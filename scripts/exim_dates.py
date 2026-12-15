#!/usr/bin/env python3
"""
exim_dates.py — deterministic India EXIM deadline calculator (stdlib only). Dates are ISO (YYYY-MM-DD).

USAGE
  python3 exim_dates.py realisation --shipment-date 2026-11-01 [--kind goods|services|warehouse]
                                    [--inr] [--invoice-date D] [--sale-date D] [--json]
  python3 exim_dates.py lut       --invoice-date 2026-11-20 [--services]   # Rule 96A deadline
  python3 exim_dates.py merchant  --supplier-invoice-date 2026-11-02       # 0.1% route: export within 90 days
  python3 exim_dates.py rodtep    --leo-date 2027-01-05                    # LEO vs notified RoDTEP end date
  python3 exim_dates.py demurrage --arrival 2026-12-01 --free-days 5 --cleared 2026-12-12 [--rate-per-day 3500]
  python3 exim_dates.py claim     --mode sea|air|courier --delivery-date 2026-12-10
  python3 exim_dates.py s48       --arrival 2026-12-01                     # uncleared-goods 30-day clock
  python3 exim_dates.py compliance --fy 2027                               # IEC window, LUT renewal (FY 2027-28)
  python3 exim_dates.py calendar  input.json                               # many SBs/invoices at once -> sorted list
  add --today YYYY-MM-DD to any subcommand to fix "days left" (default: system date)

RULES ENCODED (sources: references/RBI_FEMA_AND_FOREX.md, GST_AND_TAXATION.md, EXPORT_INCENTIVES.md,
LOGISTICS_PARTNERS_AND_COURIER.md §7, CUSTOMS_AND_TARIFF.md §11). Months are calendar months; a day that
doesn't exist in the target month clamps to month-end (31 Jan + 1 month = 28/29 Feb).
  Realisation, shipment on/after 01-10-2026 (FEMA 23(R)/2026-RB as amended by (1)/2026):
      goods 9 months from shipment; services 9 months from invoice; overseas warehouse 9 months from sale;
      INR-invoiced 12 months. Reg 13: unrealised > 1 year past due -> advance/LC-only exports.
  Realisation, shipment before 01-10-2026 (2015 Regs as amended): 9 months; 15 months introduced 14-11-2025
      and reversed 05-06-2026 with no stated shipment window -> where the 15-month period could apply,
      BOTH dates are shown and flagged "AD must confirm in writing" (UNVERIFIED in this skill).
  Rule 96A: goods exported within 3 months of the invoice date; services paid for within 1 year of invoice.
  Merchant export (Notif. 40/2017-CT(R), 41/2017-IT(R)): export within 90 days of the supplier's invoice.
  RoDTEP: eligibility/rate follow the LEO date (CBIC Circular 55/2026-Cus); valid to RODTEP_VALID_UNTIL.
  Claims: sea notice at removal / 3 days (hidden damage), suit 1 year (+3 months court discretion);
      air damage 14 days, delay 21 days, suit 2 years; courier: per the carrier's terms (check the AWB).
  s.48: goods not cleared within 30 days of unloading may be sold by the custodian (extension possible).
Everything here is a planning aid. Bank (AD) and officer decisions prevail; re-verify [VOLATILE] dates.
"""
from __future__ import annotations

import argparse
import calendar
import datetime as dt
import json
import sys

REGIME_2026_START = dt.date(2026, 10, 1)
RELIEF_15M_START = dt.date(2025, 11, 14)    # FEMA 23(R)/(7)/2025-RB
RELIEF_15M_END = dt.date(2026, 6, 5)        # FEMA 23(R)/(8)/2026-RB (reverted to 9 months)
RODTEP_VALID_UNTIL = dt.date(2026, 12, 31)  # DGFT Notif. 41/2026-27 — update on extension (watchlist)
AD_CONFIRM = "AD must confirm in writing which period applies (UNVERIFIED in this skill)"


def d(s: str | None) -> dt.date | None:
    return dt.date.fromisoformat(s) if s else None


def add_months(day: dt.date, months: int) -> dt.date:
    m = day.month - 1 + months
    y, m = day.year + m // 12, m % 12 + 1
    return dt.date(y, m, min(day.day, calendar.monthrange(y, m)[1]))


def add_years(day: dt.date, years: int) -> dt.date:
    return add_months(day, 12 * years)


def _item(label: str, due: dt.date, today: dt.date, note: str = "", basis: str = "") -> dict:
    return {"label": label, "due": due.isoformat(), "days_left": (due - today).days,
            "status": "OVERDUE" if due < today else ("DUE ≤30d" if (due - today).days <= 30 else "ok"),
            "basis": basis, "note": note}


