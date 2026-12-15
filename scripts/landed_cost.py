#!/usr/bin/env python3
"""
landed_cost.py — deterministic India import landed-cost calculator (stdlib only).

USAGE
    python3 landed_cost.py input.json                  # human-readable table
    python3 landed_cost.py input.json --json           # JSON output
    python3 landed_cost.py input.json --max-budget 1500000
        # back-solve the max FOB (in input currency) whose total cash outflow fits the INR budget
    python3 landed_cost.py input.json --scenarios
        # base / FX +5% / FX -5% / selling price -10% / 30-day delay table (BUSINESS_VIABILITY §5)

INPUT (JSON)  — all money in the stated unit; rates are percentages (10 = 10%)
{
  "currency": "USD",
  "incoterm": "FOB",                  # EXW/FCA/FOB/CFR/CIF/CPT/CIP/DAP/DPU/DDP (default FOB)
  "mode": "sea",                      # sea | air | courier — air/courier: freight in AV capped at 20% of FOB
  "fob": 10000,                       # foreign currency, goods price at the stated incoterm (CFR/CIF: enter the FOB part)
  "origin_charges": 0,                # foreign currency; EXW/FCA only: origin inland + loading up to the vessel/aircraft
  "freight": 600,                     # foreign currency; null => customs fallback 20% of FOB (flagged)
  "insurance": null,                  # foreign currency; null => customs fallback 1.125% of FOB (flagged)
  "customs_fx": 84.50,                # CBIC-notified customs rate for the BE date (INR per unit)
  "bank_fx": 85.20,                   # optional: rate the bank actually charges; drives forex cost line
  "quantity": 100,                    # units, for per-unit figures and per-unit ADD
  "rates": {"bcd": 10, "sws": 10, "aidc": 0, "igst": 18, "cess": 0},
  "add": {"mode": "percent", "value": 0},       # ADD/CVD/safeguard. Modes:
        # {"mode":"percent","value":20,"base":"av"|"landed_value"}       % of AV (CIF) or of landed value
        # {"mode":"per_unit","value_inr":250}                            INR per unit
        # {"mode":"fc_per_unit","value_fc":120,"fx":84.5}                e.g. USD per MT; fx defaults to customs_fx
        # {"mode":"reference_price","ref_price_fc":900,"fx":84.5}        ADD = max(0, qty*ref*fx - landed value)
        # landed value = AV + BCD + SWS + AIDC (all customs duties except CTA ss.3, 8B, 9, 9A); read each notification
        # optional "quantity": the shipment quantity in the NOTIFICATION's unit (e.g. 18.5 MT) when "quantity" above
        #   is in pieces/cartons; used by per_unit / fc_per_unit / reference_price instead of the main quantity
  "sws_on_aidc": false,               # leave false unless the notification says otherwise
  "other_duties": [{"name": "NCCD", "pct": 1}],   # optional; or {"name": "...", "inr": 1234}. Included in IGST base
  "local_gst_pct": 18,                # GST on local services; added as cost ONLY when itc_eligible is false
  "local_costs_inr": {"cb_fees": 8000, "port_cfs": 15000, "inland": 12000,
                      "warehousing": 0, "bank_charges": 3000, "other": 0},
  "working_capital": {"annual_rate_pct": 12, "days": 90},
  "delay_cost_per_day_inr": 0,        # optional: demurrage/detention per day, used by --scenarios "delay" case
  "itc_eligible": true,               # registered under GST and goods used for taxable supplies
  "selling_price_per_unit_inr": 14000,# ex-GST, optional
  "sources": {"bcd": "Tariff 8517.62.90 + Notif 50/2017 S.No.x, verified 2026-12-15"}
}
Any rate without an entry in "sources" is labelled ASSUMED in the output. Local costs are taken
as ex-GST (GST on services is normally creditable).

METHOD (Customs Valuation Rules 2007 as amended by Notif. 91/2017-Cus (NT); CTA s.3(7)-(9); duties rounded to the rupee)
    FOB* = FOB + origin_charges (EXW/FCA)        (no 1% landing charge since 26-09-2017;
                                                  transhipment cost within India is excluded from AV)
    freight_AV = freight, but for air/courier min(freight, 20% of FOB*) (Rule 10(2) proviso)
    AV = (FOB* + freight_AV + insurance) * customs_fx
    Cash CIF uses the ACTUAL freight, so cash outflow can exceed AV for air cargo.
    BCD = AV*bcd ; AIDC = AV*aidc ; SWS = (BCD [+AIDC]) * sws ; ADD = AV*% or qty*per_unit
    OTHER = sum(AV*pct or fixed inr)   (additional duty u/s 3(1), NCCD, Health Cess...; verify base per notification)
    IGST base = AV + BCD + SWS + AIDC + ADD + OTHER ; IGST = base*igst ; cess = base*cess
    Forex line = cash CIF_fc * (bank_fx - customs_fx), may be negative (gain).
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
AIR_FREIGHT_CAP_PCT = Decimal("20")       # CVR 2007 Rule 10(2) proviso, air (verify)
RATE_KEYS = ("bcd", "sws", "aidc", "igst", "cess")
INCOTERMS = ("EXW", "FCA", "FOB", "CFR", "CIF", "CPT", "CIP", "DAP", "DPU", "DDP")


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

    incoterm = str(inp.get("incoterm") or "FOB").upper()
    if incoterm not in INCOTERMS:
        raise ValueError(f"unknown incoterm {incoterm!r}")
    mode = str(inp.get("mode") or "sea").lower()
    if mode not in ("sea", "air", "courier"):
        raise ValueError("mode must be sea, air or courier")
    origin = D(inp.get("origin_charges"))
    if incoterm in ("EXW", "FCA") and origin == 0:
        flags.append(f"{incoterm} price with no origin_charges: AV must include origin inland/loading costs up to "
                     "the port/airport of export (CVR Rule 10(2)). AV is understated until you add them.")
    if incoterm not in ("EXW", "FCA") and origin != 0:
        flags.append(f"origin_charges given on a {incoterm} price: check they are not already in the price.")
    if incoterm in ("CFR", "CIF", "CPT", "CIP"):
        flags.append(f"{incoterm} invoice: 'fob' must be the FOB part only, with freight/insurance entered separately.")
    if incoterm in ("DAP", "DPU", "DDP"):
        flags.append(f"{incoterm}: exclude post-importation costs (unloading at destination, Indian duties, inland "
                     "delivery) from the price before entering 'fob'.")
    fob_star = fob + origin

    if inp.get("freight") is None:
        freight = pct(fob_star, FREIGHT_FALLBACK_PCT)
        flags.append("Freight unknown: customs fallback 20% of FOB used for AV AND cash cost. Get a real quote.")
    else:
        freight = D(inp["freight"])
    if inp.get("insurance") is None:
        insurance = pct(fob_star, INSURANCE_FALLBACK_PCT)
        flags.append("Insurance unknown: customs fallback 1.125% of FOB used for AV AND cash cost. Use the real premium if insured.")
    else:
        insurance = D(inp["insurance"])

    rates = {k: D(inp.get("rates", {}).get(k, 0)) for k in RATE_KEYS}
    sources = inp.get("sources", {}) or {}
    rate_labels = {k: (sources.get(k) or "ASSUMED") for k in RATE_KEYS}

    freight_av = freight
    if mode in ("air", "courier"):
        cap = pct(fob_star, AIR_FREIGHT_CAP_PCT)
        if freight > cap:
            freight_av = cap
            flags.append(f"Air freight {freight:.2f} exceeds 20% of FOB; capped at {cap:.2f} for AV "
                         "(CVR Rule 10(2) proviso). The actual freight stays in the cash outflow.")
    cif_fc = fob_star + freight_av + insurance          # customs CIF
    cash_cif_fc = fob_star + freight + insurance        # what you actually pay
    av = rupee(cif_fc * cfx)
    bcd = rupee(pct(av, rates["bcd"]))
    aidc = rupee(pct(av, rates["aidc"]))
    sws_base = bcd + (aidc if inp.get("sws_on_aidc") else Decimal(0))
    sws = rupee(pct(sws_base, rates["sws"]))

    landed_value = av + bcd + sws + aidc   # notification definition: all customs duties except CTA ss.3, 8B, 9, 9A
    add_cfg = inp.get("add") or {"mode": "percent", "value": 0}
    add_mode = add_cfg.get("mode", "percent")
    add_qty = D(add_cfg["quantity"]) if add_cfg.get("quantity") is not None else qty
    if add_mode in ("per_unit", "fc_per_unit", "reference_price") and add_qty <= 0:
        if any(D(add_cfg.get(k)) > 0 for k in ("value_inr", "value_fc", "ref_price_fc")):
            raise ValueError(f"{add_mode} ADD needs a positive 'quantity'")
    add_fx = D(add_cfg.get("fx") or cfx)
    if add_mode == "per_unit":
        add = rupee(add_qty * D(add_cfg.get("value_inr")))
    elif add_mode == "fc_per_unit":
        add = rupee(add_qty * D(add_cfg.get("value_fc")) * add_fx)
    elif add_mode == "reference_price":
        add = rupee(max(Decimal(0), add_qty * D(add_cfg.get("ref_price_fc")) * add_fx - landed_value))
        flags.append("Reference-price ADD: quantity must be in the notification's unit (e.g. MT) and landed value "
                     "computed per the notification's definition. Verify with your CB.")
    elif add_mode == "percent":
        base = add_cfg.get("base", "av")
        if base not in ("av", "landed_value"):
            raise ValueError("percent ADD base must be 'av' or 'landed_value'")
        add = rupee(pct(landed_value if base == "landed_value" else av, D(add_cfg.get("value"))))
    else:
        raise ValueError(f"unknown ADD mode {add_mode!r}")
    if add_mode in ("per_unit", "fc_per_unit") and add and add_cfg.get("quantity") is None:
        flags.append("Specific ADD charged on 'quantity'. If the notification's unit differs (e.g. per MT while "
                     "quantity is pieces), set add.quantity in that unit.")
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
    cash_cif_inr = rupee(cash_cif_fc * cfx)
    forex_cost = rupee(cash_cif_fc * (bfx - cfx))   # negative = gain vs customs rate

    cash_before_wc = cash_cif_inr + total_duty + local_total + local_gst + forex_cost
    wc = inp.get("working_capital") or {}
    wc_cost = rupee(cash_before_wc * D(wc.get("annual_rate_pct")) / 100 * D(wc.get("days")) / 365)
    delay_cost = rupee(D(inp.get("_delay_days")) * D(inp.get("delay_cost_per_day_inr")))
    total_cash = cash_before_wc + wc_cost + delay_cost

    recoverable = igst + cess if itc else Decimal(0)
    if not itc:
        flags.append("ITC not eligible: IGST/cess and GST on local services treated as permanent cost.")
    effective = total_cash - recoverable

    out = {
        "inputs": {"currency": inp.get("currency", "FC"), "incoterm": incoterm, "mode": mode, "fob": str(fob),
                   "origin_charges": str(origin), "freight": str(freight), "freight_in_av": str(freight_av),
                   "insurance": str(insurance), "customs_fx": str(cfx), "bank_fx": str(bfx), "quantity": str(qty)},
        "rate_labels": {**rate_labels, "add": add_label},
        "rates_pct": {k: str(v) for k, v in rates.items()},
        "lines": {
            "cash_cif_inr": cash_cif_inr, "assessable_value": av, "landed_value_for_add": landed_value, "bcd": bcd, "sws": sws, "aidc": aidc, "add_cvd_sg": add, "other_duties": other,
            "igst_base": igst_base, "igst": igst, "comp_cess": cess, "total_customs_duty": total_duty,
            "local_costs": local_total, "local_gst_non_recoverable": local_gst, "forex_conversion_cost": forex_cost, "working_capital_cost": wc_cost, "delay_cost": delay_cost,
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


def scenarios(inp: dict) -> list[dict]:
    """Base / FX +5% / FX -5% / selling price -10% / 30-day delay (BUSINESS_VIABILITY §5)."""
    def fx(f):
        d = dict(inp)
        d["customs_fx"] = D(inp["customs_fx"]) * f
        if inp.get("bank_fx"):
            d["bank_fx"] = D(inp["bank_fx"]) * f
        return d
    def price(f):
        d = dict(inp)
        if inp.get("selling_price_per_unit_inr"):
            d["selling_price_per_unit_inr"] = D(inp["selling_price_per_unit_inr"]) * f
        return d
    def delay(days):
        d = dict(inp)
        wc = dict(inp.get("working_capital") or {})
        wc["days"] = D(wc.get("days")) + days
        d["working_capital"] = wc
        d["_delay_days"] = days
        return d
    cases = [("Base", dict(inp)), ("INR weakens 5%", fx(Decimal("1.05"))), ("INR strengthens 5%", fx(Decimal("0.95"))),
             ("Selling price -10%", price(Decimal("0.90"))), ("30-day delay", delay(30))]
    rows = []
    for name, d in cases:
        o = compute(d)
        pu = o.get("per_unit", {})
        rows.append({"case": name, "total_cash_outflow": o["lines"]["total_cash_outflow"],
                     "effective_cost": o["lines"]["effective_cost"],
                     "unit_effective_cost": pu.get("effective_cost"), "gross_margin_pct": pu.get("gross_margin_pct")})
    return rows


def inr(x) -> str:
    x = Decimal(x)
    s = f"{abs(x):,.0f}"
    return ("-₹" if x < 0 else "₹") + s


def render(o: dict) -> str:
    L, rl, rp = o["lines"], o["rate_labels"], o["rates_pct"]
    i = o["inputs"]
    rows = [
        (f'Customs CIF ({i["incoterm"]}, {i["mode"]})', f'{i["currency"]} {Decimal(i["fob"]) + Decimal(i["origin_charges"]) + Decimal(i["freight_in_av"]) + Decimal(i["insurance"]):,.2f} @ {i["customs_fx"]}', "freight in AV " + i["freight_in_av"]),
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
        ("Goods + freight + insurance (cash, customs rate)", inr(L["cash_cif_inr"]), "actual freight"),
        ("Working-capital cost", inr(L["working_capital_cost"]), "user rate/days"),
        ("Delay cost (scenario)", inr(L["delay_cost"]), "demurrage/detention" if L["delay_cost"] else "n/a"),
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
    ap.add_argument("--scenarios", action="store_true", help="base/FX/price/delay sensitivity table")
    a = ap.parse_args(argv)
    with open(a.input, encoding="utf-8") as fh:
        inp = json.load(fh)
    res = compute(inp)
    if a.max_budget is not None:
        res["max_fob_for_budget"] = {"budget_inr": a.max_budget, "max_fob": max_fob_for_budget(inp, a.max_budget),
                                     "currency": inp.get("currency", "FC")}
    if a.scenarios:
        res["scenarios"] = scenarios(inp)
    if a.json:
        print(json.dumps(res, default=_default, indent=2, ensure_ascii=False))
    else:
        print(render(res))
        if "scenarios" in res:
            print("\nScenario                Cash outflow    Effective cost  Unit cost   Margin %")
            for r in res["scenarios"]:
                uc = inr(r["unit_effective_cost"]) if r["unit_effective_cost"] is not None else "-"
                gm = f'{r["gross_margin_pct"]}%' if r["gross_margin_pct"] is not None else "-"
                print(f'{r["case"]:<22}{inr(r["total_cash_outflow"]):>14}  {inr(r["effective_cost"]):>14}  {uc:>10}  {gm:>8}')
        if "max_fob_for_budget" in res:
            m = res["max_fob_for_budget"]
            print(f"\nMax FOB that fits budget {inr(m['budget_inr'])}: {m['currency']} {m['max_fob']:,}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
