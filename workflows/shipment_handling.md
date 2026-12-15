# Workflow: Handling a shipment end-to-end (import / export / courier)

**Load:** LOGISTICS_PARTNERS_AND_COURIER.md, COMMON_MISTAKES.md, DOCUMENT_STANDARDS.md, SHIPPING_AND_LOGISTICS.md. Add EDPMS_IDPMS_EBRC.md for close-out.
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
| A5 | Cargo readiness | Pre-shipment inspection; packing/marking/ISPM-15; DG check | PSI passed; photos | W-26, W-27 |
| A6 | Departure | Approve the B/L/AWB draft (consignee = your IEC name, or "to order of bank" under LC); insurance (if your risk) | Draft approved; insurance certificate | W-03, W-73 |
| A7 | Pre-arrival | Collect the document set (invoice, PL, B/L, CoO, certificates) → CB; **approve the BE checklist**; advance BE filing | You signed the checklist | W-23, W-32, W-33, W-61 |
| A8 | Clearance | Pay duty on ICEGATE; attend examination; other-agency clearance (FSSAI/PQ etc.); OOC | Duty challan + OOC | W-31, W-34, W-35 |
| A9 | Release & delivery | Pay DO/local charges against itemised invoices; inspect the seal and cargo; note damage | Clean or claused delivery receipt | W-21, W-71, W-72 |
| A10 | Close-out | Empty container return + deposit; submit the BE to the AD (IDPMS); ITC in GSTR-3B; archive | IDPMS closed; deposit refunded | W-28, W-57, W-64 |

## Lane B: EXPORT (sea/air cargo)

| # | Stage | Do | Gate | Warnings |
|---|---|---|---|---|
| B1 | Order | Contract; buyer checks; payment security; LC review if any | Contract signed / LC acceptable | W-13, W-53 |
| B2 | Readiness | IEC, AD code at port, LUT, RCMC (if benefits), export licences/SCOMET, destination-market requirements | All in place | W-01, W-02, W-04 |
| B3 | Booking | Forwarder booking via SLI; cut-offs; container/air space | Booking confirmation | W-22 |
| B4 | Documents | Export invoice (GST Rule 46 endorsement) + PL + CoO; matching matrix | Matrix passed | W-61, W-62 |
| B5 | SB filing | Approve the SB checklist (HS, value, scheme codes: RoDTEP/drawback/AA, LUT/IGST) | Checklist signed | W-32 |
| B6 | Stuffing & gate-in | Supervised stuffing; seal no.; **VGM**; DG docs; customs examination → LEO | LEO before cut-off | W-25, W-27 |
| B7 | Departure | B/L draft approved (consignee/notify per payment terms); **original B/L custody** decided | B/L issued | W-51, W-52 |
| B8 | Documents to buyer/bank | LC presentation / DP-DA lodgement through the AD / direct after payment | Documents lodged | W-51, W-53 |
| B9 | Realisation | Run `export_payment.md` (payment ref on invoice, same AD, EDPMS closure, e-BRC) | EDPMS closed | W-54, W-55, W-56 |
| B10 | Benefits & close-out | IGST refund status / ITC refund; RoDTEP scrip; drawback; archive | Credits received | W-62, W-64 |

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
