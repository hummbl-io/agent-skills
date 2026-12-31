# Copyright 2026 Reuben Bowlby
# SPDX-License-Identifier: Apache-2.0
"""Offline tests for the arXiv scripts, with a fake HTTP client.

Run from the skill folder: python -m unittest discover -s tests
"""

import argparse
import contextlib
import importlib
import io
import json
import pathlib
import sys
import tempfile
import types
import unittest
from unittest import mock

SCRIPTS = pathlib.Path(__file__).resolve().parents[1] / "scripts"
FEED = (
    b'<feed xmlns="http://www.w3.org/2005/Atom"><entry>'
    b"<id>http://arxiv.org/abs/2305.10601v1</id><title>A paper</title>"
    b"</entry></feed>"
)


class HttpError(Exception):
  def __init__(self, status_code):
    super().__init__(status_code)
    self.status_code = status_code


class FakeClient:
  reply = b""
  urls = []

  def __init__(self, base_url, qps):
    self.urls.append(base_url)

  def fetch_bytes(self, url):
    self.urls.append(url)
    if isinstance(self.reply, Exception):
      raise self.reply
    return self.reply


class ArxivScriptsTest(unittest.TestCase):

  def setUp(self):
    http_client = types.SimpleNamespace(
        HttpClient=FakeClient, HttpError=HttpError
    )
    FakeClient.urls = []
    names = ("download_paper", "download_paper_source", "search_arxiv")
    fake = {"polite_http": types.SimpleNamespace(http_client=http_client)}
    for patch in (
        mock.patch.dict(sys.modules, fake),
        mock.patch.object(sys, "path", [str(SCRIPTS), *sys.path]),
        mock.patch.object(sys, "dont_write_bytecode", True),
    ):
      patch.start()
      self.addCleanup(patch.stop)
    for name in names:
      sys.modules.pop(name, None)
    self.paper, self.source, self.search = map(importlib.import_module, names)

  def run_script(self, function, **kwargs):
    out, err, code = io.StringIO(), io.StringIO(), 0
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
      try:
        function(argparse.Namespace(**kwargs))
      except SystemExit as stop:
        code = stop.code
    return code, out.getvalue(), err.getvalue()

  def downloads(self, output):
    yield self.source.download_source, {"id": "1", "output": output}
    for kind in ("pdf", "html"):
      yield self.paper.download_paper, {
          "id": "1", "format": kind, "output": output,
      }

  def test_missing_file_fails_and_leaves_an_old_file_alone(self):
    FakeClient.reply = HttpError(404)
    with tempfile.TemporaryDirectory() as folder:
      old = pathlib.Path(folder) / "paper"
      old.write_bytes(b"old")
      for function, kwargs in self.downloads(str(old)):
        with self.subTest(**kwargs):
          code, out, err = self.run_script(function, **kwargs)
          self.assertEqual(code, 1)
          self.assertNotIn("Success", out)
          self.assertIn("Nothing was written", err)
          self.assertEqual(old.read_bytes(), b"old")

  def test_other_http_errors_are_raised(self):
    FakeClient.reply = HttpError(503)
    for function, kwargs in self.downloads("unused"):
      with self.subTest(**kwargs), self.assertRaises(HttpError):
        self.run_script(function, **kwargs)

  def test_download_succeeds(self):
    FakeClient.reply = b"new"
    with tempfile.TemporaryDirectory() as folder:
      path = pathlib.Path(folder) / "paper"
      for function, kwargs in self.downloads(str(path)):
        with self.subTest(**kwargs):
          path.write_bytes(b"old")
          self.assertEqual(self.run_script(function, **kwargs)[0], 0)
          self.assertEqual(path.read_bytes(), b"new")

  def test_search_prints_one_json_object_and_uses_https(self):
    FakeClient.reply = FEED
    code, out, _ = self.run_script(
        self.search.search_arxiv, query="q", id_list=None, start=0,
        max_results=1, sort_by=None, sort_order=None,
    )
    self.assertEqual(code, 0)
    self.assertEqual(json.loads(out)["papers"][0]["id"], "2305.10601v1")
    for url in FakeClient.urls:
      self.assertTrue(url.startswith("https://"), url)


if __name__ == "__main__":
  unittest.main()
