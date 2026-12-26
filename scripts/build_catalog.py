#!/usr/bin/env python3
"""Regenerate the README skills catalog from skills/*/SKILL.md frontmatter.

Source of truth: each skill's own SKILL.md frontmatter (name, description,
author, license, category). The catalog is split into Universal skills and
Fleet Operations skills (category: fleet-ops) so HUMMBL-internal workflows are
visibly separated from the generic public catalog.

Usage: python scripts/build_catalog.py [--check]
  --check  verify README catalog matches generated output without writing.
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILLS = os.path.join(ROOT, "skills")
README = os.path.join(ROOT, "README.md")
NOT_LISTED = "Not listed"

# Credited in ATTRIBUTION.md, not in the skill itself. The document skills are
# unmodified copies, so their files must not be edited to add an author.
CREDITED = {name: "Anthropic" for name in ("docx", "pdf", "pptx", "xlsx")}


def author(name, fm):
    """Never assume HUMMBL wrote a skill that doesn't name its author."""
    if fm.get("author"):
        return cell(fm["author"])
    if name.startswith("aws-"):
        return "Amazon Web Services"
    return CREDITED.get(name, NOT_LISTED)


def frontmatter(path):
    """Minimal YAML-subset parser: top-level scalars, folded/literal blocks,
    and one level of nested maps (e.g. metadata.author)."""
    text = open(path, encoding="utf-8", errors="replace").read()
    if not text.startswith("---"):
        return {}
    end = text.find("\n---", 3)
    if end == -1:
        return {}
    lines = text[3:end].splitlines()
    fields = {}
    section = None
    i = 0

    def plain_continuations():
        """Consume indented continuation lines of a plain (unquoted,
        non-block) YAML scalar. Stops at the next key-looking line or at a
        non-indented line."""
        nonlocal i
        buf = []
        while i < len(lines):
            nxt = lines[i]
            if not nxt.startswith((" ", "\t")):
                break
            cont = nxt.strip()
            if not cont:
                buf.append(cont)
                i += 1
                continue
            if cont.startswith("-") or re.match(r"^[A-Za-z0-9_-]+:(\s|$)", cont):
                break
            buf.append(cont)
            i += 1
        return [b for b in buf if b]

    while i < len(lines):
        line = lines[i]
        i += 1
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        top = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", line)
        nested = re.match(r"^\s+([A-Za-z0-9_-]+):\s*(.*)$", line)
        if top:
            key, val = top.group(1).lower(), top.group(2).strip()
            section = key if val == "" else None
            if val in (">", "|", ">-", "|-", ">+", "|+"):
                buf = []
                while i < len(lines) and (lines[i].startswith((" ", "\t")) or not lines[i].strip()):
                    buf.append(lines[i].strip())
                    i += 1
                fields[key] = " ".join(b for b in buf if b)
            elif val:
                fields[key] = " ".join(
                    [val.strip('"').strip("'")] + plain_continuations()
                )
        elif nested and section == "metadata":
            key, val = nested.group(1).lower(), nested.group(2).strip()
            if val in (">", "|", ">-", "|-", ">+", "|+"):
                buf = []
                while i < len(lines) and (lines[i].startswith((" ", "\t")) or not lines[i].strip()):
                    buf.append(lines[i].strip())
                    i += 1
                fields[key] = " ".join(b for b in buf if b)
            elif val:
                fields.setdefault(
                    key, " ".join([val.strip('"').strip("'")] + plain_continuations())
                )
    return fields


def cell(text):
    return (text or "").replace("|", "\\|").replace("\n", " ").strip()


def collect():
    rows = []
    for name in sorted(os.listdir(SKILLS)):
        path = os.path.join(SKILLS, name, "SKILL.md")
        if not os.path.isfile(path):
            continue
        fm = frontmatter(path)
        raw = open(path, encoding="utf-8", errors="replace").read()
        rows.append({
            "dir": name,
            "name": fm.get("name") or name,
            "desc": cell(fm.get("description")) or "—",
            "author": author(name, fm),
            "license": cell(fm.get("license")) or "Apache-2.0",
            "fleet": fm.get("category") == "fleet-ops",
            "internal": "~/.agents" in raw,
        })
    return rows


