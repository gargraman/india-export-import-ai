# Workflow: Export business / first export

**Load:** DGFT_AND_FTP.md, EXPORT_INCENTIVES.md, GST_AND_TAXATION.md, PRODUCT_COMPLIANCE.md (export rows: SCOMET, APEDA/MPEDA, commodity boards, EIC), COMMON_MISTAKES.md. Add TRADE_FINANCE.md (step 4), TRADE_AGREEMENTS.md + DESTINATION_MARKETS.md (step 3), LOGISTICS_PARTNERS_AND_COURIER.md (booking/courier). For the physical shipment, hand over to `shipment_handling.md` Lane B (or C for courier).

**Visual:** render the steps you give as a coloured flow with `scripts/render_flow.py` (SKILL.md §4 flow rule). Starting point: `scripts/examples/flows/export_lc.json`; change it to the user's facts and triggered W-IDs.

0. **Product and market selection (if not yet decided).** Screen with MARKET_INTELLIGENCE §4 (gaps, niches, momentum, barrier flags), refresh with `scripts/trade_niche.py`, confirm the HS-8 line on the TIA portal, then continue with the shortlisted product.
0. **Manufacturer or merchant?** If you buy from a domestic manufacturer and export, run `merchant_export.md` alongside this workflow (0.1% GST route, 90-day limit).
1. **Readiness gate.** Need IEC, GSTIN, AD code registered **at the port of export**, and LUT (if exporting without IGST). RCMC if claiming FTP benefits.
2. **Export policy check.** ITC(HS) Schedule II: Free/Restricted/Prohibited/STE; SCOMET; product-board registration (APEDA scheduled products, MPEDA for marine); mandatory pre-shipment inspection (EIC) where notified.
3. **Destination market access.** The partner country's tariff for Indian origin, its standards/labelling/SPS rules, and whether an FTA preferential CoO helps the buyer (TRADE_AGREEMENTS §3). Use the destination check table in DESTINATION_MARKETS §8 (US FDA/tariffs, EU REACH/CE/CBAM/EUDR, GCC, sanctions) and the country customs links in SOURCE_REGISTRY. Agri goods: check export bans/MEP first (DGFT, W-08).
4. **Buyer and payment security.** Verify the buyer with `templates/buyer_due_diligence.md` (ECGC buyer credit limit, references, sanctions, fake-LC red flags W-16), and choose the payment method (TRADE_FINANCE §3).
5. **Pricing.** Run `export_cost.md` with `scripts/export_cost.py` (incentives only if valid on the **LEO date**; check the RoDTEP watchlist, W-09).
6. **GST route.** LUT vs IGST-paid (GST_AND_TAXATION §3). Under LUT, export within 3 months of the invoice (Rule 96A, W-06): diarise with `scripts/exim_dates.py lut`. E-invoice (IRN) if turnover > ₹5 Cr; e-way bill to the port (W-29). Preferential CoO: `templates/documents/coo_data_prep_sheet.md`.
7. **Shipping Bill.** Correct scheme declarations on the SB (drawback/RoDTEP/AA codes). **A missed declaration usually means a lost benefit.**
8. **Realisation.** Run `export_payment.md`: EDPMS closure and e-BRC (`scripts/exim_dates.py realisation`; `templates/edpms_idpms_register.md`).
9. **Deliver.** `templates/export_document_checklist.md` + priority table + one next action.

**Services exports** (e.g. software): skip SB/customs. Focus on the place-of-supply test (IGST Act s.13), LUT, the EDF/SOFTEX rules post-2026 (RBI_FEMA_AND_FOREX §2, Reg 3(2)), realisation in 9 months, e-BRC/IRM for the refund, and an STPI/SEZ unit if relevant.
