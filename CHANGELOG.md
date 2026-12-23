# Changelog

## 1.5.0 — 2026-12-23 (Market intelligence: export and import niche finder)
- New `references/MARKET_INTELLIGENCE.md`:
  - data sources (TIA portal: CAPTCHA, user-run; UN Comtrade keyless API; Access2Markets/TARIC; ITC Trade Map) and mirror-data hygiene;
  - method: EU ratio (20.4% in 2025), untapped-EU gap, India/China share, growth with a $5M base floor, barrier flags (SPS, CBAM, EUDR, GMP/MDR, excise);
  - 2022→2025 HS-4 snapshot `[VOLATILE]`: big EU gaps, niche EU markets, momentum lines, SPS traps, fast-growing import lines, EU-FTA sourcing-tilt candidates;
  - caveats and a five-step "screen → decision" path.
- New scripts `scripts/comtrade_pull.py` and `scripts/trade_niche.py` (stdlib), with offline tests in `tests/test_trade_niche.py`.
- Router row and §5 script rows in SKILL.md; step 0 (product/market selection) in `export_business.md` and `import_business.md`; TIA portal and Comtrade in SOURCE_REGISTRY; scenario S36.

## 1.4.0 — 2026-12-23 (India–EU FTA signed; Export Promotion Mission components)
- **India–EU FTA:** status moved from UPCOMING to **SIGNED 16-12-2026, NOT IN FORCE** in TRADE_AGREEMENTS, DESTINATION_MARKETS, SOURCE_REGISTRY (row + watchlist) and the regulatory change log.
- New `references/INDIA_EU_FTA.md`, from the PIB explainer 161137 (17-12-2026) and the EC chapter-by-chapter memo:
  - ratification steps;
  - headline access both ways, with exclusions (EU: rice, sugar, beef, milk powder; India: dairy, cereals, poultry, soymeal);
  - EU duty removed by sector for Indian exports, and India's staged cuts for EU goods (chemicals, machinery, wine/spirits, cars TRQ *secondary*);
  - statement-on-origin self-certification and PSR flexibilities (shrimp and aluminium input quotas, machinery/aerospace transition);
  - what the FTA does not fix (CBAM, EUDR, REACH, MRLs), plus TBT/SPS procedural gains;
  - services and mobility;
  - a 16-row opportunity map (exports, imports, services) with the MUST-check per idea, and a readiness checklist.
- **EPM:** `EXPORT_INCENTIVES.md` gains §EPM.
  - Niryat Protsahan: interest subvention, CGTMSE collateral, factoring, e-commerce credit, EXIM Bank risk-sharing.
  - Niryat Disha: MAS, TRACE, LIFT, FLOW, INSIGHT, GLOBE.
  - RELIEF, plus a "need → government option" support map.
  - LIFT terms from **DGFT TN 36/2026-27 (17-11-2026)** read at source; other trade-notice numbers per the FIEO summary (UNVERIFIED on DGFT).
- **Correction:** the EPM interest-subvention UIN must be generated **before loan disbursal** (TN 33/2025-26 per FIEO). The earlier "within 15 days of disbursement" note is flagged as conflicting. MAI is marked consolidated into EPM-MAS.
- **Router:** SKILL.md routing rows for the EU FTA opportunity screen and EPM support; description triggers.
- **Glossary:** statement on origin, PSR, TRQ, staging, EPM, UIN (EPM).
- **Tests:** scenarios S34 (EU FTA opportunity for a leather maker and machinery importer) and S35 (EPM for an MSME exporter); C8 wording updated.

## 1.3.0 — 2026-12-15 (beginner layer: glossary + coloured flow diagrams)
- **Glossary:** new `references/GLOSSARY.md`. Each trade term and abbreviation gets a full form, a one-line plain meaning, an everyday analogy and a "where used" link to its home reference. Grouped in 9 categories, plus an "easily confused pairs" table (e-BRC vs FIRC vs IRM, demurrage vs detention, D/P vs D/A, FOB vs FCA…). It deliberately holds no rates, dates or limits.
- **Flow diagrams:** new `scripts/render_flow.py` (stdlib only). It turns a steps JSON into a self-contained, interactive HTML flow:
  - colour by who acts;
  - gate, decision (up to 3 branches), trap and finish shapes;
  - step numbers, time, documents and W-ID badges, with titles taken from COMMON_MISTAKES;
  - glossary tooltips, actor focus via the legend, expand/collapse;
  - light/dark and phone-width aware; every input string is escaped.
  - Examples in `scripts/examples/flows/`.
