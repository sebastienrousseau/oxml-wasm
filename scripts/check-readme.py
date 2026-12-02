#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Fail if README.md drifts from the portfolio README template.

The template (README-TEMPLATE.md in sebastienrousseau/standards) fixes
the level-2 headings and their order, so every repository's README can
be read the same way. This checks the two things a reviewer misses:
a heading added, dropped or moved, and a `{{PLACEHOLDER}}` left behind
outside code. Standard library only.
"""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
HEADINGS = [
    "Contents",
    "Install",
    "Requirements",
    "Quick Start",
    "The {project} ecosystem",
    "Capabilities at a glance",
    "Ecosystem comparison",
    "Benchmarks",
    "Features",
    "Configuration",
    "Examples",
    "When not to use {project}",
    "Development",
    "Security",
    "Documentation",
    "Stability guarantees",
    "License",
]
TITLE = re.compile(r'<h1 align="center">([^<]+)</h1>')
TOKEN = re.compile(r"\{\{\s*[A-Z][A-Z0-9_]*\s*\}\}")
FENCED = re.compile(r"(?ms)^[ \t]*(```|~~~).*?^[ \t]*\1[ \t]*$")
INLINE = re.compile(r"`[^`\n]*`")


def required_headings(project: str) -> list[str]:
    return [h.format(project=project) for h in HEADINGS]


def problems(text: str) -> list[str]:
    title = TITLE.search(text)
    if not title:
        return ['centered <h1 align="center"> project title missing']
    prose = INLINE.sub("", FENCED.sub("", text))
    found = [f"unresolved template variable: {t}" for t in TOKEN.findall(prose)]
    actual = re.findall(r"(?m)^## ([^\n]+)$", FENCED.sub("", text))
    required = required_headings(title.group(1).strip())
    if actual != required:
        drift = [f"missing heading: {h}" for h in required if h not in actual]
        drift += [f"unexpected heading: {h}" for h in actual if h not in required]
        found += drift or ["required headings are out of order"]
    return found


def main() -> int:
    found = problems((ROOT / "README.md").read_text())
    for problem in found:
        print(f"README.md: {problem}")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