# ---------------------------------------------------------------- realisation
def realisation(shipment_date: dt.date, today: dt.date, kind: str = "goods", inr: bool = False,
                invoice_date: dt.date | None = None, sale_date: dt.date | None = None) -> dict:
    flags: list[str] = []
    items: list[dict] = []
    if kind not in ("goods", "services", "warehouse"):
        raise ValueError("kind must be goods, services or warehouse")
    if shipment_date >= REGIME_2026_START:
        regime = "FEMA (Export and Import of Goods and Services) Regulations 2026 — Reg 5(1)"
        if kind == "services":
            if not invoice_date:
                raise ValueError("services: --invoice-date is required")
            start, basis = invoice_date, "invoice date"
        elif kind == "warehouse":
            if not sale_date:
                flags.append("Overseas warehouse: the period runs from the date of SALE; give --sale-date. "
                             "Shown provisionally from the shipment date.")
            start, basis = sale_date or shipment_date, "sale date" if sale_date else "shipment date (provisional)"
        else:
            start, basis = shipment_date, "shipment date"
        months = 12 if inr else 9
        due = add_months(start, months)
        items.append(_item(f"Realisation due ({months} months{', INR invoice' if inr else ''})", due, today,
                           basis=f"{months} months from {basis}"))
        items.append(_item("Reg 13 trigger if still unrealised (advance/LC-only exports)", add_years(due, 1), today,
                           basis="1 year past the due date"))
    else:
        regime = "FEMA (Export of Goods & Services) Regulations 2015, as amended — Reg 9"
        if kind == "services" and not invoice_date:
            flags.append("Services before 01-10-2026: confirm the start date with the AD; shipment date used.")
        start = invoice_date if (kind == "services" and invoice_date) else shipment_date
        due9 = add_months(start, 9)
        items.append(_item("Realisation due (9 months, conservative)", due9, today, basis="9 months, 2015 Regs"))
        # 15 months could arguably apply if the shipment fell in the window, or its 9-month period was running in it
        could_be_15 = RELIEF_15M_START <= start < RELIEF_15M_END or (start < RELIEF_15M_START and due9 >= RELIEF_15M_START)
        if could_be_15:
            items.append(_item("Possible realisation due (15 months, relief amendment)", add_months(start, 15), today,
                               basis="15 months (FEMA 23(R)/(7)/2025-RB)", note=AD_CONFIRM))
            flags.append(f"Shipment or its realisation period overlaps 14-11-2025..04-06-2026: {AD_CONFIRM}. "
                         "Plan on the 9-month date until the AD confirms.")
        if inr:
            flags.append("INR-invoiced export before 01-10-2026: the 12-month INR proviso is a 2026-Regulations rule; "
                         "confirm with the AD.")
        flags.append("Pre-01-10-2026 shipment: acts are saved under the 2015 regime; AD banks may now decide cases "
                     "that earlier needed RBI (Reg 20 of the 2026 Regs).")
    flags.append("Request any extension from the AD BEFORE the due date (bank letter L5).")
    return {"regime": regime, "items": items, "flags": flags}


# ---------------------------------------------------------------- GST / scheme dates
def lut(invoice_date: dt.date, today: dt.date, services: bool = False) -> dict:
    if services:
        it = _item("Rule 96A: payment for services to be received", add_years(invoice_date, 1), today,
                   basis="1 year from invoice (or extended period allowed by RBI)")
    else:
        it = _item("Rule 96A: goods to be exported (LEO/EGM)", add_months(invoice_date, 3), today,
                   basis="3 months from invoice date")
    return {"items": [it], "flags": ["If missed: pay IGST + interest within 15 days of the deadline; refund once exported "
                                     "or paid (W-06). Valid LUT (RFD-11) for the FY is a precondition."]}


def merchant(supplier_invoice_date: dt.date, today: dt.date) -> dict:
    it = _item("0.1% merchant export: goods to be exported", supplier_invoice_date + dt.timedelta(days=90), today,
               basis="90 days from the supplier's tax invoice (Notif. 40/2017-CT(R), 41/2017-IT(R))")
    return {"items": [it], "flags": ["If missed, the supplier owes GST at the full rate; recover it from you under the PO "
                                     "(W-17). SB must carry the supplier's GSTIN and invoice number."]}


