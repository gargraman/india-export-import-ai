# Workflow: Scheme / incentive eligibility

**Load:** EXPORT_INCENTIVES.md, DGFT_AND_FTP.md (AA/EPCG), TRADE_AGREEMENTS.md (FTA benefits), CUSTOMS_AND_TARIFF.md §4 (import exemptions).

## Decision sequence (per scheme)
1. **Is it alive?** Check the scheme status for the *transaction date* (EXPORT_INCENTIVES table + SOURCE_REGISTRY watchlist). If you can, verify live. If expired → say so and stop.
2. **Is the user eligible?** Entity type, IEC/RCMC, manufacturer vs merchant, DTA/SEZ/EOU/AA status.
3. **Is the product eligible?** HS line in the appendix/schedule; exclusions.
4. **Is the transaction eligible?** Mode (courier/e-commerce limits), payment realisation, deemed vs physical export, re-export exclusions.
5. **What's the benefit?** Rate × base, cap per unit → an estimate.
6. **What does it cost/oblige?** Export obligation (AA/EPCG), bond/BG, documentation, post-export compliance (EODC).
7. **How to claim**: declaration on the SB/BE, application on DGFT/ICEGATE, timelines.
8. **Interactions**: e.g. drawback vs IGST refund route; RoDTEP + AA coverage.

## Output table
| Scheme | Alive on date? | You eligible? | Product eligible? | Est. benefit | Obligations | Verdict | Source + verified date |
|---|---|---|---|---|---|---|---|

Verdict values: **Eligible** · **Eligible subject to [condition]** · **Not eligible (reason)** · **Can't confirm (what's missing)**.
