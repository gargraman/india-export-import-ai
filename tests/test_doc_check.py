"""Tests for scripts/doc_check.py using the bundled example shipments. Run: python3 -m pytest tests/"""
import copy
import json
import os
import sys
import unittest

HERE = os.path.dirname(__file__)
sys.path.insert(0, os.path.join(HERE, "..", "scripts"))
import doc_check as C  # noqa: E402

CLEAN = json.load(open(os.path.join(HERE, "..", "scripts", "schema", "shipment.example.json"), encoding="utf-8"))
BAD = json.load(open(os.path.join(HERE, "..", "scripts", "examples", "shipment_with_errors.json"), encoding="utf-8"))


def fails(ship):
    return [r for r in C.check(ship).rows if r["status"] == "FAIL"]


def mutate(**docs):
    s = copy.deepcopy(CLEAN)
    for d, fields in docs.items():
        s["documents"][d].update(fields)
    return s


class Examples(unittest.TestCase):
    def test_clean_has_no_fail(self):
        self.assertEqual(fails(CLEAN), [])

    def test_planted_errors_caught(self):
        f = fails(BAD)
        self.assertTrue(any(r["check"] == "gross_weight_kg" and r["docs"] == "packing_list ↔ bl" for r in f))
        self.assertTrue(any(r["tag"] == "W-62" and "invoice_no" in r["check"] for r in f))

    def test_cli_exit_codes(self):
        self.assertEqual(C.main([os.path.join(HERE, "..", "scripts", "schema", "shipment.example.json")]), 0)
        self.assertEqual(C.main([os.path.join(HERE, "..", "scripts", "examples", "shipment_with_errors.json")]), 1)


class Rules(unittest.TestCase):
    def test_line_arithmetic(self):
        s = copy.deepcopy(CLEAN)
        s["documents"]["invoice"]["lines"][0]["amount"] = 19000
        checks = {r["check"] for r in fails(s)}
        self.assertIn("invoice arithmetic", checks)
        self.assertIn("invoice total", checks)

    def test_net_over_gross(self):
        self.assertTrue(any(r["check"] == "net ≤ gross" for r in fails(mutate(packing_list={"net_weight_kg": 11000}))))

    def test_lc_amount_tolerance(self):
        self.assertEqual(fails(mutate(lc={"amount": 28600})), [])          # 28600*1.05 = 30030 >= 30000
        self.assertTrue(fails(mutate(lc={"amount": 28500})))               # 29925 < 30000

    def test_late_shipment_and_presentation(self):
        f = {r["check"] for r in fails(mutate(bl={"shipment_date": "2027-01-16"}))}
        self.assertIn("on-board date ≤ LC 44C", f)
        s = copy.deepcopy(CLEAN)
        s["presentation_date"] = "2027-01-26"                               # 04-01 + 21d = 25-01
        self.assertIn("presentation within period/expiry", {r["check"] for r in fails(s)})

    def test_lc_description_must_appear_in_invoice(self):
        self.assertTrue(any(r["tag"] == "W-53" for r in fails(mutate(lc={"description": "Brass kitchen sinks"}))))

    def test_insurance(self):
        self.assertTrue(fails(mutate(insurance={"insured_value": 32000})))  # < 110% of 30000
        self.assertTrue(fails(mutate(insurance={"cover_date": "2027-01-05"})))

    def test_freight_prepaid_vs_incoterm(self):
        self.assertTrue(any(r["check"] == "B/L freight vs incoterm" for r in fails(mutate(bl={"freight": "collect"}))))

    def test_rule_96a_warning(self):
        s = mutate(invoice={"invoice_date": "2026-09-20"}, sb={"invoice_date": "2026-09-20"},
                   gst_invoice={"invoice_date": "2026-09-20"})
        self.assertTrue(any(r["tag"] == "W-06" for r in C.check(s).rows))

    def test_missing_invoice(self):
        self.assertTrue(fails({"documents": {"bl": {}}}))


if __name__ == "__main__":
    unittest.main()