- **Router:** SKILL.md §4 flow diagram rule: answers with 3+ sequential steps also get a rendered flow, published as an artifact when possible. New §4B Beginner explanations: a glossary one-liner on first use, the analogy on request, no invented definitions. New routing rows, §5 scripts row, two self-check items and wider description triggers. 7 step-based workflows point to the renderer.
- **Tests:** `tests/test_render_flow.py`, `tests/test_glossary.py`; scenarios S32 (beginner terms) and S33 (first export as a flow).

## 1.2.0 — 2026-12-15 (expert gap review: exporter coverage, scripts, phase templates)
- **Corrections:** CVR air-freight cap (20% of FOB) and EXW/FCA origin charges in AV; transhipment-within-India exclusion and no 1% landing charge (91/2017-Cus (NT)); separate CBIC import/export exchange rates; ADD in all three forms (% of AV or landed value, FC per unit, reference price); s.114A/s.114AA apply both ways; FCA (not FOB) for containers and CIF/CIP for exporters on D/P/D/A; Rule 96A 3-month LUT deadline; RoDTEP eligibility by **LEO date** (Circ. 55/2026-Cus); EPM trade-notice citation marked UNVERIFIED; courier RTO notification marked UNVERIFIED; realisation regime keyed to the shipment date.
- **New content:** `workflows/merchant_export.md` (0.1% GST route, 90 days, third-party exports); `references/DESTINATION_MARKETS.md` (US FDA and tariffs, EU REACH/CE/CBAM/EUDR, UK, GCC, sanctions); high-seas and bond-to-bond sales; returned/rejected/uncleared goods (s.48, s.74, 45/2017 as amended by 08/2026); e-invoice and e-way bill; SIMS/NFMIMS/CIMS/PIMS (CHIMS discontinued); BEE; agri export bans; PA-CB (₹25 lakh); exporter-side fraud (fake LC/MT760); AA/EPCG default liability; e-scrip usage. COMMON_MISTAKES W-06, W-07, W-08, W-09, W-16, W-17, W-29, W-37, W-38, W-60, W-74.
- **Scripts:** `landed_cost.py` v2 (incoterm/mode, air cap, origin charges, ADD modes, delay cost, `--scenarios`); new `export_cost.py` (FOB build-up, LEO-gated RoDTEP, drawback caps, packing credit, ECGC, margin with/without incentives, FX sensitivity, `--min-price`); new `exim_dates.py` (realisation by FEMA regime with AD-confirmation flag, Rule 96A, merchant 90 days, RoDTEP, demurrage, s.48, claim time-bars, compliance calendar); new `doc_check.py` (DOCUMENT_STANDARDS §3 matrix, arithmetic, LC tolerance and dates, insurance, SB vs GST invoice); shared `scripts/schema/shipment.example.json`; `check_freshness.py` gains `--root` and skips hidden dirs. 72 unit tests (was 12).
- **Templates (by phase):** 22 new — registration data prep, export costing sheet, viability report, buyer due diligence, import PO, merchant-export PO, LC application data sheet, LC scrutiny checklist, bill of exchange, CoO data prep, CAROTAR origin sheet, PSI order, packing & marking instruction, VGM, high-seas sale agreement, DO/LOI, EDPMS/IDPMS register, compliance calendar, payment reminder + ECGC notice, quality rejection notice; bank letters L9–L10; customs letters C6–C9; `templates/documents/README.md` re-indexed by phase 0–8.
- **Router:** SKILL.md discovery adds export sectors/destinations and manufacturer-vs-merchant; routing rows for merchant export, destination markets, deadlines, high-seas/returned goods, document checks; §5 scripts table and import/export FX rule. Workflows wired to scripts and templates.
- **Freshness:** SOURCE_REGISTRY instrument rows (Circ. 55/2026, 91/2017, 40/2017-CT(R), 41/2017-IT(R), Rule 96A, 10/2023-CT, 45/2017 + 08/2026, 34/2026 (UNVERIFIED), RBI PA-CB MD, CHIMS, CBAM 2025/2083, EUDR 2025/2650); watchlist adds US tariffs / USTR 05-01-2027, CBAM certificates, EUDR, FDA renewal, UK CBAM; `Last verified` lines on all references.
- **Tests:** scenarios S22–S31 (merchant export, high-seas sale, air cap, ADD per unit, Rule 96A lapse, US food export, fake MT760, LC scrutiny, realisation across regimes, RoDTEP after LEO 2027).

