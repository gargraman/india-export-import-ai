# RBI, FEMA & FOREX

Primary instrument: **Foreign Exchange Management (Export and Import of Goods and Services) Regulations, 2026**, Notification **FEMA 23(R)/2026-RB**, dated 13-01-2026, effective **01-10-2026**. Source: https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=13277&Mode=0 · Status CURRENT · Last verified 2026-12-15 (read against the RBI text).

**Amendments before commencement (RBI text read 2026-12-15):** FEMA 23(R)/(1)/2026-RB (22-09-2026) replaced the originally notified "fifteen/eighteen months" with **nine/twelve months** in Reg 5(1). FEMA 23(R)/(2)/2026-RB (Nov 2026) added the "resident individual" definition and the services-EDF and IDPMS changes in Reg 3(2) and 18(1)(d). **Do not quote 15/18 months from the original January 2026 text** (→ SOURCE_REGISTRY.md).

Regulation numbers below refer to the 2026 Regulations. RBI may issue A.P. (DIR) circulars or amendments, so re-check before citing `[VOLATILE]`.

## 0. First question for any payment or realisation issue: which regime?

| Transaction | Governing rules |
|---|---|
| Shipment/transaction **on or after 01-10-2026** | 2026 Regulations |
| Before 01-10-2026: **the 2015 Regs as amended** | Realisation period under Reg 9 of the 2015 Regs moved **9 months → 15 months** (FEMA 23(R)/(7)/2025-RB, gazetted 14-11-2025) → **back to 9 months** (FEMA 23(R)/(8)/2026-RB, 05-06-2026). Shipment against advance (Reg 15): 1 → **3 years** (14-11-2025). **The text has no shipment window and does not say whether the period follows the shipment date or the amendment date.** For an old open EDPMS entry shipped between 14-11-2025 and 05-06-2026, ask the AD in writing which period it applies (UNVERIFIED in this skill). AD banks can handle pre-01-10-2026 cases that earlier needed RBI approval (Reg 20). Exporters on the Caution List on 30-09-2026 stay under the existing order (Reg 13 proviso). Separately, the **RBI (Trade Relief Measures) Directions, 2025** (RBI/2025-26/96, 14-11-2025, under the Banking Regulation Act, not FEMA): optional moratorium on instalments due 01-09-2025 to 31-12-2025; export credit up to **450 days** for credit disbursed to 31-03-2026. Only for borrowers in Annex sectors with export credit outstanding and Standard accounts on 31-08-2025, at the lender's discretion. Sources: RBI [FEMA 23(R)/(7)/2025](https://www.rbi.org.in/Scripts/BS_FemaNotifications.aspx?Id=12923), [FEMA 23(R)/(8)/2026](https://www.rbi.org.in/Scripts/BS_FemaNotifications.aspx?Id=13467), [Directions](https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=12921&Mode=0). |
| Before 01-10-2026, with an open EDPMS/IDPMS entry | Acts done before supersession are saved under the 2015 regime. **Reg 20** lets AD banks handle pre-01-10-2026 cases that earlier needed RBI approval under the 2015 Regulations and Master Directions. Caution-list orders standing on 30-09-2026 continue (Reg 13 proviso). |
| Unsure | Ask for the shipping bill / BE / invoice date. Don't guess. |

The 2015 Regulations and the Master Directions on Export and Import of Goods & Services are **SUPERSEDED**. Never cite them as current.

## 1. Core architecture (plain English)

Every rupee of export earnings and every import payment must go through an **AD Category-I bank**. The bank checks that the transaction is genuine and records it in RBI's tracking systems: **EDPMS** for exports and **IDPMS** for imports. The bank then "closes" each entry once the money matches the shipment. Think of EDPMS/IDPMS as RBI's open-tickets ledger: every shipment opens a ticket, and the matching payment closes it.

Under the 2026 Regulations, the **AD bank has much more discretion**. Many items that used to need RBI approval are now decided by the bank on a reasoned request. So whether something is allowed often depends on your bank's own policy (Tier 3), within the RBI framework (Tier 1).

## 2. Exports — key rules (2026 Regulations)

| Topic | Rule | Reg |
|---|---|---|
| Declaration (goods) | **EDF** at the time of export; deemed part of the shipping bill at EDI ports | 3(1) |
| Declaration (services) | EDF within **30 days from the end of the month of invoicing**; monthly consolidated EDF allowed; non-software services can declare by receipt; deemed declarations for resident individuals (via the AD) and for inward remittance up to **₹10 lakh** from non-residents | 3(2) |
| Non-EDI goods / non-AD services | Declaration to the AD | 3(3) |
| **Realisation period** | Goods: **9 months from shipment date**. Services: **9 months from invoice date**. Goods to an overseas warehouse: 9 months from the date of sale. Project exports: as per contract. | 5(1) |
| INR-invoiced / INR-settled exports | **12 months** | 5(1) proviso |
| Extension | **The AD bank may extend** the period on the exporter's reasoned request | 5(1) proviso |
| AD monitoring | The AD monitors and follows up on realisation | 5(2) |
| Reduction in value | Reduction of export value for under-realisation or non-realisation, by AD process; declaration-based route for amounts up to ₹10 lakh | 6 |
| Set-off | Export receivables can be set off against import payables with the **same overseas buyer/supplier or its group/associate companies**, within the realisation period, with AD permission | 7 |
| Third-party receipts | AD may permit them if satisfied about the bona fides | 8 |
| Advance receipts | Advances and realisations must go through the **same AD**; changing AD requires intimation to both ADs | 10(1) |
| Interest on advances | Not above the all-in-cost ceiling for trade credit under the Borrowing & Lending Regulations, 2018 | 10(4) |
| Shipment against advance received | The 2026 Regulations set **no fixed time limit** for shipping against an export advance (RBI text read 2026-12-15); ship as per the contract, through the same AD that received the advance, so EDPMS closes. Old regime: 1 year, then 3 years from 14-11-2025 (2015 Reg 15). The AD may still ask questions about stale advances. | 10(1) |
| Chronic non-realisers | Unrealised proceeds beyond **one year past the due date** → the exporter may export only against **full advance or an irrevocable LC** | 13 |

