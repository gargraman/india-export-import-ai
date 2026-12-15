# BANKING DOCUMENTATION

*Last verified: 2026-12-15 (skill-wide source pass). Facts tagged `[VOLATILE]` must still be re-checked live before quoting.*

**Golden rule:** the lists below cover typical requirements. Each bank publishes its own forms and SOPs (Tier 3). When the user names a bank, fetch that bank's official EXIM/trade-services page or customer guide and build a bank-specific checklist with `templates/bank_document_checklist.md`. Never claim the forms are identical across banks.

Status key: **M** = mandatory (law or near-universal requirement) · **C** = conditional (state the condition) · **O** = optional.

## 1. Business account opening (current account + AD services)

| Document | Who issues | Status | Notes |
|---|---|---|---|
| Bank's account opening form + mandate | Bank | M | Format varies by bank |
| Entity PAN | Income Tax Dept | M | |
| Constitution proof: Certificate of Incorporation + MoA/AoA (Co); LLP agreement + incorporation cert (LLP); partnership deed + registration certificate if registered (firm); for a proprietorship, two proofs of business existence (e.g. GST cert, Udyam, shop & establishment licence) | MCA / State / various | M | Proprietorship proofs are per RBI KYC Directions, bank-specific list |
| Board resolution (Co) / partners' authority letter (firm/LLP) authorising signatories | Entity | M | Must specify operation mode |
| KYC of authorised signatories, directors/partners and beneficial owners | Individuals | M | RBI KYC Master Direction; BO threshold per PMLA rules `[VOLATILE]` |
| Beneficial ownership declaration | Entity | M (for non-individuals) | |
| Registered office address proof | Entity | M | Utility bill/rent agreement + NOC |
| GST certificate | GSTN | C | If registered |
| IEC | DGFT | C | Needed to activate EXIM/AD services; can be added after the account is opened |
| FATCA/CRS self-certification | Entity | M | |
| Udyam certificate | MSME | O | Helps with MSME lending |

## 2. Import transaction documents

| Document | Issued by | Submitted to | When | Status | If missing |
|---|---|---|---|---|---|
| Proforma invoice / quotation | Supplier | Bank (advance), you | Before order/advance | M for advance remittance | Bank won't release the advance |
| Purchase order / import contract | Importer | Bank | Advance/LC | C (bank-dependent; strongly advised) | Weak dispute position |
| Outward remittance application (often "Form A2" or bank's import payment form) + FEMA declaration | Bank format, signed by importer | AD bank | Each remittance | M | No remittance |
| Commercial invoice | Supplier | Customs, bank | Shipment/payment | M | Customs and bank will reject |
| Packing list | Supplier | Customs | Shipment | M | Examination delays |
| Bill of Lading / Air Waybill | Carrier | Bank (LC/collection), customs | Shipment | M | Can't take delivery (B/L is a title document) |
| **Bill of Entry** | Customs (filed by CB) | Bank (to close IDPMS) | After clearance | M | IDPMS stays open |
| Insurance policy/certificate | Insurer | Bank (CIF/LC), you | Shipment | C (depends on Incoterm/LC terms) | Uninsured risk |
| Certificate of Origin | Exporter's chamber/authority | Customs | For FTA claims; for ADD (origin-specific) | C | Lose FTA rate; ADD may apply |
| Import licence / authorisation | DGFT or regulator | Customs | Restricted items / regulated products | C | Goods detained/confiscated |
| Bill of exchange | Supplier/drawer | Bank | D/P, D/A, usance LC | C | |
| SBLC / advance payment guarantee from supplier's bank | Supplier's bank | Your AD | Advance above bank threshold, or bank requirement (Reg 10(3)/12) | C | AD may refuse the advance |
| Form 15CA/15CB | Importer / CA | Bank / IT portal | Where tax rules require it for the remittance purpose `[VOLATILE]` | C | |

## 3. Export transaction documents

| Document | Issued by | Submitted to | Status | Notes |
|---|---|---|---|---|
| Export order / contract / buyer PO | Buyer/exporter | Bank (packing credit), you | C (advised) | Basis for packing credit and disputes |
| Commercial invoice | Exporter | Customs, buyer, bank | M | Must match the SB and GSTR-1 |
| Packing list | Exporter | Customs | M | |
| **Shipping Bill** (contains EDF at EDI ports) | Customs (CB files) | — | M | Opens EDPMS |
| Transport document (B/L, AWB) | Carrier | Bank (collection/LC), buyer | M | |
| Bill lodgement / collection instruction | Bank format | AD bank | C (for D/P, D/A, LC) | Called "export bill lodgement" |
| Bill of exchange | Exporter | Bank | C (collection/LC) | |
| Certificate of Origin (preferential or non-preferential) | EPC/chamber/designated agency via the DGFT CoO platform | Buyer | C (buyer's FTA claim or customs) | |
| LUT acknowledgment | GSTN | Your records/CB | C (export without IGST) | |
| e-BRC | DGFT system | Your records | M once realised, as proof for incentives/refund | Not the same as IRM/FIRC |
| SOFTEX form | Exporter → STPI/SEZ for certification | AD | C: software exports in non-physical form `[VOLATILE]` (check post-2026 EDF rules for services, Reg 3(2)) | |
| ECGC policy | ECGC | Bank (as collateral support) | O | Credit-risk cover |
| Inspection/phytosanitary/health cert | EIC/PQ/APEDA etc. | Buyer/foreign customs | C (product/market) | |

## 4. Trade-finance documents → TRADE_FINANCE.md

## 5. How to build a bank-specific checklist
1. Ask: which bank? Which branch type (trade-finance hub, or a regular branch routing to a CPC)?
2. Search the bank's official site for its "trade services", "export/import forms" or "forex forms" page (Tier 3).
3. Fill `templates/bank_document_checklist.md` with that bank's form names. Mark anything you couldn't find on the official site as **"confirm with RM"**.
4. Separate **FEMA-required** rows from **bank-policy** rows.
