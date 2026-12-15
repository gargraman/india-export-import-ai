"""Unit tests for scripts/landed_cost.py. Run: python3 -m unittest discover -s tests -p 'test_*.py'"""
import pathlib
import sys
import unittest
from decimal import Decimal

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "scripts"))
import landed_cost as lc  # noqa: E402

BASE = {
    "currency": "USD", "fob": 1000, "freight": 100, "insurance": 10, "customs_fx": 80,
    "quantity": 10, "rates": {"bcd": 10, "sws": 10, "aidc": 0, "igst": 18, "cess": 0},
    "local_costs_inr": {}, "itc_eligible": True,
}


class LandedCostTests(unittest.TestCase):
    def test_duty_stack_hand_computed(self):
        L = lc.compute(BASE)["lines"]
        self.assertEqual(L["assessable_value"], Decimal("88800"))   # 1110*80
        self.assertEqual(L["bcd"], Decimal("8880"))
        self.assertEqual(L["sws"], Decimal("888"))
        self.assertEqual(L["igst_base"], Decimal("98568"))
        self.assertEqual(L["igst"], Decimal("17742"))               # 17742.24 rounded
        self.assertEqual(L["recoverable_itc"], L["igst"])
        self.assertEqual(L["effective_cost"], L["total_cash_outflow"] - L["igst"])

    def test_itc_ineligible_makes_igst_sunk(self):
        L = lc.compute({**BASE, "itc_eligible": False})["lines"]
        self.assertEqual(L["recoverable_itc"], 0)
        self.assertEqual(L["effective_cost"], L["total_cash_outflow"])

    def test_freight_insurance_fallback_flagged(self):
        o = lc.compute({**BASE, "freight": None, "insurance": None})
        self.assertEqual(Decimal(o["inputs"]["freight"]), Decimal("200"))
        self.assertEqual(Decimal(o["inputs"]["insurance"]), Decimal("11.25"))
        self.assertTrue(any("fallback" in f for f in o["flags"]))

    def test_per_unit_add(self):
        L = lc.compute({**BASE, "add": {"mode": "per_unit", "value_inr": 500}})["lines"]
        self.assertEqual(L["add_cvd_sg"], Decimal("5000"))
        self.assertEqual(L["igst_base"], Decimal("103568"))

    def test_unsourced_rates_labelled_assumed(self):
        o = lc.compute(BASE)
        self.assertEqual(o["rate_labels"]["bcd"], "ASSUMED")
        o2 = lc.compute({**BASE, "sources": {"bcd": "Notif X"}})
        self.assertEqual(o2["rate_labels"]["bcd"], "Notif X")

    def test_budget_backsolve_fits(self):
        budget = Decimal("500000")
        fob = lc.max_fob_for_budget(BASE, budget)
        self.assertLessEqual(lc.compute({**BASE, "fob": fob})["lines"]["total_cash_outflow"], budget)
        self.assertGreater(lc.compute({**BASE, "fob": fob + 5})["lines"]["total_cash_outflow"], budget)

    def test_rejects_bad_fx(self):
        with self.assertRaises(ValueError):
            lc.compute({**BASE, "customs_fx": 0})


    def test_other_duties_enter_igst_base(self):
        L = lc.compute({**BASE, "other_duties": [{"name": "NCCD", "pct": 1}, {"name": "HC", "inr": 100}]})["lines"]
        self.assertEqual(L["other_duties"], Decimal("988"))          # 888 + 100
        self.assertEqual(L["igst_base"], Decimal("99556"))           # 98568 + 988
        self.assertEqual(L["total_customs_duty"], L["bcd"] + L["sws"] + L["other_duties"] + L["igst"])

    def test_forex_gain_is_negative(self):
        L = lc.compute({**BASE, "bank_fx": 79})["lines"]
        self.assertEqual(L["forex_conversion_cost"], Decimal("-1110"))

    def test_local_gst_only_when_itc_ineligible(self):
        b = {**BASE, "local_costs_inr": {"cha": 10000}}
        self.assertEqual(lc.compute(b)["lines"]["local_gst_non_recoverable"], 0)
        L = lc.compute({**b, "itc_eligible": False})["lines"]
        self.assertEqual(L["local_gst_non_recoverable"], Decimal("1800"))
        self.assertEqual(L["effective_cost"], L["total_cash_outflow"])

    def test_per_unit_add_without_quantity_rejected(self):
        with self.assertRaises(ValueError):
            lc.compute({**BASE, "quantity": 0, "add": {"mode": "per_unit", "value_inr": 500}})

    def test_budget_below_fixed_costs_rejected(self):
        with self.assertRaises(ValueError):
            lc.max_fob_for_budget({**BASE, "local_costs_inr": {"cb": 50000}}, Decimal("10000"))


if __name__ == "__main__":
    unittest.main()
