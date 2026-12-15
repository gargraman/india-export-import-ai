# LOGISTICS PARTNERS, COURIER & POSTAL

*Last verified: 2026-12-15 (skill-wide source pass). Facts tagged `[VOLATILE]` must still be re-checked live before quoting.*

How to choose, contract, pay and supervise the people who physically move and clear your goods. Incoterms and modes → SHIPPING_AND_LOGISTICS.md. Mistake catalogue (warning IDs `W-xx`) → COMMON_MISTAKES.md. Document formats → templates/documents/.

---

## 1. Who does what (and who can hurt you)

| Partner | What they actually do | Licence / registration to verify | Where they can hurt you |
|---|---|---|---|
| **Customs Broker (CB / "CHA")** | Files BE/SB on ICEGATE, attends examination, liaises with customs | CBLR 2018 licence from CBIC. Check the licence number on the CBIC/ICEGATE CB list; the CB must do **KYC on you** (CBLR Reg 10(n)) | Wrong HS/value declared in **your** name (you remain liable), padded "customs expenses", handling duty cash (W-31) |
| **Freight forwarder / NVOCC** | Books space with carriers, consolidates LCL, issues **House B/L (HBL)**, coordinates origin/destination agents | Multimodal Transport Operator (MTO) registration with DG Shipping if issuing their own B/L; FIATA/industry membership is a plus, not a licence | Unregistered HBL issuer, holding the B/L for disputed dues (lien), hidden destination charges (W-21) |
| **Shipping line / airline** | Carriage; issues the **Master B/L (MBL) / MAWB**; owns containers | — | Detention on containers, container deposit refund delays |
| **CFS / ICD / port terminal (custodian)** | Stores cargo, de-stuffs, hosts customs examination | Customs-approved custodian (Handling of Cargo in Customs Areas Regulations 2009) | Ground rent / demurrage after the free period |
| **Express courier (authorised courier)** | Door-to-door express; files the **courier BE/SB** electronically on its own system under the Courier Regulations 2010 | **Authorised Courier registration** with customs (lifetime validity since a 2021 amendment) | Clears under the wrong category, files without your IEC/AD code (W-41), limited liability |
| **India Post (DNK / foreign post office)** | Postal export, especially e-commerce, via **Dak Ghar Niryat Kendra**; Postal Bill of Export | — | Slow for B2B; limited tracking/claims |
| **Surveyor / inspection agency** | Pre-shipment inspection, damage survey, PSIC for used goods | Accreditation as notified where required (e.g. PSIC agencies) | A weak survey makes an insurance claim fail |
| **Transporter (inland)** | Port/ICD ↔ warehouse | GST-registered; e-way bill compliance | Damage/pilferage; e-way bill lapses |

> 💡 For a first shipment, use **one forwarder that is also a licensed CB** (or a tightly paired CB). Fewer hand-offs mean fewer gaps, but you still have to check every declaration yourself.

---

## 2. Selecting a partner (checklist)

1. **Licence check**: CB licence number; MTO registration if they issue HBLs; courier is an authorised courier at the relevant port.
2. **References**: two current clients in your product category, especially for regulated goods (BIS/WPC/FSSAI) where the CB's experience matters.
3. **All-inclusive written quote** (see the template `templates/documents/freight_quote_and_booking_checklist.md`): every origin, freight and destination charge itemised, **validity date**, **free days** (port/CFS + container), currency, GST, and who pays which local charges.
4. **Service-level terms**: filing timelines (e.g. BE filed before arrival), examination attendance, document turnaround, escalation contact.
5. **Liability and insurance**: what they're liable for; whether cargo insurance is yours (it should be per the Incoterm).
6. **Payment terms**: credit vs advance; invoices in your entity name with GSTIN so you can claim ITC; no cash.
7. **Agreement**: a short service agreement or a signed rate confirmation plus your standard terms. Include a clause that **no declaration is filed without your written approval of the checklist**.

---

## 3. Money with logistics partners

