# Export Costing Sheet: {{product}} → {{destination}} ({{qty}} {{UQC}})

*Preparation sheet for the exporter (Phase 1). Pairs with `scripts/export_cost.py`: fill the assumptions, run the script, paste its output. Every rate must carry a source or the tag UNVERIFIED.*

**Incoterm quoted:** {{FOB Nhava Sheva / CIF Hamburg}}, Incoterms® 2020 · **Payment terms:** {{}} · **Quote date:** {{}} · **Bank FX (buy):** {{}} · **Customs FX (export):** {{rate, CBIC notification date}}

## Assumptions
| Input | Value | Source / status |
|---|---|---|
| Ex-works product cost (incl. packing) | {{}} | {{supplier quote / own costing}} |
| Inland haulage to port/ICD | {{}} | {{quote / ASSUMED}} |
| CHA/CB, port, CFS, documentation | {{}} | {{quote}} |
| Ocean/air freight (if CFR/CIF/CPT/CIP) | {{}} | {{forwarder quote, validity}} |
| Insurance (if CIF/CIP, 110%) | {{}} | {{}} |
| Bank charges (LC/collection, remittance) | {{}} | {{bank schedule}} |
| ECGC premium (if taken) | {{}} | {{}} |
| Finance cost: rate % × credit days | {{}} | {{packing credit / own funds}} |
| GST route | {{LUT / IGST paid & refunded}} | {{}} |
| Merchant export: supplier GST at 0.1% | {{Y/N}} | Notif. 40/2017-CT(Rate) conditions met? |
| RoDTEP rate % (cap) | {{}} | {{Appendix 4R entry / UNVERIFIED}} `[VOLATILE]` — notified to 31-12-2026; eligibility by LEO date |
| Duty drawback (AIR) % | {{}} | {{Drawback schedule S.No. / UNVERIFIED}} |
| Target margin % | {{}} | {{}} |

## Calculation (paste `scripts/export_cost.py` output)
```
{{script output}}
```

## Price read-out
| | Without incentives | With incentives |
|---|---|---|
| Total cost per unit (₹) | {{}} | {{}} |
| Minimum price per unit ({{currency}}) at target margin | {{}} | {{}} |
| Margin at buyer's target price {{}} | {{%}} | {{%}} |

## FX sensitivity
| INR/{{currency}} | Realisation ₹ | Margin % |
|---|---|---|
| Base {{}} | | |
| INR +3% (stronger) | | |
| INR +5% (stronger) | | |
| INR −5% (weaker) | | |

## Verdict
{{Quote at ___ / Do not quote below ___ / Decline}} — deciding factors: {{1–3 bullets}}.

## Notes
- **Price without depending on incentives.** Quote so the deal works on the "without incentives" column. RoDTEP beyond 31-12-2026 is unconfirmed; eligibility is decided by the LEO date (CBIC Circular 55/2026-Cus) `[VOLATILE]`.
- IGST paid on export is refunded, not earned: show it as working capital (refund lag), not margin.
- Long credit terms in foreign currency → consider forward cover (W-59). Realisation deadline: 9 months for goods under FEMA 2026 regulations (12 for INR invoicing).