def table(rows):
    out = [
        "| Skill | Author / Upstream | License | Description |",
        "|:---|:---|:---|:---|",
    ]
    for r in rows:
        marker = " †" if r.get("internal") and not r["fleet"] else ""
        out.append(
            f"| [`{r['name']}`](skills/{r['dir']}/SKILL.md){marker} | {r['author']} | "
            f"{r['license']} | {r['desc']} |"
        )
    return "\n".join(out)


def catalog_section(rows):
    universal = [r for r in rows if not r["fleet"]]
    fleet = [r for r in rows if r["fleet"]]
    upstream = sorted({r["author"] for r in rows if r["author"] != NOT_LISTED and not r["author"].startswith("HUMMBL")})
    parts = [
        f"## Skills Catalog ({len(rows)} Total)",
        "",
        "This catalog is generated from each skill's `SKILL.md` frontmatter by "
        "`scripts/build_catalog.py`. Regenerate with "
        "`python scripts/build_catalog.py` after adding or editing skills.",
        "",
        f"### Universal skills ({len(universal)})",
        "",
        "Skills marked † contain references to the `~/.agents` runtime path "
        "in their `SKILL.md`; they are published for reference but assume "
        "the HUMMBL runtime environment.",
        "",
        table(universal),
        "",
        f"### Fleet operations skills ({len(fleet)})",
        "",
        "Skills tagged `category: fleet-ops` in their `SKILL.md` frontmatter "
        "(coordination bus, AARs, guardrails, mesh ops). Published for fleet "
        "reference; many assume the HUMMBL runtime environment "
        "(`~/.agents`, the coordination bus).",
        "",
        table(fleet),
        "",
        "## Upstream Licensing & Attribution",
        "",
        "This repository contains HUMMBL's own skills and skills copied from "
        "other authors. Skills that list HUMMBL as the author are licensed "
        "under [Apache-2.0](LICENSE) unless their own `license` field says "
        "otherwise. Skills by other authors keep their original license and "
        "copyright, as recorded in [ATTRIBUTION.md](ATTRIBUTION.md).",
        "",
        f"\"{NOT_LISTED}\" means the skill doesn't name its author and nobody "
        "has confirmed who wrote it. Check where it came from before reusing it.",
        "",
    ]
    if upstream:
        parts.append(
            "Upstream-attributed authors in this catalog: "
            + ", ".join(f"{a}" for a in upstream)
            + "."
        )
        parts.append("")
    return "\n".join(parts)


def main():
    rows = collect()
    section = catalog_section(rows)
    readme = open(README, encoding="utf-8").read()
    start = readme.index("## Skills Catalog")
    end = readme.index("## Upstream Licensing & Attribution")
    # keep everything before catalog + everything after the old attribution
    # section's trailing content: attribution section ends at EOF here, but be
    # safe and preserve any content after the attribution heading's list.
    tail_marker = "See [ATTRIBUTION.md](ATTRIBUTION.md)"
    tail_at = readme.find(tail_marker, end)
    if tail_at != -1:
        tail_end = readme.find("\n", tail_at)
        suffix = readme[tail_end:] if tail_end != -1 else ""
    else:
        suffix = ""
    new = (readme[:start] + section + suffix).rstrip("\n") + "\n"
    if "--check" in sys.argv:
        if new == readme:
            print("catalog up to date")
            return 0
        print("catalog stale")
        return 1
    open(README, "w", encoding="utf-8", newline="\n").write(new)
    print(f"catalog regenerated: {len(rows)} skills "
          f"({sum(1 for r in rows if r['fleet'])} fleet-ops)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
