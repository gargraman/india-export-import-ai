"""Offline tests for scripts/trade_niche.py (no network). Run: python3 -m pytest tests/"""
import csv
import json
import os
import sys
import tempfile
import unittest
import pathlib

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
import trade_niche as T  # noqa: E402

M = 1e6


def write(d, name, rows):
    with open(d / name, "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["reporter", "partner", "flow", "period", "hs", "value_usd", "net_kg"])
        for hs, period, v in rows:
            w.writerow(["x", "x", "x", period, hs, v, ""])


class Helpers(unittest.TestCase):
    def test_growth_needs_min_base(self):
        self.assertIsNone(T.growth(T.MIN_BASE - 1, 100 * M))
        self.assertAlmostEqual(T.growth(10 * M, 15 * M), 0.5)

    def test_flags(self):
        self.assertIn("CBAM", T.flag("7308"))
        self.assertIn("EUDR", T.flag("0901"))
        self.assertIn("SPS", T.flag("0405"))
        self.assertIn("GMP", T.flag("3004"))
        self.assertEqual(T.flag("7113"), "")

    def test_formatting(self):
        self.assertEqual(T.fp(None), "—")
        self.assertEqual(T.fp(0.25), "+25%")
        self.assertEqual(T.fm(1234 * M), "1,234")


class EndToEnd(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        d = self.d = pathlib.Path(self.tmp.name)
        # India exports: 7113 = 1000 (latest), 8471 = 1000, 2709 (fuel, excluded) = 5000
        write(d, "in_x_world.csv", [("7113", "2022", 800 * M), ("7113", "2025", 1000 * M),
                                    ("8471", "2025", 1000 * M), ("2709", "2025", 5000 * M)])
        # EU imports from India: 7113 = 50, 8471 = 350 → ratio = 400/2000 = 20% (fuel ignored)
        write(d, "eu_m_india.csv", [("7113", "2025", 50 * M), ("8471", "2025", 350 * M)])
        write(d, "eu_m_world.csv", [("7113", "2022", 600 * M), ("7113", "2025", 900 * M),
                                    ("8471", "2025", 5000 * M), ("1006", "2025", 900 * M)])
        write(d, "in_m_world.csv", [("8504", "2022", 100 * M), ("8504", "2025", 300 * M)])
        write(d, "in_m_china.csv", [("8504", "2025", 180 * M)])
        write(d, "eu_x_india.csv", [("8504", "2025", 60 * M)])
        write(d, "eu_m_china.csv", [])
        self.hs = d / "HS.json"
        self.hs.write_text(json.dumps({"results": [
            {"id": "7113", "text": "7113 - Jewellery"}, {"id": "8471", "text": "8471 - Computers"},
            {"id": "8504", "text": "8504 - Transformers"}]}))
        self.out, self.csv = d / "r.md", d / "m.csv"
        T.main(["--dir", str(d), "--base", "2022", "--latest", "2025", "--hs-ref", str(self.hs),
                "--out", str(self.out), "--csv", str(self.csv)])
        self.rows = {r["hs"]: r for r in csv.DictReader(open(self.csv))}
        self.md = self.out.read_text()

    def tearDown(self):
        self.tmp.cleanup()

    def test_eu_ratio_excludes_fuels(self):
        self.assertIn("**20.0%**", self.md)
        self.assertNotIn("2709", self.rows)

    def test_gap(self):
        # 7113: 1000 × 20% − 50 = 150 ; 8471: 1000 × 20% − 350 < 0 → 0
        self.assertAlmostEqual(float(self.rows["7113"]["gap"]), 150 * M)
        self.assertEqual(float(self.rows["8471"]["gap"]), 0.0)

    def test_fta_excluded_marked_and_dropped_from_gap_table(self):
        self.assertEqual(self.rows["1006"]["eu_fta_excluded"], "True")
        section1 = self.md.split("## 2.")[0]
        self.assertIn("| 7113 |", section1)
        self.assertNotIn("| 1006 |", section1)

    def test_import_shares(self):
        r = self.rows["8504"]
        self.assertAlmostEqual(float(r["cn_share_in_m"]), 0.6)
        self.assertAlmostEqual(float(r["eu_share_in_m"]), 0.2)
        self.assertAlmostEqual(float(r["in_m_g"]), 2.0)
        self.assertIn("| 8504 |", self.md.split("## 5.")[1])  # tilt: ≥150M, EU 20%, China 60%


if __name__ == "__main__":
    unittest.main()
