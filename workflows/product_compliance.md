# Workflow: Product-level compliance engine (17 steps)

**Load:** HS_CLASSIFICATION.md, DGFT_AND_FTP.md, PRODUCT_COMPLIANCE.md, CUSTOMS_AND_TARIFF.md, TRADE_AGREEMENTS.md (only if the origin is an FTA partner).
**Output:** templates/product_compliance_report.md

If the specs are insufficient at step 1, **stop and ask** (HS_CLASSIFICATION §3), or continue provisionally with the candidate codes clearly labelled.

| # | Step | How | Evidence to record |
|---|---|---|---|
| 1 | Product + specs | Collect function, material, power, wireless, new/used, packaging | User input |
| 2 | Candidate HS codes | GRI method; list 1–3 candidates with deciding facts | HSN notes/rulings |
| 3 | Indian tariff item | 8-digit in the current Customs Tariff | CBIC tariff, date |
| 4 | ITC(HS) status | Free/Restricted/Prohibited/STE + policy condition | DGFT ITC(HS) |
| 5 | Licensing | DGFT authorisation if restricted; import-management systems | DGFT notification |
| 6 | Other regulators | Walk the PRODUCT_COMPLIANCE §1 matrix row by row | Regulator page |
| 7 | Standards/QCO | BIS ISI/CRS; MTCTE | BIS/CRS list |
| 8 | Labelling/packaging | Legal Metrology; FSSAI labelling; EPR marks; ISPM-15 | Rules |
| 9 | Origin requirements | CoO needs; marking of origin | CAROTAR / FTA |
| 10 | Sanctions/trade remedies | ADD/CVD/safeguard by origin and exporter; sanctions screening | DGTR / CBIC ADD notification |
| 11 | Customs duty + exemptions | BCD (effective), SWS, AIDC, exemptions + conditions | Notification no. + S. no. |
| 12 | GST | IGST rate for the HSN (post-22-09-2025 slabs); cess if any | CBIC rate notification |
| 13 | FTA eligibility | Agreement in force + concession + RoO | FTA tariff notification |
| 14 | Bank documents | BANKING_DOCUMENTATION §2/3, plus licences the bank wants to see | — |
| 15 | Customs documents | Invoice, PL, B/L, licences, certificates, CoO | — |
| 16 | Economics | `landed_cost.md` or `export_cost.md` | Script output |
| 17 | Verdict | Risk (H/M/L per area) + viability + blockers | — |

**Verdict wording:** "Importable subject to: [list]" / "Not importable without: [licence]" / "Prohibited" / "Can't conclude until: [missing info]".

Every rate or status must carry a source and a verified date, or be marked `UNVERIFIED — confirm with CB/authority`.
