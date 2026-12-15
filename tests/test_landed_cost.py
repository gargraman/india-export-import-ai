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

    # --- v2: air cap, EXW origin charges, ADD modes, scenarios ---
    def test_air_freight_capped_in_av_not_in_cash(self):
        o = lc.compute({**BASE, "mode": "air", "freight": 300})
        L = o["lines"]
        self.assertEqual(L["assessable_value"], Decimal("96800"))   # (1000 + 200 cap + 10) * 80
        self.assertEqual(L["cash_cif_inr"], Decimal("104800"))      # actual freight 300
        self.assertTrue(any("capped" in f for f in o["flags"]))

    def test_sea_freight_not_capped(self):
        L = lc.compute({**BASE, "mode": "sea", "freight": 300})["lines"]
        self.assertEqual(L["assessable_value"], Decimal("104800"))

    def test_exw_origin_charges_enter_av(self):
        L = lc.compute({**BASE, "incoterm": "EXW", "origin_charges": 50})["lines"]
        self.assertEqual(L["assessable_value"], Decimal("92800"))   # (1000 + 50 + 100 + 10) * 80

    def test_exw_without_origin_charges_flagged(self):
        o = lc.compute({**BASE, "incoterm": "EXW"})
        self.assertTrue(any("understated" in f for f in o["flags"]))

    def test_fc_per_unit_add(self):
        L = lc.compute({**BASE, "add": {"mode": "fc_per_unit", "value_fc": 5}})["lines"]
        self.assertEqual(L["add_cvd_sg"], Decimal("4000"))          # 10 * 5 * 80

    def test_fc_per_unit_add_with_notification_quantity(self):
        o = lc.compute({**BASE, "add": {"mode": "fc_per_unit", "value_fc": 185, "quantity": "0.5"}})
        self.assertEqual(o["lines"]["add_cvd_sg"], Decimal("7400"))   # 0.5 MT * 185 * 80, not 10 pieces
        self.assertFalse(any("set add.quantity" in f for f in o["flags"]))

    def test_specific_add_without_unit_quantity_is_flagged(self):
        o = lc.compute({**BASE, "add": {"mode": "fc_per_unit", "value_fc": 5}})
        self.assertTrue(any("set add.quantity" in f for f in o["flags"]))

    def test_reference_price_add(self):
        L = lc.compute({**BASE, "add": {"mode": "reference_price", "ref_price_fc": 130}})["lines"]
        self.assertEqual(L["landed_value_for_add"], Decimal("98568"))
        self.assertEqual(L["add_cvd_sg"], Decimal("5432"))          # 104000 - 98568
        L2 = lc.compute({**BASE, "add": {"mode": "reference_price", "ref_price_fc": 100}})["lines"]
        self.assertEqual(L2["add_cvd_sg"], 0)                        # landed value above reference

    def test_percent_add_on_landed_value(self):
        L = lc.compute({**BASE, "add": {"mode": "percent", "value": 10, "base": "landed_value"}})["lines"]
        self.assertEqual(L["add_cvd_sg"], Decimal("9857"))          # 9856.8

    def test_unknown_incoterm_rejected(self):
        with self.assertRaises(ValueError):
            lc.compute({**BASE, "incoterm": "FAS2"})

    def test_scenarios_direction(self):
        rows = {r["case"]: r for r in lc.scenarios({**BASE, "selling_price_per_unit_inr": 15000,
                                                     "working_capital": {"annual_rate_pct": 12, "days": 60},
                                                     "delay_cost_per_day_inr": 100})}
        self.assertGreater(rows["INR weakens 5%"]["effective_cost"], rows["Base"]["effective_cost"])
        self.assertLess(rows["INR strengthens 5%"]["effective_cost"], rows["Base"]["effective_cost"])
        self.assertLess(rows["Selling price -10%"]["gross_margin_pct"], rows["Base"]["gross_margin_pct"])
        self.assertGreaterEqual(rows["30-day delay"]["total_cash_outflow"] - rows["Base"]["total_cash_outflow"], 3000)


if __name__ == "__main__":
    unittest.main()
