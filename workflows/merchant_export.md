# Workflow: Merchant export (buy from an Indian manufacturer, export)

**Load:** GST_AND_TAXATION.md (§3, §3A, §3B), DGFT_AND_FTP.md (§Merchant and third-party exports, §Agri export restrictions), EXPORT_INCENTIVES.md, DESTINATION_MARKETS.md, COMMON_MISTAKES.md. Add TRADE_FINANCE.md (step 4), PRODUCT_COMPLIANCE.md (export rows), EDPMS_IDPMS_EBRC.md (step 10). For the physical shipment, hand over to `shipment_handling.md` Lane B (or C for courier).

**Visual:** render the steps you give as a coloured flow with `scripts/render_flow.py` (SKILL.md §4 flow rule). Starting point: `scripts/examples/flows/export_lc.json`; change it to the user's facts and triggered W-IDs.

**Scripts:** `scripts/export_cost.py` (pricing, incentives, margin with/without incentives) and `scripts/exim_dates.py` (90-day, Rule 96A and realisation deadlines). Never compute these by hand.

1. **Readiness gate (MUST).** IEC (updated Apr–Jun), GSTIN, AD code registered **at the port/ICD of export**, **LUT** for the FY (if exporting without IGST), and an **RCMC from the relevant EPC or Commodity Board** (required for the 0.1% GST route and most FTP benefits). Missing items → `business_onboarding.md`.
2. **Export policy and destination check (MUST).** ITC(HS) Schedule II status on the expected **LEO date** (agri bans/MEP change overnight, W-08), SCOMET, board registration (APEDA/MPEDA/Spices Board). Then fill the destination check table (DESTINATION_MARKETS.md §8): duty for Indian origin, origin document, standards, labelling, SPS, registration, sanctions.
3. **Supplier choice (MUST).** Confirm the manufacturer's GSTIN is active and its returns are filed (the 0.1% supply and your ITC depend on it), its capacity and quality, and who holds any product certificates the buyer needs (FDA registration, BIS, test reports). Agree who arranges the **pre-shipment inspection**.
4. **Buyer and payment security (MUST).** ECGC buyer limit / Specific Approval List check before D/A or open account; accept only bank-authenticated LCs (W-16); choose the Incoterm (CIF/CIP if on D/P, D/A or open account, SHIPPING_AND_LOGISTICS §1). Align the buyer's payment date with the supplier's credit terms.
5. **GST route decision (MUST).** Compare both routes for the order (run `scripts/export_cost.py` for each):

| Route | How | Cash flow | Conditions/risk |
|---|---|---|---|
| **A. 0.1% merchant route** (Notif. 40/2017-CT(R), 41/2017-IT(R)) `[VOLATILE]` | Supplier charges 0.1%; you export under LUT and claim a refund of the small ITC | Almost no GST blocked | All conditions in GST §3A: **export within 90 days of the supplier invoice**, RCMC, PO copy to the supplier's tax officer, goods **directly to port/ICD or a registered warehouse**, **supplier GSTIN + invoice no. on the SB**, SB + EGM copy to the supplier. Breach → supplier owes full GST (W-17) |
| **B. Full-GST purchase** | Supplier charges full GST; you take ITC; export under LUT and claim an ITC refund (RFD-01), or pay IGST on export and get the automatic refund | GST blocked for the refund cycle (often 1–3 months) | No 0.1% conditions; easier when goods need processing/repacking at your premises or the export date is uncertain |

   Recommend route A when the goods go straight from the supplier to the port within 90 days; route B when you repack/aggregate at your own unregistered premises or the shipment date is uncertain.
6. **Purchase order (MUST).** Use `templates/documents/merchant_export_purchase_order.md`: 0.1% clause with the notification numbers, your GSTIN, IEC and **RCMC number**, port/ICD or registered warehouse as the ship-to, the 90-day export clause, supplier's obligation to invoice at 0.1% and generate the e-way bill, quality/inspection terms, and who bears the GST if the conditions fail. Send the PO copy to the supplier's jurisdictional officer (route A).
7. **Movement (MUST).** Goods move **directly** from the supplier to the port/ICD/CFS or registered warehouse with an **e-way bill** (ship-to = port/warehouse) and the supplier's tax invoice (W-29). Note the **supplier invoice date**: the 90-day clock starts there (`scripts/exim_dates.py`).
8. **Shipping bill (MUST).** Instruct the CB in writing: **supplier's GSTIN and tax invoice number** on the SB (route A), the LUT/IGST status, your AD code, the RoDTEP/drawback declarations, and, for a **third-party export** (manufacturer or another party named as required by the FTP), the manufacturer's name and address on the invoice/SB. Approve the checklist before filing (W-32). Your own export invoice under LUT must be exported within **3 months** of its date (**Rule 96A applies to your export invoice, not to the 0.1% purchase**, W-06); carry the IRN if you are above the e-invoicing threshold.
9. **Incentives (CONDITIONAL)** `[VOLATILE]`:
   - **RoDTEP**: available to merchant exporters for eligible HS lines; eligibility and rate follow the **LEO date** (Circular 55/2026-Cus). **The scheme lapses 31-12-2026 with no 2027 notification as of 2026-12-15** (W-09).
   - **Drawback (AIR)**: available to merchants; a **supplier's disclaimer certificate** may be needed so that the manufacturer does not also claim. **Brand rate** needs the manufacturer's input-cost data, so it only works with the manufacturer's cooperation.
   - AA/EPCG: only if a **supporting manufacturer** is named on the authorisation; the EO default risk is shared (EXPORT_INCENTIVES.md §AA/EPCG).
10. **Proof to the supplier and closure (MUST).** After the EGM is filed, send the supplier (and its jurisdictional officer, route A) the **SB + EGM copy** within the time the notification requires. Keep a register: supplier invoice no./date → SB no./LEO date → EGM → date sent to the supplier → 90-day check.
11. **Realisation (MUST).** Run `export_payment.md`: EDPMS closure and e-BRC within the FEMA period (`scripts/exim_dates.py`). PA-CB receipts need transaction-level mapping (W-60).

**Warnings to fire (check every time):** W-17 (0.1% conditions) · W-06 (Rule 96A) · W-29 (e-way bill) · W-08 (agri ban/MEP) · W-09 (RoDTEP after scheme end) · W-16 (fake LC/MT760) · W-74 (D/P abandonment) · W-60 (PA-CB mapping) · W-02, W-04, W-32, W-62.

**Deliver.**
1. Priority table: **MUST / CONDITIONAL / OPTIONAL** (registrations, GST route, PO, e-way bill, SB fields, proof to supplier, incentives).
2. Document list: merchant-export PO, supplier tax invoice (0.1%), e-way bill, commercial invoice + packing list, SB (with supplier GSTIN + invoice no.), EGM, CoO/origin document, SB + EGM copy to the supplier, e-BRC (`templates/export_document_checklist.md`).
3. Key dates: supplier invoice + 90 days; export invoice + 3 months (Rule 96A); realisation due date.
4. **One next action.**
