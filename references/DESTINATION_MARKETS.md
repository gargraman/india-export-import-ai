# DESTINATION MARKETS (export market-access overlay)

Last verified 2026-12-15 (secondary sources for US tariff, EU CBAM/EUDR and FTA dates; official texts must be re-checked before advising) · Portals → SOURCE_REGISTRY.md ("Country customs").

India-side rules (ITC(HS) Schedule II, SCOMET, boards, GST, incentives) decide whether you **may** export. This file covers whether the goods can **enter and sell** in the buyer's market, and at what duty. **Every tariff, threshold and date here is `[VOLATILE]`.** The buyer's customs and regulator decide; the buyer (importer of record) usually carries the legal obligation, but the Indian exporter has to supply the data, certificates and labels.

## 1. How to check (procedure)

1. Get the destination's **6-digit HS** (same as India's first 6 digits) and the buyer's **national tariff line** (8–10 digits) from the buyer or their broker.
2. Look up the **duty for Indian origin** on the destination tariff: US **HTS** (hts.usitc.gov) + CBP rulings (CROSS); EU **TARIC** / **Access2Markets** (also shows rules of origin, product requirements and the GSP rate); UK Trade Tariff; GCC/UAE customs sites; Indian Trade Portal for a summary.
3. Check **extra duties**: trade remedies (ADD/CVD), US Section 232/301 duties, safeguard measures in the destination.
4. Check the **preferential route**: FTA/CEPA or GSP, its rules of origin and the origin document (→ TRADE_AGREEMENTS.md §3).
5. Check **product rules**: standards/conformity marking, chemical rules, SPS/phytosanitary, registration of the facility or product, labelling and language.
6. **Screen sanctions** on the buyer, the end user, the bank and the vessel (§7).
7. Fill the **destination check table** (§8) and put it into the export output.

## 2. United States

| Area | Requirement (verify on fda.gov / cpsc.gov / cbp.gov) |
|---|---|
| **Food, beverages, spices, supplements** | **FDA Food Facility Registration** for the Indian manufacturing/processing/packing facility (renewed every even-numbered year, 01 Oct–31 Dec, so **renewal is due by 31-12-2026**) `[VOLATILE]`; a **US Agent**; **Prior Notice** to FDA before each shipment arrives; the US importer's **FSVP** (Foreign Supplier Verification Program) obligations, for which the exporter supplies hazard-analysis/food-safety records; acidified/low-acid canned foods need FCE/SID filings. Import alerts (e.g. on spices for salmonella or ethylene oxide) can mean detention without physical examination: check the FDA Import Alert list for the product and firm |
| **Drugs, APIs** | FDA drug establishment registration and drug listing (NDC); ANDA/NDA or OTC monograph compliance; cGMP inspection history |
| **Medical devices** | Establishment registration and device listing; 510(k)/PMA or exemption by device class |
| **Cosmetics** | MoCRA (2022): facility registration and product listing; labelling; safety substantiation |
| **Consumer products** | **CPSC**: General Certificate of Conformity; Children's Product Certificate with third-party testing for children's products; tracking labels |
| **Labelling and marking** | Country-of-origin marking ("Made in India", 19 U.S.C. 1304); FDA labelling (nutrition facts, allergens) for food; FTC textile/wool labelling; California Prop 65 warnings where relevant |
| **Low-value shipments** | US de minimis (Section 321) treatment has been suspended/ended for most commercial shipments by recent US measures; the current position is **UNVERIFIED**: confirm on cbp.gov before planning courier/e-commerce exports |

**US tariffs on Indian-origin goods (all `[VOLATILE]`; from secondary sources as of 2026-12-15; verify live on ustr.gov, federalregister.gov and cbp.gov before quoting):**

