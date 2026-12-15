# GST & TAXATION (EXIM view)

*Last verified: 2026-12-15 (skill-wide source pass). Facts tagged `[VOLATILE]` must still be re-checked live before quoting.*

Instrument metadata → SOURCE_REGISTRY.md. Rates `[VOLATILE]`.

## 1. Current structure (since 22-09-2025, "GST 2.0")
- Main slabs **5% / 18% / 40%**, plus 3% for gold/silver/jewellery and a few special rates. The 12% and 28% slabs were removed.
- **Compensation cess removed for most goods** from 22-09-2025, and nil for tobacco/pan masala from 01-02-2026. Those goods moved to 40% GST plus central excise / Health Security se National Security Cess `[VOLATILE]`.
- Import IGST follows the domestic rate for the same goods.
- Always check the current rate for the exact HSN in the CBIC rate notifications. Do not rely on old slab tables.

## 2. Imports
| Point | Rule |
|---|---|
| Tax | IGST + (cess, if applicable), collected by customs with the BE |
| ITC | Available to a registered person if the goods are used in the course of business for taxable supplies; the BE is the eligible document; claimed through GSTR-2B/ICEGATE data in GSTR-3B |
| ITC blocked | Under s.17(5) (e.g. certain motor vehicles, personal use) and where the outward supply is exempt |
| Cash-flow impact | IGST is paid upfront at import and recovered only when set off against output tax. **That is working capital, not a saving.** |
| Unregistered importer | IGST becomes a sunk cost |
| High-seas sale / bond-to-bond sale | **Not a supply** (CGST Schedule III para 8). IGST is paid once, by the person who files the BE (high-seas buyer) or the ex-bond BE (warehouse buyer) → CUSTOMS_AND_TARIFF.md §10 |

## 3. Exports (zero-rated supplies, IGST Act s.16)
Two routes. Pick one per shipment:

| Route | How | Refund | Best when |
|---|---|---|---|
| **A. Under LUT, without IGST** | File LUT (RFD-11) each FY; invoice marked "supply meant for export under LUT without payment of IGST" | Refund of **accumulated ITC** via RFD-01 | Most exporters; avoids blocking cash in IGST |
| **B. With payment of IGST** | Charge IGST on the export invoice, paid via ITC or cash | **Automatic refund** via SB + GSTR-1 Table 6A + GSTR-3B match | When ITC is large and the auto-refund flow is reliable for you |

Common refund failures: mismatched invoice numbers or values between the SB and GSTR-1, a missing EGM, a wrong bank account in ICEGATE, PFMS validation failures, or an IGST/drawback rate-choice conflict. → EDPMS_IDPMS_EBRC.md §4 (troubleshooting) and `templates/documents/customs_letters.md` C5.

**Provisional refund:** for zero-rated supplies (LUT route), CGST s.54(6) provides a **provisional refund of 90%** of the claim, subject to conditions and risk-based processing `[VOLATILE]`.
**AA/EPCG exporters:** inputs imported duty-free under AA/EPCG have historically restricted the IGST-paid refund route (the Rule 96(10) history). Check the current position with your CA before choosing the IGST-paid route.

**Rule 96A (exports under LUT/bond) — MUST check on every LUT export:**

| Export of | Deadline | If missed |
|---|---|---|
| **Goods** | Export **within 3 months from the date of the tax invoice**, or the further period the Commissioner allows | Pay **IGST + interest** (s.50) **within 15 days** after the 3 months (or extended period) expire. The LUT facility can be withdrawn until it is paid |
| **Services** | Payment in convertible foreign exchange (or INR where permitted) **within 1 year from the invoice date**, or the further period allowed by RBI/FEMA | Pay IGST + interest within 15 days after that period |

Text last substituted by **Notif. 12/2024-Central Tax** `[VOLATILE]`. A delayed vessel or a production slip can push a raised invoice past 3 months, so raise the export invoice close to the shipment date, and diarise the deadline (`scripts/exim_dates.py`). Warning **W-06**.

**Services exports:** export of services needs **payment received in convertible foreign exchange or INR where RBI permits** (IGST Act s.2(6)). Place-of-supply rules decide whether it is an export at all.

## 3A. Merchant exports: 0.1% GST on domestic procurement

A merchant exporter (buys from a domestic supplier and exports) can buy at a concessional **0.1%** GST instead of the full rate. Workflow → `workflows/merchant_export.md`.

