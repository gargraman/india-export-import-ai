# Landed Cost Sheet: {{product}} ({{qty}} units)

**BE date assumed:** {{}} · **Customs FX:** {{rate, CBIC notification date}} · **Bank FX:** {{}}

## Assumptions
| Input | Value | Source / status |
|---|---|---|
| FOB | {{}} | Supplier PI |
| Freight | {{}} | Quote / fallback 20% FOB (customs) |
| Insurance | {{}} | Quote / fallback 1.125% FOB |
| BCD % | {{}} | {{notification + S.No. / UNVERIFIED}} |
| SWS % | {{}} | {{}} |
| AIDC % | {{}} | {{}} |
| ADD | {{}} | {{}} |
| IGST % | {{}} | {{}} |
| Cess % | {{}} | {{}} |
| Local costs | {{}} | {{quotes / ASSUMED}} |
| WC rate, days | {{}} | {{}} |
| ITC eligible | {{Y/N}} | GSTIN + taxable use |

## Calculation (paste `scripts/landed_cost.py` output)
```
{{table}}
```

## Read-out
- **Cash you need:** ₹{{total_cash_outflow}}
- **Recoverable later through GST:** ₹{{recoverable_itc}} (working capital, not profit)
- **True cost:** ₹{{effective}} → ₹{{per unit}} per unit
- **Margin at ₹{{price}} ex-GST:** {{%}}

## Sensitivity
| Scenario | Effective cost / unit | Margin % |
|---|---|---|
| Base | | |
| INR −5% | | |
| Alternative HS (duty {{x}}%) | | |
| 1-month delay (WC + demurrage) | | |
