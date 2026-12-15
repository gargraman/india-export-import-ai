# PRODUCT COMPLIANCE (beyond DGFT policy)

*Last verified: 2026-12-15 (skill-wide source pass). Facts tagged `[VOLATILE]` must still be re-checked live before quoting.*

**A Free ITC(HS) status does not waive any of the requirements below.** Check every row that could apply. Portals → SOURCE_REGISTRY.md. Lists of covered products change often `[VOLATILE]`.

## 1. Regulator matrix

| Regulator / regime | Covers | Trigger (import) | What you need | Stage |
|---|---|---|---|---|
| **BIS – ISI mark (Scheme I)** | Products under a **Quality Control Order (QCO)**: steel, toys, cables, appliances, some chemicals/polymers etc. **Many chemical and polymer QCOs were revoked or deferred in late 2025, so check the live QCO list** | Product's HS/description appears in a notified QCO in force | BIS licence held by the **foreign manufacturer** (FMCS), with the ISI mark on goods | Before shipment; customs checks at clearance |
| **BIS – CRS (Scheme II)** | Electronics & IT goods under MeitY's Compulsory Registration Order (adapters, laptops, LED products, power banks, CCTV, etc.) | Product in the CRS list | Registration number per **manufacturer + model + brand**, with testing at a BIS-recognised lab; R-number labelling | Before import; registration takes weeks or more |
| **WPC (DoT) – ETA** | Any equipment with **wireless/radio** (Wi-Fi, BT, RF, cellular modules) | Device transmits radio | Equipment Type Approval (self-declaration or test-based depending on band) via Saral Sanchar; import licence for some bands | Before import |
| **TEC – MTCTE** | Telecom equipment (routers, switches, IP phones, etc.) | Product in the MTCTE phase list | TEC certificate (essential requirements testing) | Before sale/import |
| **FSSAI** | Food, beverages, food ingredients, supplements | Any food import | **FSSAI Central Licence (import)** + IEC; product clearance via **FICS** at port (sampling, labelling check); shelf-life rule at import `[VOLATILE]` | At the port |
| **Plant Quarantine (PQ Order 2003)** | Plants, seeds, grains, fresh produce, wood packaging | Plant-origin items; ISPM-15 for wooden pallets | Import permit (where required), phytosanitary certificate | At the port |
| **Animal Quarantine** | Livestock products, pet food, etc. | Animal-origin items | Sanitary import permit (DAHD) + health certificate | Before shipment/at port |
| **CDSCO** | Drugs, cosmetics, medical devices, diagnostics | Product is a drug/cosmetic/device under D&C Act / MDR 2017 | Import licence/registration (Form numbers per rules); device classification A–D | Before import |
| **Legal Metrology (Packaged Commodities Rules 2011)** | Any **pre-packaged** goods for retail sale | Retail packaging | Importer registration; mandatory declarations (importer name/address, MRP, net qty, country of origin, month/year, customer care) | **Before** customs clearance (labelling may be done in a customs-bonded area where permitted) |
| **CPCB – EPR** | **E-waste**, **battery**, **plastic packaging**, tyres, used oil | Importer = "producer" under the EPR rules for those categories | EPR registration on the CPCB portal; annual targets | Before placing on the market (customs may ask) |
| **MoEFCC – Hazardous & Other Wastes Rules 2016** | Used/second-hand goods, scrap, hazardous materials | Schedule listing | Permission / PSIC | Before import |
| **PESO** | Explosives, gas cylinders, petroleum, pressure vessels | Product listed | Licence/approval | Before import |
| **Chemicals – Insecticides Act / CIB&RC; NDPS (precursors); ODS rules** | Pesticides, narcotic precursors, ozone-depleting substances | Listed chemicals | Registration/licence/quota | Before import |
| **DGFT import monitoring systems: SIMS / NFMIMS / CIMS / PIMS** | Steel (**SIMS**), non-ferrous metals: aluminium, copper etc. (**NFMIMS**), coal (**CIMS**), paper and paperboard (**PIMS**), for the notified HS lines `[VOLATILE]` | Importing a notified HS line (policy condition in ITC(HS) Schedule I) | **Online registration on the DGFT portal before the BE is filed**; the registration number goes on the BE. Fee **₹500 per registration** (HBP Appendix 2K) `[VOLATILE]`. Registration is per consignment/estimated arrival window: **PIMS registration is valid for 75 days**; the **NFMIMS** registration timing was changed from **30-06-2026** (check the current window on dgft.gov.in). **CHIMS (chips) was discontinued** by DGFT Notif. 41/2024-25 dated 29-11-2024. Official 2026 status page for SIMS/CIMS is **UNVERIFIED**: confirm on dgft.gov.in. Warning W-07 | Before BE filing (typically before arrival) |
| **BEE star labelling** | Appliances notified under the **Energy Conservation Act 2001**: air-conditioners, refrigerators, LED lamps, ceiling fans, water heaters, TVs, washing machines, etc. (list grows by notification) `[VOLATILE]` | Importing/selling a notified appliance | **Mandatory** BEE registration of the model and the star label for **mandatory** categories (voluntary for others); the importer/brand owner registers on the BEE portal | Before sale; labels before clearance in practice |
| **DGTR trade remedies** | ADD/CVD/safeguard | Product + origin + exporter in a notification | Not a licence; changes cost → CUSTOMS_AND_TARIFF.md | At assessment |
| **SCOMET** (exports) | Dual-use goods/tech | Item in SCOMET list | DGFT authorisation | Before export |
| **APEDA** (exports) | Scheduled agri/processed food products; organic (NPOP) | Exporting a scheduled product | APEDA RCMC; organic certification for "organic" claims; some products need a registration-cum-allocation certificate | Before export |
| **MPEDA** (exports) | Marine products | Any marine export | MPEDA registration; approved processing plant; health certificate (EIC) for many markets | Before export |
| **Commodity Boards** (exports) | Spices (Spices Board CRES), Tea, Coffee, Rubber, Tobacco | Exporting that commodity | Board registration certificate (e.g. **CRES for spices**); quality certificates where required | Before export |
| **Export Inspection Council (EIC)** (exports) | Notified products (e.g. some food, marine, egg, milk products to specific markets) | Product/market under compulsory pre-shipment inspection | Export inspection certificate / health certificate | Before shipment |
| **Destination-market rules** (exports) | Standards, MRLs/pesticide limits, labelling, US FDA, EU CE/REACH, **CBAM, EUDR**, REX for GSP | Every export | Run the destination check table in **DESTINATION_MARKETS.md**; buyer's specs | Before contract |
| **Sanctions** | UN, plus the buyer/bank's OFAC/EU exposure | Counterparty/country | Screening; bank may refuse | Before contract |

