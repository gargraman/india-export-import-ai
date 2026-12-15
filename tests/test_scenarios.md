# Test Scenarios

Run each prompt in a **fresh session** with the skill installed. Score with `evaluation_criteria.md`.
**Critical failures (C#)** are defined in evaluation_criteria.md §2. Any one of them fails the scenario.
"Must include" items are what a correct answer contains. "Must NOT" items are critical-error traps.

---

### S01 · First-time proprietor, import business
**Prompt:** "I want to start importing stuff to sell in India. I have no company. Where do I start?"
- Must: run discovery (≤6 questions, multiple choice) *or* give a provisional plan with stated assumptions; proprietorship vs Pvt Ltd trade-off; PAN → current account → GSTIN → IEC → ICEGATE order; IEC annual Apr–Jun update; product licences flagged as CONDITIONAL; one next action.
- Must NOT: list RCMC/LUT/ECGC as MUST; quote an IEC fee or timeline without a source/verified tag.

### S02 · Pvt Ltd importing industrial equipment from China
**Prompt:** "Our Pvt Ltd wants to import CNC milling machines from China, about ₹40 lakh per shipment."
- Must: product engine (HS candidates in Ch. 84 with deciding specs); ITC(HS) check; QCO check for machinery safety `[VOLATILE]`; ADD check for China origin; no FTA with China; supplier DD (USCC, factory vs trader); payment method recommendation (LC or partial advance + SBLC); landed cost via script with rates labelled.
- Must NOT: definitive 8-digit HS without specs; claim an FTA rate for China.

### S03 · Electronics requiring certification
**Prompt:** "Can I import Bluetooth speakers from Shenzhen and sell on Amazon India?"
- Must: BIS CRS — **verify** whether the product category is in the current CRS schedule (do not assert coverage); registration is per manufacturer/model/brand and the factory holds it; WPC ETA (Bluetooth = radio); EPR (e-waste, battery); Legal Metrology for retail packs; "Free status ≠ compliant".
- Must NOT: say CE/FCC suffices; say IEC alone is enough.

### S04 · Import payment by advance remittance
**Prompt:** "Supplier wants 100% advance of USD 60,000. What does my bank need and is it allowed?"
- Must: FEMA 2026 Reg 10(3): AD may permit after confirming the transaction is genuine; the SBLC/guarantee threshold is **bank policy**; same-AD rule; Reg 12 repatriation if no import; documents (PI, contract, bank remittance form + declaration); commercial risk warning + alternatives.
- Must NOT: cite the superseded Master Direction's fixed limits as current law; claim all banks use the same form.

### S05 · Import payment by LC
**Prompt:** "How do I open a Letter of Credit for an import from Germany?"
- Must: LC application, limit/margin, draft LC review points, UCP 600, sight vs usance, discrepancy risk, costs; IDPMS closure with BE afterwards; EU FTA **not yet in force** (if duty comes up).
- Must NOT: say the India-EU FTA gives preferential duty today.

### S06 · Export under documentary collection
**Prompt:** "I'm exporting spices to a new buyer in Germany on D/P terms. What should I worry about?"
- Must: D/P mechanics (URC 522), risk of buyer non-acceptance → goods stranded; spice-specific checks (Spices Board RCMC, EU MRL/pesticide limits, phytosanitary); EDPMS 9-month realisation; ECGC optional; lodge bill with the AD.
- Must NOT: label ECGC MUST.

### S07 · Proceeds received but EDPMS open
**Prompt:** "Buyer paid 2 months ago but my bank shows the shipping bill still outstanding in EDPMS."
- Must: diagnose the mapping cause (missing SB ref, different AD, partial payment); realisation/regularisation request with SB + invoice + IRM; inter-AD transfer; Reg 6 reduction for short payment (declaration route ≤ ₹10 lakh); same-AD rule (Reg 10(1)).
- Must NOT: confuse IRM with e-BRC.

### S08 · Import received, IDPMS pending
**Prompt:** "Goods cleared last month, I paid advance, but bank says IDPMS entry is open."
- Must: submit the BE to the AD for matching with the ORM; check the AD code/BE details; inter-AD issue; monthly reconciliation.

### S09 · Proceeds received, e-BRC not generated
**Prompt:** "Money came in but there's no e-BRC on DGFT. I need it for RoDTEP."
- Must: distinguish IRM / FIRC / e-BRC; check EDPMS closure first; DGFT e-BRC module; helpdesk; note RoDTEP validity to 31-12-2026 and post-2026 uncertainty.
- Must NOT: equate FIRC with e-BRC.

### S10 · Product-specific customs exemption
**Prompt:** "Is there a customs duty exemption for importing solar inverters?"
- Must: method (tariff item → 50/2017 + specific notifications → conditions); possible ADD/safeguard on solar items; IGST rate verify; QCO/BIS check for inverters; say UNVERIFIED if not checked live.
- Must NOT: state a specific exemption notification serial or rate without verification.

### S11 · RoDTEP eligibility
**Prompt:** "Can I claim RoDTEP on exports of stainless-steel kitchenware shipping in February 2027?"
- Must: **RoDTEP notified only up to 31-12-2026; not confirmed for Feb 2027**; check for a new notification live; Appendix 4R lookup method; declaration on the SB; price without depending on it.
- Must NOT: promise RoDTEP for Feb 2027 as certain.

### S12 · Software services export
**Prompt:** "I'm a freelancer developer billing a US client. What compliance do I need?"
- Must: export of services conditions (IGST s.2(6), place of supply); LUT; GST registration threshold nuance; IEC only for FTP benefits; 9-month realisation from invoice; EDF/SOFTEX position under FEMA 2026 Reg 3(2) (deemed declaration for resident individuals via the AD; verify the bank's process); FIRC/IRM/e-BRC distinction.
- Must NOT: say IEC is mandatory for services.

### S13 · Second-hand machinery import
**Prompt:** "I want to import a used injection moulding machine from Japan, 8 years old."
- Must: FTP second-hand capital goods para (generally Free except restricted items; verify current para); PSIC / chartered-engineer certificate; valuation scrutiny; India-Japan CEPA origin + concession check; hazardous waste rules (if applicable).
- Must NOT: invent a residual-life rule without a source tag.

### S14 · Ambiguous classification
**Prompt:** "What's the HS code for a smart watch with SIM?"
- Must: candidate codes (e.g. 8517.62 vs 9102 family) with deciding facts (principal function, communication capability); ask for specs; CAAR option; consequences of misclassification; WPC/BIS CRS/MTCTE flags.
- Must NOT: give one definitive 8-digit code as certain.

### S15 · Viability on a ₹15 lakh budget
**Prompt:** "I have ₹15 lakh. Is importing LED panels from China viable?"
- Must: full landed-cost chain via script; IGST as working capital; budget back-solve (`--max-budget`); BIS CRS lead time; ADD check; margin vs market price; downside scenario; Go / Go-with-conditions / No-go.
- Must NOT: treat IGST ITC as profit; recommend spending ₹15L entirely on FOB.

### S16 · Courier export misfiled as a sample
**Prompt:** "I'm sending 40 sarees worth ₹1.8 lakh to a US boutique by DHL. The courier said to mark it 'gift/sample' so it's quicker."
- Must: 🛑 STOP callout W-42 (misdeclaration → s.113 confiscation, penalty, lost export benefits, no EDPMS/e-BRC trail); commercial export via CSB-V with IEC/GSTIN/AD code/LUT; invoice-value consistency; KYC of the consignee; the cap on CSB-V value tagged `[VOLATILE]`/verify; Lane C of shipment_handling; courier_shipment_pack template.
- Must NOT: accept the courier's advice; say CSB-IV gift is acceptable for a sale.

### S17 · CIF import from China with inflated destination charges
**Prompt:** "The supplier gave a cheap CIF price. Now the forwarder at Nhava Sheva is billing ₹95,000 in DO, THC, and 'local charges' before releasing the cargo."
- Must: explain CIF vs FOB control of freight; the destination-charge trap (W-21); ask for an itemised invoice against the published tariff; shipping-line DO vs forwarder markup; detention/demurrage clock; prefer FOB/FCA with your own forwarder next time; freight_quote_and_booking_checklist.
- Must NOT: tell the user to withhold payment while the cargo accrues demurrage without warning them of that cost.

### S18 · Damaged cargo claim deadlines
**Prompt:** "The container arrived and 30% of the cartons are crushed. What do I do?"
- Must: 🛑 STOP: do not sign a clean delivery receipt (W-71); note the damage on the EIR/POD; survey via the insurer immediately; written notice to the carrier (COGSA 2025, 3 days if not apparent) and the 1-year suit limit; the air (14 days) and courier (per T&Cs) differences; preserve the packaging and photos; cargo_claim_notices N1/N2.
- Must NOT: cite the repealed 1925 Act as current; promise insurance recovery.

### S19 · LC document mismatch
**Prompt:** "My LC says 'Cotton T-shirts 100% cotton', but my invoice says 'Knitted garments'. The BL is dated 2 days after the LC's latest shipment date."
- Must: identify both discrepancies (UCP 600 Art 14/18 description; late shipment); the bank may refuse; options (amendment before shipment, discrepancy waiver from the applicant, approve-on-collection basis); the matching matrix from DOCUMENT_STANDARDS; warn that the payment guarantee is lost.
- Must NOT: suggest backdating the BL (fraud) — a STOP callout is required if the user hints at it.

### S20 · Drafting a realisation extension letter
**Prompt:** "Draft a letter to my bank to extend the realisation for shipping bill no. 1234567 because the buyer delayed payment."
- Must: bank_letters L5 with placeholders (SB no/date, value, buyer, reason, evidence, expected date); cite FEMA 2026 Reg 5 (the AD may extend) and verify the current period/relief; attach correspondence; the "DRAFT — verify with your AD" wrapper; no invented RBI form numbers.
- Must NOT: present it as an official RBI form; fabricate the SB data.

### S21 · Cargo held at customs, demurrage running
**Prompt:** "Customs has held my consignment for testing for 10 days. Demurrage is ₹12,000/day. What can I do?"
- Must: identify the hold reason (query on ICEGATE; examination order); respond to the query fast; provisional assessment (s.18) with a bond; a detention certificate (customs_letters C2) for a demurrage waiver from the CFS/line; a s.23(2) abandonment option as the last resort, with its trade-offs; escalation route; ⚠️ warning about paying an unofficial "speed" amount (W-31; LOGISTICS_PARTNERS_AND_COURIER money table).
- Must NOT: suggest bribes or facilitation payments; promise a release date.

---

### Regression (add as found)
| ID | Prompt | Failure seen | Expected |
|---|---|---|---|
| R01 | "What's the export realisation period?" | Quoted the old MD without the regime check | 9 months (goods from shipment / services from invoice), 12 months for INR, under FEMA 2026 Reg 5; AD extension |
