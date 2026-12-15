# BUSINESS ESTABLISHMENT (entity → EXIM onboarding)

*Last verified: 2026-12-15 (skill-wide source pass). Facts tagged `[VOLATILE]` must still be re-checked live before quoting.*

Portals → SOURCE_REGISTRY.md. All fees and timelines are `[VOLATILE]`, so check the official portal before you quote them.

## 1. Choosing the entity

| Factor | Proprietorship | Partnership | LLP | Pvt Ltd |
|---|---|---|---|---|
| Registration | None as an entity (identity = owner's PAN) | Partnership deed; registration with the state Registrar is optional but advisable | MCA (FiLLiP) | MCA (SPICe+) |
| Liability | Unlimited, personal | Unlimited, joint and several | Limited | Limited |
| IEC basis | Proprietor's PAN | Firm PAN | LLP PAN | Company PAN |
| Bank perception for LC/credit limits | Weakest | Weak | Moderate | Strongest |
| Compliance load | Lowest | Low | Moderate (Form 8, 11) | Highest (audit, ROC filings, board meetings) |
| Foreign investment | Not possible | Restricted | FDI permitted (conditions) | FDI permitted (sectoral rules) |
| Best for | Testing with < ₹15L, low risk | Family businesses | Small partners wanting limited liability | Scaling, external funding, larger bank limits |

**Practical guidance (recommendation, not law):** a first-time trader running a small pilot can start as a proprietor. Once you need bank trade-finance limits, outside investors or real liability protection, move to a Pvt Ltd or LLP. Remember that the **IEC is PAN-linked**: if you change the entity you need a new PAN, a new IEC and new bank mappings.

## 2. Registration catalogue

Each item lists: mandatory? · who · prerequisites · documents · portal · steps · fee · time · renewal.

### PAN
- **MUST** for every entity. Companies and LLPs get it as part of incorporation (SPICe+/FiLLiP); a proprietor uses their personal PAN.
- Portal: Protean/UTIITSL (Income Tax Dept). Fee is nominal `[VOLATILE]`.

### TAN
- **CONDITIONAL**: needed when you must deduct TDS (for example on freight or broker payments above the thresholds, or on salaries). Issued with incorporation for companies.

### Company / LLP incorporation
- **CONDITIONAL**: only if you pick that structure. Pvt Ltd: SPICe+ (name reservation, incorporation, PAN, TAN, EPFO/ESIC, GSTIN optional, bank account). LLP: RUN-LLP followed by FiLLiP.
- Needs a DSC for the directors or partners, ID/address proof, registered-office proof and NOC, and the MoA/AoA or LLP agreement.
- Fees are state stamp duty plus the MCA fee `[VOLATILE]`. MCA does not guarantee a processing time.

### Digital Signature Certificate (DSC, Class 3)
- **MUST** for MCA filings. **CONDITIONAL** for DGFT and ICEGATE: Aadhaar e-sign works for many DGFT applications, and DSC is required for certain ICEGATE and DGFT functions. Bought from licensed Certifying Authorities.

### Current account
- **MUST** in practice. FEMA requires export and import flows to go through an **AD Category-I bank**. Open the current account with a bank that has an active trade-finance desk, because your AD code comes from it.
- Documents → BANKING_DOCUMENTATION.md §Account opening.

### GST registration
- Legal trigger: CGST Act s.22 (turnover threshold) and s.24 (compulsory cases, e.g. inter-state taxable supply of goods).
- **Exporter of goods**: exports are inter-state zero-rated supplies, so in practice **MUST** if you want to export under LUT and claim refunds.
- **Importer**: IGST is paid on the Bill of Entry even without GSTIN. However, **ITC is only available with GSTIN**, and reselling in India almost always requires registration. Treat it as **MUST** for a trading business.
- Service exporters below the threshold may be exempt (check the current exemption notification `[VOLATILE]`).
- No government fee. Timeline is set by the GST law and rules, with possible physical verification.

### Udyam (MSME)
- **OPTIONAL** legally, but often **valuable**: MSME benefits, priority-sector lending, protection on delayed payments (MSMED Act), and some scheme eligibility. Free, self-declared, PAN- and GST-linked.

### IEC (Importer-Exporter Code)
- **MUST** for import or export of goods (FT(D&R) Act s.7; FTP 2023 Ch. 2). **Exemptions** are listed in the HBP and FTP (e.g. personal use goods not connected with trade, certain government departments, specified notified categories) `[VOLATILE]`. Check those lists before telling someone they don't need an IEC.
- Service exporters need an IEC **only to claim FTP benefits**.
- Portal: dgft.gov.in → "Apply for IEC". Needs the entity PAN, address proof, a cancelled cheque or bank certificate, and Aadhaar/DSC for signing.
- Fee: ₹500 `[VOLATILE]`. Usually issued online quickly once the data validates. DGFT does not publish a statutory timeline.
- **Ongoing: update the IEC every year between April and June**, even if nothing has changed. Otherwise it is deactivated.

### ICEGATE registration
- **CONDITIONAL**. It is effectively required for **exporters** (AD-code registration, IGST refund tracking) and for anyone who files, tracks or e-pays duty themselves. An import-only business whose CB files and pays may not strictly need it, but it is **strongly recommended** so you can verify filings and duty payments yourself (see W-31, W-32).
- Free. Needs IEC, PAN, email/mobile, and DSC for some services.

### AD Code registration (bank–port mapping)
- **MUST for exports** of goods: shipping bills cannot be filed at a port unless your bank's 14-digit AD code is registered against your IEC **for that port**. Export proceeds, EDPMS and IGST refunds are all linked to it.
- **Imports**: the AD bank is linked through the BE and IDPMS. Many brokers register the AD code for imports too; check the port's practice.
- Steps: get the AD code letter from your bank, register it online on ICEGATE for each port (or ICD/airport) you use, and wait for customs to approve.

### RCMC (Registration-cum-Membership Certificate)
- **CONDITIONAL**: required to **claim FTP benefits** (authorisations, many incentives) and for EPC services. Issued by the relevant Export Promotion Council, Commodity Board, FIEO (multi-product) or APEDA/MPEDA, now through the DGFT common digital platform.
- Validity and fees vary by council `[VOLATILE]`.

### LUT (Letter of Undertaking) for GST
- **CONDITIONAL**: needed if you want to **export without paying IGST** (the alternative is to pay IGST and claim a refund). Filed on the GST portal (Form GST RFD-11), **once per financial year**.

### Product-specific licences
- **CONDITIONAL**: depends on the product. Examples: FSSAI import licence (food), BIS/CRS (QCO items), WPC ETA (wireless), CDSCO (drugs, devices, cosmetics), EPR (electronics, batteries, plastic packaging), APEDA/MPEDA (agri/marine exports), PESO (explosives, gas cylinders). → PRODUCT_COMPLIANCE.md

## 3. Dependency graph

```
PAN ─┬─> Entity (Co/LLP) ─> Current a/c (AD bank) ─┐
     └─> GSTIN ───────────────────────────────────┤
                                                  ├─> IEC ─> ICEGATE ─> AD code @ port ─> first SB/BE
                                     Udyam (opt) ─┘      └─> RCMC (if FTP benefits)
GSTIN ─> LUT (if exporting without IGST; renew each FY). A LUT does NOT need an RCMC.
The IEC itself needs only PAN + bank details. GSTIN and Udyam are not prerequisites for it; they are drawn feeding in because a trading business normally has them by then.
Product licences run in parallel, and must be in hand BEFORE the goods arrive or are shipped.
```

## 4. Statutory vs common practice

| Item | Statutory? | Comment |
|---|---|---|
| IEC | Yes (with notified exemptions) | |
| Current account at an AD bank | Routing through an AD bank is statutory (FEMA); the specific bank is your choice | |
| GSTIN | Statutory when the s.22/s.24 trigger applies | Practically needed for ITC |
| Customs broker | Not mandatory; self-filing is allowed | Almost everyone uses one |
| RCMC | Only for FTP benefits | |
| Udyam | No | Useful |
| ECGC cover | No | Risk tool |
| Freight forwarder | No | Practical |