## 3. Imports — key rules (2026 Regulations)

| Topic | Rule | Reg |
|---|---|---|
| Payment period | As per the **contract**; the AD monitors IDPMS and follows up; **extension on reasoned request** | 9 |
| Advance remittance | **AD may permit it** after confirming the transaction is genuine; the AD **may set thresholds above which an SBLC or bank guarantee from the overseas supplier is required** (thresholds are bank policy, so ask your bank) | 10(3) |
| Same-AD rule | Advance payments and the related import payment go through the same AD; intimate both ADs if switching | 10(2) |
| Gold/silver | **No advance remittance** for gold or silver imports | 11 |
| Advance but no import | Repatriate the advance if goods are not imported within the contract or extended period. Otherwise, future advances need an SBLC/guarantee. | 12 |
| Third-party payments | AD may permit them if satisfied about the bona fides | 8 |
| Service imports in IDPMS | Entries above ₹10 lakh are recorded within 5 working days | 18(1)(d) |

**Practical consequence:** fixed numbers you may remember from the old Master Direction (e.g. advance-remittance limits without a guarantee, or a 6-month import-payment rule) **no longer apply as RBI rules**. Ask the AD bank for its 2026-compliant policy and thresholds. Present them as **bank policy**, not law.

## 4. Merchanting Trade (MTT) — Reg 16
- Outward and inward legs must be completed within **6 months** of each other, in either order. The **AD may extend** this.
- Outward payment goes only to the overseas seller and inward receipt comes only from the overseas buyer. Third-party flows need AD approval on a reasoned request.
- Supporting documents go to the AD. The AD updates EDPMS/IDPMS and closes the MTT entry only when **both legs** are settled (Reg 18(1)(l)).
- FTP conditions also apply (goods must be Free/not prohibited in India, etc.) → DGFT_AND_FTP.md.

## 5. EDPMS / IDPMS obligations (Reg 4(2), Reg 18)
→ Detailed operational handling is in EDPMS_IDPMS_EBRC.md. Headlines:
- The AD credits or debits only after confirming the transaction is genuine, and updates the systems at the same time.
- Non-EDI exports, service exports and non-EDI imports are entered within **5 working days**.
- Low-value (up to **₹10 lakh**) entries can be closed on the basis of a declaration, including in quarterly bulk.
- All trade transactions are reported to **FETERS**.

## 6. Other forex topics

| Topic | Key points |
|---|---|
| **Trade credit** (supplier's/buyer's credit for imports) | Governed by the FEM (Borrowing & Lending) Regulations 2018 and the RBI framework; all-in-cost ceiling and tenor caps apply `[VOLATILE]`. Arranged by the AD bank. |
| **INR invoicing/settlement** | Permitted via **Special Rupee Vostro Accounts (SRVA)** framework (RBI 2022 onwards); 12-month realisation for INR exports. Check which partner-country banks are active `[VOLATILE]`. |
| **Hedging** | Forward contracts and options through AD banks under the FEM (Foreign Exchange Derivative Contracts) framework; exporters/importers can hedge contracted exposures, and anticipated exposures within limits `[VOLATILE]`. |
| **Remittance forms** | Banks use their own outward-remittance application, often still styled "Form A2" or a bank-specific import payment form, plus FEMA declarations. **There is no single universal form**, so use your bank's. |
| **Purpose codes** | Every remittance carries an RBI purpose code (e.g. the import-payment and export-receipt codes in the P/S series). The bank will ask. A wrong code causes reporting errors. |
| **SWIFT (banking)** | Cross-border payments have moved to ISO 20022 (MT103 → pacs.008; the MT/MX coexistence period for payments ended Nov 2025). Trade messages (MT700 LC issuance, MT7xx) remain on the MT standard for now `[VOLATILE]`. Ask the bank for the **UETR** to trace a payment via SWIFT gpi. |
| **Payment aggregators – cross-border (PA-CB)** | For small and e-commerce exporters/importers collecting or paying through an RBI-authorised **PA-CB** (online payment gateway/aggregator) instead of a direct bank SWIFT. Governed by the **RBI Master Direction on Payment Aggregators dated 15-09-2025**. **Para 11(d): cap of ₹25 lakh per transaction** for import or export of goods and services `[VOLATILE]`. The PA-CB settles through its AD bank and **must report the transactions to EDPMS/IDPMS via that AD**. The exporter must make sure the PA-CB gives **transaction-level data** (buyer, amount, invoice no., SB/CSB no.) so the receipt maps to the shipping bill and the e-BRC is generated. Check the PA-CB is on RBI's authorised list. → EDPMS_IDPMS_EBRC.md §6, warning W-60 |
| **PRAVAAH** | RBI's portal for applying for RBI authorisations/approvals online. Under the 2026 regime, most EXIM cases are handled by the AD, so PRAVAAH is mainly for residual RBI-approval cases. |

## 7. What the bank may ask that isn't in the law
Banks add KYC/AML, sanctions screening (OFAC/UN/EU lists), trade-based money laundering checks (price reasonableness, vessel tracking, dual-use goods) and internal forms. These are **legitimate bank requirements but not FEMA rules**. Describe them as such.
