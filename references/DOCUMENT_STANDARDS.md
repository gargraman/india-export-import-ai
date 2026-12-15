# DOCUMENT STANDARDS

*Last verified: 2026-12-15 (skill-wide source pass). Facts tagged `[VOLATILE]` must still be re-checked live before quoting.*

What each authority or partner expects, the formatting rules that avoid rejections, and the **cross-document matching matrix**. Ready-to-fill formats → `templates/documents/`. Legal background → BANKING_DOCUMENTATION.md (banks), CUSTOMS_AND_TARIFF.md (customs).

> 🛑 **Official government forms are not re-created in this skill.** Bill of Entry, Shipping Bill, LUT (RFD-11), IEC application, CoO applications and ANF forms are generated on their portals (ICEGATE, GST, DGFT). For these, the skill **guides you on the data you need to prepare**; it does not produce look-alike forms. Every template in `templates/documents/` is a *commercial* document, a *letter to an authority*, or a *preparation sheet*, and is labelled that way.

---

## 1. Who asks for what (document request map)

| Requester | Typically asks for | Format notes |
|---|---|---|
| **Customs (via CB, on ICEGATE/e-Sanchit)** | Commercial invoice, packing list, B/L/AWB, licences/certificates, CoO, product literature/catalogue, valuation declaration data, KYC (via CB) | Uploaded through **e-Sanchit** as PDFs, digitally signed (DSC) by the CB/importer; file-size/format limits apply `[VOLATILE]` |
| **Customs Broker** | KYC pack (CBLR Reg 10(n)), authorisation letter, invoice, PL, B/L, licences, product specs for HS, previous BE/SB | Template: `customs_broker_authorisation_and_kyc.md` |
| **Courier** | KYC, authority letter, invoice, PL, DG/non-DG declaration, MSDS | Template: `courier_shipment_pack.md` |
| **Freight forwarder / airline / line** | Shipping instructions (SLI), booking request, PL, invoice copy, VGM, DG declaration/MSDS, B/L draft approval | Templates: `shipper_letter_of_instruction.md`, `non_dg_declaration.md` |
| **AD bank** | PI/contract, invoice, transport docs, BE/SB, remittance application + FEMA declaration, LC/collection documents, request letters (extension, regularisation, transfer) | **Bank's own format wins**; templates in `bank_letters.md` are a fallback / cover letters |
| **GST** | Tax invoice per CGST Rule 46, LUT, shipping bill + EGM (refund), BRC/FIRC (services refund) | Invoice endorsement text in `commercial_invoice.md` |
| **DGFT** | IEC data, e-BRC, authorisation applications, RCMC | Portal only |
| **Insurer / carrier (claims)** | Notice of loss, survey report, invoice, PL, B/L, delivery receipt with remarks, photos | Template: `cargo_claim_notices.md` |
| **Buyer's customs (exports)** | Invoice to destination-country requirements, CoO, certificates (phyto, health, conformity) | Check the destination customs site (SOURCE_REGISTRY country links) |

---

## 2. Formatting rules that prevent rejections

1. **Legal names**: the exporter/importer name and address exactly as on the **IEC and GSTIN**. Consignee, buyer and notify party stated separately if they differ.
2. **Identifiers on every commercial document**: IEC, GSTIN, (exports) AD code, invoice number/date, Incoterm with named place + "Incoterms® 2020".
3. **Description**: plain technical description (what it is, material, model) plus **8-digit HS**. Never just "spare parts" or "electronic goods".
4. **Quantities**: use the **Unit Quantity Code (UQC)** matching the Customs Tariff for that HS (NOS, KGS, MTR, SET…). Net and gross weights.
5. **Values**: currency code (ISO 4217), unit price, line total, invoice total, and the Incoterm cost split (FOB, freight, insurance) where relevant.
6. **Country of origin** per line where mixed.
7. **Marks & numbers**: carton numbering (1–N) identical on the cartons, the PL and the B/L.
8. **Signatures**: authorised signatory with name and designation. For an LC, signed originals as the LC requires (UCP 600 Art. 3 accepts many forms of signature unless the LC says otherwise).
9. **Dates**: invoice date ≤ shipment date; LC: within the LC's shipment and presentation windows.
10. **Numbering**: unique invoice series (GST requires a consecutive serial unique per FY).
11. **Language**: English (or with an English translation).
12. **Retention**: keep digital copies per shipment; statutory retention periods apply under customs, GST and FEMA `[VOLATILE]`.

---

## 3. Cross-document matching matrix (run before releasing any shipment)

✅ = must match exactly · ≈ = must be consistent (within tolerance) · — = not on that document

| Field | Proforma/Contract | Commercial invoice | Packing list | B/L / AWB | SB / BE | LC (if any) | GST invoice (exports) | Insurance |
|---|---|---|---|---|---|---|---|---|
| Seller/buyer legal names | ✅ | ✅ | ✅ | ✅ (shipper/consignee per LC) | ✅ (IEC) | ✅ | ✅ | ✅ |
| Goods description | ≈ | ✅ | ✅ | ≈ (may be general if not inconsistent, UCP Art. 14(e)) | ✅ | ✅ invoice must correspond to LC wording (Art. 18(c)) | ✅ | ≈ |
| HS code | ≈ | ✅ | — | — | ✅ | — | ✅ (HSN) | — |
| Quantity / UQC | ✅ | ✅ | ✅ | ≈ (packages) | ✅ | ✅ (tolerance per LC / Art. 30) | ✅ | — |
| Net/gross weight | — | ≈ | ✅ | ✅ gross | ✅ | ≈ | — | — |
| No. of packages, marks & numbers | — | ≈ | ✅ | ✅ | ✅ | ≈ | — | ≈ |
| Value / currency | ✅ | ✅ | — | — | ✅ | ✅ (not over LC amount) | ✅ (INR conversion per GST rules) | ✅ (≥ 110% CIF if LC says) |
| Incoterm + place | ✅ | ✅ | — | ≈ (freight prepaid/collect consistent) | ✅ | ✅ | — | ≈ |
| Invoice no./date | — | ✅ | ✅ (ref) | — | ✅ | ✅ | ✅ **same no. for IGST refund** | ≈ |
| Port of loading/discharge | ✅ | ✅ | ≈ | ✅ | ✅ | ✅ | ≈ | ✅ |
| Shipment date | — | ≤ | — | on-board date | ✅ | ≤ latest shipment date | — | Cover date ≤ shipment date |
| Country of origin | ✅ | ✅ | ≈ | — | ✅ | ✅ | — | — |

> ⚠️ **WARNING: Mismatches cause most document failures.** Run this matrix every time. A weight difference between the PL and B/L, or an invoice number that differs between the SB and GSTR-1, blocks IGST refunds, LC payments and customs clearance.

---

## 4. Document-quality checklist (paste into any output)
- [ ] Names and addresses exactly as IEC/GSTIN
- [ ] IEC / GSTIN / AD code present
- [ ] Incoterm with named place and version
- [ ] Technical description + 8-digit HS + UQC
- [ ] Values, currency, totals arithmetic correct
- [ ] Origin stated
- [ ] Marks & numbers consistent
- [ ] Matching matrix passed
- [ ] Endorsements (LUT/IGST text, LC references) present
- [ ] Signed by the authorised signatory
