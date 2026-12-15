# TRADE FINANCE

FEMA rules → RBI_FEMA_AND_FOREX.md. Pricing and limits are commercial and bank-specific, so never quote a bank's rate as a fact without its published source.

## 1. Payment methods ranked by risk

```
Exporter's safety ▲
  Advance payment
  Letter of Credit (confirmed > unconfirmed; sight > usance)
  Documentary collection: D/P (documents against payment)
  Documentary collection: D/A (documents against acceptance)
  Open account
Importer's safety ▼ (reverse order)
```

| Method | How it works (plain) | Exporter risk | Importer risk | Bank docs |
|---|---|---|---|---|
| **Advance** | Buyer pays before shipment | None | High: the supplier may not ship | Proforma, remittance form; SBLC above bank threshold |
| **LC** | Buyer's bank promises to pay if compliant documents are presented (UCP 600) | Low if documents are compliant; country/bank risk if unconfirmed | Pays against documents, not goods | LC application, PI, insurance; exporter: LC-compliant document set |
| **D/P** | Bank releases title documents only when the buyer pays | Buyer may refuse the goods, leaving them stranded at the destination | Low | Collection instruction (URC 522), BoE |
| **D/A** | Bank releases documents when the buyer accepts a bill payable later | Credit risk until maturity | Low | Accepted bill of exchange |
| **Open account** | Goods and documents sent directly; payment later | Highest | Lowest | Invoice; ECGC cover strongly advised |

**LC discrepancies** (late shipment, documents inconsistent with each other, wrong description) are the #1 reason for refused payment under an LC. Have the bank check the draft LC **before** accepting it.

## 2. Instruments

| Instrument | Purpose | Who uses it | Key conditions |
|---|---|---|---|
| **Letter of Credit** (sight/usance; confirmed; transferable; back-to-back) | Payment security | Importer opens; exporter receives | Needs a credit limit or cash margin at the opening bank; UCP 600 |
| **Bank Guarantee (BG)** | Performance or financial guarantee within India or abroad | Either side | Limit/margin; counter-guarantee for foreign BGs |
| **SBLC (Standby LC)** | Guarantee-like LC, paid on default (ISP98/UCP) | Supplier provides one to secure the importer's advance; or a buyer's credit backing | May be required by the AD for advance remittances (Reg 10(3)) |
| **Packing Credit (PCFC / pre-shipment, INR or FC)** | Working capital to make or buy export goods | Exporters with confirmed orders/LCs | Repaid from export proceeds; tenor and interest are bank/RBI framework `[VOLATILE]` |
| **Post-shipment credit** (bill discounting/negotiation, EBRD) | Cash after shipment, before buyer pays | Exporters | Under LC or collection; ECGC cover may be required |
| **Buyer's credit** | An overseas bank lends to the Indian importer to pay the supplier | Importers | **Trade credit framework**: all-in-cost ceiling and tenor caps `[VOLATILE]`; arranged via the AD (LoU/LoC practice has changed over the years, so confirm the current mechanism) |
| **Supplier's credit** | The overseas supplier or its bank gives a deferred-payment period | Importers | Trade credit rules apply |
| **Invoice discounting / factoring / TReDS** | Monetise receivables | Domestic MSME sales (TReDS); exports (international factoring, FCI rules) | |
| **ECGC policies** | Insurance against buyer or country default | Exporters; banks (ECIB) | Premium by buyer and country rating; claims require timely default reporting |
| **Forward contract / options** | Fix the forex rate | Both | Hedge only underlying exposure (FEM derivative regulations) |

## 3. Choosing (decision heuristics)
- **New buyer, unknown country risk**: advance or confirmed LC.
- **Repeat buyer with a good track record**: D/P → D/A → open account with ECGC cover.
- **Importing from a new supplier**: avoid a 100% advance. Use an LC, or a partial advance with an SBLC, plus pre-shipment inspection.
- **Small value (< ₹5 lakh)**: LC costs can exceed the benefit, so use partial advance plus inspection plus a reputable platform/escrow, with the risk stated.

## 4. Cost lines to include in viability
LC opening/amendment/negotiation fees, SWIFT charges, confirmation fee (foreign bank), discounting interest, forex spread, BG commission, ECGC premium. Use the bank's published schedule of charges or say "assumed".