| Point | Rule `[VOLATILE]` |
|---|---|
| Instrument | **Notif. 40/2017-Central Tax (Rate)** (0.05% CGST + 0.05% SGST) and **Notif. 41/2017-Integrated Tax (Rate)** (0.1% IGST), both dated **23-10-2017**. Reported as still in force after the 22-09-2025 rate rationalisation; **verify on cbic-gst.gov.in** before each new arrangement |
| Export deadline | The merchant exporter must export the goods **within 90 days from the date of the supplier's tax invoice** |
| Registration | The merchant exporter must be **registered with an Export Promotion Council or Commodity Board** (RCMC) |
| Purchase order | The merchant exporter places an order on the supplier for procurement at the concessional rate, and gives a **copy of the order to the jurisdictional tax officers** of the supplier |
| Movement | Goods move **directly from the supplier** to the **port, ICD, airport or land customs station** of export, **or to a registered warehouse** from where they go to the port. If warehoused, the merchant informs the supplier, and goods from several suppliers can be aggregated in the warehouse before export |
| Shipping bill | The SB (or bill of export) must show the **supplier's GSTIN and tax invoice number** |
| Proof to supplier | The merchant exporter gives the supplier and the supplier's jurisdictional officer a copy of the **SB/bill of export with the EGM** (proof of export) within the period the notification requires |
| If the conditions fail | The supplier loses the concession and is liable for the **full GST** (plus interest), which it will try to recover from the merchant. Warning **W-17** |
| Merchant's export | The merchant's own export invoice is zero-rated (LUT or IGST-paid route, §3). ITC of the 0.1% paid is refundable under the LUT route |

**Alternative route:** buy at the full GST rate, take ITC, and export under LUT with an ITC refund (RFD-01), or pay IGST on export and get the automatic refund. This blocks working capital for the refund cycle but avoids the 0.1% conditions; compare both in `workflows/merchant_export.md`.

## 3B. E-invoicing and e-way bills

| Topic | Rule `[VOLATILE]` |
|---|---|
| **E-invoicing (IRN)** | Mandatory for registered persons whose **aggregate turnover in any FY from 2017-18 exceeds ₹5 crore** (Notif. 10/2023-Central Tax, w.e.f. 01-08-2023). Covers B2B supplies **and export invoices** (exports are reported as "EXPWP"/"EXPWOP"). The invoice must carry the **IRN and signed QR code** from the IRP; an export invoice without a valid IRN is not a valid tax invoice for GST |
| Reporting window | Taxpayers with AATO **≥ ₹10 crore** must report the invoice to the IRP **within 30 days** of the invoice date (GSTN advisory, from 01-04-2025) |
| **E-way bill (Rule 138, CGST Rules)** | Needed for movement of goods above the threshold value (generally **₹50,000** consignment value; state thresholds vary for intra-state movement) |
| Import movement | Moving imported goods **from the port/ICD/CFS to the warehouse or factory**: generate the e-way bill with document type **"Bill of Entry"**, quoting the **BE number and date** (and the port code as the "from" location) |
| Export movement | Moving export goods **from the factory/warehouse to the port/ICD**: e-way bill against the export invoice (supply type "Export"; ship-to = the port of export). Merchant exports on 0.1%: the supplier generates it with ship-to = the port or the registered warehouse |
| Consequence | Goods moving without a valid e-way bill can be **detained and seized** (s.129) with a penalty; a common hold-up on port↔warehouse legs. Warning **W-29** |

## 4. Direct-tax touchpoints (flag only, then refer to a CA)
- TDS/TCS on foreign remittances (Income Tax Act; Form 15CA/15CB where applicable) `[VOLATILE]`. Many import-of-goods payments fall outside 15CA/CB by RBI/CBDT exclusion lists, but banks may still ask for declarations.
- TDS on domestic freight, broker or professional payments within India.
- Transfer pricing for related-party EXIM.

## 5. Common errors to prevent
- Treating IGST ITC as a cost reduction in landed cost. Show it as **recoverable**.
- Export invoice in the wrong currency or with wrong details, so the SB and GSTR-1 don't match.
- Forgetting to renew the LUT on 1 April. Exports then technically require IGST payment.
- **Rule 96A lapse:** export of goods under LUT more than 3 months after the invoice date without an extension → IGST + interest (W-06).
- **0.1% merchant export conditions breached** (export after 90 days, supplier's GSTIN/invoice number missing from the SB, goods not moved directly to the port/registered warehouse, no EPC/Board registration) → supplier liable for full GST (W-17).
- **No e-way bill** on the port → warehouse (document type "Bill of Entry") or factory → port leg (W-29).
- **No IRN** on an export invoice when the turnover crosses the e-invoicing threshold.
- Charging GST on a **high-seas sale** invoice (it is not a supply).
