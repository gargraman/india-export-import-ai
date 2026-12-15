# Workflow: Receiving export proceeds / EDPMS / e-BRC

**Load:** RBI_FEMA_AND_FOREX.md §0, §2; EDPMS_IDPMS_EBRC.md; TRADE_FINANCE.md (LC/collection); GST_AND_TAXATION.md §3 (refund issues). Letters: `templates/documents/bank_letters.md` L4–L10. **Tool:** `scripts/exim_dates.py realisation` (due dates; never compute them by hand). **Register:** `templates/edpms_idpms_register.md`.

**Visual:** render the steps you give as a coloured flow with `scripts/render_flow.py` (SKILL.md §4 flow rule). Starting point: `scripts/examples/flows/export_lc.json`; change it to the user's facts and triggered W-IDs.

1. **Regime check** (§0): **shipment date** relative to 01-10-2026 (the regime follows the shipment/transaction; use the SB/LEO date as evidence of the shipment date).
2. **Due date** (post-01-10-2026 shipments): goods: 9 months from shipment; services: 9 months from invoice; INR exports: 12 months; overseas warehouse: 9 months from sale (Reg 5). **For shipments before 01-10-2026**, the 2015 Regs apply: 9 months, 15 months from 14-11-2025, then back to 9 months from 05-06-2026. Confirm in writing with the AD which period applies to a given SB (RBI_FEMA_AND_FOREX §0). Run `python3 scripts/exim_dates.py realisation --shipment-date YYYY-MM-DD [--kind services --invoice-date …] [--inr]`; for pre-regime shipments it prints both the 9-month and the possible 15-month date, flagged for AD confirmation. For many SBs at once use `exim_dates.py calendar`.
3. **Method-specific steps**
   - *Advance received*: same AD (Reg 10(1)); link the IRM to the SB once shipped.
   - *LC*: scrutinise the LC on receipt (`templates/lc_scrutiny_checklist.md`, W-53); run `scripts/doc_check.py` on the document set before presentation; present within the LC validity and presentation period; negotiate or discount.
   - *Collection (D/P, D/A)*: lodge the export bill with the AD (`bank_letters.md` L9 collection instruction, URC 522; draft `templates/documents/bill_of_exchange.md`); track acceptance and maturity. Buyer abandons cargo → W-74.
   - *Open account*: invoice + follow-up; ECGC advisable.
4. **Close the loop**: IRM → realisation request → AD maps it to the SB → EDPMS closed → e-BRC generated (EDPMS_IDPMS_EBRC §2).
5. **Troubleshooting** (EDPMS_IDPMS_EBRC §4):
   - Money received, EDPMS open → mapping/regularisation request.
   - Overdue → buyer reminder / final notice / ECGC intimation (`templates/documents/payment_reminder_and_ecgc_notice.md`); extension request to the AD (Reg 5 proviso); warn about Reg 13 consequences.
   - PA-CB receipt (payment aggregator) → transaction-level mapping to the SB; ₹25 lakh per-transaction cap (EDPMS_IDPMS_EBRC §6, W-60).
   - Short-realised → reduction in value (Reg 6; declaration route up to ₹10 lakh).
   - e-BRC missing → check EDPMS closure, then the DGFT e-BRC module, then a helpdesk ticket.
   - Set-off against imports from the same party/group → Reg 7 with AD permission.
   - Third-party payer → Reg 8, AD discretion with documents.
6. **Downstream**: e-BRC/realisation evidence is needed for RoDTEP/drawback retention, the GST refund (LUT route) and state incentives.

**Output:** a status diagnosis table (entry → state → action → owner) + next action.