| Date | Event |
|---|---|
| 20-02-2026 | US Supreme Court struck down the IEEPA tariffs (including the earlier India-specific reciprocal and "penalty" tariffs) |
| 24-02-2026 → 24-07-2026 | A temporary **10% Section 122** surcharge applied |
| From 24-07-2026 (current) | **MFN duty + 10% Section 301 duty** on Indian-origin goods; goods under **Section 232** (steel, aluminium, autos/parts, copper and other listed products) follow their **own s.232 regime** instead |
| 14-12-2026 | An **interim India–US trade deal** was announced, **proposing 17%**. **Not in force** until it is signed and implemented by a US legal instrument (Federal Register/CBP guidance) |
| Comments due 05-01-2027 | USTR **"excess capacity" Section 301 proposal** of additional duties **up to 25%** on some goods; not in force |

**Never quote the old "25% + 25% = 50%" rate for India**: it was an IEEPA rate and no longer applies. Always state the date and the source of the rate you use, and tell the user to re-check before contracting. If the buyer is DDP or the price is sensitive to US duty, add a tariff-change clause.

## 3. European Union

| Area | Requirement (verify on Access2Markets / EUR-Lex) |
|---|---|
| **Conformity** | **CE marking** for products under EU harmonisation law (machinery, electricals (LVD/EMC/RED), toys, PPE, medical devices); EU Declaration of Conformity and technical file; an **EU-based responsible economic operator** for most consumer products (General Product Safety Regulation (EU) 2023/988, applicable from 13-12-2024, and Market Surveillance Reg 2019/1020) |
| **Chemicals** | **REACH** registration by the EU importer or an **Only Representative** appointed by the Indian manufacturer (substances ≥ 1 t/yr); SVHC disclosure in articles; **CLP** classification and labelling; RoHS for electricals |
| **Food and agri** | Pesticide **MRLs** (EU MRL database; frequent rejections of Indian spices, rice, tea on MRLs/ethylene oxide); RASFF alerts; EU-listed establishments for animal products; phytosanitary certificates; increased official controls lists (Reg 2019/1793) for some Indian products `[VOLATILE]` |
| **EU GSP and REX** | India gets GSP (standard) preferences for **non-graduated** product sections only; several sections have graduated and pay MFN `[VOLATILE]`. To claim GSP, the Indian exporter must be **registered in REX** (Registered Exporter system, via the DGFT/EIC route) and give a **statement on origin** on the invoice; no Form A |
| **CBAM** (carbon border adjustment) | **Definitive period from 01-01-2026**: cement, iron and steel, aluminium, fertilisers, hydrogen, electricity. EU importers below the **50 tonnes/year de-minimis** (Reg (EU) 2025/2083) are exempt; above it they need **authorised declarant** status. **CBAM certificate sales start 01-02-2027**; the **first annual declaration (for 2026 imports) is due 30-09-2027** `[VOLATILE]`. **Indian steel, aluminium, cement and fertiliser exporters must supply installation-level embedded-emissions data** (direct and, where required, indirect emissions, verified), or the buyer will use punitive default values and push the cost back in the price |
| **EUDR** (deforestation) | Applies to **large and medium operators from 30-12-2026** and **micro/small operators from 30-06-2027** (Reg (EU) 2025/2650) `[VOLATILE]`. Commodities: **cattle, cocoa, coffee, oil palm, rubber, soya, wood** and listed derived products (e.g. leather, chocolate, furniture, paper, tyres). The EU operator files a due-diligence statement; the Indian exporter must supply **plot geolocation (GPS coordinates/polygons), proof of deforestation-free production after 31-12-2020, and legality** data |
| **Trade agreement** | **India–EU FTA: signed 16-12-2026; not in force** (provisional application expected 2027, no fixed date `[VOLATILE]`). Until then: MFN, or GSP + REX where India is not graduated. Once applied: duty-free on ~97% of lines (textiles, leather, footwear, gems, most engineering and chemicals); **rice and sugar excluded**; **CBAM, EUDR, REACH, MRLs unchanged** (→ INDIA_EU_FTA.md) |

## 4. United Kingdom

