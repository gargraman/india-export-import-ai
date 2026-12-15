#!/usr/bin/env python3
"""
landed_cost.py — deterministic India import landed-cost calculator (stdlib only).

USAGE
    python3 landed_cost.py input.json                  # human-readable table
    python3 landed_cost.py input.json --json           # JSON output
    python3 landed_cost.py input.json --max-budget 1500000
        # back-solve the max FOB (in input currency) whose total cash outflow fits the INR budget

INPUT (JSON)  — all money in the stated unit; rates are percentages (10 = 10%)
{
  "currency": "USD",
  "fob": 10000,                       # foreign currency, total for the consignment
  "freight": 600,                     # foreign currency; null => customs fallback 20% of FOB (flagged)
  "insurance": null,                  # foreign currency; null => customs fallback 1.125% of FOB (flagged)
  "customs_fx": 84.50,                # CBIC-notified customs rate for the BE date (INR per unit)
  "bank_fx": 85.20,                   # optional: rate the bank actually charges; drives forex cost line
  "quantity": 100,                    # units, for per-unit figures and per-unit ADD
  "rates": {"bcd": 10, "sws": 10, "aidc": 0, "igst": 18, "cess": 0},
  "add": {"mode": "percent", "value": 0},       # or {"mode": "per_unit", "value_inr": 250}
  "sws_on_aidc": false,               # leave false unless the notification says otherwise
  "other_duties": [{"name": "NCCD", "pct": 1}],   # optional; or {"name": "...", "inr": 1234}. Included in IGST base
  "local_gst_pct": 18,                # GST on local services; added as cost ONLY when itc_eligible is false
  "local_costs_inr": {"cb_fees": 8000, "port_cfs": 15000, "inland": 12000,
                      "warehousing": 0, "bank_charges": 3000, "other": 0},
  "working_capital": {"annual_rate_pct": 12, "days": 90},
  "itc_eligible": true,               # registered under GST and goods used for taxable supplies
  "selling_price_per_unit_inr": 14000,# ex-GST, optional
  "sources": {"bcd": "Tariff 8517.62.90 + Notif 50/2017 S.No.x, verified 2026-12-15"}
}
Any rate without an entry in "sources" is labelled ASSUMED in the output. Local costs are taken
as ex-GST (GST on services is normally creditable).

METHOD (Customs Valuation Rules 2007; Customs Tariff Act s.3(7)-(9); duties rounded to the rupee, s.154A)
    AV = (FOB + freight + insurance) * customs_fx
    BCD = AV*bcd ; AIDC = AV*aidc ; SWS = (BCD [+AIDC]) * sws ; ADD = AV*% or qty*per_unit
    OTHER = sum(AV*pct or fixed inr)   (additional duty u/s 3(1), NCCD, Health Cess...; verify base per notification)
    IGST base = AV + BCD + SWS + AIDC + ADD + OTHER ; IGST = base*igst ; cess = base*cess
    Forex line = CIF_fc * (bank_fx - customs_fx), may be negative (gain).
    Recoverable = IGST + cess if itc_eligible else 0
The rate inputs are the user's responsibility: verify them (workflows/regulatory_verification.md).
"""
from __future__ import annotations

import argparse
import json
import sys
from decimal import ROUND_HALF_UP, Decimal

FREIGHT_FALLBACK_PCT = Decimal("20")      # CVR 2007 Rule 10 proviso (verify)
INSURANCE_FALLBACK_PCT = Decimal("1.125") # CVR 2007 Rule 10 proviso (verify)
RATE_KEYS = ("bcd", "sws", "aidc", "igst", "cess")


def D(x) -> Decimal:
    return Decimal(str(x if x is not None else 0))


def rupee(x: Decimal) -> Decimal:
    return x.quantize(Decimal("1"), rounding=ROUND_HALF_UP)


def pct(base: Decimal, rate: Decimal) -> Decimal:
    return base * rate / Decimal(100)


