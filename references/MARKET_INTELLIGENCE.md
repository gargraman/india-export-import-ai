# MARKET INTELLIGENCE: finding export and import niches from trade data

*Last verified: 2026-12-23.* This file covers **product and market selection** ("what should I export or import, and to or from where?"). It does not cover compliance or pricing. Once a candidate passes this screen, hand it to `workflows/export_business.md` or `workflows/import_business.md`.

The snapshot in §4 is a **screen, not advice**. It shows HS-4 (4-digit) headings, 2022 → 2025, in USD million, from UN Comtrade. The figures are `[VOLATILE]`: re-run the scripts (§3) before quoting a number for a live decision.

---

## 1. Data sources (which one, when)

| Source | What it gives | Access | Use for |
|---|---|---|---|
| **Trade Intelligence & Analytics (TIA) portal**, Dept of Commerce: https://trade-analytics.commerce.gov.in/public/de?pg=de | DGCI&S India exports/imports by HS-8, country, **port**, month | Free, but **every query needs a CAPTCHA**. The skill cannot pull it automatically: the user runs the query and exports a CSV/Excel | Final check on the **exact HS-8 line**, the port (which ICD/port your competitors ship from), and monthly seasonality |
| **UN Comtrade** public API: https://comtradeapi.un.org/ | Annual/monthly trade for any reporter and partner, HS-2/4/6, value and weight | Keyless preview: **1 period per call, ≤500 rows**. `scripts/comtrade_pull.py` handles batching and caching | First-pass screen across all HS-4 lines; **mirror data** (what the EU or US reports importing from India) |
| **EU Access2Markets / TARIC**: https://trade.ec.europa.eu/access-to-markets/ | EU tariff for Indian origin, rules of origin, requirements by product; Eurostat statistics | Free | Duty and barrier check for an EU shortlist (INDIA_EU_FTA §3, §6) |
| **ITC Trade Map**: https://www.trademap.org/ | Market-by-market import data, competitor countries, unit values | Free registration (developing-country users) | Unit-value (price-point) comparison; non-EU markets |
| **DGCI&S / commerce ministry monthly press release** | Monthly headline exports/imports by commodity group | Free | Trend check only (too coarse for niche picking) |

> Data hygiene: India's own figures (DGCI&S) and the partner's mirror figures differ because of FOB vs CIF valuation, timing, re-exports via hubs (Netherlands/Belgium for the EU, UAE/Singapore for Asia), and HS classification. Use one side consistently in a comparison, and name it.

---

## 2. Method (what the metrics mean)

Analogy: the screen looks for products where India is **already a proven cook** (big global exports) but the EU **diner is barely eating India's dish** (low India share of EU imports), in a **restaurant that is getting busier** (EU imports growing).

| Metric | Definition | Read it as |
|---|---|---|
| **EU ratio** | EU imports from India ÷ India's exports to the world, all HS-4 lines except fuels, ores, bullion, rough diamonds, aircraft, ships and arms. **20.4% in 2025** | India's "normal" EU share across its exports |
| **Untapped EU gap** | max(0, India→World × EU ratio − EU imports from India) | Extra sales if this product reached the EU at India's normal share. A **ranking signal, not a forecast** |
| **India share of EU** | EU imports from India ÷ EU imports from the world | Headroom: under 5% leaves room to grow; over 25% is already well penetrated |
| **China share** | China's share of EU imports (export side) or of India's imports (import side) | Export side: China is the price benchmark you must beat. Import side: concentration risk, and room for an EU-FTA substitute |
| **Growth** | Latest ÷ base − 1, shown **only when the base year is ≥ $5M**, so tiny bases don't produce absurd percentages | Value growth includes **price effects** (copper, cocoa, aluminium) |
| **Barrier flag** | SPS (animal products), CBAM (steel, aluminium, fertiliser, cement, hydrogen), EUDR (coffee, cocoa, rubber, wood, paper, leather, palm, soy), excise (tobacco), EU GMP/MDR (pharma, devices) | **Zero duty does not mean easy access.** See DESTINATION_MARKETS §3 and INDIA_EU_FTA §6 |

**Excluded from the screen:** fuels and ores (ch. 25–27), bullion and rough diamonds, aircraft/ships/arms, big-ticket OEM goods (cars, trucks, turbines, chips), and the lines excluded from the India–EU FTA (rice, wheat, sugar, beef, poultry, milk powder, bananas, ethanol). A merchant exporter cannot realistically enter these lines.

---

## 3. Re-run the screen (scripts)

