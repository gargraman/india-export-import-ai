# SOURCE REGISTRY

The single list of authoritative sources and of the regulatory instruments the skill relies on. Every other reference links here and does not repeat URLs or instrument metadata.

## Source priority

| Tier | Type | Can it decide a legal question? |
|---|---|---|
| 1 | Acts, Rules, Regulations, Gazette notifications, government orders | Yes |
| 2 | Official procedures, circulars, tariff databases, regulator FAQs (DGFT HBP, CBIC circulars, RBI FAQs) | Yes, unless Tier 1 says otherwise |
| 3 | Official bank SOPs, customer guides, bank forms | Only for *that bank's* process |
| 4 | Big-4/law-firm alerts, industry bodies, trade press | Explains things; **never the sole evidence** for a legal conclusion |

A lower tier never overrides a higher one. If a Tier-4 summary and the Tier-1 text conflict, the text wins, and you should tell the user about the conflict.

## Official portals

| Institution | URL | Use for |
|---|---|---|
| DGFT | https://dgft.gov.in/ | IEC, FTP, HBP, ITC(HS) policy, authorisations, RoDTEP, e-BRC |
| DGFT notifications | https://content.dgft.gov.in/ | Notifications, public notices, trade notices |
| CBIC | https://www.cbic.gov.in/ | Customs Act/Tariff, duty notifications, circulars, exchange rates, drawback schedule |
| ICEGATE | https://www.icegate.gov.in/ | Customs e-filing, AD code registration, BE/SB status, duty payment |
| RBI | https://www.rbi.org.in/ | FEMA regulations, notifications, A.P. (DIR) circulars, FAQs |
| RBI FEMA notifications | https://www.rbi.org.in/Scripts/BS_FemaNotifications.aspx | FEMA regulation texts |
| MCA | https://www.mca.gov.in/ | Company/LLP incorporation (SPICe+, FiLLiP) |
| GST | https://www.gst.gov.in/ | GST registration, LUT (RFD-11), refunds |
| Gazette of India | https://egazette.gov.in/ | Tier-1 confirmation of any notification |
| Commerce Ministry | https://www.commerce.gov.in/ | FTA texts and factsheets, trade policy |
| TIA portal (Commerce, DGCI&S data) | https://trade-analytics.commerce.gov.in/public/de?pg=de | India exports/imports by HS-8, country, port, month (CAPTCHA per query: user runs and exports; MARKET_INTELLIGENCE §1) |
| UN Comtrade (Tier 2: statistics) | https://comtradeapi.un.org/ | Mirror trade data for niche screening (`scripts/comtrade_pull.py`) |
| India Trade Connect | https://www.trade.gov.in/ | FTA tariff lookup, export guidance |
| Indian Trade Portal | https://www.indiantradeportal.in/ | Partner-country tariffs, SPS/TBT |
| BIS | https://www.bis.gov.in/ | QCOs, ISI/CRS registration |
| CRS (BIS) | https://www.crsbis.in/ | Electronics compulsory registration |
| WPC / Saral Sanchar | https://saralsanchar.gov.in/ | ETA for wireless equipment |
| FSSAI | https://www.fssai.gov.in/ | Food import licences, FICS |
| CDSCO | https://cdsco.gov.in/ | Drugs, cosmetics, medical devices |
| CPCB | https://cpcb.nic.in/ | EPR (e-waste, plastic, battery) |
| MoEFCC | https://moef.gov.in/ | Hazardous and other wastes (used goods) |
| APEDA | https://apeda.gov.in/ | Agri export RCMC, organic, scheduled products |
| MPEDA | https://mpeda.gov.in/ | Marine export registration |
| DGTR | https://dgtr.gov.in/ | Anti-dumping, CVD and safeguard investigations |
| ECGC | https://www.ecgc.in/ | Export credit insurance, buyer risk |
| Udyam | https://udyamregistration.gov.in/ | MSME registration |
| MSME Ministry | https://msme.gov.in/ | MSME schemes |
| Legal Metrology (DoCA) | https://consumeraffairs.nic.in/ | Packaged Commodities Rules |
| FIEO | https://www.fieo.org/ | RCMC (multi-product), export guidance |