## 2. Product-family quick checks

| Family | Typical checks to run |
|---|---|
| Electronics/electrical | BIS CRS or ISI (QCO) · WPC ETA if wireless · MTCTE if telecom · **BEE star label** for notified appliances (ACs, refrigerators, LED lamps, fans…) · EPR (e-waste, battery) · Legal Metrology if retail packed · ADD on specific items (check DGTR) |
| IT/networking/data-centre | HS 8471/8473/8517 policy conditions (e.g. 8471 import management `[VOLATILE]`) · MTCTE for 8517 · CRS for some IT items · WPC if wireless · EPR |
| Industrial machinery | Generally Free; QCOs on certain machinery safety standards (rolling notifications `[VOLATILE]`) · second-hand rules → DGFT_AND_FTP.md · CE marking alone is **not** an Indian requirement |
| Food/agri | FSSAI licence + FICS · PQ / AQ · labelling (FSS Labelling & Display Regs) · shelf-life · some items Restricted/STE |
| Chemicals | QCO (many chemicals under BIS) · CIB&RC (pesticides) · NDPS precursors · MSDS · ADD (frequent on chemicals) · hazardous cargo (IMDG) |
| Steel / metals / coal / paper (import) | **SIMS** (steel) · **NFMIMS** (aluminium, copper, other non-ferrous) · **CIMS** (coal) · **PIMS** (paper) registration before the BE · BIS QCO for many steel and aluminium products · ADD/safeguard (frequent on steel and aluminium) |
| Any export | ITC(HS) Schedule II on the **LEO date** (agri bans/MEP change overnight) → DGFT_AND_FTP.md · SCOMET · board registration · destination check → **DESTINATION_MARKETS.md** (US FDA, EU CBAM/EUDR/REACH, REX) |

## 3. Output expectation
For a product query, produce `templates/product_compliance_report.md` with every regulator row marked **Applies / Does not apply / Need more info (state what)** plus the evidence link.
