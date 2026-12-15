"""Tests for scripts/check_freshness.py on a synthetic skill tree. Run: python3 -m pytest tests/"""
import contextlib
import io
import os
import pathlib
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
import check_freshness as F  # noqa: E402

REGISTRY = """# SOURCE REGISTRY
| Source | Last verified |
|---|---|
| RBI | 2026-12-01 |

## Time-critical watchlist
| Item | Date | Action |
|---|---|---|
| RoDTEP validity | 31-12-2026 | re-check |
| COGSA | in force since 10-09-2025 | none |

## Other
"""


def tree(files: dict) -> pathlib.Path:
    root = pathlib.Path(tempfile.mkdtemp())
    for rel, text in files.items():
        p = root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")
    return root


def run(root, *args):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        code = F.main(["--root", str(root), *args])
    return code, buf.getvalue()


class Freshness(unittest.TestCase):
    def setUp(self):
        self.root = tree({
            "references/SOURCE_REGISTRY.md": REGISTRY,
            "references/GST.md": "Rate [VOLATILE]. Last verified 2026-12-01.\nSee workflows/ok.md",
            "workflows/ok.md": "uses `scripts/missing.py`",
            ".claude/worktrees/x/references/GST.md": "BROKEN workflows/nothing.md",
        })

    def test_broken_link_and_hidden_dirs_skipped(self):
        code, out = run(self.root, "--today", "2026-12-15")
        self.assertEqual(code, 1)
        self.assertIn("BROKEN workflows/ok.md: scripts/missing.py", out)
        self.assertNotIn("nothing.md", out)   # .claude/ copies are ignored

    def test_watchlist_soon_vs_pastdue(self):
        _, out = run(self.root, "--today", "2026-12-15")
        self.assertIn("SOON   watchlist 'RoDTEP validity'", out)
        self.assertNotIn("COGSA", out)
        _, out = run(self.root, "--today", "2027-01-05")
        self.assertIn("PASTDUE watchlist 'RoDTEP validity'", out)

    def test_stale_dates(self):
        _, out = run(self.root, "--today", "2027-04-15", "--days", "90")
        self.assertIn("STALE  references/GST.md", out)

    def test_nodate_warning(self):
        (self.root / "references" / "X.md").write_text("Duty 10% [VOLATILE]", encoding="utf-8")
        _, out = run(self.root, "--today", "2026-12-15")
        self.assertIn("NODATE references/X.md", out)

    def test_clean_tree_passes(self):
        (self.root / "workflows" / "ok.md").write_text("fine", encoding="utf-8")
        code, _ = run(self.root, "--today", "2026-12-01")
        self.assertEqual(code, 0)


if __name__ == "__main__":
    unittest.main()
