#!/usr/bin/env python3
"""
export_cost.py — deterministic India export costing & net-realisation calculator (stdlib only).

USAGE
    python3 export_cost.py input.json                      # human-readable table
    python3 export_cost.py input.json --json               # JSON output
    python3 export_cost.py input.json --min-price 12       # lowest price/unit (input currency) for a 12% margin
    python3 export_cost.py input.json --min-price 12 --without-incentives

INPUT (JSON) — money in the stated unit; rates are percentages (1.5 = 1.5%)
{
  "currency": "USD",
  "incoterm": "FOB",                  # EXW/FCA/FOB/CFR/CIF/CPT/CIP/DAP/DPU/DDP
  "quantity": 1000,                   # units (use the RoDTEP/drawback cap unit if a cap applies)
  "price_per_unit_fc": 12.50,         # export price per unit at the stated incoterm
  "freight_fc": 0,                    # main carriage you pay (CFR/CIF/CPT/CIP/D-terms)
  "insurance_fc": 0,                  # cargo insurance you pay (CIF/CIP/D-terms)
  "destination_costs_fc": 0,          # D-terms only: destination charges/duties you bear
  "export_fx": 83.50,                 # CBIC-notified EXPORT exchange rate (SB date) -> INR FOB for incentives
  "bank_fx": 84.10,                   # rate you expect the bank to credit -> realisation
  "costs_inr": {                      # ex-GST (GST on inputs is a refund/ITC line, not a cost)
      "procurement": 700000, "packaging": 15000, "inland_to_port": 18000,
      "cha_port_cfs": 12000, "documentation_coo": 3000, "other": 0},
  "bank_charges_inr": 6000,           # LC advising/confirmation/negotiation, collection, SWIFT
  "ecgc_premium_pct": 0.0,            # % of invoice value (optional)
  "packing_credit": {"amount_inr": 500000, "annual_rate_pct": 9, "days": 75},
  "incentives": {
      "rodtep_pct": 0.9, "rodtep_cap_inr_per_unit": null, "scrip_realisation_pct": 95,
      "drawback_pct": 1.2, "drawback_cap_inr_per_unit": null},
  "leo_date": "2026-12-20",           # RoDTEP eligibility/rate follows the LEO date (CBIC Circular 55/2026-Cus)
  "gst_refund_inr": 0,                # ITC/IGST refund expected: CASH-FLOW line only, not income
  "fx_sensitivity_pct": 5,
  "sources": {"rodtep_pct": "Appendix 4R line xxxx, verified 2026-12-15"}
}

METHOD
    Invoice_fc   = price_per_unit_fc * quantity
    FOB_fc       = Invoice_fc - freight_fc - insurance_fc - destination_costs_fc   (EXW/FCA/FOB: = Invoice_fc)
    FOB_inr      = FOB_fc * export_fx                       (base for RoDTEP / drawback)
    RoDTEP       = min(FOB_inr * rate, qty * cap) * scrip_realisation%   (0 if LEO after RODTEP_VALID_UNTIL)
    Drawback     = min(FOB_inr * rate, qty * cap)            (All Industry Rate)
    Realisation  = Invoice_fc * bank_fx
    Total cost   = costs_inr + (freight + insurance + destination)_fc * bank_fx + bank charges
                   + ECGC premium + packing-credit interest
    Margin       = Realisation (+ incentives) - Total cost
Rates are the user's responsibility: verify them (workflows/regulatory_verification.md). Unsourced
incentive rates are labelled ASSUMED. RODTEP_VALID_UNTIL must be updated when DGFT extends the scheme.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import sys
from decimal import ROUND_HALF_UP, Decimal

RODTEP_VALID_UNTIL = dt.date(2026, 12, 31)   # DGFT Notif. 41/2026-27; update when DGFT extends (watchlist)
INCOTERMS = ("EXW", "FCA", "FOB", "CFR", "CIF", "CPT", "CIP", "DAP", "DPU", "DDP")
BUYER_PAYS_CARRIAGE = ("EXW", "FCA", "FOB")


def D(x) -> Decimal:
    return Decimal(str(x if x is not None else 0))


def rupee(x: Decimal) -> Decimal:
    return x.quantize(Decimal("1"), rounding=ROUND_HALF_UP)


def pct(base: Decimal, rate: Decimal) -> Decimal:
    return base * rate / Decimal(100)


def compute(inp: dict) -> dict:
    flags: list[str] = []
    incoterm = str(inp.get("incoterm") or "FOB").upper()
    if incoterm not in INCOTERMS:
        raise ValueError(f"unknown incoterm {incoterm!r}")
    qty = D(inp.get("quantity"))
    if qty <= 0:
        raise ValueError("quantity must be > 0")
    price = D(inp.get("price_per_unit_fc"))
    if price < 0:
        raise ValueError("price_per_unit_fc must be >= 0")
    efx = D(inp.get("export_fx"))
    bfx = D(inp.get("bank_fx") or inp.get("export_fx"))
    if efx <= 0 or bfx <= 0:
        raise ValueError("export_fx and bank_fx must be > 0")

    freight, insurance, dest = D(inp.get("freight_fc")), D(inp.get("insurance_fc")), D(inp.get("destination_costs_fc"))
    carriage_fc = freight + insurance + dest
    if incoterm in BUYER_PAYS_CARRIAGE and carriage_fc:
        flags.append(f"{incoterm}: the buyer pays main carriage, yet freight/insurance/destination costs were entered; "
                     "they are counted as your cost. Remove them if the buyer pays.")
    if incoterm in ("CFR", "CPT") and not freight:
        flags.append(f"{incoterm} with freight_fc = 0: FOB (the incentive base) is overstated until you enter freight.")
    if incoterm in ("CIF", "CIP") and not (freight and insurance):
        flags.append(f"{incoterm}: enter both freight_fc and insurance_fc, or FOB is overstated.")
    if incoterm in ("DAP", "DPU", "DDP") and not dest:
        flags.append(f"{incoterm}: destination charges (and duties for DDP) are yours; destination_costs_fc is 0.")
    if incoterm == "DDP":
        flags.append("DDP: you are the importer of record abroad (registration, duties, VAT). Check feasibility.")
    if incoterm == "EXW":
        flags.append("EXW export: the shipping bill still needs the FOB value. Confirm it with the buyer's forwarder.")

    invoice_fc = price * qty
    fob_fc = invoice_fc if incoterm in BUYER_PAYS_CARRIAGE else invoice_fc - carriage_fc
    if fob_fc < 0:
        raise ValueError("freight/insurance/destination costs exceed the invoice value")
    fob_inr = rupee(fob_fc * efx)
    realisation = rupee(invoice_fc * bfx)

    sources = inp.get("sources", {}) or {}
    inc = inp.get("incentives") or {}
    labels = {k: (sources.get(k) or ("ASSUMED" if D(inc.get(k)) else "n/a")) for k in ("rodtep_pct", "drawback_pct")}

    rodtep_alive = True
    leo = inp.get("leo_date")
    if leo:
        if dt.date.fromisoformat(leo) > RODTEP_VALID_UNTIL:
            rodtep_alive = False
            if D(inc.get("rodtep_pct")):
                flags.append(f"LEO {leo} is after RoDTEP's notified end date {RODTEP_VALID_UNTIL.isoformat()}: RoDTEP set to 0. "
                             "Re-check dgft.gov.in for an extension before quoting it.")
    elif D(inc.get("rodtep_pct")):
        flags.append("No leo_date given: RoDTEP assumed alive. Its eligibility and rate follow the LEO date.")

    rodtep_gross = pct(fob_inr, D(inc.get("rodtep_pct"))) if rodtep_alive else Decimal(0)
    if inc.get("rodtep_cap_inr_per_unit") is not None:
        rodtep_gross = min(rodtep_gross, qty * D(inc.get("rodtep_cap_inr_per_unit")))
    scrip_pct = D(inc.get("scrip_realisation_pct", 100))
    rodtep = rupee(pct(rodtep_gross, scrip_pct))
    if rodtep and scrip_pct == 100:
        flags.append("RoDTEP scrip valued at 100%: scrips usually sell at a discount, and can pay BCD only.")
    drawback = pct(fob_inr, D(inc.get("drawback_pct")))
    if inc.get("drawback_cap_inr_per_unit") is not None:
        drawback = min(drawback, qty * D(inc.get("drawback_cap_inr_per_unit")))
    drawback = rupee(drawback)

    costs = {k: D(v) for k, v in (inp.get("costs_inr") or {}).items()}
    goods_and_local = sum(costs.values(), Decimal(0))
    carriage_inr = rupee(carriage_fc * bfx)
    bank = D(inp.get("bank_charges_inr"))
    ecgc_rate = D(inp.get("ecgc_premium_pct"))
    ecgc = rupee(pct(realisation, ecgc_rate))
    pc = inp.get("packing_credit") or {}
    pc_interest = rupee(D(pc.get("amount_inr")) * D(pc.get("annual_rate_pct")) / 100 * D(pc.get("days")) / 365)
    total_cost = goods_and_local + carriage_inr + bank + ecgc + pc_interest

    incentives = rodtep + drawback
    margin_without = realisation - total_cost
    margin_with = margin_without + incentives

    def m_pct(m):
        return (m / realisation * 100).quantize(Decimal("0.1")) if realisation else None

    s = D(inp.get("fx_sensitivity_pct", 5))
    sens = []
    for sign in (-1, 1):
        f = 1 + sign * s / 100
        r = rupee(invoice_fc * bfx * f)
        c = goods_and_local + rupee(carriage_inr * f) + bank + rupee(pct(r, ecgc_rate)) + pc_interest
        i = rupee(incentives * f)
        sens.append({"inr_move": f"{'+' if sign > 0 else '-'}{s}% ({'INR weakens' if sign > 0 else 'INR strengthens'})",
                     "margin_without_incentives": r - c, "margin_with_incentives": r - c + i})

    if incentives and margin_without <= 0 < margin_with:
        flags.append("The deal is profitable ONLY with incentives: a policy-risk dependency (RoDTEP/drawback can change).")
    unsourced = [k for k, v in labels.items() if v == "ASSUMED"]
    if unsourced:
        flags.append(f"Incentive rates not source-verified (ASSUMED): {', '.join(unsourced)}")
    if D(inp.get("gst_refund_inr")):
        flags.append("GST refund shown as cash-flow only; it is not income.")

    return {
        "inputs": {"currency": inp.get("currency", "FC"), "incoterm": incoterm, "quantity": str(qty),
                   "price_per_unit_fc": str(price), "export_fx": str(efx), "bank_fx": str(bfx)},
        "lines": {
            "invoice_value_fc": invoice_fc, "fob_value_fc": fob_fc, "fob_inr_export_rate": fob_inr,
            "realisation_inr": realisation, "goods_and_local_costs": goods_and_local, "carriage_paid_by_you": carriage_inr,
            "bank_charges": bank, "ecgc_premium": ecgc, "packing_credit_interest": pc_interest, "total_cost": total_cost,
            "rodtep_net_of_scrip_discount": rodtep, "drawback": drawback, "incentives_total": incentives,
            "margin_without_incentives": margin_without, "margin_with_incentives": margin_with,
            "margin_pct_without": m_pct(margin_without), "margin_pct_with": m_pct(margin_with),
            "gst_refund_cash_flow": D(inp.get("gst_refund_inr")),
        },
        "per_unit": {"cost": rupee(total_cost / qty), "realisation": rupee(realisation / qty),
                     "margin_with_incentives": rupee(margin_with / qty)},
        "rate_labels": labels,
        "fx_sensitivity": sens,
        "cost_breakdown": costs,
        "flags": flags,
    }


def min_price(inp: dict, target_margin_pct: Decimal, with_incentives: bool = True) -> Decimal:
    """Bisection on price_per_unit_fc so that margin % >= target."""
    key = "margin_pct_with" if with_incentives else "margin_pct_without"

    def ok(p: Decimal) -> bool:
        d = dict(inp)
        d["price_per_unit_fc"] = p
        m = compute(d)["lines"][key]
        return m is not None and m >= target_margin_pct

    if target_margin_pct >= 100:
        raise ValueError("target margin must be below 100%")
    lo, hi = Decimal(0), Decimal(1)
    while not ok(hi):
        hi *= 2
        if hi > Decimal(10) ** 9:
            raise ValueError("target margin not reachable")
    for _ in range(80):
        mid = (lo + hi) / 2
        if ok(mid):
            hi = mid
        else:
            lo = mid
    return hi.quantize(Decimal("0.01"), rounding="ROUND_UP")


def inr(x) -> str:
    x = Decimal(x)
    return ("-₹" if x < 0 else "₹") + f"{abs(x):,.0f}"


def render(o: dict) -> str:
    L, i, lb = o["lines"], o["inputs"], o["rate_labels"]
    cur = i["currency"]
    rows = [
        (f"Invoice value ({i['incoterm']})", f"{cur} {L['invoice_value_fc']:,.2f}", f"{i['quantity']} x {i['price_per_unit_fc']}"),
        ("FOB value", f"{cur} {L['fob_value_fc']:,.2f}", "incentive base"),
        ("FOB in INR @ export rate", inr(L["fob_inr_export_rate"]), f"CBIC export rate {i['export_fx']}"),
        ("Realisation @ bank rate", inr(L["realisation_inr"]), f"bank {i['bank_fx']}"),
        ("Goods + local costs (ex-GST)", inr(L["goods_and_local_costs"]), "quotes/ASSUMED"),
        ("Freight/insurance/destination you pay", inr(L["carriage_paid_by_you"]), "per incoterm"),
        ("Bank charges", inr(L["bank_charges"]), ""),
        ("ECGC premium", inr(L["ecgc_premium"]), ""),
        ("Packing-credit interest", inr(L["packing_credit_interest"]), ""),
        ("= TOTAL COST", inr(L["total_cost"]), ""),
        ("Margin WITHOUT incentives", inr(L["margin_without_incentives"]), f"{L['margin_pct_without']}%"),
        ("+ RoDTEP (after scrip discount)", inr(L["rodtep_net_of_scrip_discount"]), lb["rodtep_pct"]),
        ("+ Drawback (AIR)", inr(L["drawback"]), lb["drawback_pct"]),
        ("Margin WITH incentives", inr(L["margin_with_incentives"]), f"{L['margin_pct_with']}%"),
        ("GST refund (cash-flow, not income)", inr(L["gst_refund_cash_flow"]), ""),
    ]
    w = max(len(r[0]) for r in rows)
    out = [f"{'Line':<{w}}  {'Amount':>18}  Note", "-" * (w + 45)]
    out += [f"{a:<{w}}  {b:>18}  {c}" for a, b, c in rows]
    pu = o["per_unit"]
    out += ["", f"Per unit: cost {inr(pu['cost'])} | realisation {inr(pu['realisation'])} | "
                f"margin (with incentives) {inr(pu['margin_with_incentives'])}", "", "FX sensitivity:"]
    for s in o["fx_sensitivity"]:
        out.append(f"  {s['inr_move']:<28} without {inr(s['margin_without_incentives']):>12}   "
                   f"with {inr(s['margin_with_incentives']):>12}")
    if o["flags"]:
        out.append("")
        out += [f"⚠ {f}" for f in o["flags"]]
    return "\n".join(out)


def _default(o):
    if isinstance(o, Decimal):
        return str(o)
    raise TypeError


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("input")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--min-price", type=Decimal, metavar="MARGIN_PCT", help="lowest price/unit for this margin %%")
    ap.add_argument("--without-incentives", action="store_true", help="with --min-price: ignore RoDTEP/drawback")
    a = ap.parse_args(argv)
    with open(a.input, encoding="utf-8") as fh:
        inp = json.load(fh)
    res = compute(inp)
    if a.min_price is not None:
        res["min_price"] = {"target_margin_pct": a.min_price, "with_incentives": not a.without_incentives,
                            "price_per_unit_fc": min_price(inp, a.min_price, not a.without_incentives)}
    if a.json:
        print(json.dumps(res, default=_default, indent=2, ensure_ascii=False))
    else:
        print(render(res))
        if "min_price" in res:
            m = res["min_price"]
            basis = "with" if m["with_incentives"] else "without"
            print(f"\nLowest price for {m['target_margin_pct']}% margin ({basis} incentives): "
                  f"{inp.get('currency', 'FC')} {m['price_per_unit_fc']} per unit")
    return 0


if __name__ == "__main__":
    sys.exit(main())