def compute(inp: dict) -> dict:
    flags: list[str] = []
    fob = D(inp["fob"])
    if fob < 0:
        raise ValueError("fob must be >= 0")
    cfx = D(inp["customs_fx"])
    if cfx <= 0:
        raise ValueError("customs_fx must be > 0")
    bfx = D(inp.get("bank_fx") or inp["customs_fx"])
    qty = D(inp.get("quantity") or 0)

    if inp.get("freight") is None:
        freight = pct(fob, FREIGHT_FALLBACK_PCT)
        flags.append("Freight unknown: customs fallback 20% of FOB used for AV AND cash cost. Get a real quote.")
    else:
        freight = D(inp["freight"])
    if inp.get("insurance") is None:
        insurance = pct(fob, INSURANCE_FALLBACK_PCT)
        flags.append("Insurance unknown: customs fallback 1.125% of FOB used for AV AND cash cost. Use the real premium if insured.")
    else:
        insurance = D(inp["insurance"])

    rates = {k: D(inp.get("rates", {}).get(k, 0)) for k in RATE_KEYS}
    sources = inp.get("sources", {}) or {}
    rate_labels = {k: (sources.get(k) or "ASSUMED") for k in RATE_KEYS}

    cif_fc = fob + freight + insurance
    av = rupee(cif_fc * cfx)
    bcd = rupee(pct(av, rates["bcd"]))
    aidc = rupee(pct(av, rates["aidc"]))
    sws_base = bcd + (aidc if inp.get("sws_on_aidc") else Decimal(0))
    sws = rupee(pct(sws_base, rates["sws"]))

    add_cfg = inp.get("add") or {"mode": "percent", "value": 0}
    if add_cfg.get("mode") == "per_unit":
        if qty <= 0 and D(add_cfg.get("value_inr")) > 0:
            raise ValueError("per-unit ADD needs a positive 'quantity'")
        add = rupee(qty * D(add_cfg.get("value_inr")))
    else:
        add = rupee(pct(av, D(add_cfg.get("value"))))
    add_label = sources.get("add") or ("ASSUMED" if add else "n/a")

    other_lines = []
    for od in inp.get("other_duties") or []:
        amt = rupee(D(od["inr"])) if "inr" in od else rupee(pct(av, D(od.get("pct"))))
        other_lines.append({"name": od.get("name", "other"), "amount": amt})
    other = sum((o["amount"] for o in other_lines), Decimal(0))
    if other_lines and not sources.get("other_duties"):
        flags.append("Other duties included without a source: verify base and rate per notification.")

    igst_base = av + bcd + sws + aidc + add + other
    igst = rupee(pct(igst_base, rates["igst"]))
    cess = rupee(pct(igst_base, rates["cess"]))
    total_duty = bcd + sws + aidc + add + other + igst + cess

    lc = {k: D(v) for k, v in (inp.get("local_costs_inr") or {}).items()}
    local_total = sum(lc.values(), Decimal(0))
    itc = inp.get("itc_eligible", True)
    local_gst = Decimal(0) if itc else rupee(pct(local_total, D(inp.get("local_gst_pct", 18))))
    forex_cost = rupee(cif_fc * (bfx - cfx))   # negative = gain vs customs rate

    cash_before_wc = av + total_duty + local_total + local_gst + forex_cost
    wc = inp.get("working_capital") or {}
    wc_cost = rupee(cash_before_wc * D(wc.get("annual_rate_pct")) / 100 * D(wc.get("days")) / 365)
    total_cash = cash_before_wc + wc_cost

    recoverable = igst + cess if itc else Decimal(0)
    if not itc:
        flags.append("ITC not eligible: IGST/cess and GST on local services treated as permanent cost.")
    effective = total_cash - recoverable

    out = {
        "inputs": {"currency": inp.get("currency", "FC"), "fob": str(fob), "freight": str(freight),
                   "insurance": str(insurance), "customs_fx": str(cfx), "bank_fx": str(bfx), "quantity": str(qty)},
        "rate_labels": {**rate_labels, "add": add_label},
        "rates_pct": {k: str(v) for k, v in rates.items()},
        "lines": {
            "assessable_value": av, "bcd": bcd, "sws": sws, "aidc": aidc, "add_cvd_sg": add, "other_duties": other,
            "igst_base": igst_base, "igst": igst, "comp_cess": cess, "total_customs_duty": total_duty,
            "local_costs": local_total, "local_gst_non_recoverable": local_gst, "forex_conversion_cost": forex_cost, "working_capital_cost": wc_cost,
            "total_cash_outflow": total_cash, "recoverable_itc": recoverable,
            "sunk_duty": total_duty - recoverable, "effective_cost": effective,
        },
        "local_cost_breakdown": lc,
        "other_duty_breakdown": other_lines,
        "flags": flags,
    }
    if qty > 0:
        out["per_unit"] = {"cash_outflow": rupee(total_cash / qty), "effective_cost": rupee(effective / qty)}
        sp = inp.get("selling_price_per_unit_inr")
        if sp:
            sp = D(sp)
            unit_cost = effective / qty
            margin = sp - unit_cost
            out["per_unit"].update({
                "selling_price_ex_gst": sp, "gross_margin": rupee(margin),
                "gross_margin_pct": (margin / sp * 100).quantize(Decimal("0.1")) if sp else None,
            })
    return out


