# EDPMS / IDPMS Register: {{entity}} · FY {{}}

*Register kept by the importer/exporter (Phase 7). Reconcile it monthly with the AD bank's EDPMS (exports) and IDPMS (imports) outstanding statements. Compute due dates with `scripts/exim_dates.py`. The regime depends on the shipment date: FEMA (Export and Import of Goods and Services) Regulations 2026 apply from 01-10-2026, and earlier shipments follow the regime in force when they shipped.*

## Exports (EDPMS)
| SB no. | SB date | LEO date | Port | Invoice no. | FOB value | Currency | Regime (pre/post 01-10-2026) | Due date (exim_dates.py) | IRM ref(s) | Amount realised | Short / reduction (Reg 6) | Closure date | e-BRC no. | Extension requested (date / up to) | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| {{}} | {{}} | {{}} | {{}} | {{}} | {{}} | {{}} | {{}} | {{}} | {{}} | {{}} | {{}} | {{}} | {{}} | {{}} | {{Open / Part / Closed / Overdue / Extended}} |

## Imports (IDPMS)
| BE no. | BE date | Port | Invoice no. | Value | Currency | ORM ref(s) / advance date | Amount remitted | BE submitted to AD (date, L3) | Closure date | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| {{}} | {{}} | {{}} | {{}} | {{}} | {{}} | {{}} | {{}} | {{}} | {{}} | {{}} |

## Monthly reconciliation
| Month | Bank outstanding count/value | Register count/value | Differences & action | Done by |
|---|---|---|---|---|
| {{}} | {{}} | {{}} | {{}} | {{}} |

## Notes
- Post-01-10-2026 shipments: goods must be realised within **9 months** from the shipment date, or **12 months** for INR invoicing. The AD may extend. Ask **before** the due date with `bank_letters.md` L5 (W-56). Overdue entries attract Reg 13 consequences.
- Pre-01-10-2026 shipments keep the period of their own regime, possibly including relief windows. Confirm with the AD `[VOLATILE]`.
- Unmapped receipts → L4; wrong AD → L7; short realisation → L6 (W-54, W-55).
- An e-BRC is needed for incentives and as GST refund evidence. An IRM is not an e-BRC.
