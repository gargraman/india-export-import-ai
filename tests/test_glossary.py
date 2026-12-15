"""Format and safety checks for references/GLOSSARY.md. Run: python3 -m pytest tests/"""
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GLOSSARY = ROOT / "references" / "GLOSSARY.md"
sys.path.insert(0, str(ROOT / "scripts"))
import render_flow as R  # noqa: E402

# Volatile facts must not creep into meanings/analogies: they live in the home reference.
VOLATILE = re.compile(r"\d\s*%|₹|\b\d+\s*(day|days|month|months|year|years|lakh|crore|hours?)\b|\b(19|20)\d{2}\b", re.I)
LINK = re.compile(r"(workflows/)?([A-Za-z_]+\.md)")
MUST_HAVE = ["IEC", "AD code", "GSTIN", "ICEGATE", "LUT", "BE", "SB", "LEO", "HS code", "B/L", "LC", "D/P", "D/A",
             "FOB", "CIF", "EDPMS", "IDPMS", "e-BRC", "RoDTEP", "Demurrage", "Detention", "CB", "BIS", "FTA"]


def rows():
    """Yield (section, cells) for every data row of the 5-column tables."""
    section = ""
    for line in GLOSSARY.read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            section = line
            continue
        s = line.strip()
        if not (s.startswith("|") and s.endswith("|")):
            continue
        cells = [c.strip() for c in s[1:-1].split("|")]
        if cells[0] in ("Term", "Pair") or set(cells[0]) <= set("-: "):
            continue
        yield section, cells


@unittest.skipUnless(GLOSSARY.is_file(), "GLOSSARY.md not present")
class Glossary(unittest.TestCase):
    def test_last_verified_line(self):
        self.assertRegex(GLOSSARY.read_text(encoding="utf-8")[:600], r"Last verified: \d{4}-\d{2}-\d{2}")

    def test_column_counts(self):
        for section, cells in rows():
            want = 3 if "Easily confused" in section else 5
            self.assertEqual(len(cells), want, f"{section}: {cells[0]!r} has {len(cells)} cells")

    def test_no_duplicate_terms(self):
        seen = {}
        for section, cells in rows():
            if len(cells) != 5:
                continue
            for alias in (a.strip().strip("`") for a in cells[0].split(" / ")):
                self.assertNotIn(alias, seen, f"{alias!r} in {section} and {seen.get(alias)}")
                seen[alias] = section

    def test_no_volatile_numbers_in_meaning_or_analogy(self):
        for _, cells in rows():
            if len(cells) == 5:
                for col in (cells[2], cells[3]):
                    self.assertIsNone(VOLATILE.search(col), f"{cells[0]}: volatile number in {col!r}")

    def test_meaning_is_one_line_and_filled(self):
        for _, cells in rows():
            if len(cells) == 5:
                self.assertTrue(cells[2] and cells[3], f"{cells[0]}: empty meaning/analogy")
                self.assertLessEqual(len(cells[2].split()), 35, f"{cells[0]}: meaning too long")

    def test_where_used_links_resolve(self):
        for _, cells in rows():
            if len(cells) != 5:
                continue
            links = LINK.findall(cells[4])
            self.assertTrue(links, f"{cells[0]}: no 'where used' link")
            for wf, name in links:
                path = ROOT / ("workflows" if wf else "references") / name
                self.assertTrue(path.is_file(), f"{cells[0]}: {wf}{name} does not exist")

    def test_core_terms_present_and_loadable(self):
        g = R.load_glossary(GLOSSARY)
        self.assertGreaterEqual(len({v["term"] for v in g.values()}), 120)
        for t in MUST_HAVE:
            self.assertIn(t, g, f"core term {t} missing")

    def test_confused_pairs_table(self):
        pairs = [c[0] for s, c in rows() if "Easily confused" in s]
        self.assertGreaterEqual(len(pairs), 5)
        text = " ".join(pairs)
        for needle in ("e-BRC", "Demurrage", "D/P", "FOB"):
            self.assertIn(needle.lower(), text.lower())


if __name__ == "__main__":
    unittest.main()
