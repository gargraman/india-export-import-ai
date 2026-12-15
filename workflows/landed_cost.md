# Workflow: Import landed cost & margin

**Load:** CUSTOMS_AND_TARIFF.md §1–3, GST_AND_TAXATION.md §2, BUSINESS_VIABILITY.md.
**Tool:** `scripts/landed_cost.py`. **Never do duty arithmetic by hand in the answer.**
**Output:** templates/landed_cost_calculator.md (or the script's table).

## 1. Gather inputs
| Input | Source | If unknown |
|---|---|---|
| FOB value + currency | Supplier PI | Ask |
| Freight, insurance | Forwarder quote | Freight 20% / insurance 1.125% of FOB is the *customs* fallback (CVR Rule 10). For the cash cost, use a real quote or label it ASSUMED |
| Customs exchange rate | CBIC notification for the BE date | Use the latest notified rate, labelled with its date |
| BCD %, SWS %, AIDC %, ADD | Tariff + exemption + ADD notifications | Mark UNVERIFIED and give a range |
| IGST % | CBIC rate notification for the HSN | Mark UNVERIFIED |
| Cess % | 0 for practically all goods (removed 22-09-2025; nil for tobacco/pan masala from 01-02-2026) | Confirm |
| Other duties (additional duty u/s 3(1), NCCD, Health Cess) | Item-specific notifications | Pass as `other_duties`; mark UNVERIFIED |
| GST % on local services | 18% typical | Only matters when ITC is not eligible |
| Clearance/logistics/bank costs | CB + forwarder + bank schedule | Label ASSUMED |
| Bank forex rate | Bank card rate | Customs rate + spread, ASSUMED |
| Working capital rate + days | User | Ask, or assume and label |
| Selling price (ex-GST) + quantity | User/market | Ask |
| ITC eligible? | GSTIN + taxable use | Ask |

## 2. Run
Write the inputs to a JSON file in a temp/scratch directory, then run:
```bash
python3 scripts/landed_cost.py input.json            # table
python3 scripts/landed_cost.py input.json --json     # machine-readable
```
Input schema: see the docstring at the top of `scripts/landed_cost.py`, and the example in `scripts/examples/china_switch.json`.

## 3. Present
1. **Assumptions table**: each rate with its source + date, or ASSUMED/UNVERIFIED.
2. **Duty stack** (AV → BCD → SWS → … → IGST).
3. **Cash outflow** vs **recoverable ITC** vs **effective cost**, as separate lines.
4. **Per-unit cost, gross margin, break-even.**
5. **Sensitivity**: forex ±5%, duty-rate alternative (if the HS code is ambiguous), a 1-month delay.
6. **Budget fit**: if the user has a budget cap, back-solve the maximum FOB with `--max-budget`.

**Say plainly:** "IGST of ₹X is cash you pay at the port and recover later through GST set-off. It affects working capital, not margin, *if* you are registered and your sales are taxable."
