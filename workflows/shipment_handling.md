# Workflow: Handling a shipment end-to-end (import / export / courier)

**Load:** LOGISTICS_PARTNERS_AND_COURIER.md, COMMON_MISTAKES.md, DOCUMENT_STANDARDS.md, SHIPPING_AND_LOGISTICS.md. Add EDPMS_IDPMS_EBRC.md for close-out.

**Visual:** render the steps you give as a coloured flow with `scripts/render_flow.py` (SKILL.md §4 flow rule). Starting point: `scripts/examples/flows/import_sea.json`; change it to the user's facts and triggered W-IDs.
**Tools:** `scripts/doc_check.py` (matching matrix on the document set, gates A7/B4/B8) and `scripts/exim_dates.py` (free days/demurrage, s.48, claim time-bars, Rule 96A, realisation). Templates by phase: `templates/documents/README.md`.
**Rule:** at every stage, list the **triggered warnings** from COMMON_MISTAKES.md in the SKILL.md §4A format. Don't wait for the user to ask.

## 0. Identify the shipment profile
Direction (import/export) · mode (sea FCL / sea LCL / air / courier / post) · Incoterm + named place · payment method · product regulated? · DG? · value · first shipment with this partner?
Pick the **lane** below. Courier and post use lane C.

---

## Lane A: IMPORT (sea/air cargo)

| # | Stage | Do | Gate (don't move on until…) | Warnings to check |
|---|---|---|---|---|
| A1 | Pre-order | Product compliance done; licences in hand; landed cost approved | Licence/registration numbers exist | W-05, W-15, W-58 |
| A2 | Contract | Sales contract + PI; Incoterm with place; payment terms; inspection clause | Signed contract | W-12, W-13, W-14, W-21 |
| A3 | Partners | Appoint forwarder (if FOB/EXW) + CB; all-inclusive quote; KYC + authorisation to CB | Rate confirmation signed; CB KYC done | W-22, W-24 |
| A4 | Payment (advance/LC) | Run `import_payment.md` | Bank accepted remittance / LC issued | W-11, W-55 |
| A5 | Cargo readiness | Pre-shipment inspection (`pre_shipment_inspection_order.md`); packing/marking/ISPM-15 (`packing_marking_instruction.md`); DG check; FTA claim → supplier origin info (`carotar_origin_information_sheet.md`) | PSI passed; photos | W-26, W-27 |
| A6 | Departure | Approve the B/L/AWB draft (consignee = your IEC name, or "to order of bank" under LC); insurance (if your risk) | Draft approved; insurance certificate | W-03, W-73 |
| A7 | Pre-arrival | Collect the document set (invoice, PL, B/L, CoO, certificates) → CB; run `scripts/doc_check.py`; **approve the BE checklist**; advance BE filing; steel/metals/coal/paper → SIMS/NFMIMS/CIMS/PIMS registration done (W-07); selling in transit → `high_seas_sale_agreement.md` | You signed the checklist | W-23, W-32, W-33, W-61 |
| A8 | Clearance | Pay duty on ICEGATE; attend examination; other-agency clearance (FSSAI/PQ etc.); OOC. Query → `customs_letters.md` C6; need time → C7 (s.48 clock: `exim_dates.py s48`, W-37); provisional assessment → C9. Free-days clock: `exim_dates.py demurrage` | Duty challan + OOC | W-31, W-34, W-35 |
| A9 | Release & delivery | Pay DO/local charges against itemised invoices (no original B/L → `delivery_order_and_loi.md`, read its STOP warning); inspect the seal and cargo; note damage (claim deadlines: `exim_dates.py claim`); defective goods → `quality_rejection_notice.md` | Clean or claused delivery receipt | W-21, W-71, W-72 |
| A10 | Close-out | Empty container return + deposit; submit the BE to the AD (IDPMS); ITC in GSTR-3B; archive | IDPMS closed; deposit refunded | W-28, W-57, W-64 |

## Lane B: EXPORT (sea/air cargo)

| # | Stage | Do | Gate | Warnings |
|---|---|---|---|---|
| B1 | Order | Contract; buyer checks; payment security; LC review if any | Contract signed / LC acceptable | W-13, W-53 |
| B2 | Readiness | IEC, AD code at port, LUT, RCMC (if benefits), export licences/SCOMET, destination-market requirements | All in place | W-01, W-02, W-04 |
| B3 | Booking | Forwarder booking via SLI; cut-offs; container/air space | Booking confirmation | W-22 |
| B4 | Documents | Export invoice (GST Rule 46 endorsement; IRN if e-invoicing applies) + PL + CoO; matching matrix via `scripts/doc_check.py`; e-way bill to port (W-29) | Matrix passed | W-61, W-62 |
| B5 | SB filing | Approve the SB checklist (HS, value, scheme codes: RoDTEP/drawback/AA, LUT/IGST) | Checklist signed | W-32 |
| B6 | Stuffing & gate-in | Supervised stuffing; seal no.; **VGM** (`vgm_declaration.md`); DG docs; customs examination → LEO (LEO date drives RoDTEP and the duty rate) | LEO before cut-off | W-25, W-27 |
| B7 | Departure | B/L draft approved (consignee/notify per payment terms); **original B/L custody** decided | B/L issued | W-51, W-52 |
| B8 | Documents to buyer/bank | `doc_check.py` again with the B/L; LC presentation / DP-DA lodgement through the AD (L9, `bill_of_exchange.md`) / direct after payment | Documents lodged | W-51, W-53 |
| B9 | Realisation | Run `export_payment.md` (payment ref on invoice, same AD, EDPMS closure, e-BRC) | EDPMS closed | W-54, W-55, W-56 |
| B10 | Benefits & close-out | IGST refund status / ITC refund; RoDTEP scrip; drawback; merchant export: SB+EGM to supplier; returned goods → C8 (re-import/s.74); archive | Credits received | W-62, W-64 |

## Lane C: COURIER / POSTAL

| # | Stage | Do | Warnings |
|---|---|---|---|
| C1 | Fit check | Is courier the right route? (value/category limits `[VOLATILE]`, regulated goods, DG) | W-43, W-27 |
| C2 | Category | Import: CBE-XI/XII/XIII/XIV. Export: **CSB-V for commercial**. Never "gift/sample" for a sale. | W-42 |
| C3 | KYC & authority | Give KYC + authority letter (`courier_shipment_pack.md`) | W-41 |
| C4 | Paperwork | Invoice + PL in proper format; IEC/GSTIN/AD code; LUT/IGST status; DG/non-DG declaration | W-61 |
| C5 | Cover | Declared value / insurance | W-44 |
| C6 | Verify filing | Get the **filed CSB/CBE copy**; check IEC, value, category | W-41 |
| C7 | Close-out | Exports: EDPMS entry appears → realisation → e-BRC. Imports: duty-paid invoice/BE copy kept for ITC. | W-54 |

---

## Shipment status report format (for "where is my shipment / what's pending")

| Item | Status | Owner | Due | Blocker / warning |
|---|---|---|---|---|
| B/L / AWB | | | | |
| BE / SB | | | | |
| Duty / LEO | | | | |
| Delivery / loading | | | | |
| Bank (IDPMS/EDPMS) | | | | |
| Refund / incentive | | | | |

End with: **top warnings → one next action**.
