# CUSTOMS & TARIFF

*Last verified: 2026-12-15 (skill-wide source pass). Facts tagged `[VOLATILE]` must still be re-checked live before quoting.*

Instrument metadata → SOURCE_REGISTRY.md. **Every rate in this file is `[VOLATILE]`.** Rates change with each Union Budget (usually 1 Feb) and through ad-hoc notifications. Always verify against the CBIC tariff and exemption notifications **applicable on the Bill of Entry date**. The duty rate is fixed by the date of filing the BE or the date of entry inward, whichever is later (Customs Act s.15).

## 1. Duty components on imports

| Component | Legal basis | Base | Typical treatment | Creditable as ITC? |
|---|---|---|---|---|
| **Basic Customs Duty (BCD)** | Customs Tariff Act, First Schedule; exemption notifications (e.g. 50/2017-Cus as amended) | Assessable value (AV) | Tariff rate, or the effective rate after exemption/FTA | **No**, a permanent cost |
| **Social Welfare Surcharge (SWS)** | Finance Act 2018 s.110 | BCD amount (AIDC has generally been exempted from SWS; verify per notification) | 10% of BCD as default; **exempted or reduced for many goods** `[VOLATILE]` | **No** |
| **AIDC (Agriculture Infrastructure & Development Cess)** | Finance Act 2021 | AV | Only on specified goods; BCD is often reduced to offset it | **No** |
| **Anti-dumping duty (ADD)** | CTA s.9A; DGTR → MoF notification | **Read the notification; there are three forms:** (1) **% of CIF/landed value**; (2) a **fixed amount in USD per MT/unit**, converted at the customs exchange rate on the BE date; (3) **reference price minus landed value** (duty = the shortfall, if any). **Specific to origin and exporter.** "Landed value" in ADD notifications is usually defined as the AV plus all customs duties **except** duties under CTA ss.3, 8B, 9 and 9A (some older notifications also exclude s.3A). Read the definition in each notification | Check whether the producer/exporter appears in the notification table | **No** |
| **Countervailing duty (CVD, anti-subsidy)** | CTA s.9 | Same as ADD | Origin-specific | **No** |
| **Safeguard duty** | CTA s.8B | AV | Can apply to all origins, with developing-country exclusions | **No** |
| **IGST** | CTA s.3(7) | AV + BCD + SWS + other customs duties (including ADD/safeguard) | Same rate as domestic GST for the item: **5% / 18% / 40%** (bullion 3%) since 22-09-2025 | **Yes**, if registered and used for taxable business supplies |
| **GST compensation cess** | GST (Compensation to States) Act; CTA s.3(9) | Same base as IGST | **Removed for most goods from 22-09-2025, and nil for tobacco/pan masala from 01-02-2026.** Default to 0 unless a current notification says otherwise `[VOLATILE]` | Yes, where it still applies |
| **Other duties/cesses** (additional duty under CTA s.3(1) equal to central excise, e.g. on tobacco; NCCD; Health Cess on medical devices (Finance Act 2020); Health Security se National Security Cess Act 2025 (pan masala; check whether it applies to imports)) | Respective Acts | Usually AV or the IGST-type base; varies | Item-specific. Check whenever the product is tobacco, pan masala, a medical device, or another excise-linked item `[VOLATILE]` | **No** |

**Note on IGST valuation:** the IGST value is the AV plus BCD plus any other duty chargeable under the Customs Act/CTA, excluding IGST and cess themselves. When ADD, CVD or safeguard duty applies, confirm with the customs broker how the ICES system computes the stack for that specific tariff line.

## 2. Customs valuation (CVR 2007)

