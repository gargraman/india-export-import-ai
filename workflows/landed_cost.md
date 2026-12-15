# Workflow: Import landed cost & margin

**Load:** CUSTOMS_AND_TARIFF.md §1–3, GST_AND_TAXATION.md §2, BUSINESS_VIABILITY.md.
**Tool:** `scripts/landed_cost.py`. **Never do duty arithmetic by hand in the answer.**
**Output:** templates/landed_cost_calculator.md (or the script's table).

## 1. Gather inputs
| Input | Source | If unknown |
|---|---|---|
| FOB value + currency | Supplier PI | Ask |
| Incoterm + mode | PI / booking | EXW/FCA: add `origin_charges` (loading, export clearance) to AV. Air/courier: freight in AV is capped at 20% of FOB (CVR r.10(2) proviso); the script applies the cap and keeps the actual freight in cash |
| Freight, insurance | Forwarder quote | Freight 20% / insurance 1.125% of FOB is the *customs* fallback (CVR Rule 10). For the cash cost, use a real quote or label it ASSUMED |
| Customs exchange rate | CBIC **import** rate notified for the BE presentation date (s.14) | Use the latest notified rate, labelled with its date |
| BCD %, SWS %, AIDC %, ADD | Tariff + exemption + ADD notifications. ADD form per notification: `percent` (base `av` or `landed_value`), `per_unit` (INR), `fc_per_unit` (e.g. USD/MT), `reference_price` (reference − landed value) | Mark UNVERIFIED and give a range |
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
python3 scripts/landed_cost.py input.json --scenarios # base / INR ±5% / price −10% / 30-day delay
```
Input schema: see the docstring at the top of `scripts/landed_cost.py`, and the examples `scripts/examples/china_switch.json` (sea, FOB) and `scripts/examples/air_spares.json` (air, FCA, capped freight).

## 3. Present
1. **Assumptions table**: each rate with its source + date, or ASSUMED/UNVERIFIED.
2. **Duty stack** (AV → BCD → SWS → … → IGST).
3. **Cash outflow** vs **recoverable ITC** vs **effective cost**, as separate lines.
4. **Per-unit cost, gross margin, break-even.**
5. **Sensitivity**: `--scenarios` (forex ±5%, price −10%, 30-day delay with `delay_cost_per_day_inr`), plus a duty-rate alternative if the HS code is ambiguous. Feed it into `templates/viability_report.md` for a Go/No-go.
6. **Budget fit**: if the user has a budget cap, back-solve the maximum FOB with `--max-budget`.

**Say plainly:** "IGST of ₹X is cash you pay at the port and recover later through GST set-off. It affects working capital, not margin, *if* you are registered and your sales are taxable."
