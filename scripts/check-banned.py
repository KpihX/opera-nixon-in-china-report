#!/usr/bin/env python3
"""Pre-ship scan for non-human Unicode in the report's source prose."""
from pathlib import Path

BANNED = (
    "\u2014\u2013\u2012\u2015\u2026"
    "\u201c\u201d\u2018\u2019\u2022\u2192"
    "\u00a0\u202f\u2009\u200b\ufeff"
    "\u00d7\u2264\u2265\u2260\u2081\u00b2\u25c6\u25aa"
)
ROOT = Path(__file__).resolve().parent.parent
FILES = [
    ROOT / "main.tex",
    ROOT / "README.md",
    ROOT / "AGENTS.md",
    ROOT / "FINAL.md",
    ROOT / "refs" / "SOURCES.md",
]

hits = []
for path in FILES:
    if not path.exists():
        continue
    for index, char in enumerate(path.read_text(encoding="utf-8")):
        if char in BANNED:
            hits.append((str(path.relative_to(ROOT)), index, hex(ord(char))))

if hits:
    for hit in hits[:50]:
        print("BANNED", *hit)
    print("check-banned FAILED:", len(hits), "non-human codepoint(s)")
    raise SystemExit(1)

print("check-banned OK: no banned Unicode in report sources")