- **Assessable value = transaction value of the goods + cost of transport to the place of importation + insurance**, i.e. CIF. The Indian port is the place of importation.
- Freight not ascertainable → **20% of FOB**. Insurance not ascertainable → **1.125% of FOB** (CVR 2007, Rule 10 provisos) `[VOLATILE]`.
- **Air-freight cap:** for goods imported **by air**, the freight included in the AV **cannot exceed 20% of FOB, even when the actual freight is known and higher** (CVR 2007 Rule 10(2), proviso). The cash freight you pay can be higher than the freight in the AV; keep both figures separate in the landed cost `[VOLATILE]`.
- **EXW / FCA purchases:** add the **origin charges up to the place of loading** (inland haulage at origin, export clearance, origin terminal handling) as well as the main freight and insurance (Rule 10(2)(a)). Leaving them out understates the AV.
- **Transhipment within India excluded:** the cost of transporting the goods from the port of entry to an inland ICD/CFS (transhipment within India) is **not** included in the AV (Rule 10(2) proviso added in 2017).
- **No 1% landing charge:** the old 1% "landing charges" loading was **abolished by Notif. 91/2017-Cus (NT) dated 26-09-2017**. Indian Kanoon copies, old textbooks and some broker spreadsheets still show it; do not add it.
- Add royalties/licence fees, buying commissions excluded, assists, etc. where Rule 10 applies.
- **Exchange rate:** use the **CBIC-notified customs exchange rate**, **not** the bank's rate. CBIC notifies **separate rates for imports and for exports** (normally twice a month) `[VOLATILE]`:

| Flow | Which rate | Which date | Rate of duty fixed on |
|---|---|---|---|
| **Import** | The **import** rate | The rate in force on the date of filing the **BE** (s.14) | BE filing or entry inward, whichever is later (s.15); ex-bond: date of the ex-bond BE |
| **Export** | The **export** rate | The rate in force on the date of **presentation of the Shipping Bill** (s.14) | **LEO date** (s.16) for export duty |

The export rate is what converts the FOB into INR for RoDTEP and drawback (→ EXPORT_INCENTIVES.md).
- **Related-party imports**: SVB (Special Valuation Branch) procedures may apply.
- Customs can reject a declared value that looks low (Rule 12), so keep the contract, invoice, payment proof and price lists ready.

## 3. Calculation chain (imports)

```
AV (INR)        = (FOB + origin charges [EXW/FCA] + freight [air: ≤ 20% of FOB] + insurance) × customs import exchange rate
BCD             = AV × BCD%
SWS             = BCD × SWS%                       (if not exempt)
AIDC            = AV × AIDC%                       (if applicable)
ADD/CVD/SG      = per notification (% of CIF/landed value, qty × USD rate × customs rate, or reference price − landed value)
Other duties    = additional duty u/s 3(1) / NCCD / Health Cess etc. (if applicable)
IGST base       = AV + BCD + SWS + AIDC + ADD/CVD/SG + other duties
IGST            = IGST base × IGST%
Comp cess       = IGST base × cess%                (only if still applicable)
Total duty      = BCD + SWS + AIDC + ADD/CVD/SG + other duties + IGST + cess
Recoverable     = IGST + cess (if eligible for ITC)
Sunk duty       = Total duty − Recoverable
```
Run it with: `scripts/landed_cost.py` (→ workflows/landed_cost.md).

## 4. Exemptions & concessions — how to verify

1. Find the tariff item (8-digit) in the current Customs Tariff.
2. Check the **master exemption notification 50/2017-Customs** (as amended), plus any item-specific notification.
3. Read the **conditions** column. Many exemptions require end-use certification, registration under the IGCR rules (Import of Goods at Concessional Rate of Duty), or project import status.
4. FTA concession: check the FTA-specific tariff notification **and** that the rules of origin are satisfied → TRADE_AGREEMENTS.md.
5. Record the notification number, serial number, conditions and the date checked.

## 5. Import process (Bill of Entry)

1. Goods arrive. The shipping line files the IGM (Import General Manifest). **Advance BE filing is a legal requirement**: Customs Act s.46(3), as amended by Finance Act 2021, sets the deadline relative to arrival, and **late-filing charges apply**. Check the current deadline wording and charges `[VOLATILE]`.
2. The customs broker files the **Bill of Entry** on ICES/ICEGATE: Home Consumption, Warehousing (Into-bond) or Ex-bond.
3. Assessment by the RMS (Risk Management System) gives one of: facilitated (no exam), assessment-only, or examination plus assessment.
4. Duty is paid electronically on ICEGATE. Delayed payment attracts interest.
5. Examination, if selected → Out-of-Charge (OOC) → release from CFS/port after port/CFS charges and the shipping line's DO (delivery order).
6. **Other regulators** clear at the same time where applicable (FSSAI, PQ, AQ, drug controller, WPC etc.), integrated via **SWIFT** (Single Window Interface for Facilitating Trade). *Note: the customs "SWIFT" is unrelated to banking SWIFT messaging.*

