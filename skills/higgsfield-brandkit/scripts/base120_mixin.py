#!/usr/bin/env python3
"""Base120 Mixin — self-contained cognitive structuring for skill scripts.

DESIGN PRINCIPLE: This file is intentionally self-contained (stdlib-only, no
imports from other skill modules). It is designed to be COPIED into a skill's
scripts/ directory and used directly. This preserves the fleet's standalone
skill principle — no shared library dependency.

USAGE (3 steps):

1. Copy this file into your skill's scripts/ directory:
   cp base120_mixin.py ~/.agents/skills/<your-skill>/scripts/

2. Import and add the flag in your script:
   from base120_mixin import Base120Formatter, add_base120_arg

   # In your argparse setup:
   parser = argparse.ArgumentParser(...)
   add_base120_arg(parser)  # adds --base120 flag
   # ... your other args ...

3. Use the formatter in your output section:
   if args.json:
       print_json(...)
   elif args.base120:
       fmt = Base120Formatter("Your Skill Name")
       fmt.header()
       fmt.section("Overview", "P6", "Point-of-View Anchoring")
       fmt.metric("Skills scanned", 42)
       fmt.finding("Missing eval suite", "CRIT",
           why="A verification skill without an eval suite has no ground truth.",
           reveals="The skill's accuracy claims are untestable.",
           action="Create an eval/ directory with corpus cases and a scorer.",
           code="DE1", code_name="Root Cause Analysis")
       fmt.footer()
   else:
       print_report(...)  # your existing human-readable output

That's it. The formatter handles:
- Header with "Base120 Cognitive Structuring" label
- Section headers with Base120 operator codes
- Findings with Why/Reveals/Action analysis
- "Base120 Applied:" footer with all codes used
- --json always takes precedence over --base120 (you control this in your if/elif)

Stdlib-only. Zero dependencies. Copy-paste safe.
"""

from __future__ import annotations

import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


# ─── Registry Resolution ────────────────────────────────────────────────
#
# The canonical Base120 registry has 120 operators across 6 families
# (P/IN/CO/DE/RE/SY × 20). We resolve it at import time from the first
# available source. If no external registry is found, a 27-entry fallback
# subset is used so scripts never break.

_FALLBACK_CODES: dict[str, str] = {
    "P1": "First Principles Framing",
    "P5": "Empathy Mapping",
    "P6": "Point-of-View Anchoring",
    "P9": "Cultural Lens Shifting",
    "P16": "Identity-Context Reciprocity",
    "CO1": "Synergy Principle",
    "CO7": "Network Effects",
    "CO11": "Pattern Composition (Tiling)",
    "CO15": "Combinatorial Design",
    "CO19": "Multi-Modal Integration",
    "DE1": "Root Cause Analysis (5 Whys)",
    "DE5": "Dimensional Reduction",
    "DE7": "Pareto Decomposition (80/20)",
    "DE17": "Orthogonalization",
    "IN5": "Negative Space Framing",
    "IN6": "Inverse/Proof by Contradiction",
    "IN8": "Contrapositive Reasoning",
    "IN16": "Inverse Optimization",
    "IN17": "Counterfactual Negation",
    "IN20": "Antigoals & Anti-Patterns Catalog",
    "RE1": "Recursive Improvement (Kaizen)",
    "RE4": "Nested Narratives",
    "RE13": "Gradient Descent Heuristic",
    "RE16": "Retrospective -> Prospective Loop",
    "RE17": "Versioning & Diff",
    "SY1": "Leverage Points",
    "SY13": "Incentive Architecture",
}


def _registry_search_paths() -> list[Path]:
    """Build ordered list of registry candidate paths."""
    home = Path.home()
    candidates = [
        # 1. Bundled copy in the skill directory (self-contained)
        Path(__file__).parent.parent / "registry" / "base120_registry.json",
        # 2. hummbl-governance canonical JSON
        home / "Projects" / "hummbl-governance" / "hummbl-governance" / "hummbl_governance"
        / "cognition" / "data" / "base120_registry.json",
        # 3. base120 repo YAML (parsed minimally)
        home / "Projects" / "base120" / "Base120_Canonical_Model_Registry.yaml",
    ]
    # 4. Explicit env var override (highest priority — inserted at front)
    env_path = os.environ.get("BASE120_REGISTRY_PATH")
    if env_path:
        candidates.insert(0, Path(env_path))
    return candidates


def _load_registry_json(path: Path) -> dict[str, str]:
    """Load a JSON registry file (list of operator objects)."""
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, list):
        raise ValueError("registry JSON must be a list of operator objects")
    codes: dict[str, str] = {}
    for entry in data:
        code_id = entry.get("id", "")
        name = entry.get("name", "")
        if code_id and name:
            codes[code_id] = name
    return codes


