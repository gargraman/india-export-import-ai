"""Hand-computed tests for scripts/export_cost.py. Run: python3 -m pytest tests/"""
import copy
import os
import sys
import unittest
from decimal import Decimal

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
import export_cost as X  # noqa: E402

BASE = {
    "currency": "USD", "incoterm": "FOB", "quantity": 100, "price_per_unit_fc": 10,
    "export_fx": 80, "bank_fx": 80,
    "costs_inr": {"procurement": 60000, "local": 10000},
    "bank_charges_inr": 2000,
    "incentives": {"rodtep_pct": 1, "scrip_realisation_pct": 90, "drawback_pct": 2},
    "leo_date": "2026-12-20",
    "sources": {"rodtep_pct": "test", "drawback_pct": "test"},
}


def run(**over):
    d = copy.deepcopy(BASE)
    d.update(over)
    return X.compute(d)


class FobBasics(unittest.TestCase):
    def test_fob_lines(self):
        L = run()["lines"]
        self.assertEqual(L["invoice_value_fc"], Decimal(1000))
        self.assertEqual(L["fob_inr_export_rate"], Decimal(80000))
        self.assertEqual(L["realisation_inr"], Decimal(80000))
        self.assertEqual(L["total_cost"], Decimal(72000))
        self.assertEqual(L["rodtep_net_of_scrip_discount"], Decimal(720))   # 80000*1%*90%
        self.assertEqual(L["drawback"], Decimal(1600))                      # 80000*2%
        self.assertEqual(L["margin_without_incentives"], Decimal(8000))
        self.assertEqual(L["margin_with_incentives"], Decimal(10320))
        self.assertEqual(L["margin_pct_without"], Decimal("10.0"))

    def test_cif_strips_freight_from_fob_and_adds_cost(self):
        o = run(incoterm="CIF", freight_fc=80, insurance_fc=20)
        L = o["lines"]
        self.assertEqual(L["fob_value_fc"], Decimal(900))
        self.assertEqual(L["fob_inr_export_rate"], Decimal(72000))
        self.assertEqual(L["carriage_paid_by_you"], Decimal(8000))
        self.assertEqual(L["drawback"], Decimal(1440))

    def test_separate_export_and_bank_rates(self):
        L = run(export_fx=79, bank_fx=81)["lines"]
        self.assertEqual(L["fob_inr_export_rate"], Decimal(79000))
        self.assertEqual(L["realisation_inr"], Decimal(81000))


class Incentives(unittest.TestCase):
    def test_caps(self):
        o = run(incentives={"rodtep_pct": 1, "rodtep_cap_inr_per_unit": 5, "scrip_realisation_pct": 100,
                            "drawback_pct": 2, "drawback_cap_inr_per_unit": 10})
        self.assertEqual(o["lines"]["rodtep_net_of_scrip_discount"], Decimal(500))
        self.assertEqual(o["lines"]["drawback"], Decimal(1000))

    def test_rodtep_zero_after_end_date(self):
        o = run(leo_date="2027-01-05")
        self.assertEqual(o["lines"]["rodtep_net_of_scrip_discount"], Decimal(0))
        self.assertTrue(any("after RoDTEP" in f for f in o["flags"]))
        self.assertEqual(o["lines"]["drawback"], Decimal(1600))  # drawback unaffected

    def test_profitable_only_with_incentives_flag(self):
        o = run(costs_inr={"procurement": 79000})
        self.assertTrue(any("ONLY with incentives" in f for f in o["flags"]))

    def test_unsourced_rates_flagged(self):
        o = run(sources={})
        self.assertEqual(o["rate_labels"]["rodtep_pct"], "ASSUMED")


class Finance(unittest.TestCase):
    def test_packing_credit_and_ecgc(self):
        L = run(packing_credit={"amount_inr": 365000, "annual_rate_pct": 10, "days": 30}, ecgc_premium_pct=0.5)["lines"]
        self.assertEqual(L["packing_credit_interest"], Decimal(3000))
        self.assertEqual(L["ecgc_premium"], Decimal(400))

    def test_fx_sensitivity_direction(self):
        s = run()["fx_sensitivity"]
        self.assertLess(s[0]["margin_without_incentives"], s[1]["margin_without_incentives"])


class MinPrice(unittest.TestCase):
    def test_min_price_without_incentives(self):
        # cost 72000; realisation = p*100*80 = 8000p; margin 10% -> 0.9*8000p >= 72000 -> p = 10.00
        self.assertEqual(X.min_price(copy.deepcopy(BASE), Decimal(10), with_incentives=False), Decimal("10.00"))

    def test_min_price_with_incentives_lower(self):
        b = copy.deepcopy(BASE)
        self.assertLess(X.min_price(b, Decimal(10), True), X.min_price(b, Decimal(10), False))


class Validation(unittest.TestCase):
    def test_bad_incoterm(self):
        with self.assertRaises(ValueError):
            run(incoterm="FAS")

    def test_carriage_exceeds_invoice(self):
        with self.assertRaises(ValueError):
            run(incoterm="CIF", freight_fc=2000, insurance_fc=1)


if __name__ == "__main__":
    unittest.main()
