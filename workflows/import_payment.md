# Workflow: Paying a foreign supplier

**Load:** RBI_FEMA_AND_FOREX.md §0, §3; TRADE_FINANCE.md; EDPMS_IDPMS_EBRC.md §3–4; COMMON_MISTAKES.md §F. Letters: `templates/documents/bank_letters.md` L2, L3, L7, L8, L10 (SBLC/advance-payment guarantee request to the supplier).

**Visual:** render the steps you give as a coloured flow with `scripts/render_flow.py` (SKILL.md §4 flow rule). Starting point: `scripts/examples/flows/import_sea.json`; change it to the user's facts and triggered W-IDs.

1. **Regime check**: is the transaction date on or after 01-10-2026 → 2026 Regulations? Earlier → transition (§0).
2. **Method**: advance / LC / D/P / D/A / open account. Recommend one by risk (TRADE_FINANCE §3).
3. **Advance remittance path**
   - Documents: proforma invoice, PO/contract, the bank's remittance form + FEMA declaration, IEC, KYC.
   - The AD checks the transaction is genuine (Reg 10(3)). **Ask the bank for its threshold above which an SBLC or guarantee from the supplier's bank is needed.** That is bank policy, not a fixed RBI number.
   - Same AD for the advance and the later BE matching (Reg 10(2)).
   - Gold/silver: no advance (Reg 11).
   - If the goods don't come: repatriate within the contract or extended period (Reg 12).
4. **LC path**: LC application (prepare `templates/documents/lc_application_data_sheet.md`; the bank's form prevails), credit limit or margin, draft LC review (Incoterm, latest shipment date, documents required, tolerance), UCP 600; payment on compliant documents; usance LC → acceptance and maturity.
5. **Collection (D/P, D/A)**: the bank receives documents and releases them against payment or acceptance; pay through the same AD.
6. **After clearance**: submit the BE to the AD → the IDPMS entry is closed. Reconcile monthly.
7. **Costs**: SWIFT, remittance charges, forex spread, LC fees → feed into the landed cost.
8. **Fraud guard**: the beneficiary name must match the supplier on the invoice; verify any change of bank details out-of-band.

**Output:** priority table, document list, "ask your bank" list, next action.
