# Registration Data Preparation Sheet (IEC · ICEGATE · AD code · LUT · RCMC)

*Preparation sheet — **not** an official form. For a new importer/exporter (Phase 0). The actual applications are made only on the portals listed below; this sheet collects the data and documents so each filing is done once, correctly. Do not create look-alike forms. Fees and timelines are `[VOLATILE]`. Check them on the portal.*

## Common master data (must be identical everywhere: W-03)
| Field | Value | Source document |
|---|---|---|
| Legal name (exactly as PAN) | {{}} | PAN |
| Constitution (proprietor / partnership / LLP / Pvt Ltd) | {{}} | Deed / COI |
| PAN | {{}} | PAN card |
| GSTIN + principal place of business | {{}} | GST registration certificate |
| Registered address (identical on every document) | {{}} | GST / utility bill |
| Current account no., bank, branch, IFSC | {{}} | Cancelled cheque / bank letter |
| Authorised signatory (name, PAN, Aadhaar-linked mobile, email) | {{}} | Board resolution / authority letter |
| Class 3 DSC holder | {{}} | DSC |

## Registration-wise checklist
| # | Registration | Portal | Data / documents to keep ready | Prerequisite | Done (date / no.) |
|---|---|---|---|---|---|
| 1 | **IEC** | DGFT portal | PAN, address proof, cancelled cheque/bank certificate, signatory details, DSC/Aadhaar e-sign | PAN, bank a/c | {{IEC no.}} |
| 2 | **IEC annual update** | DGFT portal | Same data, confirm even if unchanged (1 Apr–30 Jun each year) | IEC | {{}} (W-01) |
| 3 | **ICEGATE registration** | ICEGATE | IEC, GSTIN, signatory, DSC, email/mobile | IEC | {{ICEGATE ID}} |
| 4 | **AD code per port** | ICEGATE (port registration) | Bank's AD code letter (`bank_letters.md` L1) listing **each** port/ICD/air cargo/courier terminal | ICEGATE ID | {{ports registered}} (W-02) |
| 5 | **LUT (RFD-11)** for exports without IGST | GST portal | GSTIN, FY, two witnesses (name, address, occupation), signatory | GSTIN, no disqualifying prosecution | {{ARN, FY}} (W-04) |
| 6 | **RCMC** (if claiming FTP benefits / product requires) | DGFT portal → relevant EPC / Commodity Board / FIEO | IEC, product group, membership fee, self-declaration of exporter category | IEC | {{RCMC no., expiry}} |
| 7 | Product licences (BIS/CRS, WPC, FSSAI, EPR, APEDA…) | Respective portals | Per product — see `templates/product_compliance_report.md` | Varies | {{}} (W-05) |

## AD code per port
| Port / ICD / ACC / courier terminal | Customs code | AD code letter date | Registered on ICEGATE (date) |
|---|---|---|---|
| {{}} | {{}} | {{}} | {{}} |

## Notes
- File the LUT at the start of **each** FY. Under CGST Rule 96A, goods supplied under LUT must be exported within 3 months of the invoice, or IGST with interest becomes payable (see COMMON_MISTAKES: Rule 96A lapse).
- Merchant exporters wanting the 0.1% GST procurement need RCMC with the relevant EPC/Commodity Board (Notif. 40/2017-CT(Rate)) — see `merchant_export_purchase_order.md`.
- RCMC renewal and IEC update dates go into `templates/compliance_calendar.md`.
- Portal workflows, fees and fields change `[VOLATILE]`; the portal's current screens take precedence over this sheet.