| Payment | Paid to | How it should be paid | Proof to keep |
|---|---|---|---|
| **Customs duty / IGST** | Government | **ICEGATE e-payment from the importer's own bank account** (or a CB-initiated e-payment you can verify on ICEGATE) | ICEGATE e-challan / duty-paid BE |
| Ocean/air freight (if you're the payer) | Forwarder / line | Bank transfer against a GST invoice in your name | Invoice + freight certificate |
| Destination local charges (DO, THC, BL fee, seal, cleaning) | Line / forwarder | Bank transfer against itemised invoices | Itemised invoice |
| CFS / port charges | Custodian | Usually paid through the CB or online on the CFS portal | CFS invoice |
| Container deposit (imports) | Shipping line | Refundable deposit or cheque | Receipt; **follow up the refund once the empty is returned** |
| CB agency fee + reimbursements | CB | Against an invoice with **receipts for every reimbursement** | Original third-party receipts |
| Courier charges | Courier | Account billing; duty-and-taxes-paid (DTP) invoices for imports | Courier invoice + courier BE copy |

> ⚠️ **WARNING: "Duty in cash" requests.** Customs duty is paid electronically. If a broker asks for cash or a personal transfer "for duty", stop. **Pay through ICEGATE and keep the challan.** Cash payments with no challan are a known way money goes missing, and they leave no audit trail for your ITC claim.

> ⚠️ **WARNING: Never pay "speed money" or unofficial charges.** Offering or paying a bribe to customs officers is a criminal offence under the Prevention of Corruption Act. If someone demands one, escalate through the CBIC grievance channels, the jurisdictional Commissioner, or the vigilance wing.

**GST on logistics services:** freight forwarding, CB and courier fees generally carry GST. Specific exemptions and rates for international freight have changed several times `[VOLATILE]`, so confirm the rate on the invoice with your CA.

---

## 4. Express courier: when to use it and the rules

### 4.1 When it fits
- Samples, prototypes, documents, urgent spares, small high-value B2B consignments, and e-commerce exports.
- **Not** suitable for: restricted or licensed goods, regulated products needing an FSSAI/PQ/drug clearance (couriers often refuse them), dangerous goods without DG acceptance, or consignments where you need full export benefits that the courier route doesn't support `[VOLATILE]`.

### 4.2 Courier import categories (Courier Regulations 2010, as amended) `[VOLATILE]`

| Form | Category | Key condition (verify current values) |
|---|---|---|
| CBE-XI | Documents | No commercial value |
| CBE-XII | Gifts and samples | Samples: free-of-charge commercial samples **up to ₹10,000**. Gifts: the ₹10,000 gift exemption is **overridden by DGFT Notification 35/2015-20 (Dec 2019) and CBIC Circular 4/2020**, which restrict gift imports by courier/post (exceptions: life-saving drugs, rakhi). Gifts may still be imported **on payment of full applicable duty** (the ₹5,000 gift exemption is denied). Same rule in FTP 2023 para 2.26. Source: [CBIC Circular 4/2020-Customs, 21-01-2020](https://courier.cbic.gov.in/ECCS/advisory/2020/Circular-No-04-2020.pdf) (verified 2026-12-15) |
| CBE-XIII | Low-value dutiable consignments | Invoice value **up to ₹1 lakh** (Reg 3(1)(ga), verified 2026-12-15). Form D has IEC fields; whether IEC is required for every CBE-XIII (e.g. individuals) is **UNVERIFIED as a blanket rule**: ask the courier |
| CBE-XIV | Other dutiable consignments | Above CBE-XIII limits/conditions. Many couriers hand these over for **regular BE clearance** through a CB. |

### 4.3 Courier export categories `[VOLATILE]`
- **CSB-V** (Form HA): **commercial exports involving foreign exchange**, i.e. the route for B2B and e-commerce courier exports. It carries your IEC, GSTIN, AD code, invoice details and, where allowed, LUT/IGST status.
- **Value cap: removed from 01-04-2026** for all commercial courier exports, not only e-commerce (CBIC Circular 17/2026-Customs dt 31-03-2026; Notif. 33/2026-Cus (NT) amending the 2010 Regs and Notif. 34/2026-Cus (NT) amending the 1998 Clearance Regs). The earlier limit was ₹10 lakh. A **15-day Return-to-Origin (RTO)** rule was also introduced: it has been credited to Notif. 33/2026 (Reg 5(6)), but the source check points to **Notif. 34/2026-Cus (NT)** (with an order of 31-03-2026) as the instrument for return-to-origin of uncleared goods. **UNVERIFIED: confirm which instrument (33/2026 or 34/2026-Cus (NT)) carries the RTO rule against the gazette text on egazette.gov.in / cbic.gov.in.** The value-cap removal itself was verified 2026-12-15 against the PIB-hosted notification PDFs. → CUSTOMS_AND_TARIFF.md §11. High-value consignments are still subject to normal risk-based checks and export-benefit conditions.
- Other CSB categories cover documents, gifts/samples and non-commercial goods. **A commercial sale wrongly filed as a "gift" or "sample"** means no EDPMS entry, no proof of export for GST, a FEMA realisation problem and misdeclaration exposure (W-42).

### 4.4 What you must give the courier (exports and imports)
- **KYC**: entity PAN, GSTIN, IEC, address proof, authorised-signatory ID. Couriers are required to do KYC on consignors and consignees.
- **Authority letter** allowing the courier to file the CBE/CSB in your name (template: `templates/documents/courier_shipment_pack.md`).
- **Commercial invoice + packing list** (proper format, with HS, value, currency, origin).
- For exports: AD code registered for the courier terminal/port `[VOLATILE]`, plus LUT details or IGST-paid status.
- DG declaration / MSDS if there are any batteries, liquids, powders, magnets or perfumes.

> 🛑 **STOP: Don't ship commercial goods in a personal name or as a "gift" to avoid paperwork.** That is misdeclaration under the Customs Act (s.111 confiscation for imports, s.113 for exports; penalties s.112 imports, s.114 exports). For exports, it also leaves the shipment without an EDPMS or GST export record.

---

## 5. Postal exports (DNK / India Post)
- Suited to small e-commerce B2C exports. The **Postal Bill of Export (PBE)** is filed electronically through the post office/DNK.
- It supports IEC, GSTIN and export-benefit flows for eligible categories `[VOLATILE]`.
- Weight, value and country limits vary, so check India Post's international service rules.

---

## 6. Supervising the consignment (control points)

| Stage | What to control | Evidence |
|---|---|---|
| Before booking | Incoterm, named place, who pays which charge, free days, cut-offs | Signed rate confirmation |
| Cargo readiness | Packing, marking, labelling, ISPM-15 pallets, DG check, photos | Photos, PL, pre-shipment inspection report |
| Stuffing (FCL) | Supervised stuffing, seal number recorded, **VGM declared (SOLAS)** for exports | Stuffing photos, seal no., VGM certificate |
| Departure | B/L draft checked **before** issue; on-board date; original B/L custody | Approved B/L draft, B/L copy |
| In transit | Tracking (B/L/container/AWB); pre-alert with documents; **file the BE in advance** | Pre-alert email, BE acknowledgment |
| Arrival / clearance | IGM status, BE assessment, duty challan, examination attendance, OOC | ICEGATE status, challan, OOC copy |
| Delivery | Seal intact and matching, outer condition, **note any damage on the delivery receipt before signing**, survey if damaged | EIR/delivery note with remarks, photos, survey report |
| Close-out | Empty container returned (refund deposit), all invoices reconciled, BE to bank (IDPMS) / SB realisation (EDPMS) | Reconciliation sheet |

---

## 7. Claims (loss, damage, delay)

| Mode | Legal regime (India) | Notice deadline | Suit/claim time bar |
|---|---|---|---|
| Sea | **Carriage of Goods by Sea Act 2025** (Act 19 of 2025, Hague-Visby based; repealed the 1925 Act; assent 08-08-2025; repeal in s.12(1); in force 10-09-2025 per India Code (S.O. 4082(E), secondary)). Schedule Art. III r.6 verified against the Gazette text | Written notice **at removal**, or **within 3 days** if the damage isn't apparent | **1 year** from delivery (extendable by agreement); an Indian proviso lets the court allow up to **3 more months** |
| Air (international) | Carriage by Air Act 1972 (Montreal Convention applied) | Damage: **within 14 days** of receipt. Delay: **within 21 days** | 2 years |
| Courier | Courier's terms (contract) | Usually very short (days); read the T&Cs | Per contract; **liability often capped per kg or per shipment unless declared value/insurance was purchased** |
| Insurance (cargo policy) | Policy terms (ICC A/B/C) | Immediate intimation; survey before taking delivery where possible | Per policy |

Carrier liability is limited per package or per kg, so **cargo insurance is your real protection**. Notice templates: `templates/documents/cargo_claim_notices.md`.