**Country customs (for export market access):** US CBP https://www.cbp.gov/ · USITC HTS https://hts.usitc.gov/ · EU TARIC https://ec.europa.eu/taxation_customs/dds2/taric/ · EU Access2Markets https://trade.ec.europa.eu/access-to-markets/ · UK Trade Tariff https://www.trade-tariff.service.gov.uk/ · UAE https://www.u.ae/ (federal customs: ICP) · China GACC http://english.customs.gov.cn/ · Australia ABF https://www.abf.gov.au/ · Japan Customs https://www.customs.go.jp/english/ · Singapore Customs https://www.customs.gov.sg/

## Instrument register

Each row records: Title | Authority | Number | Published | Effective | Status | Supersedes | URL | Last verified.

| Title | Authority | No. | Published | Effective | Status | Supersedes | URL | Last verified |
|---|---|---|---|---|---|---|---|---|
| Foreign Trade (Development & Regulation) Act | Parliament | 22 of 1992 | 1992 | 1992 (amended) | CURRENT | — | https://dgft.gov.in/ | 2026-12-15 |
| Foreign Trade Policy 2023 | DGFT | Notif. 01/2023 | 31-03-2023 | 01-04-2023, no sunset date | CURRENT (amended from time to time) | FTP 2015-20 | https://content.dgft.gov.in/ | 2026-12-15 |
| Handbook of Procedures 2023 | DGFT | PN 01/2023 | 31-03-2023 | 01-04-2023 | CURRENT (amended) | HBP 2015-20 | https://content.dgft.gov.in/ | 2026-12-15 |
| Customs Act | Parliament | 52 of 1962 | — | — | CURRENT | — | https://www.cbic.gov.in/ | 2026-12-15 |
| Customs Tariff Act | Parliament | 51 of 1975 | — | — | CURRENT (First Schedule amended by each Finance Act) | — | https://www.cbic.gov.in/ | 2026-12-15 |
| Customs Valuation (Determination of Value of Imported Goods) Rules | CBIC | 2007 | — | 10-10-2007 | CURRENT | 1988 Rules | https://www.cbic.gov.in/ | 2026-12-15 |
| CAROTAR (Customs Administration of Rules of Origin under Trade Agreements) Rules | CBIC | Notif. 81/2020-Cus (NT) | 21-08-2020 | 21-09-2020 | CURRENT | — | https://www.cbic.gov.in/ | 2026-12-15 |
| FEMA | Parliament | 42 of 1999 | — | 01-06-2000 | CURRENT | FERA 1973 | https://www.rbi.org.in/ | 2026-12-15 |
| **FEM (Export and Import of Goods and Services) Regulations, 2026** | RBI | FEMA 23(R)/2026-RB | 13-01-2026 (posted 16-01-2026) | **01-10-2026** | **CURRENT** | FEMA 23(R)/2015-RB; Master Direction – Export of Goods & Services; Master Direction – Import of Goods & Services | https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=13277&Mode=0 | 2026-12-15 |
| FEM (Export and Import of Goods and Services) (Amendment) Regulations, 2026 | RBI | FEMA 23(R)/(1)/2026-RB | 22-09-2026 (gazetted 24-09-2026) | 01-10-2026 | CURRENT. Substituted "fifteen months" → **nine months** and "eighteen months" → **twelve months** (INR) in Reg 5(1) before commencement | — (amends FEMA 23(R)/2026-RB) | https://www.rbi.org.in/Scripts/BS_FemaNotifications.aspx?Id=13714 | 2026-12-15 (RBI text read) |
| FEM (Export and Import of Goods and Services) (Second Amendment) Regulations, 2026 | RBI | FEMA 23(R)/(2)/2026-RB | 11-2026 (listed 03-11-2026) | 01-10-2026 | CURRENT. Inserts "resident individual" (Reg 2(1)(da)), Reg 3(2)(a)/(b) on services EDF; Reg 18(1)(d): IDPMS for service imports by persons other than resident individuals | — | https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=13277&Mode=0 | 2026-12-15 (exact date of notification: confirm on rbi.org.in) |
| FEM (Export of Goods & Services) Regulations, 2015 | RBI | FEMA 23(R)/2015-RB | 12-01-2016 | — | **SUPERSEDED** 01-10-2026 (saving clause for acts done before that date) | — | rbi.org.in | 2026-12-15 |
| Master Direction – Export of Goods and Services | RBI | — | 2016 (updated) | — | **SUPERSEDED** 01-10-2026 | — | rbi.org.in | 2026-12-15 |
| Master Direction – Import of Goods and Services | RBI | — | 2016 (updated) | — | **SUPERSEDED** 01-10-2026 | — | rbi.org.in | 2026-12-15 |
| FEM (Export of Goods & Services) (Second Amendment) Regulations, 2025 | RBI | FEMA 23(R)/(7)/2025-RB | 13-11-2025 (gazetted 14-11-2025) | Amended 2015 Regs: realisation (Reg 9) 9→**15 months**; shipment against advance (Reg 15) 1→**3 years**. **No shipment window in the text** | 15-month part **REVERSED** by FEMA 23(R)/(8)/2026; 3-year part stayed until the 2015 Regs were superseded 01-10-2026 | — | https://www.rbi.org.in/Scripts/BS_FemaNotifications.aspx?Id=12923 | 2026-12-15 (RBI text read) |
| FEM (Export of Goods & Services) (First Amendment) Regulations, 2026 | RBI | FEMA 23(R)/(8)/2026-RB | 05-06-2026 | Reg 9(1), 9(2)(a) of 2015 Regs: "fifteen months" → **"nine months"** | AMENDED → SUPERSEDED with the 2015 Regs on 01-10-2026 | — | https://www.rbi.org.in/Scripts/BS_FemaNotifications.aspx?Id=13467 | 2026-12-15 (RBI text read) |
| RBI (Trade Relief Measures) Directions, 2025 | RBI (under Banking Regulation Act ss.21, 35A, 56) | RBI/2025-26/96 DOR.STR.REC.60/21.04.048/2025-26 | 14-11-2025 | Lender relief: optional moratorium on loans due 01-09-2025 to 31-12-2025; export credit up to 450 days for credit disbursed to 31-03-2026. Only for borrowers in the Annex I sectors (HS chapters 03, 29, 38, 39, 40, 42, 57, 61–64, 68, 71, 73, 76, 84, 85, 87, 90, 94) with export credit outstanding and Standard status on 31-08-2025. **At the lender's discretion.** Not a FEMA instrument | CURRENT (time-bound) | — | https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=12921&Mode=0 (Tier 1; no FEMA/realisation provision) | 2026-12-15 (RBI text read) |
| Carriage of Goods by Sea Act, 2025 | Parliament | Act 19 of 2025 | 08-08-2025 (assent) | 10-09-2025 (S.O. 4082(E) dt 08-09-2025; commencement seen only in secondary sources quoting India Code) | CURRENT | Indian Carriage of Goods by Sea Act, 1925 (repealed by s.12(1)) | https://egazette.gov.in/WriteReadData/2025/265333.pdf | 2026-12-15 (Gazette text read) |
| Health Security se National Security Cess Act, 2025 | Parliament | Act 35 of 2025 | 15-12-2025 (assent) | 01-02-2026 (S.O. 6153(E), secondary) | CURRENT. Cess on machines/processes for manufacturing pan masala (2106 90 20) and other Schedule I goods, by rated capacity | — | https://egazette.gov.in/WriteReadData/2025/268562.pdf | 2026-12-15 (Gazette text read) |
| Notif. 03/2025-Compensation Cess (Rate) | Dept of Revenue | 03/2025-CC(Rate) | 31-12-2025 | 01-02-2026 | CURRENT. Compensation cess on tobacco/pan masala set to **Nil** | amends 1/2017-CC(Rate) | https://taxinformation.cbic.gov.in/content/pdf/tax_repository/gst/notifications/03-2025-CompensationCess-Rate-Eng.pdf | 2026-12-15 (text read) |
| Courier Imports and Exports (Electronic Declaration and Processing) Regulations, 2010 | CBIC | Notif. 36/2010-Cus (NT), as amended | 2010 | — | CURRENT. Amended by Notif. 33/2026-Cus (NT) (G.S.R. 234(E)) from 01-04-2026: ₹10 lakh commercial export cap omitted; 15-day RTO rule added. Companion: Notif. 34/2026-Cus (NT), Circular 17/2026-Customs (31-03-2026) | — | https://courier.cbic.gov.in/ ; https://www.pib.gov.in/PressReleasePage.aspx?PRID=2247313 | 2026-12-15 (notification text read) |
| FEM (Borrowing and Lending) Regulations, 2018 (trade credit) | RBI | FEMA 3(R)/2018-RB | 2018 | — | CURRENT. Amended by FEMA 3(R)(4)/2025-RB (06-10-2025: AD may lend INR to residents of Bhutan/Nepal/Sri Lanka for cross-border trade, Reg 7A(iv)) and FEMA 3(R)(5)/2026-RB (09-02-2026: Reg 2 substituted; trade credit = "credit extended by the overseas supplier or financial institution for permissible imports into India"). Schedule I tenor/cost ceiling: check the current text `[VOLATILE]` | — | https://www.rbi.org.in/Scripts/BS_FemaNotifications.aspx?Id=13306 | 2026-12-15 (headline read) |
| CGST Act / IGST Act | Parliament | 12 & 13 of 2017 | — | 01-07-2017 | CURRENT | — | https://www.gst.gov.in/ | 2026-12-15 |
| GST rate rationalisation ("GST 2.0", 56th Council) | GST Council / CBIC | Rate notifications Sept 2025 | 09-2025 | 22-09-2025 | CURRENT. Slabs 5% / 18% / 40% (+3% bullion); compensation cess removed for most goods (22-09-2025), and nil for tobacco/pan masala from 01-02-2026 `[VOLATILE]` | Earlier 5/12/18/28 structure | https://www.cbic.gov.in/ | 2026-12-15 |
| RoDTEP Scheme continuation | DGFT | Notif. 41/2026-27 (on dgft.gov.in; S.O. number blank in the DGFT copy, "S.O. 5435(E)" only in secondary sources) | 30-09-2026 | to **31-12-2026** | CURRENT. **Expiry imminent** | Notif. 74/2025-26 (to 30-09-2026) | https://www.dgft.gov.in/CP/?opt=rodtep | 2026-12-15 |
| Interest Equalisation Scheme | DGFT/RBI | RBI circular 09-10-2024 | — | ended 31-12-2024 | **EXPIRED**; consolidated into the Export Promotion Mission | — | https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=12738 | 2026-12-15 |
| Export Promotion Mission (EPM) | Cabinet / DGFT | Cabinet approval 12-11-2025; DGFT Trade Notice 20/2025-26 (02-01-2026) **UNVERIFIED**; trade notices found: TN 03/2026-27 (13-05-2026) + July 2026 clarification (MSME-only, UIN within 15 days) | 12-11-2025 | FY2025-26 to 2030-31 | CURRENT. ₹25,060 crore outlay; Niryat Protsahan interest subvention 2.75% p.a. for MSMEs (cap ₹50 lakh/yr; positive HSN list; pilot via RBI) `[VOLATILE]` | IES, MAI (consolidated) | https://www.pib.gov.in/PressReleasePage.aspx?PRID=2189381 | 2026-12-15 |
| India–UAE CEPA | MoC&I | — | 18-02-2022 | 01-05-2022 | CURRENT | — | commerce.gov.in | 2026-12-15 |
| India–Australia ECTA | MoC&I | — | 02-04-2022 | 29-12-2022 | CURRENT | — | commerce.gov.in | 2026-12-15 |
| India–EFTA TEPA | MoC&I | — | 10-03-2024 | 01-10-2025 | CURRENT | — | https://www.efta.int/trade-relations/free-trade-network/india | 2026-12-15 |
| India–Oman CEPA | MoC&I | — | 18-12-2025 | 01-06-2026 | CURRENT | — | https://www.pib.gov.in/PressReleasePage.aspx?PRID=2268595 | 2026-12-15 |
| India–UK CETA | MoC&I | — | 24-07-2025 | 15-07-2026 | CURRENT | — | https://www.pib.gov.in/PressReleasePage.aspx?PRID=2274280 ; https://www.business.gov.uk/campaign/alive-with-opportunity/the-uk-india-trade-deal/ | 2026-12-15 |
| India–New Zealand FTA | MoC&I | — | 27-04-2026 | 20-10-2026 | CURRENT (Customs Notif. 32/2026-Cus per secondary listing) | — | https://www.mfat.govt.nz/en/trade/free-trade-agreements/free-trade-agreements-in-force/new-zealand-india-free-trade-agreement | 2026-12-15 |
| India–EU FTA | MoC&I / EU | — | **Signed 16-12-2026** | Not in force; provisional application after both sides notify completion of internal procedures (no fixed date) | **SIGNED, NOT IN FORCE** | — | PIB explainer 161137 (17-12-2026) https://www.pib.gov.in/PressNoteDetails.aspx?NoteId=161137&ModuleId=3&reg=48&lang=2 ; EC memo https://policy.trade.ec.europa.eu/eu-trade-relationships-country-and-region/countries-and-regions/india/eu-india-agreements/memo-eu-india-free-trade-agreement-chapter-chapter-summary_en ; Consilium 09-12-2026 | 2026-12-23 |
| EPM: LIFT amendment | DGFT | Trade Notice 36/2026-27 | 17-11-2026 | shipments on/after 17-11-2026 | CURRENT. All MSME merchandise except the negative list, listed districts, 100–400 km, air for NE/J&K/Ladakh | TN 29/2025-26 (original LIFT) | https://content.dgft.gov.in/ | 2026-12-23 |
| EPM: component guidelines (MAS, TRACE, FLOW, INSIGHT, interest subvention, collateral, factoring, e-com credit, risk-sharing) | DGFT / CGTMSE / EXIM Bank | TN 19, 20, 21, 22, 25, 26, 27, 28, 31, 32, 33/2025-26 *(numbers per FIEO summary, **UNVERIFIED** on DGFT)*; Nov 2026 amendments to MAS/TRACE (secondary) | 2025-12 to 2026-03 | to FY2030-31 | CURRENT. Terms → EXPORT_INCENTIVES.md §EPM | IES, MAI | https://www.dgft.gov.in/CP/?opt=scheme-guidelines | 2026-12-23 |
| CBIC Circular 55/2026-Customs (RoDTEP/RoSCTL by LEO date) | CBIC | Circ. 55/2026-Cus | 10-12-2026 | on issue | CURRENT. Eligibility and rate follow the **LEO date**, not the SB filing date (confirm the text on cbic.gov.in) | — | https://www.cbic.gov.in/ | 2026-12-15 |
| Customs Valuation Rules amendment (CVR r.10(2)) | CBIC | Notif. 91/2017-Cus (NT) | 26-09-2017 | 26-09-2017 | CURRENT. Air freight in AV capped at 20% of FOB; transhipment within India excluded; 1% landing charge abolished | — | https://www.cbic.gov.in/ | 2026-12-15 |
| Merchant export at 0.1% GST | CBIC (GST) | Notif. 40/2017-CT(R), 41/2017-IT(R) | 23-10-2017 | 23-10-2017 | CURRENT. Export within 90 days of the supplier invoice, EPC registration, direct movement, supplier GSTIN on the SB | — | https://www.cbic.gov.in/ | 2026-12-15 |
| CGST Rule 96A (export under LUT) | CBIC (GST) | Text last substituted by Notif. 12/2024-CT | 10-07-2024 | — | CURRENT. Goods: export within 3 months of invoice; services: payment within 1 year | — | https://www.cbic.gov.in/ | 2026-12-15 |
| E-invoicing threshold ₹5 Cr | CBIC (GST) | Notif. 10/2023-CT | 10-05-2023 | 01-08-2023 | CURRENT | — | https://www.cbic.gov.in/ | 2026-12-15 |
| Re-import of exported goods | CBIC | Notif. 45/2017-Cus, as amended by 08/2026-Cus | 30-06-2017 | amended 01-04-2026 | CURRENT. Read with s.74 (98% drawback on re-export within 2 years) and s.48 (30-day custodian sale) | — | https://www.cbic.gov.in/ | 2026-12-15 |
| Courier return-to-origin for uncleared goods | CBIC | Notif. 34/2026-Cus (NT) vs 33/2026 Reg 5(6) | 2026 | 01-04-2026 | **UNVERIFIED** which notification carries the 15-day RTO rule; reconcile with the gazette text | — | PIB PRID 2247313 | 2026-12-15 |
| Payment aggregators — cross-border (PA-CB) | RBI | Master Direction 15-09-2025 | 15-09-2025 | — | CURRENT. ₹25 lakh per transaction cap; transaction-level mapping to EDPMS | — | https://www.rbi.org.in/ | 2026-12-15 |
| Chemical Import Monitoring System (CHIMS) | DGFT | Notif. 41/2024-25 | 2024 | 29-11-2024 | **DISCONTINUED**. SIMS / NFMIMS / CIMS / PIMS continue (₹500 each; PIMS valid 75 days); official 2026 status page UNVERIFIED | — | https://content.dgft.gov.in/ | 2026-12-15 |
| EU CBAM simplification (de-minimis 50 t/yr) | EU | Reg (EU) 2025/2083 | 2025 | definitive period from 01-01-2026 | CURRENT. Certificate sales from 01-02-2027; first annual declaration 30-09-2027 | — | https://taxation-customs.ec.europa.eu/ | 2026-12-15 |
| EUDR application dates | EU | Reg (EU) 2025/2650 | 2025 | large operators 30-12-2026; micro/small 30-06-2027 | CURRENT | — | https://environment.ec.europa.eu/ | 2026-12-15 |