def _load_registry_yaml(path: Path) -> dict[str, str]:
    """Minimally parse the base120 YAML registry (no yaml dependency)."""
    codes: dict[str, str] = {}
    current_id: str | None = None
    for line in path.read_text(encoding="utf-8").splitlines():
        stripped = line.strip()
        if stripped.startswith("- id:"):
            current_id = stripped.split("id:", 1)[1].strip()
        elif stripped.startswith("name:") and current_id:
            name = stripped.split("name:", 1)[1].strip()
            codes[current_id] = name
            current_id = None
    return codes


def load_registry() -> tuple[dict[str, str], str]:
    """Load the Base120 operator registry from the first available source.

    Returns:
        Tuple of (code→name dict, source label).
        Source label is one of: "env", "bundled", "hummbl-governance",
        "base120-yaml", "fallback".
    """
    for path in _registry_search_paths():
        if not path.exists():
            continue
        try:
            if path.suffix == ".json":
                codes = _load_registry_json(path)
                if codes:
                    if os.environ.get("BASE120_REGISTRY_PATH") and path == Path(
                        os.environ["BASE120_REGISTRY_PATH"]
                    ):
                        return codes, "env"
                    return codes, "bundled" if "registry" in str(path) else "hummbl-governance"
            elif path.suffix in (".yaml", ".yml"):
                codes = _load_registry_yaml(path)
                if codes:
                    return codes, "base120-yaml"
        except (OSError, ValueError, json.JSONDecodeError):
            continue
    return _FALLBACK_CODES.copy(), "fallback"


# ─── Base120 Operator Catalog (registry-backed) ─────────────────────────

BASE120_CODES, REGISTRY_SOURCE = load_registry()
REGISTRY_COUNT = len(BASE120_CODES)


def add_base120_arg(parser: Any) -> None:
    """Add the --base120 argument to an argparse parser.

    Usage:
        parser = argparse.ArgumentParser(...)
        add_base120_arg(parser)
    """
    parser.add_argument(
        "--base120",
        action="store_true",
        help="Apply Base120 cognitive structuring to report output",
    )


def code_name(code: str) -> str:
    """Get the human-readable name for a Base120 code, or the code itself."""
    return BASE120_CODES.get(code, code)


# ─── Formatter ──────────────────────────────────────────────────────────