```bash
# 1. Pull (stdlib only, keyless; cached in ~/.cache/comtrade). Seven files, two years:
python3 scripts/comtrade_pull.py --reporter 699 --partner 0   --flow X --periods 2022,2025 --level 4 --out DATA/in_x_world.csv
python3 scripts/comtrade_pull.py --reporter 699 --partner 0   --flow M --periods 2022,2025 --level 4 --out DATA/in_m_world.csv
python3 scripts/comtrade_pull.py --reporter 699 --partner 156 --flow M --periods 2022,2025 --level 4 --out DATA/in_m_china.csv
python3 scripts/comtrade_pull.py --reporter 97  --partner 0   --flow M --periods 2022,2025 --level 4 --out DATA/eu_m_world.csv
python3 scripts/comtrade_pull.py --reporter 97  --partner 699 --flow M --periods 2022,2025 --level 4 --out DATA/eu_m_india.csv
python3 scripts/comtrade_pull.py --reporter 97  --partner 156 --flow M --periods 2022,2025 --level 4 --out DATA/eu_m_china.csv
python3 scripts/comtrade_pull.py --reporter 97  --partner 699 --flow X --periods 2022,2025 --level 4 --out DATA/eu_x_india.csv
# 2. HS descriptions: https://comtradeapi.un.org/files/v1/app/reference/HS.json → DATA/HS.json
# 3. Score:
python3 scripts/trade_niche.py --dir DATA --base 2022 --latest 2025 --hs-ref DATA/HS.json --out report.md --csv metrics.csv
```

Reporter codes: 699 India, 97 EU-27 (extra-EU trade), 156 China, 842 USA, 784 UAE, 826 UK, 0 World. To target another market, swap 97 for that code. The script's section labels say "EU", but the arithmetic is the same. The latest year may be provisional; Comtrade revises it.

---

## 4. Snapshot findings (2022 → 2025, HS-4, USD M) `[VOLATILE]`

### 4.1 Exports: big "untapped EU" gaps (India proven globally, under-sold to the EU)

| HS4 | Product | India→World | EU imports (growth) | India share of EU | China share of EU | Gap | Barrier / note |
|---|---|---|---|---|---|---|---|
| 7113 | Gold/silver jewellery | 13,697 | 8,496 (+24%) | 7.5% | 8% | 2,154 | Hallmarking and buyer audits; FTA duty cut (INDIA_EU_FTA §3) |
| 3004 | Medicaments (dosage form) | 22,636 | 60,045 (+15%) | 4.2% | 7% | 2,056 | **EU GMP + marketing authorisation**: a long road, not a merchant play |
| 3808 | Agrochemical formulations | 4,120 | 2,166 (0%) | 4.7% | 11% | 738 | EU active-substance approval (Reg. 1107/2009) and REACH |
| 8711 | Two-wheelers | 3,736 | 6,295 (+8%) | 3.4% | 37% | 549 | EU type approval; beat China on price and quality |
| 0306 | Shrimp / crustaceans | 5,108 | 4,853 (−3%) | 14.0% | 3% | 361 | **SPS**: EU-listed plant, residue testing; FTA TRQ for some lines |
| 6304 | Home furnishings | 1,792 | 562 (−19%) | 16.5% | 51% | 272 | Textiles PSR (origin of fabric); FTA zero duty narrows the gap with Bangladesh |
| 0904 | Pepper / chilli / capsicum | 1,418 | 822 (+30%) | 5.8% | 25% | 241 | EU **MRL / aflatoxin** controls (high rejection risk); APEDA/Spices Board |
| 7308 | Steel structures | 1,820 | 6,974 (+34%) | 2.2% | 39% | 220 | **CBAM** reporting: the importer needs your embedded-emissions data |
| 5208 | Cotton fabrics | 1,257 | 726 (−34%) | 6.7% | 26% | 207 | Shrinking EU demand; PSR |
| 0713 | Pulses (dried) | 998 | 1,258 (+3%) | 1.9% | 7% | 180 | MRL / phytosanitary certificate; India also imports pulses (domestic price policy) |
| 7408 | Copper wire | 806 | 1,121 (+24%) | **0.3%** | 2% | 161 | Value includes the copper price; quality certification (EN/IEC) |

*Reading it:* 7113 and 3004 are large because India's base is large. **For a new or small trader, the actionable lines are 0904, 7408, 6304 and 7308** (if you can supply CBAM data).

### 4.2 Exports: niche EU markets ($100M–2B, growing ≥10%, India share <5%, India's exports growing)

