# Compliance Calendar: {{entity}} · {{year}}

*Register for the importer/exporter (Phase 7). Fill one row per obligation with its real date and owner, and review monthly. Dates marked `[VOLATILE]` must be re-checked on the source portal. GST return dates depend on your filing scheme (monthly or QRMP).*

## Recurring
| Obligation | When | Source / portal | Owner | Next due | Done |
|---|---|---|---|---|---|
| **IEC annual update** (even if unchanged) | 1 Apr – 30 Jun every year | DGFT (W-01) | | {{}} | ☐ |
| **LUT (RFD-11)** for the new FY | Before the first export of each FY (from 1 Apr) | GST portal (W-04) | | {{}} | ☐ |
| **RCMC renewal** | On expiry ({{date}}) | DGFT / EPC | | {{}} | ☐ |
| **EPR annual returns** (plastic / e-waste / battery, as applicable) | As notified by CPCB `[VOLATILE]` | CPCB EPR portals | | {{}} | ☐ |
| GSTR-1 (export invoices in Table 6A, same invoice no. as SB: W-62) | Monthly / quarterly `[VOLATILE]` | GST portal | | {{}} | ☐ |
| GSTR-3B | Monthly / quarterly `[VOLATILE]` | GST portal | | {{}} | ☐ |
| EDPMS / IDPMS reconciliation | Monthly | `edpms_idpms_register.md` | | {{}} | ☐ |
| Product licence renewals (BIS/CRS, WPC, FSSAI, APEDA…) | On expiry | Respective portals | | {{}} | ☐ |
| **Union Budget day**: re-verify duty rates, exemptions, incentives for live quotes | Budget day (usually 1 Feb) | CBIC / DGFT notifications | | {{}} | ☐ |

## Shipment-driven deadlines (one row per document)
| Trigger document | Deadline rule | Ref | Due | Done |
|---|---|---|---|---|
| Export invoice under LUT {{no./date}} | Export within **3 months** of invoice (CGST Rule 96A), else pay IGST + interest (see COMMON_MISTAKES: Rule 96A lapse) | | {{}} | ☐ |
| Merchant-export supplier invoice {{}} (0.1% GST) | Export within **90 days**; SB copy to supplier (`merchant_export_purchase_order.md`) | | {{}} | ☐ |
| SB {{}} realisation | 9 months (goods) / 12 months (INR) from shipment for post-01-10-2026 shipments; extension request before due (`scripts/exim_dates.py`) | | {{}} | ☐ |
| Import advance ORM {{}} | BE to AD for IDPMS closure; repatriate if no import (Reg 12) | | {{}} | ☐ |
| Imported goods landed {{date}} | Clear within 30 days or seek extension (s.48; `customs_letters.md` C7) | | {{}} | ☐ |
| ECGC policy: monthly shipment declaration / overdue reporting | Per your policy terms (policy-specific) | | {{}} | ☐ |

## Watchlist
| Item | Date | Action |
|---|---|---|
| **RoDTEP notified only up to 31-12-2026** `[VOLATILE]` | 31-12-2026 | Check for an extension notification. Eligibility follows the **LEO date** (CBIC Circular 55/2026-Cus). Don't price post-2026 shipments on RoDTEP |
| Advance Authorisation export obligation period | {{authorisation no., EO expiry}} | Track exports vs EO; apply for extension/EODC in time |
| EPCG export obligation (block-wise) | {{authorisation no., block end dates}} | Track block-wise EO and file returns |
| FTA / ADD / QCO changes for your HS codes | Monthly | `templates/regulatory_change_log.md` |