**Late BE filing** and **demurrage/detention** are real costs, so file early.

## 6. Export process (Shipping Bill)

1. The customs broker files the **Shipping Bill** on ICEGATE, with the invoice, packing list, AD code and declarations (including the scheme code for drawback/RoDTEP/AA etc.).
2. RMS assessment → examination (if any) → **Let Export Order (LEO)**.
3. The goods ship and the EGM is filed. **The EGM must match**, or IGST refunds and RoDTEP get stuck.
4. The SB data flows to **EDPMS** at the AD bank → realisation tracking (→ EDPMS_IDPMS_EBRC.md).
5. IGST refund (if exported with payment of IGST): this is automated via the SB plus the GSTR-1 Table 6A/GSTR-3B match.

## 7. Warehousing (bonded)
- Customs Act Ch. IX (s.57–73A). Goods can be stored in a customs-bonded warehouse **without paying duty until ex-bond clearance**, which helps cash flow when you sell gradually.
- MOOWR (s.65) allows manufacturing in a bonded warehouse, with duty deferred or waived on re-export.
- A bond and security apply; storage charges and time limits apply `[VOLATILE]`.

## 8. Post-clearance remedies & facilitation
| Topic | Rule (verify current text) |
|---|---|
| **Refund of excess duty** | Customs Act s.27. Apply within the limitation period (generally 1 year from the date of payment) `[VOLATILE]`; unjust-enrichment test applies |
| **Demand for short-levy** | s.28 show-cause notice (normal period, longer if there is fraud or suppression); voluntary payment with interest before the SCN reduces the penalty |
| **Provisional assessment** | s.18, when the value or classification needs testing or documents; bond/security; finalised later |
| **Appeals** | Commissioner (Appeals) → CESTAT → High Court/Supreme Court; strict time limits and pre-deposit |
| **Advance ruling (CAAR)** | Binding ruling on classification, valuation, or exemption applicability, for new or planned imports/exports |
| **AEO (Authorised Economic Operator)** | Tiered status (T1–T3, LO) that gives faster clearance, deferred duty payment for higher tiers, and lower examination rates. Worth it for regular importers. |
| **Trade-remedy lifecycle** | DGTR initiation → final findings → MoF notification within the statutory window (else it may lapse); sunset reviews after ~5 years; mid-term reviews. Track the DGTR case page for your product. |

## 9. Penalties / risks worth flagging
| Provision | Applies to | What it does |
|---|---|---|
| **s.111 / s.112** | Imports | Confiscation of improperly imported goods / penalty on the person concerned |
| **s.113 / s.114** | Exports | Confiscation of goods attempted to be improperly exported / penalty |
| **s.114A** | **Any person, imports or exports** | Mandatory penalty equal to the duty/interest where duty was short-levied or not levied by **collusion, wilful misstatement or suppression** (linked to a s.28(4) demand); reduced penalty if paid within 30 days of the order `[VOLATILE]` |
| **s.114AA** | **Any person, both directions** | Penalty (up to 5× the value of goods) for knowingly using a **false or incorrect declaration, statement or document** in any customs transaction |

- Misdeclaration of value, quantity or HS code → confiscation (s.111 import / s.113 export) and penalty (s.112 / s.114), plus s.114A where duty is short-levied by fraud or suppression and s.114AA for false documents, in either direction.
- Prohibited or restricted goods without licence → confiscation, possibly redemption fine.
- Wrongly claimed FTA benefit → demand of duty plus interest plus penalty (CAROTAR places the burden on the importer).

## 10. High-seas sale and bond-to-bond sale

**High-seas sale (HSS):** the original importer sells the goods to a buyer **after dispatch from the origin port and before the goods are cleared** in India (normally by endorsing the B/L to the buyer).

