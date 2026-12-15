#!/usr/bin/env python3
"""
check_freshness.py — maintenance linter for the india-exim-intelligence skill (stdlib only).

USAGE
    python3 scripts/check_freshness.py              # default: stale if Last verified > 90 days
    python3 scripts/check_freshness.py --days 30
    python3 scripts/check_freshness.py --today 2027-01-05   # simulate a date
    python3 scripts/check_freshness.py --root PATH          # lint another copy of the skill

CHECKS
  1. Stale verification dates: any YYYY-MM-DD in a 'Last verified' column/line older than --days.
  2. UNVERIFIED markers: counts per file (informational).
  3. Watchlist expiry: rows in SOURCE_REGISTRY 'Time-critical watchlist' whose date (DD-MM-YYYY) is
     within 30 days or already past → warn (e.g. RoDTEP 31-12-2026).
  4. Broken internal links: references to `*.md` / `scripts/*.py` paths that don't exist.
  5. Reference files that contain [VOLATILE] facts but no 'Last verified' date (warn only).
Exit code 1 if any stale date, past-due watchlist item, or broken link is found.
"""
from __future__ import annotations

import argparse
import datetime as dt
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
ISO = re.compile(r"\b(20\d\d-\d\d-\d\d)\b")
DMY = re.compile(r"\b(\d\d)-(\d\d)-(20\d\d)\b")
LINK = re.compile(r"(?:references|workflows|templates|tests|scripts)/[A-Za-z0-9_./-]+\.(?:md|py|json)")
BARE_REF = re.compile(r"\b([A-Z][A-Z_]+\.md)\b")


def md_files(root: pathlib.Path):
    """All .md files under root, skipping hidden dirs (.git, .claude/worktrees copies, caches)."""
    return sorted(p for p in root.rglob("*.md") if not any(part.startswith(".") for part in p.relative_to(root).parts))


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--days", type=int, default=90)
    ap.add_argument("--today", type=lambda s: dt.date.fromisoformat(s), default=dt.date.today())
    ap.add_argument("--root", type=pathlib.Path, default=ROOT, help="skill root (default: this script's parent)")
    a = ap.parse_args(argv)
    root = a.root.resolve()
    problems = 0
    ref_names = {p.name for p in (root / "references").glob("*.md")}

    print(f"== Freshness check (today={a.today}, stale>{a.days}d) ==")
    for f in md_files(root):
        rel = f.relative_to(root)
        text = f.read_text(encoding="utf-8")
        # 1. stale dates on lines mentioning verification or in register tables
        for n, line in enumerate(text.splitlines(), 1):
            if "verified" in line.lower() or (rel.name == "SOURCE_REGISTRY.md" and line.startswith("|")):
                for d in ISO.findall(line):
                    age = (a.today - dt.date.fromisoformat(d)).days
                    if age > a.days:
                        print(f"STALE  {rel}:{n}  {d} ({age}d old)")
                        problems += 1
        # 5. volatile facts with no verification date anywhere in the file
        if rel.parts[0] == "references" and "[VOLATILE]" in text and "last verified" not in text.lower():
            print(f"NODATE {rel}: has [VOLATILE] facts but no 'Last verified' date")
        # 2. unverified count
        c = text.count("UNVERIFIED")
        if c and rel.parts[0] == "references":
            print(f"INFO   {rel}: {c} UNVERIFIED marker(s)")
        # 4. links
        for m in LINK.findall(text):
            target = root / m
            if not target.exists():
                print(f"BROKEN {rel}: {m}")
                problems += 1
        if rel.parts[0] in ("workflows", "references") or rel.name == "SKILL.md":
            for m in BARE_REF.findall(text):
                if m in ("SKILL.md", "README.md", "CHANGELOG.md", "MEMORY.md") or m in ref_names:
                    continue
                print(f"BROKEN {rel}: bare reference {m} not in references/")
                problems += 1

    # 3. watchlist
    reg = root / "references" / "SOURCE_REGISTRY.md"
    if reg.exists():
        sect = reg.read_text(encoding="utf-8").split("## Time-critical watchlist", 1)
        if len(sect) == 2:
            body = sect[1].split("\n## ", 1)[0]
            for line in body.splitlines():
                cols = [c.strip() for c in line.split("|")]
                if not line.startswith("|") or len(cols) < 3:
                    continue
                item, date_col = cols[1], cols[2]
                if "since" in date_col.lower():   # informational "in force since" rows aren't deadlines
                    continue
                for dd, mm, yy in dict.fromkeys(DMY.findall(date_col)):
                    d = dt.date(int(yy), int(mm), int(dd))
                    delta = (d - a.today).days
                    if delta < 0:
                        print(f"PASTDUE watchlist '{item}' date {d} passed {-delta}d ago, update registry/references")
                        problems += 1
                    elif delta <= 30:
                        print(f"SOON   watchlist '{item}' date {d} in {delta}d")

    print(f"== {problems} problem(s) ==")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
