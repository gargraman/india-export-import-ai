# CUSTOMS & TARIFF

Instrument metadata → SOURCE_REGISTRY.md. **Every rate in this file is `[VOLATILE]`.** Rates change with each Union Budget (usually 1 Feb) and through ad-hoc notifications. Always verify against the CBIC tariff and exemption notifications **applicable on the Bill of Entry date**. The duty rate is fixed by the date of filing the BE or the date of entry inward, whichever is later (Customs Act s.15).

## 1. Duty components on imports

| Component | Legal basis | Base | Typical treatment | Creditable as ITC? |
|---|---|---|---|---|
| **Basic Customs Duty (BCD)** | Customs Tariff Act, First Schedule; exemption notifications (e.g. 50/2017-Cus as amended) | Assessable value (AV) | Tariff rate, or the effective rate after exemption/FTA | **No**, a permanent cost |
| **Social Welfare Surcharge (SWS)** | Finance Act 2018 s.110 | BCD amount (AIDC has generally been exempted from SWS; verify per notification) | 10% of BCD as default; **exempted or reduced for many goods** `[VOLATILE]` | **No** |
| **AIDC (Agriculture Infrastructure & Development Cess)** | Finance Act 2021 | AV | Only on specified goods; BCD is often reduced to offset it | **No** |
| **Anti-dumping duty (ADD)** | CTA s.9A; DGTR → MoF notification | Usually AV, or a fixed amount per unit; **specific to origin and exporter** | Check whether the producer/exporter appears in the notification table | **No** |
| **Countervailing duty (CVD, anti-subsidy)** | CTA s.9 | Same as ADD | Origin-specific | **No** |
| **Safeguard duty** | CTA s.8B | AV | Can apply to all origins, with developing-country exclusions | **No** |
| **IGST** | CTA s.3(7) | AV + BCD + SWS + other customs duties (including ADD/safeguard) | Same rate as domestic GST for the item: **5% / 18% / 40%** (bullion 3%) since 22-09-2025 | **Yes**, if registered and used for taxable business supplies |
| **GST compensation cess** | GST (Compensation to States) Act; CTA s.3(9) | Same base as IGST | **Removed for most goods from 22-09-2025, and nil for tobacco/pan masala from 01-02-2026.** Default to 0 unless a current notification says otherwise `[VOLATILE]` | Yes, where it still applies |
| **Other duties/cesses** (additional duty under CTA s.3(1) equal to central excise, e.g. on tobacco; NCCD; Health Cess on medical devices (Finance Act 2020); Health Security se National Security Cess Act 2025 (pan masala; check whether it applies to imports)) | Respective Acts | Usually AV or the IGST-type base; varies | Item-specific. Check whenever the product is tobacco, pan masala, a medical device, or another excise-linked item `[VOLATILE]` | **No** |

**Note on IGST valuation:** the IGST value is the AV plus BCD plus any other duty chargeable under the Customs Act/CTA, excluding IGST and cess themselves. When ADD, CVD or safeguard duty applies, confirm with the customs broker how the ICES system computes the stack for that specific tariff line.

## 2. Customs valuation (CVR 2007)

- **Assessable value = transaction value of the goods + cost of transport to the place of importation + insurance**, i.e. CIF. The Indian port is the place of importation.
- Freight not ascertainable → **20% of FOB**. Insurance not ascertainable → **1.125% of FOB** (CVR 2007, Rule 10 provisos) `[VOLATILE]`.
- Add royalties/licence fees, buying commissions excluded, assists, etc. where Rule 10 applies.
- **Exchange rate:** use the **CBIC-notified customs exchange rate** in force on the BE date (normally notified twice a month), **not** the bank's rate.
- **Related-party imports**: SVB (Special Valuation Branch) procedures may apply.
- Customs can reject a declared value that looks low (Rule 12), so keep the contract, invoice, payment proof and price lists ready.

## 3. Calculation chain (imports)

```
AV (INR)        = (FOB + freight + insurance) × customs exchange rate
BCD             = AV × BCD%
SWS             = BCD × SWS%                       (if not exempt)
AIDC            = AV × AIDC%                       (if applicable)
ADD/CVD/SG      = per notification (AV × % or qty × specific rate)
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
- Misdeclaration of value, quantity or HS code → confiscation (imports s.111; exports s.113) and penalty (imports s.112/114A; exports s.114/114AA).
- Prohibited or restricted goods without licence → confiscation, possibly redemption fine.
- Wrongly claimed FTA benefit → demand of duty plus interest plus penalty (CAROTAR places the burden on the importer).