def max_fob_for_budget(inp: dict, budget_inr: Decimal) -> Decimal:
    """Bisection on FOB so total_cash_outflow <= budget. Freight/insurance scale only if fallback (null)."""
    lo, hi = Decimal(0), Decimal(1)
    probe = dict(inp)
    probe["fob"] = Decimal(0)
    if compute(probe)["lines"]["total_cash_outflow"] > budget_inr:
        raise ValueError("budget does not cover fixed costs (local costs/freight) even at FOB 0")
    while True:
        probe["fob"] = hi
        if compute(probe)["lines"]["total_cash_outflow"] > budget_inr or hi > Decimal(10) ** 12:
            break
        hi *= 2
    for _ in range(80):
        mid = (lo + hi) / 2
        probe["fob"] = mid
        if compute(probe)["lines"]["total_cash_outflow"] <= budget_inr:
            lo = mid
        else:
            hi = mid
    return lo.quantize(Decimal("0.01"), rounding="ROUND_DOWN")


def inr(x) -> str:
    x = Decimal(x)
    s = f"{abs(x):,.0f}"
    return ("-₹" if x < 0 else "₹") + s


def render(o: dict) -> str:
    L, rl, rp = o["lines"], o["rate_labels"], o["rates_pct"]
    i = o["inputs"]
    rows = [
        ("FOB + freight + insurance", f'{i["currency"]} {Decimal(i["fob"]) + Decimal(i["freight"]) + Decimal(i["insurance"]):,.2f} @ {i["customs_fx"]}', ""),
        ("Assessable value (AV)", inr(L["assessable_value"]), "CVR 2007"),
        (f'BCD @ {rp["bcd"]}%', inr(L["bcd"]), rl["bcd"]),
        (f'SWS @ {rp["sws"]}% of BCD', inr(L["sws"]), rl["sws"]),
        (f'AIDC @ {rp["aidc"]}%', inr(L["aidc"]), rl["aidc"]),
        ("ADD / CVD / safeguard", inr(L["add_cvd_sg"]), rl["add"]),
        ("Other duties (add'l duty/NCCD/cess)", inr(L["other_duties"]), "verify" if L["other_duties"] else "n/a"),
        (f'IGST @ {rp["igst"]}% on {inr(L["igst_base"])}', inr(L["igst"]), rl["igst"]),
        (f'Comp. cess @ {rp["cess"]}%', inr(L["comp_cess"]), rl["cess"]),
        ("= Total customs duty", inr(L["total_customs_duty"]), ""),
        ("Local costs (CB, port/CFS, inland, bank…)", inr(L["local_costs"]), "quotes/ASSUMED"),
        ("GST on local services (non-ITC)", inr(L["local_gst_non_recoverable"]), "only if ITC ineligible"),
        ("Forex conversion cost (− = gain)", inr(L["forex_conversion_cost"]), "bank vs customs rate"),
        ("Working-capital cost", inr(L["working_capital_cost"]), "user rate/days"),
        ("= TOTAL CASH OUTFLOW", inr(L["total_cash_outflow"]), ""),
        ("− Recoverable ITC (IGST+cess)", inr(L["recoverable_itc"]), "cash-flow, not saving"),
        ("= EFFECTIVE ECONOMIC COST", inr(L["effective_cost"]), ""),
        ("  of which sunk duty", inr(L["sunk_duty"]), ""),
    ]
    w = max(len(r[0]) for r in rows)
    out = [f"{'Line':<{w}}  {'Amount':>16}  Source/label", "-" * (w + 40)]
    out += [f"{a:<{w}}  {b:>16}  {c}" for a, b, c in rows]
    if "per_unit" in o:
        pu = o["per_unit"]
        out.append("")
        out.append(f"Per unit: cash {inr(pu['cash_outflow'])} | effective {inr(pu['effective_cost'])}")
        if "gross_margin" in pu:
            out.append(f"Selling (ex-GST) {inr(pu['selling_price_ex_gst'])} → gross margin {inr(pu['gross_margin'])} ({pu['gross_margin_pct']}%)")
    if o["flags"]:
        out.append("")
        out += [f"⚠ {f}" for f in o["flags"]]
    assumed = [k for k, v in o["rate_labels"].items() if v == "ASSUMED"]
    if assumed:
        out.append(f"⚠ Rates not source-verified (ASSUMED): {', '.join(assumed)}")
    return "\n".join(out)


def _default(o):
    if isinstance(o, Decimal):
        return str(o)
    raise TypeError


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("input")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--max-budget", type=Decimal, help="INR budget cap; prints max FOB that fits")
    a = ap.parse_args(argv)
    with open(a.input, encoding="utf-8") as fh:
        inp = json.load(fh)
    res = compute(inp)
    if a.max_budget is not None:
        res["max_fob_for_budget"] = {"budget_inr": a.max_budget, "max_fob": max_fob_for_budget(inp, a.max_budget),
                                     "currency": inp.get("currency", "FC")}
    if a.json:
        print(json.dumps(res, default=_default, indent=2, ensure_ascii=False))
    else:
        print(render(res))
        if "max_fob_for_budget" in res:
            m = res["max_fob_for_budget"]
            print(f"\nMax FOB that fits budget {inr(m['budget_inr'])}: {m['currency']} {m['max_fob']:,}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