| Point | Position |
|---|---|
| GST | **Not a supply**: CGST Act Schedule III para 8(a) (inserted w.e.f. 01-02-2019). No GST on the HSS invoice; IGST is paid **once**, by the high-seas buyer on the BE |
| Who files the BE | The **high-seas buyer**, in its own name and IEC |
| Documents | Registered/notarised **high-seas sale agreement** (on stamp paper as per state practice), the **original seller's commercial invoice**, the **HSS invoice**, the B/L endorsed to the buyer, and the usual import documents |
| Customs AV | Based on the HSS price: the original CIF value **plus the high-seas seller's margin/commission** ("HSS loading"), as per CBIC practice. Customs commonly accepts the HSS price where it is higher; a loading of about **2% of CIF** has been applied where the margin is not shown `[VOLATILE]`, so confirm with the customs broker for the port |
| FEMA | The foreign payment is made by the **original importer** (IDPMS sits with that importer's AD); the high-seas buyer pays the seller in INR |
| Risk | The buyer depends on the seller's documents and the endorsement chain; check the B/L consignee/notify party and the date of the HSS (it must be **before** the goods are cleared/BE filed) |

**Bond-to-bond sale (sale from a customs-bonded warehouse):** goods warehoused under a Warehousing BE (s.59) are sold to another person **before ex-bond clearance for home consumption**.

| Point | Position |
|---|---|
| GST | **Not a supply**: Schedule III para 8(b) (supply of warehoused goods before clearance for home consumption). IGST is paid **once**, on the ex-bond BE |
| Who clears | The buyer files the **ex-bond BE** in its own name after the warehouse-keeper and customs record the **transfer of ownership** (s.59(3); the buyer executes its own bond) |
| AV | The value for duty at ex-bond is assessed on the **transaction value of that sale** under CBIC practice for warehoused goods `[VOLATILE]`; confirm with the CB |
| Watch | Warehousing time limits and interest (s.61) continue to run from the original warehousing date |

Template: high-seas sale agreement → `templates/documents/` (being added; see the documents README). → GST_AND_TAXATION.md §2.

## 11. Returned, rejected and uncleared goods

| Situation | Route | Key rules (verify current text) |
|---|---|---|
| **Imported goods not cleared** | s.48 | If goods are not cleared, warehoused or transhipped **within 30 days of unloading** (or the extended time allowed by the proper officer), the **custodian can sell them after notice** to the importer. Sale proceeds go first to costs, charges and duty. Ask for an extension of time **before** day 30 (customs letter template C7, being added) |
| **Importer gives up the goods** | s.23(2) abandonment | The owner may **relinquish title** before an order for clearance is made, and then **pays no duty**; not allowed once an offence has been found. Port, CFS and line charges still have to be settled with them |
| **Return to origin of uncleared imports** | Re-export without clearance | CBIC introduced a route for return/re-export of uncleared imported goods: **Notif. 34/2026-Cus (NT)** and an order dated **31-03-2026**, per secondary sources. **UNVERIFIED wording**: confirm on cbic.gov.in / egazette.gov.in before relying on it |
| **Imported goods re-exported after clearance** | s.74 drawback | **98% of the import duty** paid is repaid if the goods are **identifiable** and re-exported **within 2 years** of the date of payment of duty (extendable by the Board); lower rates apply if the goods were used `[VOLATILE]` (customs letter template C8, being added) |
| **Indian goods returned (re-import)** | Notif. 45/2017-Cus, as amended by **Notif. 08/2026-Cus w.e.f. 01-04-2026** `[VOLATILE]` | Re-import of goods exported from India (for repair, rejection or return) at nil/concessional duty subject to the time limits and conditions. **Every export benefit availed must be repaid**: drawback, RoDTEP, IGST refund, and the AA/EPCG export obligation credit. Read the amended conditions table on the BE date |
| **Exported goods rejected or abandoned abroad (D/P not taken up)** | Commercial | Choose between resale at destination, re-import (above) or abandonment abroad (destination customs auction). Costs of demurrage, return freight and destination charges fall on the exporter. → TRADE_FINANCE.md §5, COMMON_MISTAKES.md W-74 |

Related warnings: W-36, W-37 (COMMON_MISTAKES.md).
