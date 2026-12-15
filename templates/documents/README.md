# Document pack: index (by phase)

Standards, matching matrix and quality checklist → `references/DOCUMENT_STANDARDS.md`. How to draft → `workflows/document_drafting.md`. Paths are relative to `templates/`. Files without a folder prefix live in `templates/documents/`.

Official government forms (BE, SB, LUT RFD-11, IEC, CoO application, ANF) are **never** recreated. For those, use the *preparation sheets*, which point to the portal.

## 0 · Setup
| File | Type | Recipient | Use when |
|---|---|---|---|
| `../onboarding_checklist.md` | Checklist | You | Starting an import/export business |
| `registration_data_prep_sheet.md` | Preparation sheet (not an official form) | You → DGFT / ICEGATE / GST / EPC portals | Before applying for IEC, ICEGATE, AD code per port, LUT, RCMC |
| `customs_broker_authorisation_and_kyc.md` | Letter + KYC list | Customs broker | Appointing a CB |
| `bank_letters.md` L1 | Letter (bank format takes precedence) | AD bank | AD code letter for ICEGATE port registration |

## 1 · Evaluate
| File | Type | Recipient | Use when |
|---|---|---|---|
| `../product_compliance_report.md` | Report | You | Checking licences/QCO/BIS/EPR for a product |
| `../landed_cost_calculator.md` | Preparation sheet (with `scripts/landed_cost.py`) | You | Costing an import |
| `../export_costing_sheet.md` | Preparation sheet (with `scripts/export_cost.py`) | You | Pricing an export quote, with/without incentives, FX sensitivity |
| `../viability_report.md` | Report | You / investor | Go / Go with conditions / No-go decision |

## 2 · Source / sell & contract
| File | Type | Recipient | Use when |
|---|---|---|---|
| `../supplier_due_diligence.md` | Checklist | You | Vetting a foreign supplier |
| `../buyer_due_diligence.md` | Checklist | You | Vetting a foreign buyer before credit terms |
| `proforma_invoice.md` | Commercial document | Buyer / your bank | Quotation; basis for advance remittance or LC |
| `sales_contract.md` | Commercial document | Counterparty, bank | Before any first deal; supports remittance/LC |
| `purchase_order.md` | Commercial document | Foreign supplier | Import order with BIS/WPC, labelling, PSI, CAROTAR, bank-detail protocol |
| `merchant_export_purchase_order.md` | Commercial document | Indian manufacturer | Merchant export procurement at 0.1% GST |

## 3 · Payment & finance
| File | Type | Recipient | Use when |
|---|---|---|---|
| `lc_application_data_sheet.md` | Preparation sheet (bank form takes precedence) | Your bank / supplier | Opening an import LC (MT700 field map) |
| `../lc_scrutiny_checklist.md` | Checklist | You (exporter) | An LC arrives: check it and amend before shipping |
| `bill_of_exchange.md` | Commercial document | Buyer / LC bank via your bank | D/P, D/A or LC presentations |
| `bank_letters.md` L2, L9, L10 | Letters (bank format takes precedence) | AD bank / supplier | Advance remittance; export bill lodgement (URC 522); SBLC/APG request |
| `../bank_document_checklist.md` | Checklist | You | Bank document set |

## 4 · Pre-shipment
| File | Type | Recipient | Use when |
|---|---|---|---|
| `packing_marking_instruction.md` | Instruction letter | Foreign supplier | Carton marks, Legal Metrology labels, ISPM-15, DG |
| `pre_shipment_inspection_order.md` | Commercial document (agency form takes precedence) | Inspection agency | AQL inspection tied to payment |
| `carotar_origin_information_sheet.md` | Preparation sheet + letter | You / supplier | Before claiming FTA duty on import (CAROTAR Form I data) |
| `coo_data_prep_sheet.md` | Preparation sheet (not an official form) | You → DGFT e-CoO | Applying for a pref./non-pref. CoO for an export |
| `commercial_invoice.md` | Commercial document | Customs, bank, buyer, GST | Every export; brief for what your import invoice must contain |
| `packing_list.md` | Commercial document | Customs, forwarder, buyer | Every shipment |
| `freight_quote_and_booking_checklist.md` | Preparation sheet | Forwarder | Comparing and confirming freight quotes |
| `shipper_letter_of_instruction.md` | Instruction letter | Forwarder / airline | Export booking and B/L/AWB preparation |
| `vgm_declaration.md` | Declaration (line format takes precedence) | Shipping line / terminal | Every export FCL (SOLAS) |
| `non_dg_declaration.md` | Declaration | Airline / courier / forwarder | Non-hazardous goods certification |
| `courier_shipment_pack.md` | Letter + declarations | Courier | Courier import/export |
| `../export_document_checklist.md` · `../import_document_checklist.md` | Checklists | You | Per-shipment document readiness |

## 5 · Customs
| File | Type | Recipient | Use when |
|---|---|---|---|
| `be_sb_data_preparation_sheet.md` | Preparation sheet (not an official form) | Your CB | Approving the BE/SB checklist before filing |
| `high_seas_sale_agreement.md` | Commercial document | HSS buyer / seller | Selling goods afloat before BE filing |
| `customs_letters.md` C1–C9 | Letters | Customs | Amendment, detention cert, re-export, abandonment, refund follow-up, query reply, s.48 extension, re-import/s.74, provisional assessment |

## 6 · Transport & delivery
| File | Type | Recipient | Use when |
|---|---|---|---|
| `delivery_order_and_loi.md` | Letters + indemnity (line format takes precedence) | Shipping line / forwarder | DO, telex release, delivery without original B/L |
| `cargo_claim_notices.md` | Notices | Carrier / insurer / courier | Loss, damage, delay |

## 7 · Realisation & closure
| File | Type | Recipient | Use when |
|---|---|---|---|
| `bank_letters.md` L3–L8 | Letters (bank format takes precedence) | AD bank | IDPMS/EDPMS closure, extension, reduction, transfer, third party |
| `../edpms_idpms_register.md` | Register (with `scripts/exim_dates.py`) | You / AD bank | Tracking every SB/BE to closure and e-BRC |
| `../compliance_calendar.md` | Register | You | IEC, LUT, RCMC, EPR, GST, Rule 96A, realisation, RoDTEP watch |
| `payment_reminder_and_ecgc_notice.md` | Letters | Buyer / ECGC | Overdue export receivable, R1 → R4 |
| `../regulatory_change_log.md` | Register | You | Logging rule changes that affect your HS codes |

## 8 · Disputes
| File | Type | Recipient | Use when |
|---|---|---|---|
| `quality_rejection_notice.md` | Letter (without prejudice) | Foreign supplier | Imported goods don't conform |
| `cargo_claim_notices.md` | Notices | Carrier / insurer | Transit loss/damage claims |

**Conventions:** `{{placeholder}}` = must be filled; never send a document with placeholders still in it. Print on letterhead, signed by the authorised signatory, with the company stamp where customary. Where a bank, line, courier, agency or portal has its own format, theirs takes precedence. `[VOLATILE]` = verify against the live source before relying on it.
