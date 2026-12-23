# Workflow: Import business / first import

**Load:** CUSTOMS_AND_TARIFF.md, PRODUCT_COMPLIANCE.md, HS_CLASSIFICATION.md, COMMON_MISTAKES.md. Add CHINA_IMPORT_COMPLIANCE.md (China origin), BUSINESS_VIABILITY.md (economics), SHIPPING_AND_LOGISTICS.md + LOGISTICS_PARTNERS_AND_COURIER.md (step 4/7), TRADE_FINANCE.md (step 4), EDPMS_IDPMS_EBRC.md (step 8). For the physical shipment, hand over to `shipment_handling.md` Lane A.

**Visual:** render the steps you give as a coloured flow with `scripts/render_flow.py` (SKILL.md §4 flow rule). Starting point: `scripts/examples/flows/import_sea.json`; change it to the user's facts and triggered W-IDs.

0. **Product selection (if not yet decided).** MARKET_INTELLIGENCE §4.4–4.5: fast-growing import lines, China concentration, and EU-FTA sourcing-tilt candidates (staged cuts; compare with EPCG).
1. **Readiness gate.** If the user has no IEC or GSTIN or bank, insert the relevant phases from `business_onboarding.md` first. Keep it short.
2. **Product compliance.** Run `product_compliance.md` (17-step engine). Do not skip this even when the product looks simple.
3. **Supplier.** Run the due-diligence checklist (`templates/supplier_due_diligence.md`). Order on `templates/documents/purchase_order.md` (compliance, labelling, inspection and CAROTAR clauses); give the supplier `packing_marking_instruction.md`; book `pre_shipment_inspection_order.md` for a new supplier. For China, use the overlay in CHINA_IMPORT_COMPLIANCE §2.
4. **Commercial terms.** Incoterm (SHIPPING_AND_LOGISTICS §1) and payment method (TRADE_FINANCE §1–3). Recommend the method by risk and size.
5. **Payment execution.** Run `import_payment.md`. State the FEMA regime (post-01-10-2026).
6. **Landed cost and margin.** Run `landed_cost.md` with `scripts/landed_cost.py`.
7. **Clearance.** BE process (CUSTOMS_AND_TARIFF §5), customs broker selection, other-regulator clearance at the port, import monitoring registration (SIMS/NFMIMS/CIMS/PIMS, W-07), FTA claims with CAROTAR origin info (`carotar_origin_information_sheet.md`), and avoiding demurrage (`scripts/exim_dates.py demurrage`). Selling before clearance → high-seas sale (CUSTOMS §10).
8. **Post-clearance.** Submit the BE to the AD to close IDPMS (EDPMS_IDPMS_EBRC §3); claim ITC via GSTR-2B/3B; keep records.
9. **Deliver.** Documents → `templates/import_document_checklist.md`. Summary → MUST/CONDITIONAL/OPTIONAL table → one next action.

**Red flags to raise proactively:** product under QCO/CRS without the manufacturer's registration · ADD on the origin · supplier bank account mismatch · 100% advance to a new supplier · budget spent entirely on FOB.
