# Workflow: Export cost & net realisation

**Load:** EXPORT_INCENTIVES.md, SHIPPING_AND_LOGISTICS.md, GST_AND_TAXATION.md §3, TRADE_FINANCE.md §4. Merchant exporters: also `merchant_export.md`.
**Tool:** `scripts/export_cost.py` (example: `scripts/examples/export_cif_engineering.json`). **Never do incentive or margin arithmetic by hand.**
**Output:** `templates/export_costing_sheet.md`; for a Go/No-go decision add `templates/viability_report.md`.

## Build-up (per shipment and per unit)

| Line | Notes |
|---|---|
| Procurement / manufacturing cost (ex-GST if ITC is refundable) | Show the GST paid on inputs separately as a refundable/ITC item |
| Export packaging + marking | |
| Inland transport to port/ICD | |
| CHA/CB + port/CFS charges + documentation | |
| Freight + insurance (only if CFR/CIF/CIP/DAP…) | Per Incoterm |
| Bank charges (LC advising/confirmation/negotiation, collection, SWIFT) | Bank schedule |
| Forex conversion spread | Bank rate vs mid |
| ECGC premium (optional) | |
| Finance cost (packing credit interest × days) | |
| **= Total cost** | |
| Export price (FOB/CIF etc.) × expected realisation rate (bank) | |
| + Incentives: RoDTEP (if valid on the **LEO date** (CBIC Circular 55/2026-Cus) and eligible; market value of scrip ~ discounted), drawback (AIR). Base = FOB × the CBIC **export** exchange rate | `[VOLATILE]`; check the watchlist. **Shipments after 31-12-2026: RoDTEP not confirmed.** |
| + GST refund (timing only; not income) | Cash-flow line |
| **= Net realisation** | |
| **Contribution margin** = net realisation − total cost | |

## Run
```bash
python3 scripts/export_cost.py input.json                     # table + FX sensitivity + flags
python3 scripts/export_cost.py input.json --min-price 12       # lowest price/unit for a 12% margin
python3 scripts/export_cost.py input.json --min-price 12 --without-incentives
```
Input schema: docstring of `scripts/export_cost.py`. Two exchange rates: `export_fx` (CBIC export rate, drives the INR FOB for RoDTEP/drawback) and `bank_fx` (what the bank credits, drives realisation). Put the LEO date (or expected LEO) in `leo_date`; the script zeroes RoDTEP after its notified end date.

## Rules
- Show the margin **with and without incentives**. If the deal only works with incentives, say so: it is a policy-risk dependency.
- Show the effect of a forex move (±3–5%).
- Use real quotes, or label the figures ASSUMED.
- Quote the `--min-price` **without incentives** as your walk-away floor when the scheme's future is uncertain (W-09).
