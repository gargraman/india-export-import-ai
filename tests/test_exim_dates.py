"""Hand-computed tests for scripts/exim_dates.py. Run: python3 -m pytest tests/"""
import datetime as dt
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
import exim_dates as E  # noqa: E402

T = dt.date(2026, 12, 15)
D = dt.date.fromisoformat


class AddMonths(unittest.TestCase):
    def test_month_end_clamp(self):
        self.assertEqual(E.add_months(D("2026-01-31"), 1), D("2026-02-28"))
        self.assertEqual(E.add_months(D("2027-05-31"), 9), D("2028-02-29"))  # leap year
        self.assertEqual(E.add_months(D("2026-11-30"), 3), D("2027-02-28"))

    def test_year_rollover(self):
        self.assertEqual(E.add_months(D("2026-11-01"), 9), D("2027-08-01"))


class Realisation(unittest.TestCase):
    def due(self, r, i=0):
        return r["items"][i]["due"]

    def test_2026_regime_goods(self):
        r = E.realisation(D("2026-11-01"), T)
        self.assertIn("2026", r["regime"])
        self.assertEqual(self.due(r), "2027-08-01")
        self.assertEqual(self.due(r, 1), "2028-08-01")  # Reg 13: due + 1 year

    def test_2026_regime_inr_12_months(self):
        self.assertEqual(self.due(E.realisation(D("2026-10-01"), T, inr=True)), "2027-10-01")

    def test_regime_boundary(self):
        self.assertIn("2015", E.realisation(D("2026-09-30"), T)["regime"])
        self.assertIn("2026", E.realisation(D("2026-10-01"), T)["regime"])

    def test_services_from_invoice(self):
        r = E.realisation(D("2026-11-15"), T, kind="services", invoice_date=D("2026-10-20"))
        self.assertEqual(self.due(r), "2027-07-20")

    def test_services_requires_invoice(self):
        with self.assertRaises(ValueError):
            E.realisation(D("2026-11-15"), T, kind="services")

    def test_warehouse_from_sale(self):
        r = E.realisation(D("2026-10-10"), T, kind="warehouse", sale_date=D("2027-01-05"))
        self.assertEqual(self.due(r), "2027-10-05")

    def test_pre_regime_relief_window_shows_both(self):
        r = E.realisation(D("2026-03-10"), T)
        self.assertEqual([i["due"] for i in r["items"]], ["2026-12-10", "2027-06-10"])
        self.assertEqual(r["items"][0]["status"], "OVERDUE")
        self.assertTrue(any("AD must confirm" in f for f in r["flags"]))

    def test_pre_regime_after_reversal_only_9(self):
        r = E.realisation(D("2026-07-01"), T)
        self.assertEqual(len(r["items"]), 1)
        self.assertEqual(self.due(r), "2027-04-01")

    def test_pre_regime_old_shipment_running_into_window(self):
        r = E.realisation(D("2025-03-01"), T)  # 9m due 2025-12-01, after 14-11-2025
        self.assertEqual(len(r["items"]), 2)
        r = E.realisation(D("2024-12-01"), T)  # 9m due 2025-09-01, before window
        self.assertEqual(len(r["items"]), 1)


class GstAndSchemes(unittest.TestCase):
    def test_rule_96a_goods(self):
        self.assertEqual(E.lut(D("2026-11-30"), T)["items"][0]["due"], "2027-02-28")

    def test_rule_96a_services(self):
        self.assertEqual(E.lut(D("2026-11-30"), T, services=True)["items"][0]["due"], "2027-11-30")

    def test_merchant_90_days(self):
        self.assertEqual(E.merchant(D("2026-11-02"), T)["items"][0]["due"], "2027-01-31")

    def test_rodtep_leo(self):
        self.assertTrue(E.rodtep(D("2026-12-31"), T)["eligible"])
        self.assertFalse(E.rodtep(D("2027-01-05"), T)["eligible"])


class Logistics(unittest.TestCase):
    def test_demurrage(self):
        o = E.demurrage(D("2026-12-01"), 5, T, cleared=D("2026-12-12"), rate_per_day=3500)
        self.assertEqual(o["items"][0]["due"], "2026-12-05")
        self.assertEqual(o["chargeable_days"], 7)
        self.assertEqual(o["estimated_charge_inr"], 24500)

    def test_demurrage_within_free_time(self):
        self.assertEqual(E.demurrage(D("2026-12-01"), 5, T, cleared=D("2026-12-04"))["chargeable_days"], 0)

    def test_claims(self):
        sea = E.claim("sea", D("2026-12-10"), T)["items"]
        self.assertEqual([i["due"] for i in sea], ["2026-12-13", "2027-12-10"])
        air = E.claim("air", D("2026-12-10"), T)["items"]
        self.assertEqual([i["due"] for i in air], ["2026-12-24", "2026-12-31", "2028-12-10"])
        with self.assertRaises(ValueError):
            E.claim("rail", D("2026-12-10"), T)

    def test_s48(self):
        self.assertEqual(E.s48(D("2026-12-01"), T)["items"][0]["due"], "2026-12-31")

    def test_compliance(self):
        dues = [i["due"] for i in E.compliance(2027, T)["items"]]
        self.assertEqual(dues, ["2027-04-01", "2027-06-30"])


class Calendar(unittest.TestCase):
    def test_sorted_and_skips_done_items(self):
        o = E.calendar_from({"fy": 2027, "shipments": [
            {"ref": "A", "shipment_date": "2026-11-01"},
            {"ref": "B", "invoice_date": "2026-12-01", "lut": True, "supplier_invoice_date": "2026-11-20"},
            {"ref": "C", "invoice_date": "2026-10-01", "lut": True, "leo_date": "2026-10-20", "shipment_date": "2026-10-20"},
        ]}, T)
        dues = [i["due"] for i in o["items"]]
        self.assertEqual(dues, sorted(dues))
        labels = [(i["ref"], i["label"]) for i in o["items"]]
        self.assertIn(("B", "Rule 96A: goods to be exported (LEO/EGM)"), labels)
        self.assertNotIn(("C", "Rule 96A: goods to be exported (LEO/EGM)"), labels)  # already exported


if __name__ == "__main__":
    unittest.main()