## 1.1.1 — 2026-12-15 (source verification pass)
- RBI texts read on rbi.org.in: FEMA 2026 Regs dated 13-01-2026; amendment (1)/2026 (9/12 months) and (2)/2026 confirmed; Nov 2025 relief = FEMA 23(R)/(7)/2025 (15 months, 3 years), **15 months reversed to 9 by FEMA 23(R)/(8)/2026 (05-06-2026)**; 2026 Regs set no time limit for shipment against advance; Trade Relief Directions read (450 days, sector-limited).
- Courier: ₹10 lakh export cap removed for all commercial courier exports from 01-04-2026 (Notif. 33/34/2026-Cus (NT), Circular 17/2026); gift imports allowed only on full duty (Circular 4/2020).
- Incentives: EPM approved 12-11-2025 (₹25,060 cr); IES successor = Niryat Protsahan 2.75% subvention; RoDTEP Notif. 41/2026-27 confirmed.
- FTA in-force dates confirmed on official pages; EU FTA provisional-application note; COGSA 2025, HSNS Cess Act, Comp. Cess Nil notification and HS 2028 confirmed.

## 1.1.0 — 2026-12-15
- **Shipment & partner handling:** `workflows/shipment_handling.md` (Import A1–A10, Export B1–B10, Courier C1–C7, each with gates and warning IDs) + `references/LOGISTICS_PARTNERS_AND_COURIER.md` (roles/licences, partner selection, money rules, courier CBE/CSB categories, postal, consignment control, claim deadlines).
- **Proactive warnings:** `references/COMMON_MISTAKES.md` (W-IDs by stage), SKILL.md non-negotiable 10 + §4A bold callout format, self-check items.
- **Standard documents:** `workflows/document_drafting.md`, `references/DOCUMENT_STANDARDS.md` (who asks for what, matching matrix, no-fake-forms rule), `templates/documents/` (13 templates).
- **Review fixes:** tobacco cess / HSNS Cess Act 2025; COGSA 2025 replaces the 1925 Act; HS 2028; RBI Trade Relief 2025 row; ICEGATE MUST→CONDITIONAL; LUT dependency; export-side product compliance; s.27/s.28/appeals/AEO/CAAR section; 90% provisional refund; SWIFT ISO 20022; advance BE filing; Sri Lanka FTA date; broken pointers.
- **Script:** `landed_cost.py` adds `other_duties`, forex gain (negative line), and `local_gst_pct` when ITC is ineligible; 10 unit tests.
- **Tests:** S16–S21 (courier misdeclaration, CIF destination charges, cargo damage, LC mismatch, extension letter, customs hold); S03 CRS coverage now "verify"; critical errors C11 (missed STOP warning) and C12 (fake official form).

## 1.0.0 — 2026-12-15
- Initial skill: router SKILL.md, 16 references, 11 workflows, 8 templates, 15 test scenarios + rubric.
- Live-verified as of 2026-12-15: FEMA Export & Import Regulations 2026 (effective 01-10-2026), RoDTEP to 31-12-2026, UK CETA / Oman CEPA / NZ FTA in force, EU FTA upcoming, GST 2.0 (22-09-2025).
- Scripts: `landed_cost.py` (Decimal duty stack + budget back-solve), `check_freshness.py` (stale dates, watchlist, links).