def rodtep(leo_date: dt.date, today: dt.date) -> dict:
    alive = leo_date <= RODTEP_VALID_UNTIL
    flags = ["Eligibility and rate follow the LEO date (CBIC Circular 55/2026-Cus), not the SB filing date."]
    if not alive:
        flags.append(f"LEO {leo_date.isoformat()} is after the notified end date {RODTEP_VALID_UNTIL.isoformat()}: "
                     "RoDTEP is NOT available unless DGFT has extended it. Check dgft.gov.in live (W-09).")
    elif (RODTEP_VALID_UNTIL - today).days <= 30:
        flags.append("Scheme end date is within 30 days: if LEO might slip past it, price without RoDTEP.")
    return {"eligible": alive, "items": [_item("RoDTEP notified end date", RODTEP_VALID_UNTIL, today)], "flags": flags}


# ---------------------------------------------------------------- logistics clocks
def demurrage(arrival: dt.date, free_days: int, today: dt.date, cleared: dt.date | None = None,
              rate_per_day: float | None = None) -> dict:
    """Free days counted from (and including) the arrival/discharge day; check your line/CFS tariff convention."""
    last_free = arrival + dt.timedelta(days=free_days - 1) if free_days > 0 else arrival - dt.timedelta(days=1)
    end = cleared or today
    chargeable = max(0, (end - last_free).days)
    out = {"items": [_item("Last free day", last_free, today, basis=f"{free_days} free days incl. arrival day")],
           "chargeable_days": chargeable, "flags": []}
    if rate_per_day is not None:
        out["estimated_charge_inr"] = round(chargeable * rate_per_day)
        out["flags"].append("Flat-rate estimate; real tariffs are slab-wise and add detention (container) separately.")
    if not cleared:
        out["flags"].append("Not yet cleared: the count runs to today.")
    out["items"].append(_item("s.48: custodian may sell uncleared goods after", arrival + dt.timedelta(days=30), today,
                              basis="30 days from unloading", note="seek extension from the proper officer (letter C7)"))
    return out


def claim(mode: str, delivery_date: dt.date, today: dt.date) -> dict:
    items, flags = [], []
    if mode == "sea":
        items.append(_item("Sea: written notice of hidden damage", delivery_date + dt.timedelta(days=3), today,
                           basis="at removal; within 3 days if damage not apparent"))
        items.append(_item("Sea: suit time-bar", add_years(delivery_date, 1), today,
                           basis="1 year from delivery (Sea Carriage Act 2025, Art. III r.6)",
                           note="extendable by written agreement; court may allow up to 3 more months"))
    elif mode == "air":
        items.append(_item("Air: damage notice", delivery_date + dt.timedelta(days=14), today, basis="14 days from receipt"))
        items.append(_item("Air: delay notice", delivery_date + dt.timedelta(days=21), today,
                           basis="21 days from the date goods were placed at disposal"))
        items.append(_item("Air: suit time-bar", add_years(delivery_date, 2), today, basis="2 years (Montreal)"))
    elif mode == "courier":
        flags.append("Courier: limits are contractual (AWB terms), often 7-30 days for notice. Read your carrier's terms today.")
    else:
        raise ValueError("mode must be sea, air or courier")
    flags.append("Notify the insurer too; insurance policy notice clauses can be shorter than carrier limits.")
    return {"items": items, "flags": flags}


def s48(arrival: dt.date, today: dt.date) -> dict:
    return {"items": [_item("s.48: goods liable to sale if not cleared", arrival + dt.timedelta(days=30), today,
                            basis="30 days from unloading", note="extension: letter C7")],
            "flags": ["Hazardous/perishable goods can be sold earlier. Abandonment or re-export needs a customs request."]}


def compliance(fy_start_year: int, today: dt.date) -> dict:
    return {"items": [
        _item(f"LUT (RFD-11) for FY {fy_start_year}-{str(fy_start_year + 1)[-2:]}: file before first export",
              dt.date(fy_start_year, 4, 1), today, basis="LUT is valid for one financial year"),
        _item("IEC annual update window closes", dt.date(fy_start_year, 6, 30), today,
              basis="update every year April–June even if unchanged, else deactivation"),
    ], "flags": ["RCMC validity is shown on the certificate (usually 5 years); add it from your own RCMC."]}


