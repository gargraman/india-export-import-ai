#!/usr/bin/env python3
"""
doc_check.py — cross-document consistency checker for one shipment (stdlib only).
Runs the matching matrix in references/DOCUMENT_STANDARDS.md §3 plus arithmetic, LC and date rules.

USAGE
    python3 doc_check.py shipment.json            # report; exit code 1 if any FAIL
    python3 doc_check.py shipment.json --json
    Schema + clean example: scripts/schema/shipment.example.json
    Planted-error example:  scripts/examples/shipment_with_errors.json

INPUT: {"direction": "export"|"import", "presentation_date": "YYYY-MM-DD" (LC only),
        "documents": {"contract", "invoice", "packing_list", "bl", "sb" (or "be"), "lc", "gst_invoice", "insurance"}}
Each document may carry any of these fields (omit what the document doesn't show):
    seller, buyer, description, hs_code, quantity, uqc, net_weight_kg, gross_weight_kg, packages, marks,
    value, currency, incoterm, port_loading, port_discharge, invoice_no, invoice_date, shipment_date, origin
    invoice/packing_list may have "lines": [{"description", "quantity", "unit_price", "amount",
                                              "net_weight_kg", "gross_weight_kg"}]
    lc: amount, amount_tolerance_pct (39A), quantity_tolerance_pct, latest_shipment_date (44C), expiry_date (31D),
        presentation_days (48, default 21)
    bl: shipment_date = on-board date; freight ("prepaid"/"collect")
    insurance: insured_value, cover_date, required_pct (default 110)

SEVERITY: FAIL = will cause rejection/refusal/refund block; WARN = check by eye (wording, rounding); PASS.
Tags: W-61 cross-document mismatch, W-62 SB vs GST invoice (IGST refund), W-53 LC terms.
This is a consistency check, not a legal opinion: the LC text, ISBP 821 and the officer prevail.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
from decimal import Decimal

from exim_dates import add_months

E, A = "exact", "approx"
# field -> {document: rule}; the commercial invoice is the anchor for each comparison
MATRIX = {
    "seller": {"contract": E, "packing_list": E, "bl": E, "sb": E, "be": E, "lc": E, "gst_invoice": E, "insurance": E},
    "buyer": {"contract": E, "packing_list": E, "bl": E, "sb": E, "be": E, "lc": E, "gst_invoice": E, "insurance": E},
    "description": {"contract": A, "packing_list": E, "bl": A, "sb": E, "be": E, "gst_invoice": E, "insurance": A},
    "hs_code": {"contract": A, "sb": E, "be": E, "gst_invoice": A},
    "quantity": {"contract": E, "packing_list": E, "sb": E, "be": E, "gst_invoice": E},
    "uqc": {"contract": E, "packing_list": E, "sb": E, "be": E, "gst_invoice": E},
    "net_weight_kg": {"packing_list": A, "sb": A, "be": A},
    "gross_weight_kg": {"packing_list": A, "bl": A, "sb": A, "be": A},
    "packages": {"packing_list": A, "bl": A, "sb": A, "be": A, "insurance": A},
    "marks": {"packing_list": A, "bl": A},
    "value": {"contract": E, "sb": E, "be": E},
    "currency": {"contract": E, "sb": E, "be": E, "lc": E, "insurance": E},
    "incoterm": {"contract": E, "sb": E, "be": E, "lc": E, "insurance": A},
    "invoice_no": {"packing_list": E, "sb": E, "be": E, "lc": A, "gst_invoice": E, "insurance": A},
    "invoice_date": {"sb": E, "be": E, "gst_invoice": E},
    "port_loading": {"contract": E, "packing_list": A, "bl": E, "sb": E, "be": E, "lc": E, "gst_invoice": A, "insurance": E},
    "port_discharge": {"contract": E, "packing_list": A, "bl": E, "sb": E, "be": E, "lc": E, "gst_invoice": A, "insurance": E},
    "origin": {"contract": E, "packing_list": A, "sb": E, "be": E, "lc": E},
}
# where the anchor-vs-document pair must be EXACT and a mismatch is a hard failure (PL<->B/L weight is the classic)
PAIR_EXACT = {("packing_list", "bl"): ("gross_weight_kg", "packages"), ("packing_list", "sb"): ("gross_weight_kg",),
              ("packing_list", "be"): ("gross_weight_kg",)}
NUMERIC = {"quantity", "net_weight_kg", "gross_weight_kg", "packages", "value"}
WEIGHT_TOL = Decimal("0.005")   # 0.5% for "≈" weights vs the invoice
ROUND = Decimal("0.01")
STOP = {"the", "of", "and", "for", "with", "a", "an", "in", "to", "as", "per", "pcs", "nos"}


def norm(x) -> str:
    return re.sub(r"[^a-z0-9]+", " ", str(x).lower()).strip()


def tokens(x) -> set[str]:
    return {t for t in norm(x).split() if t not in STOP}


def num(x) -> Decimal:
    return Decimal(str(x).replace(",", ""))


def date(x) -> dt.date:
    return dt.date.fromisoformat(str(x))


class Report:
    def __init__(self):
        self.rows: list[dict] = []

    def add(self, status, check, detail, tag="W-61", docs=""):
        self.rows.append({"status": status, "check": check, "docs": docs, "detail": detail, "tag": tag})

    @property
    def fails(self):
        return sum(r["status"] == "FAIL" for r in self.rows)


def compare_field(rep: Report, field: str, a_doc: str, a, b_doc: str, b, rule: str):
    docs = f"{a_doc} ↔ {b_doc}"
    if field in NUMERIC:
        x, y = num(a), num(b)
        if x == y:
            return rep.add("PASS", field, f"{x}", docs=docs)
        if rule == A and field.endswith("weight_kg") and x and abs(x - y) / x <= WEIGHT_TOL:
            return rep.add("WARN", field, f"{x} vs {y} (within 0.5%; align if possible)", docs=docs)
        return rep.add("FAIL" if rule == E or field.endswith("weight_kg") or field == "packages" else "WARN",
                       field, f"{x} vs {y}", docs=docs)
    if field in ("invoice_date",):
        return rep.add("PASS" if date(a) == date(b) else "FAIL", field, f"{a} vs {b}", docs=docs)
    if norm(a) == norm(b):
        return rep.add("PASS", field, str(a), docs=docs)
    if field == "incoterm" and norm(a).split()[:1] == norm(b).split()[:1]:
        return rep.add("PASS" if rule == A else "WARN", field, f"'{a}' vs '{b}': same term, place differs/omitted", docs=docs)
    if rule == A:
        ta, tb = tokens(a), tokens(b)
        if ta and tb and (tb <= ta or ta <= tb or len(ta & tb) >= max(1, min(len(ta), len(tb)) // 2)):
            return rep.add("WARN", field, f"'{a}' vs '{b}': consistent but not identical", docs=docs)
    if field == "hs_code" and rule == A and (norm(a).startswith(norm(b)) or norm(b).startswith(norm(a))):
        return rep.add("PASS", field, f"{a} vs {b} (shorter HSN length is acceptable here)", docs=docs)
    if field == "hs_code" and norm(a)[:4] == norm(b)[:4]:
        return rep.add("WARN" if rule == A else "FAIL", field, f"{a} vs {b} (same heading, different sub-heading)", docs=docs)
    rep.add("FAIL", field, f"'{a}' vs '{b}'", docs=docs)


def check(ship: dict) -> Report:
    rep = Report()
    docs = ship.get("documents", {})
    inv = docs.get("invoice")
    if not inv:
        rep.add("FAIL", "documents", "commercial invoice missing: it is the anchor document")
        return rep

    # 1. matrix: invoice vs every other document
    for field, per_doc in MATRIX.items():
        for d, rule in per_doc.items():
            other = docs.get(d)
            if not other or field not in other or field not in inv:
                continue
            if field == "description" and d == "lc":
                continue
            compare_field(rep, field, "invoice", inv[field], d, other[field], rule)
    # 1b. pairs that must agree exactly even though neither is the invoice
    for (a_doc, b_doc), fields in PAIR_EXACT.items():
        a, b = docs.get(a_doc), docs.get(b_doc)
        if a and b:
            for f in fields:
                if f in a and f in b and num(a[f]) != num(b[f]):
                    rep.add("FAIL", f, f"{a[f]} vs {b[f]}: must be identical", docs=f"{a_doc} ↔ {b_doc}")

    # 2. arithmetic on invoice and packing list
    lines = inv.get("lines") or []
    if lines:
        tot = Decimal(0)
        for i, ln in enumerate(lines, 1):
            if {"quantity", "unit_price", "amount"} <= ln.keys():
                calc = (num(ln["quantity"]) * num(ln["unit_price"])).quantize(ROUND)
                if calc != num(ln["amount"]).quantize(ROUND):
                    rep.add("FAIL", "invoice arithmetic", f"line {i}: {ln['quantity']} x {ln['unit_price']} = {calc}, "
                                                          f"shown {ln['amount']}", docs="invoice")
            tot += num(ln.get("amount", 0))
        if "value" in inv:
            rep.add("PASS" if tot.quantize(ROUND) == num(inv["value"]).quantize(ROUND) else "FAIL", "invoice total",
                    f"sum of lines {tot} vs total {inv['value']}", docs="invoice")
        if "quantity" in inv:
            q = sum((num(ln.get("quantity", 0)) for ln in lines), Decimal(0))
            if q != num(inv["quantity"]):
                rep.add("FAIL", "invoice quantity", f"sum of lines {q} vs total {inv['quantity']}", docs="invoice")
    pl = docs.get("packing_list")
    for name, d in (("invoice", inv), ("packing_list", pl)):
        if d and "net_weight_kg" in d and "gross_weight_kg" in d and num(d["net_weight_kg"]) > num(d["gross_weight_kg"]):
            rep.add("FAIL", "net ≤ gross", f"net {d['net_weight_kg']} > gross {d['gross_weight_kg']}", docs=name)
    if pl and pl.get("lines"):
        for f in ("net_weight_kg", "gross_weight_kg"):
            if f in pl:
                s = sum((num(ln.get(f, 0)) for ln in pl["lines"]), Decimal(0))
                if s != num(pl[f]):
                    rep.add("FAIL", f"packing list {f}", f"sum of lines {s} vs total {pl[f]}", docs="packing_list")

    # 3. LC rules (UCP 600)
    lc = docs.get("lc")
    bl = docs.get("bl")
    if lc:
        if "description" in lc and "description" in inv:
            missing = tokens(lc["description"]) - tokens(inv["description"])
            rep.add("FAIL" if missing else "PASS", "invoice description vs LC 45A",
                    f"LC words missing from invoice: {sorted(missing)}" if missing else "corresponds",
                    tag="W-53", docs="invoice ↔ lc")
        if "amount" in lc and "value" in inv:
            cap = num(lc["amount"]) * (1 + num(lc.get("amount_tolerance_pct", 0)) / 100)
            rep.add("FAIL" if num(inv["value"]) > cap else "PASS", "invoice ≤ LC amount (+39A tolerance)",
                    f"{inv['value']} vs max {cap.quantize(ROUND)}", tag="W-53", docs="invoice ↔ lc")
        if "quantity" in lc and "quantity" in inv:
            tol = num(lc.get("quantity_tolerance_pct", 0)) / 100
            q, lq = num(inv["quantity"]), num(lc["quantity"])
            ok = lq * (1 - tol) <= q <= lq * (1 + tol)
            rep.add("PASS" if ok else "FAIL", "quantity within LC tolerance", f"{q} vs LC {lq} ±{tol * 100}%",
                    tag="W-53", docs="invoice ↔ lc")
        ship_d = (bl or {}).get("shipment_date")
        if ship_d and lc.get("latest_shipment_date"):
            ok = date(ship_d) <= date(lc["latest_shipment_date"])
            rep.add("PASS" if ok else "FAIL", "on-board date ≤ LC 44C", f"{ship_d} vs {lc['latest_shipment_date']}",
                    tag="W-53", docs="bl ↔ lc")
        pres = ship.get("presentation_date")
        if pres and ship_d:
            days = int(lc.get("presentation_days", 21))
            limit = date(ship_d) + dt.timedelta(days=days)
            if lc.get("expiry_date"):
                limit = min(limit, date(lc["expiry_date"]))
            rep.add("PASS" if date(pres) <= limit else "FAIL", "presentation within period/expiry",
                    f"presented {pres}, last day {limit}", tag="W-53", docs="lc")
        if lc.get("incoterm") and bl and bl.get("freight"):
            want = "collect" if lc["incoterm"].upper() in ("EXW", "FCA", "FAS", "FOB") else "prepaid"
            rep.add("PASS" if norm(bl["freight"]) == want else "FAIL", "B/L freight vs incoterm",
                    f"B/L '{bl['freight']}', expected '{want}' for {lc['incoterm']}", docs="bl ↔ lc")

    # 4. dates
    if bl and bl.get("shipment_date") and inv.get("invoice_date"):
        if date(inv["invoice_date"]) > date(bl["shipment_date"]):
            rep.add("WARN", "invoice date ≤ shipment date", f"invoice {inv['invoice_date']} after on-board "
                    f"{bl['shipment_date']}", docs="invoice ↔ bl")
        if ship.get("direction", "export") == "export":
            lut_deadline = add_months(date(inv["invoice_date"]), 3)
            if date(bl["shipment_date"]) > lut_deadline:
                rep.add("WARN", "Rule 96A (LUT exports)", f"shipped {bl['shipment_date']} > invoice + 3 months "
                        f"{lut_deadline}: IGST + interest if exported under LUT", tag="W-06", docs="invoice ↔ bl")

    # 5. insurance
    ins = docs.get("insurance")
    if ins:
        if "insured_value" in ins and "value" in inv:
            pct_req = num(ins.get("required_pct", 110))
            term = (norm(inv.get("incoterm", "")).split() or [""])[0].upper()
            cif = num(inv["value"]) if term in ("CIF", "CIP") else None
            if cif is None:
                rep.add("WARN", "insured value", "invoice is not CIF/CIP: check the cover against CIF yourself",
                        docs="insurance")
            else:
                need = (cif * pct_req / 100).quantize(ROUND)
                rep.add("PASS" if num(ins["insured_value"]) >= need else "FAIL", f"insured ≥ {pct_req}% CIF",
                        f"{ins['insured_value']} vs {need}", docs="insurance ↔ invoice")
        if ins.get("cover_date") and bl and bl.get("shipment_date"):
            rep.add("PASS" if date(ins["cover_date"]) <= date(bl["shipment_date"]) else "FAIL",
                    "insurance dated ≤ shipment", f"{ins['cover_date']} vs {bl['shipment_date']}", docs="insurance ↔ bl")

    # 6. SB vs GST invoice (IGST refund) — explicit, with its own tag
    sb, gst = docs.get("sb"), docs.get("gst_invoice")
    if sb and gst:
        for f in ("invoice_no", "invoice_date"):
            if f in sb and f in gst:
                same = norm(sb[f]) == norm(gst[f]) if f == "invoice_no" else date(sb[f]) == date(gst[f])
                rep.add("PASS" if same else "FAIL", f"SB vs GST invoice {f}", f"{sb[f]} vs {gst[f]}",
                        tag="W-62", docs="sb ↔ gst_invoice")
        if "value_inr" in sb and "value_inr" in gst:
            diff = abs(num(sb["value_inr"]) - num(gst["value_inr"]))
            rep.add("PASS" if diff <= 1 else "WARN", "SB vs GST invoice value (INR)",
                    f"{sb['value_inr']} vs {gst['value_inr']} (refund is on the lower)", tag="W-62", docs="sb ↔ gst_invoice")
    return rep


def render(rep: Report) -> str:
    order = {"FAIL": 0, "WARN": 1, "PASS": 2}
    rows = sorted(rep.rows, key=lambda r: order[r["status"]])
    out = [f"{'Status':<6}  {'Tag':<5}  {'Check':<36}  {'Documents':<26}  Detail", "-" * 110]
    for r in rows:
        out.append(f"{r['status']:<6}  {r['tag']:<5}  {r['check']:<36}  {r['docs']:<26}  {r['detail']}")
    n = {s: sum(r["status"] == s for r in rep.rows) for s in order}
    out += ["", f"{n['FAIL']} FAIL · {n['WARN']} WARN · {n['PASS']} PASS"
            + ("  →  DO NOT RELEASE: fix every FAIL first" if n["FAIL"] else "")]
    return "\n".join(out)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("input")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    with open(a.input, encoding="utf-8") as fh:
        rep = check(json.load(fh))
    print(json.dumps(rep.rows, indent=2, ensure_ascii=False) if a.json else render(rep))
    return 1 if rep.fails else 0


if __name__ == "__main__":
    sys.exit(main())