## Time-critical watchlist (re-check on every relevant answer)

| Item | Date | What to check |
|---|---|---|
| RoDTEP validity | **31-12-2026** | Re-check dgft.gov.in after 25-12-2026: any extension or 2027 rates? If not, no RoDTEP for a **LEO** after 31-12-2026 (Circ. 55/2026-Cus). Update `RODTEP_VALID_UNTIL` in `scripts/export_cost.py` and `scripts/exim_dates.py`. |
| India–EU FTA | Provisional application expected 2027, no date fixed (signed on 16 Dec 2026) | Watch: EP consent vote, EU OJ notice of provisional application, **CBIC tariff + RoO notifications**, DGFT TRQ/statement-on-origin procedure, publication of the PSR annex and the CBAM annex. Until all exist → no preferential duty |
| FEMA 2026 regime | In force since 01-10-2026 | Transactions straddling the date: Reg 20, the saving clause, and the Nov 2025 trade-relief extension (→ RBI_FEMA_AND_FOREX.md §0) |
| Union Budget | ~01-02 each year | BCD/SWS/AIDC changes from Budget day or a notified date; re-verify every duty rate quoted |
| IEC annual update | 01-04 to 30-06 every year | An IEC not updated in that window is deactivated |
| Drawback AIR schedule | Usually revised by CBIC late in the year | Use the schedule in force on the **LEO date** (s.16 / s.75) |
| Customs exchange rate | Notified by CBIC, normally twice a month | Separate **import** (BE presentation date, s.14) and **export** (SB date) rates; never the bank rate |
| US tariffs on Indian goods `[VOLATILE]` | USTR s.301 comments due 05-01-2027 | Interim India–US deal (14 Dec 2026) proposes 17%, **not in force**. Currently MFN + 10% (s.301) since 24 Jul 2026; s.232 goods separate. Never quote the old 25% + 25%. Secondary sources only → check USTR/CBP before quoting |
| EU CBAM certificates | 01-02-2027 | Certificate sales start; EU importers will pass the cost to Indian steel/aluminium exporters |
| EUDR (large operators) | 30-12-2026 | Due-diligence statement for coffee, cocoa, rubber, soy, palm, cattle, wood exports to the EU |
| US FDA food facility registration renewal | 31-12-2026 | Biennial renewal (Oct–Dec of even years); lapsed registration → US shipments refused |
| UK CBAM | 01-01-2027 | UK carbon border levy starts; check scope for steel/aluminium exports to the UK |
| HS 2028 nomenclature | 01-01-2028 | WCO HS 2028 edition → Indian tariff/ITC(HS) re-alignment; RoDTEP lines and FTA PSRs remap |

## How to verify a fact live (procedure)

→ `workflows/regulatory_verification.md`