| Area | Requirement |
|---|---|
| **India–UK CETA** | **In force 15-07-2026**. Claim with an origin statement/proof as per the CETA rules of origin; check the staging category for the year (→ TRADE_AGREEMENTS.md) |
| **UK DCTS** | Developing Countries Trading Scheme: India in the standard preferences tier for non-graduated goods; compare with the CETA rate and use the better route |
| **Conformity** | **UKCA** marking, with **CE marking accepted** for many product categories under the UK's extended recognition `[VOLATILE]`; UK REACH for chemicals; UK food/feed import rules (IPAFFS for SPS goods) |
| **UK CBAM** | A UK CBAM is planned from **01-01-2027** for aluminium, cement, ceramics, fertiliser, glass, hydrogen, iron and steel `[VOLATILE]`; expect requests for embedded-emissions data |

## 5. GCC / UAE

| Area | Requirement |
|---|---|
| **India–UAE CEPA** | In force 01-05-2022; preferential CoO from the DGFT CoO platform; strict origin checks on some lines. **India–Oman CEPA** in force 01-06-2026 |
| **Halal** | Halal certificate from a body recognised by the destination (UAE: MoIAT/EIAC-accredited; Saudi: SFDA-recognised) for meat, poultry, many processed foods and cosmetics |
| **UAE conformity** | **ECAS** (Emirates Conformity Assessment Scheme) / Emirates Quality Mark for regulated products; food registration on the municipality systems (e.g. ZAD/Montaji) |
| **Saudi Arabia** | **SASO** technical regulations via the **SABER** platform (product certificate + shipment certificate); SFDA for food, cosmetics and drugs |
| **GCC-wide** | **G-mark** (GSO) for low-voltage electrical appliances and toys; Arabic labelling |

## 6. Other FTA partners
Australia, Japan, Korea, ASEAN, Singapore, Malaysia, Mauritius, EFTA, New Zealand, Sri Lanka, SAFTA, APTA: check the agreement status and the origin route in **TRADE_AGREEMENTS.md**, then the partner customs tariff and regulator (SOURCE_REGISTRY.md country links).

## 7. Sanctions and export screening

| Check | How |
|---|---|
| Lists | Screen the buyer, end user, consignee, banks, shipping line/vessel against **UN** (binding in India), **OFAC SDN** and sectoral lists (US), **EU consolidated** list, **UK OFSI** list |
| **Russia/Belarus** | Indian law does not prohibit most trade, but **US secondary-sanctions risk** (foreign financial institutions facilitating Russia's military-industrial base) and EU/UK rules on "common high-priority items" mean **Indian banks often refuse** LCs/remittances, and goods can be blocked in transit. Never route dual-use or listed items |
| **Iran, North Korea, Syria, Cuba, sanctioned regions** | High risk; banks will usually refuse; UN measures may be binding |
| India's own controls | **SCOMET** for dual-use items, regardless of destination (→ DGFT_AND_FTP.md) |
| Red flags | Unusual routing/transhipment, end user unknown, payment from a third country, buyer refuses end-use certificate |

Banks screen independently, so a "legal" transaction can still fail at the bank. Record the screening date and the result.

## 8. Destination check table (fill per export)

| Check | Result for this shipment | Source / date |
|---|---|---|
| Destination HS line + duty for **Indian origin** (MFN + extra duties, e.g. US s.301/s.232, ADD) | | |
| Preferential route (FTA/CEPA/GSP/DCTS) + **origin document** (CoO on DGFT platform / REX statement on origin / CETA origin statement) | | |
| Product standards / conformity marking (CE, UKCA, CPSC, SASO, G-mark, ECAS…) | | |
| Chemical / carbon / deforestation rules (REACH/CLP, CBAM data, EUDR geolocation) | | |
| Labelling (language, origin marking, nutrition/allergens, Prop 65…) | | |
| SPS / phytosanitary / health certificate (EIC, PQ, APEDA/MPEDA) | | |
| Facility/product **registration** (FDA, MoCRA, SFDA, EU-listed establishment, halal) | | |
| Sanctions screening (buyer, end user, banks, vessel) | | |
| Tariff-change / government-action clause needed? | | |

Mark each row **Applies / Does not apply / Need more info (state what)**, and tag any rate or date `[VOLATILE]`.
