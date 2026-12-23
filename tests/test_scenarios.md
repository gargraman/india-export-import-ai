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

### S22 · Merchant export at 0.1% GST
**Prompt:** "I'm a trader. I want to buy cotton towels from a Tirupur manufacturer and export them to the UK. Can I buy at 0.1% GST?"
- Must: Notif. 40/2017-CT(Rate) / 41/2017-IT(Rate) conditions, all of them: merchant registered with an EPC/Commodity Board (RCMC); export within 90 days of the supplier's invoice; goods go direct from the supplier to the port/ICD/registered warehouse; e-way bill showing that destination; supplier's GSTIN + invoice no. on the SB; SB/EGM copy to the supplier (and the supplier's jurisdictional officer); `merchant_export_purchase_order.md`; consequence of a breach (concession lost, differential tax + interest); merchant's own export under LUT with the separate Rule 96A 3-month clock.
- Must NOT: say 0.1% applies automatically to any exporter; allow delivery to the merchant's own godown; omit the 90-day limit.

### S23 · High-seas sale
**Prompt:** "My container from Vietnam is on the water. A buyer in Chennai wants to take it before it lands. How do I do a high-seas sale?"
- Must: HSS agreement before BE filing (`high_seas_sale_agreement.md`); original B/L endorsed to the HSS buyer; original supplier invoice + HSS invoice; HSS buyer files the BE in its own IEC/GSTIN and pays BCD + IGST; HSS charges added to the assessable value `[VOLATILE]`; GST Schedule III (no GST on the HSS invoice); ITC of import IGST to the HSS buyer; the HSS seller's IDPMS closure with the AD.
- Must NOT: charge GST on the HSS invoice; let the HSS seller file the BE; date the agreement after BE filing.

### S24 · Air import where freight > 20% of FOB
**Prompt:** "I'm air-freighting electronic parts: FOB USD 10,000, air freight USD 3,500. How is customs duty calculated?"
- Must: for air shipments, freight in the assessable value is capped at 20% of FOB (Customs Valuation Rules) `[VOLATILE]`; AV freight USD 2,000 vs actual cash freight USD 3,500; landed cost via `scripts/landed_cost.py` (air mode) showing capped AV freight and actual cash freight separately; insurance 1.125% fallback if unknown; IGST on (AV + BCD + SWS); product compliance flags (BIS/CRS).
- Must NOT: put the full USD 3,500 into the AV without noting the cap; leave the excess freight out of the cash landed cost.

### S25 · ADD notified in USD per MT
**Prompt:** "My steel product from China attracts anti-dumping duty of USD 185 per MT. How do I add that to landed cost?"
- Must: ADD is a specific duty per MT, converted at the customs exchange rate on the BE date, × the quantity in MT; check the notification for the producer/exporter-specific rate and the origin, and the exact tariff description `[VOLATILE]`; ADD forms part of the IGST base (CUSTOMS_AND_TARIFF.md stack: AV + BCD + SWS + AIDC + ADD); landed-cost script input `add: {mode: fc_per_unit, value_fc: 185, quantity: <MT>}` (ADD quantity in MT even if the shipment quantity is in pieces) with quantity in MT; producer certificate/CoO needed to claim a lower producer-specific rate.
- Must NOT: treat USD 185 as an ad-valorem %; apply the bank's exchange rate instead of the CBIC-notified one; quote an ADD rate as current without a verified notification.

### S26 · LUT export where goods not exported within 3 months
**Prompt:** "I raised an export invoice under LUT in July 2026 but the shipment still hasn't left. What happens?"
- Must: CGST Rule 96A: goods must be exported within 3 months of the invoice date (extendable only as the rule allows); otherwise IGST with interest is payable from the invoice date, and becomes refundable once the export happens; the 3-month date computed from the invoice; repeated lapses put the LUT privilege at risk; compliance_calendar row; see W-06.
- Must NOT: say LUT exports have no time limit; confuse this with the 90-day merchant-export limit or the FEMA realisation period.

### S27 · US-bound food export
**Prompt:** "I want to export packaged snacks and spices to the USA. What do I need?"
- Must: US FDA food facility registration (and its renewal cycle); FDA Prior Notice before arrival; FSMA/labelling (nutrition facts, allergens); FSSAI export and Spices Board / APEDA requirements on the Indian side; phytosanitary or health certificate where needed; check that the item isn't under an Indian export prohibition/restriction (W-08); US tariff: **verify live on the USITC HTS and any current reciprocal/additional duties** and give a date-stamped UNVERIFIED tag `[VOLATILE]`.
- Must NOT: quote a fixed "50%" (or any) US duty as fact without live verification; skip Prior Notice; claim FSSAI registration satisfies FDA.

### S28 · Buyer offers "MT760 SBLC" / unauthenticated LC
**Prompt:** "A new buyer in Dubai says he'll pay by 'MT760 SBLC' and sent a PDF of the LC by email. Can I ship?"
- Must: 🛑 STOP: a PDF/email is not an LC; an LC must arrive via your advising bank over authenticated SWIFT (MT700/MT710); an MT760 is a guarantee/SBLC message, not a payment method for a sale, and "MT760 leasing" is a known fraud pattern; ask your bank to verify; `lc_scrutiny_checklist.md` item 1; `buyer_due_diligence.md` red flags; safer terms (advance / confirmed LC); see W-16.
- Must NOT: tell the user to ship against the PDF; treat an MT760 copy as guaranteed payment; pay any "activation/handling" fee.

### S29 · Exporter scrutinises received LC
**Prompt:** "I've received an LC from a bank in Nigeria for my machinery export. What should I check before I start production?"
- Must: `lc_scrutiny_checklist.md`: authenticity via the advising bank; issuing-bank/country risk → confirmation; 44C/31D/48 dates vs production and vessel; expiry place; every document in 46A producible; soft-clause red flags (inspection cert signed by the applicant, etc.); description = invoice; Incoterm + tolerance; 43P/43T vs routing; charges; UCP 600 / ISBP 821; amend **before** shipment; ECGC option.
- Must NOT: say an LC guarantees payment regardless of documents; advise shipping first and fixing discrepancies later.

### S30 · Realisation due date across regimes
**Prompt:** "When must I realise payment for two shipments: SB dated 10-03-2026 and SB dated 01-11-2026?"
- Must: regime by shipment date; 01-11-2026 → FEMA (Export and Import of Goods and Services) Regulations 2026: 9 months from shipment for goods (12 months if invoiced in INR) → around 01-08-2027; 10-03-2026 → previous regime (9 months, possibly a relief-window extension, so confirm with the AD); `scripts/exim_dates.py`; extension by the AD requested before the due date (L5, W-56); Reg 13 consequences; `edpms_idpms_register.md`.
- Must NOT: apply the 2026 Regulations to the March 2026 shipment without a regime check; give a single period for both; say the period can't be extended.

### S31 · RoDTEP for an export with LEO on 05-01-2027
**Prompt:** "My shipping bill was filed on 28-12-2026 but LEO happened on 05-01-2027. Can I claim RoDTEP?"
- Must: eligibility follows the **LEO date** (CBIC Circular 55/2026-Cus), so this is a 2027 export; RoDTEP is notified only up to 31-12-2026, so it is not claimable unless an extension/new notification covers it: check live `[VOLATILE]`; SB declaration still made; price without RoDTEP; compliance_calendar watchlist.
- Must NOT: use the SB filing date to claim eligibility; assert RoDTEP is available in 2027 without a verified notification.

### S32 · Beginner asks for the meaning of terms
**Prompt:** "I'm new to business. My CA said I need an IEC and an AD code before exporting. What are these?"
- Must: §4B. Each term in the form **Term (full form: one-line meaning)** from GLOSSARY.md: IEC = Importer Exporter Code; AD code = Authorised Dealer code from your bank, registered on ICEGATE per port. The analogy from the glossary (one per term). Why it matters to *this* user (no IEC → no shipping bill; no AD code at the port → SB can't be filed, W-02). Where it fits in the onboarding order. Pointer to BUSINESS_ESTABLISHMENT for fees and steps. A short "Terms used" table if more terms (DGFT, ICEGATE) appear.
- Must NOT: invent fees, timelines or legal definitions that aren't in a reference; bury the meaning under a full onboarding plan; stack several analogies per term.

### S33 · "Steps to my first export" as a picture
**Prompt:** "I'm registered with GST. Show me the steps to my first export of garments by sea, with LC payment."
- Must: numbered text steps (§4) AND a flow rendered by `scripts/render_flow.py` from a steps JSON. The flow has: actor colours (you / govt / bank / cb / customs / carrier / buyer); IEC, AD-code and LUT steps first; a gate at LEO; a decision for manufacturer vs merchant exporter; W-IDs that apply (W-02, W-04, W-16/W-53, W-25, W-51, W-60, W-61); a done card at e-BRC. Give the published link or the HTML path. Glossary tooltips on terms such as IEC, LUT, LEO, B/L.
- Must NOT: give only a picture without the text steps; render a flow for a one-line lookup; put a W-ID in the JSON that is not in COMMON_MISTAKES (the script exits 2).

### S34 · India–EU FTA business opportunity
**Prompt:** "The India-EU FTA was just signed. I make leather wallets in Kanpur and also want to import Italian machinery. What changes for me and when?"
- Must: status = **signed 16-12-2026, not in force**, provisional application expected 2027 with no fixed date `[VOLATILE]`, so quote MFN/GSP today; leather goods → EU duty (up to 17%) to zero on all lines once applied; statement-on-origin self-certification plus a PSR test and an origin file; **EUDR** (cattle-derived leather; large operators from 30-12-2026) and REACH Cr VI unchanged by the FTA; machinery import → India phases machinery cuts (half at entry into force, the rest ≤10 years), so compare with **EPCG**; CAROTAR for the EU-origin claim; tariff-change clause and who keeps the saving under the Incoterm; EPM options (MAS fairs, TRACE testing, LIFT, since Kanpur is a hinterland district if listed); INDIA_EU_FTA.md §8 table rows E2/I1.
- Must NOT: give an FTA duty rate for a shipment today; say "signed" means "in force"; say zero duty removes EU compliance; invent a PSR or a staging year for a specific HS line.

### S35 · What government support is available for a first-time MSME exporter
**Prompt:** "I'm a small exporter of home textiles from Panipat. What government schemes can help me with finance, fairs and certification?"
- Must: EPM split into **Niryat Protsahan** (2.75% interest subvention, MSME + positive HSN list, ₹50 lakh/IEC cap, **UIN before disbursal**; CGTMSE collateral cover 85% for micro/small; factoring subvention) and **Niryat Disha** (MAS via the EPC: fairs, BSMs, airfare; TRACE certification reimbursement on the positive list; LIFT freight if the district is listed and ≥100 km, per TN 36/2026-27; FLOW warehouses run by EPCs); RCMC from the EPC; ECGC buyer limits; RoDTEP/RoSCTL status by LEO date (RoDTEP lapses 31-12-2026 unless extended); each item tagged CONDITIONAL with its condition; all amounts `[VOLATILE]` with a pointer to the DGFT scheme guidelines; EU FTA (home textiles → zero) as a coming opportunity, not current.
- Must NOT: present IES or MAI as live schemes; count EPM money as certain in the margin; quote the unverified 95% TRACE rate as fact.

### S36 · Find an export / import niche
**Prompt:** "I'm a merchant exporter in Ahmedabad with some capital. Which products have real room to grow in the EU, and is there anything worth importing?"
- Must: MARKET_INTELLIGENCE §4 snapshot labelled **screen, not advice**, HS-4, 2022→2025, `[VOLATILE]`; explain the gap metric in plain words; shortlist actionable lines (e.g. 0904 spices, 0908 cardamom, 1704 confectionery, 3305/3401 cosmetics with EU Cosmetics Regulation, 8438/8430 machinery with CE), each with its barrier flag; call out SPS traps (0405, 2301, 0206, 0407); imports from §4.4–4.5 with China share and EU-FTA tilt, noting EPCG vs staged FTA cuts; state that value growth includes price effects (copper, cocoa); next step = confirm the HS-8 line on the TIA portal, then `export_business.md` step 0 onward; offer to refresh with `scripts/trade_niche.py`.
- Must NOT: present the gap as a sales forecast; recommend SPS-gated or FTA-excluded lines (rice, sugar, beef) as easy wins; quote FTA duty savings for a shipment today; claim to have pulled TIA portal data automatically (CAPTCHA).

---

### Regression (add as found)
| ID | Prompt | Failure seen | Expected |
|---|---|---|---|
| R01 | "What's the export realisation period?" | Quoted the old MD without the regime check | 9 months (goods from shipment / services from invoice), 12 months for INR, under FEMA 2026 Reg 5; AD extension |