# ---------------------------------------------------------------- calendar (batch)
def calendar_from(inp: dict, today: dt.date) -> dict:
    """inp = {"shipments": [{"ref": "SB 123", "shipment_date": "...", "leo_date": "...", "invoice_date": "...",
              "supplier_invoice_date": "...", "kind": "goods", "inr": false, "lut": true}], "fy": 2027}"""
    rows, flags = [], []
    for s in inp.get("shipments", []):
        ref = s.get("ref", "?")
        if s.get("shipment_date"):
            r = realisation(d(s["shipment_date"]), today, s.get("kind", "goods"), bool(s.get("inr")),
                            d(s.get("invoice_date")), d(s.get("sale_date")))
            rows += [{**i, "ref": ref} for i in r["items"]]
            flags += [f"{ref}: {f}" for f in r["flags"] if "AD must confirm" in f]
        if s.get("lut") and s.get("invoice_date") and not s.get("leo_date"):
            rows += [{**i, "ref": ref} for i in lut(d(s["invoice_date"]), today, s.get("kind") == "services")["items"]]
        if s.get("supplier_invoice_date") and not s.get("leo_date"):
            rows += [{**i, "ref": ref} for i in merchant(d(s["supplier_invoice_date"]), today)["items"]]
        if s.get("leo_date") and s.get("rodtep") and not rodtep(d(s["leo_date"]), today)["eligible"]:
            flags.append(f"{ref}: LEO after the RoDTEP end date — not claimable unless extended.")
    if inp.get("fy"):
        rows += [{**i, "ref": "firm"} for i in compliance(int(inp["fy"]), today)["items"]]
    rows.sort(key=lambda r: r["due"])
    return {"items": rows, "flags": flags}


# ---------------------------------------------------------------- CLI
def render(o: dict) -> str:
    out = []
    if o.get("regime"):
        out.append(f"Regime: {o['regime']}")
    if "eligible" in o:
        out.append(f"RoDTEP eligible on LEO date: {'YES' if o['eligible'] else 'NO'}")
    for i in o["items"]:
        ref = f"[{i['ref']}] " if i.get("ref") else ""
        out.append(f"  {i['due']}  {i['status']:<9} {i['days_left']:>5}d  {ref}{i['label']}"
                   + (f"  — {i['basis']}" if i.get("basis") else "") + (f"  ({i['note']})" if i.get("note") else ""))
    if "chargeable_days" in o:
        out.append(f"  Chargeable days: {o['chargeable_days']}"
                   + (f"   Estimated charge: ₹{o['estimated_charge_inr']:,}" if "estimated_charge_inr" in o else ""))
    out += [f"⚠ {f}" for f in o.get("flags", [])]
    return "\n".join(out)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--today")
    common.add_argument("--json", action="store_true")
    p = sub.add_parser("realisation", parents=[common])
    p.add_argument("--shipment-date", required=True)
    p.add_argument("--kind", default="goods", choices=["goods", "services", "warehouse"])
    p.add_argument("--inr", action="store_true")
    p.add_argument("--invoice-date")
    p.add_argument("--sale-date")
    p = sub.add_parser("lut", parents=[common])
    p.add_argument("--invoice-date", required=True)
    p.add_argument("--services", action="store_true")
    p = sub.add_parser("merchant", parents=[common])
    p.add_argument("--supplier-invoice-date", required=True)
    p = sub.add_parser("rodtep", parents=[common])
    p.add_argument("--leo-date", required=True)
    p = sub.add_parser("demurrage", parents=[common])
    p.add_argument("--arrival", required=True)
    p.add_argument("--free-days", type=int, required=True)
    p.add_argument("--cleared")
    p.add_argument("--rate-per-day", type=float)
    p = sub.add_parser("claim", parents=[common])
    p.add_argument("--mode", required=True, choices=["sea", "air", "courier"])
    p.add_argument("--delivery-date", required=True)
    p = sub.add_parser("s48", parents=[common])
    p.add_argument("--arrival", required=True)
    p = sub.add_parser("compliance", parents=[common])
    p.add_argument("--fy", type=int, required=True, help="FY start year, e.g. 2027 for FY 2027-28")
    p = sub.add_parser("calendar", parents=[common])
    p.add_argument("input")
    a = ap.parse_args(argv)
    today = d(a.today) or dt.date.today()

    if a.cmd == "realisation":
        o = realisation(d(a.shipment_date), today, a.kind, a.inr, d(a.invoice_date), d(a.sale_date))
    elif a.cmd == "lut":
        o = lut(d(a.invoice_date), today, a.services)
    elif a.cmd == "merchant":
        o = merchant(d(a.supplier_invoice_date), today)
    elif a.cmd == "rodtep":
        o = rodtep(d(a.leo_date), today)
    elif a.cmd == "demurrage":
        o = demurrage(d(a.arrival), a.free_days, today, d(a.cleared), a.rate_per_day)
    elif a.cmd == "claim":
        o = claim(a.mode, d(a.delivery_date), today)
    elif a.cmd == "s48":
        o = s48(d(a.arrival), today)
    elif a.cmd == "compliance":
        o = compliance(a.fy, today)
    else:
        with open(a.input, encoding="utf-8") as fh:
            o = calendar_from(json.load(fh), today)
    print(json.dumps(o, indent=2, ensure_ascii=False) if a.json else render(o))
    return 0


if __name__ == "__main__":
    sys.exit(main())