class Base120Formatter:
    """Cognitive structuring formatter for skill report output.

    Accumulates Base120 codes as sections and findings are added,
    then prints a "Base120 Applied:" footer at the end.
    """

    def __init__(self, skill_name: str, subtitle: str = "all") -> None:
        self.skill_name = skill_name
        self.subtitle = subtitle
        self._applied_codes: set[str] = set()
        self._lines: list[str] = []
        self._header_printed = False

    def _now(self) -> str:
        return datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")

    def header(self) -> None:
        """Print the Base120 report header. Call once at the start."""
        if self._header_printed:
            return
        self._header_printed = True
        now = self._now()
        print(f"{self.skill_name} (Base120 Cognitive Structuring) | {self.subtitle} | {now}")
        print("=" * 70)
        print()

    def section(self, title: str, code: str, code_full_name: str | None = None) -> None:
        """Print a section header with a Base120 code annotation.

        Args:
            title: Section title (e.g., "Fleet Summary")
            code: Base120 operator code (e.g., "P6")
            code_full_name: Full name of the code (e.g., "Point-of-View Anchoring").
                           If None, looked up from BASE120_CODES.
        """
        name = code_full_name or code_name(code)
        self._applied_codes.add(code)
        print(f"## {title} ({code}: {name})")

    def metric(self, label: str, value: Any, indent: int = 2) -> None:
        """Print a metric line within a section."""
        prefix = " " * indent
        print(f"{prefix}{label}: {value}")

    def metrics(self, items: dict[str, Any], indent: int = 2) -> None:
        """Print multiple metric lines."""
        for label, value in items.items():
            self.metric(label, value, indent)

    def raw(self, text: str, indent: int = 0) -> None:
        """Print a raw line (no formatting)."""
        if indent:
            print(" " * indent + text)
        else:
            print(text)

    def blank(self) -> None:
        """Print a blank line."""
        print()

    def finding(
        self,
        title: str,
        severity: str,
        why: str,
        reveals: str,
        action: str,
        code: str = "DE1",
        code_full_name: str | None = None,
        detail: str = "",
        verify_method: str | None = None,
        uncertainty: str | None = None,
        indent: int = 4,
    ) -> None:
        """Print a finding with cognitive analysis (Why/Reveals/Action).

        Args:
            title: Finding title (e.g., "Missing eval suite")
            severity: Severity level (CRIT, WARN, INFO, PASS)
            why: Why this finding matters (Base120 analysis)
            reveals: What this finding reveals about the system
            action: Recommended action to take
            code: Base120 operator code for this finding
            code_full_name: Full name of the code
            detail: Optional additional detail
            verify_method: Krineia verify-method tag (verify-after/cross-check/empirical/unverified)
            uncertainty: Krineia uncertainty level (low/medium/high/unknown) with optional basis
            indent: Indentation level for the finding block
        """
        name = code_full_name or code_name(code)
        self._applied_codes.add(code)
        prefix = " " * indent
        print(f"{prefix}[{severity:4s}] {title}" + (f" — {detail}" if detail else ""))
        print(f"{prefix}  [{code}] Why: {why}")
        print(f"{prefix}  Reveals: {reveals}")
        print(f"{prefix}  Action: {action}")
        if verify_method:
            print(f"{prefix}  Verify-method: {verify_method}")
        if uncertainty:
            print(f"{prefix}  Uncertainty: {uncertainty}")

    def analysis(
        self,
        code: str,
        why: str,
        reveals: str,
        action: str,
        code_full_name: str | None = None,
        verify_method: str | None = None,
        uncertainty: str | None = None,
        indent: int = 2,
    ) -> None:
        """Print a standalone cognitive analysis block (not tied to a finding).

        Use this for section-level analysis that doesn't map to a specific finding.
        """
        name = code_full_name or code_name(code)
        self._applied_codes.add(code)
        prefix = " " * indent
        print(f"{prefix}[{code}] Why: {why}")
        print(f"{prefix}Reveals: {reveals}")
        print(f"{prefix}Action: {action}")
        if verify_method:
            print(f"{prefix}Verify-method: {verify_method}")
        if uncertainty:
            print(f"{prefix}Uncertainty: {uncertainty}")

    def list_items(self, items: list[str], indent: int = 4, max_items: int = 10) -> None:
        """Print a list of items, truncated to max_items."""
        prefix = " " * indent
        for item in items[:max_items]:
            print(f"{prefix}{item}")
        if len(items) > max_items:
            print(f"{prefix}... and {len(items) - max_items} more")

    def footer(self) -> None:
        """Print the Base120 Applied footer. Call once at the end."""
        codes = sorted(self._applied_codes)
        print()
        print(f"Base120 Applied: {', '.join(codes)}")
        print(f"Registry: {REGISTRY_SOURCE} ({REGISTRY_COUNT} operators)")
        print("=" * 70)

    @property
    def applied_codes(self) -> set[str]:
        """Return the set of Base120 codes applied so far."""
        return self._applied_codes.copy()


# ─── Convenience: stdio fix for Windows cp1252 ──────────────────────────


def fix_stdio() -> None:
    """Reconfigure stdout/stderr for UTF-8 output on Windows.

    Call this at the top of your script if it outputs Unicode characters
    (em-dashes, arrows, etc.) and may run on Windows with cp1252 encoding.

    Usage:
        from base120_mixin import fix_stdio
        fix_stdio()
    """
    for stream in (sys.stdout, sys.stderr):
        reconfigure = getattr(stream, "reconfigure", None)
        if reconfigure:
            reconfigure(encoding="utf-8", errors="replace")


# ─── Self-test ──────────────────────────────────────────────────────────


def _self_test() -> int:
    """Run a self-test to verify the formatter works correctly."""
    fix_stdio()

    fmt = Base120Formatter("Test Skill", "self-test")
    fmt.header()

    fmt.section("Overview", "P6")
    fmt.metric("Total items", 42)
    fmt.metric("Pass rate", "95%")
    fmt.blank()

    fmt.section("Findings", "DE1", "Root Cause Analysis")
    fmt.finding(
        title="Missing eval suite",
        severity="CRIT",
        why="A verification skill without an eval suite has no ground truth.",
        reveals="The skill's accuracy claims are untestable.",
        action="Create an eval/ directory with corpus cases and a scorer.",
        code="DE1",
    )
    fmt.blank()

    fmt.section("Recommendations", "IN20", "Antigoals & Anti-Patterns Catalog")
    fmt.analysis(
        code="IN20",
        why="Each unfixed finding is an anti-pattern that propagates when synced.",
        reveals="The fleet has gaps — skills are created faster than hardened.",
        action="Block sync for CRIT skills; batch-create eval suites for WARN skills.",
    )
    fmt.footer()

    # Verify codes were tracked
    expected = {"P6", "DE1", "IN20"}
    actual = fmt.applied_codes
    if expected.issubset(actual):
        print("\nSELF-TEST PASSED: all expected codes tracked")
        return 0
    else:
        print(f"\nSELF-TEST FAILED: expected {expected}, got {actual}")
        return 1


if __name__ == "__main__":
    sys.exit(_self_test())