| HS4 | Product | India→World (growth) | EU imports (growth) | India share | China share | Why it is interesting |
|---|---|---|---|---|---|---|
| 7408 | Copper wire | 806 (+364%) | 1,121 (+24%) | 0.3% | 2% | India's capacity is new; the EU buys almost nothing from India yet |
| 0908 | Cardamom, nutmeg, mace | 419 (+129%) | 111 (+18%) | 4.6% | 0% | Spice-origin strength; Guatemala is the competitor (cardamom) |
| 8402 | Steam boilers | 249 (+35%) | 196 (+59%) | 0.3% | 48% | Engineering goods; "China+1" for EU buyers; PED (pressure equipment) CE marking |
| 1704 | Sugar confectionery | 274 (+59%) | 920 (+45%) | 1.4% | 14% | Fast-growing EU demand; EU labelling and additive rules |
| 1106 | Pulse flours (besan etc.) | 206 (+22%) | 111 (+49%) | 3.2% | 2% | Gluten-free / plant-protein trend; MRL testing |
| 8430 | Earthmoving / piling machinery | 197 (+57%) | 865 (+35%) | 0.5% | 34% | Machinery Directive CE; India's construction-equipment base is growing |
| 8438 | Food-processing machinery | 277 (+30%) | 1,103 (+19%) | 2.3% | 21% | Indian SME engineering fit; CE and hygiene design |
| 3305 | Hair preparations | 212 (+23%) | 1,269 (+29%) | 1.0% | 6% | Ayurvedic/natural positioning; **EU Cosmetics Regulation** (CPNP notification, EU Responsible Person) |
| 3401 | Soap | 165 (+20%) | 1,106 (+28%) | 0.5% | 13% | Same cosmetics rules; private-label opportunity |
| 8455 | Rolling mills and rolls | 217 (+4%) | 407 (+19%) | 2.5% | 49% | Capital goods; long sales cycle |

**SPS traps (look like niches, aren't, for now):** 0405 butter/ghee, 2301 fish/meat meal, 0206 offal and 0407 eggs show strong EU demand but near-zero India share. **EU listing of the establishment or country is the real gate**, and the FTA does not change it. Check the EU's list of approved establishments before planning these. 2403 tobacco is excise-controlled.

### 4.3 Exports: momentum (EU imports from India up ≥50%, ≥$30M now, ≥$10M base)

| HS4 | Product | EU from India (growth) | India share of EU | Signal |
|---|---|---|---|---|
| 2933 | Nitrogen heterocyclics (pharma intermediates) | 8,029 (+318%) | 18.9% | APIs and intermediates are the breakout; REACH registration needed |
| 8501 | Electric motors and generators | 538 (+242%) | 5.0% | Engineering export scale-up; ecodesign (IE efficiency class) |
| 8537 | Control panels / switchboards | 226 (+124%) | 1.9% | Electrical-equipment cluster |
| 8535 | HV switchgear | 109 (+131%) | 8.3% | Same cluster; LVD/CE |
| 3824 | Chemical preparations n.e.c. | 228 (+150%) | 4.7% | REACH |
| 2803 | Carbon black | 160 (+137%) | 24.0% | Already a strong share |
| 2941 | Antibiotics | 155 (+158%) | 7.0% | GMP / CEP |
| 9021 | Orthopaedic appliances / implants | 109 (+164%) | 0.7% | **EU MDR** certification |
| 7605 | Aluminium wire | 70 (+168%) | 6.0% | **CBAM** (aluminium) |
| 8607 | Railway parts | 60 (+168%) | 3.8% | Rail certification (TSI) |
| 5305 | Coir fibre | 74 (+140%) | 64.5% | India dominates; value-add (coir products, growing media) |
| 8518 | Loudspeakers / microphones | 49 (+260%) | 0.6% | Electronics PLI spill-over; RoHS/WEEE |

Momentum means **Indian peers are already winning EU orders**: buyers are open, and the cluster (supplier base, testing labs) exists. Join a rising line rather than pioneer a cold one.

### 4.4 Imports: fast-growing mid-size Indian import lines ($20–600M, ≥40% growth)

| HS4 | Product | India imports (growth) | China share | EU share | Note |
|---|---|---|---|---|---|
| 8417 | Industrial furnaces / ovens | 528 (+215%) | 53% | 18% | Capex boom (steel, battery, solar); EPCG route for your own plant |
| 8535 | HV switchgear | 361 (+224%) | 54% | 33% | Grid and renewables build-out; BIS/CEA approvals |
| 1804 | Cocoa butter | 404 (+315%) | 0% | 0% | **Mostly the cocoa price spike**, not volume; FSSAI |
| 7207 | Semi-finished steel | 501 (+264%) | 1% | 0% | Watch safeguard/anti-dumping duty actions (CUSTOMS_AND_TARIFF) |
| 7605 | Aluminium wire | 297 (+955%) | 5% | 2% | India also exports 597: a two-way trade arbitrage; QCO/BIS |
| 7613 | Aluminium gas cylinders | 208 (+718%) | 2% | 6% | PESO approval |
| 8485 | 3D printers (additive manufacturing) | 51 (+392%) | 35% | 37% | Small, fast-growing; distributor/service model |
| 9508 | Amusement rides | 32 (+384%) | 42% | 38% | Project-based; safety certification |
| 4809 | Carbon / transfer paper | 53 (+539%) | 87% | 1% | China-concentrated; possible ADD exposure |
| 8110 | Antimony | 61 (+296%) | 24% | 0% | China export-control risk on antimony: secure alternate supply |

### 4.5 Imports: EU-FTA sourcing-tilt candidates (India imports ≥$150M, EU already 10–45%, China ≥25%)

When India's tariff cut applies (it is **staged**: check the line's category in INDIA_EU_FTA §4), EU supply gets cheaper relative to China. These are candidates for an **importer or distributor of EU machinery and components**, and for buyers de-risking from China.

| HS4 | Product | India imports (growth) | China share | EU share |
|---|---|---|---|---|
| 8504 | Transformers, converters, inductors | 4,088 (+46%) | 63% | 13% |
| 8479 | Machinery with individual functions n.e.c. | 3,847 (+78%) | 44% | 24% |
| 8536 | Low-voltage switching / protection | 3,416 (+48%) | 39% | 22% |
| 8414 | Pumps, compressors, fans | 3,125 (+31%) | 52% | 20% |
| 8483 | Transmission shafts, gears, bearings housings | 2,290 (+34%) | 53% | 26% |
| 8477 | Plastics / rubber machinery | 1,915 (+41%) | 42% | 29% |
| 8501 | Electric motors | 1,782 (+36%) | 56% | 16% |
| 8482 | Ball / roller bearings | 1,524 (+16%) | 49% | 26% |
| 8428 | Lifting / handling machinery | 1,132 (+137%) | 63% | 18% |
| 8446 | Looms | 1,032 (+52%) | 74% | 14% |
| 8708 | Auto parts | 6,800 (+26%) | 26% | 14% |
| 2933 | Nitrogen heterocyclics | 2,350 (−13%) | 77% | 12% |

**EPCG beats the FTA during staging.** If the machinery is for your own export production, EPCG (zero duty against an export obligation, EXPORT_INCENTIVES) may be cheaper than the staged FTA rate. Run `scripts/landed_cost.py` both ways.

---

## 5. Caveats (state these whenever you quote §4)

1. **Value ≠ volume.** Growth in copper, aluminium, cocoa and precious-metal lines is largely price. Check `net_kg` in the pull for volume.
2. **HS-4 is coarse.** A heading mixes very different products (3004 covers every medicine). Confirm the HS-8 line on the TIA portal and the HS-10 line in TARIC.
3. **Mirror and timing gaps.** EU figures are extra-EU trade; goods landing in Rotterdam may be counted against the Netherlands, then moved inside the EU. The latest year may be provisional.
4. **The gap is a ranking signal, not a forecast.** Some products are under-sold to the EU for a structural reason (SPS listing, standards, a dominant competitor, freight).
5. **FTA not in force.** Today all EU trade happens at MFN/GSP rates (INDIA_EU_FTA §1). Never price an FTA preference into a current deal.

---

## 6. From screen to decision (the next five checks)

1. **Pick two or three lines** where you have a supplier or manufacturing edge. Confirm the HS-8 code (HS_CLASSIFICATION) and its trade history on the TIA portal (port, monthly trend, unit value).
2. **Market access:** the destination's duty for Indian origin (Access2Markets/TARIC, INDIA_EU_FTA §3), standards and SPS (DESTINATION_MARKETS §8), and Indian export policy (ITC(HS) Schedule II, `workflows/export_business.md` step 2).
3. **Price-point test:** compare your FOB with the competitor's unit value (Trade Map, or value ÷ kg from the Comtrade pull). Then run `scripts/export_cost.py` or `scripts/landed_cost.py`.
4. **Viability:** BUSINESS_VIABILITY (working capital, MOQ, payment terms). Support available: EPM market-access and credit schemes (EXPORT_INCENTIVES, EPM section).
5. **Buyer discovery:** EPC/board directories, trade fairs (EPM TRACE support), and buyer due diligence (`templates/buyer_due_diligence.md`).
