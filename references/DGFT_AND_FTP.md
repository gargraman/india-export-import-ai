# DGFT & FOREIGN TRADE POLICY

*Last verified: 2026-12-15 (skill-wide source pass). Facts tagged `[VOLATILE]` must still be re-checked live before quoting.*

Instrument metadata → SOURCE_REGISTRY.md. Paragraph numbers are a guide `[VOLATILE]`: DGFT renumbers paragraphs through amendments, so cite the paragraph **and** confirm it in the current FTP/HBP text.

## Legal stack (top to bottom)
1. **FT(D&R) Act 1992**. Empowers the government to prohibit, restrict or regulate trade; s.7 requires an IEC.
2. **Foreign Trade Policy 2023**. Effective 1 Apr 2023, with **no fixed end date**; it is amended by notification.
3. **Handbook of Procedures (HBP) 2023**. Sets out the procedures, forms and ANFs.
4. **ITC(HS) Schedules**. Schedule I covers import policy and Schedule II covers export policy, at the 8-digit level.
5. **Notifications** (change policy) → **Public Notices** (change procedure) → **Trade Notices** (guidance).

## Import/export policy status (ITC(HS))

| Status | Meaning | Action |
|---|---|---|
| **Free** | No DGFT licence needed | Other regulators may still apply → PRODUCT_COMPLIANCE.md |
| **Restricted** | Needs a DGFT authorisation/licence, or must meet the policy condition written in the schedule | Apply to DGFT before shipping; read the "policy condition" column |
| **Prohibited** | Cannot be imported/exported, barring narrow exceptions | Stop |
| **STE** | Only through the designated State Trading Enterprise | Route via the STE or obtain the permission |

There are also **policy conditions and import-management systems**. Some items are "Free" but subject to conditions such as registration, port restrictions or monitoring systems; an example is the import-management/authorisation system introduced in 2023 for laptops, tablets and PCs (HS 8471), which may have lapsed at the end of 2025, so **check whether it is still in force** `[VOLATILE]`. Always read the chapter notes and the policy-condition column.

**Import monitoring systems (registration before the BE):** steel (SIMS), non-ferrous metals (NFMIMS), coal (CIMS) and paper (PIMS) imports on the notified HS lines need an online DGFT registration number on the BE (₹500 each; PIMS valid 75 days; CHIMS discontinued 29-11-2024) `[VOLATILE]` → PRODUCT_COMPLIANCE.md §1, warning W-07.

## Agri export restrictions (bans, MEP, STE, quotas)

Agricultural exports are the most policy-volatile area of the FTP. Rice, wheat, sugar, onion, de-oiled rice bran and similar items have been **banned, made Restricted, put under a Minimum Export Price (MEP), routed through an STE, made subject to export duty or quotas**, often by a DGFT notification **effective the same day or overnight** `[VOLATILE]`.

| Must do | Why |
|---|---|
| Check **ITC(HS) Schedule II** (and any export duty in the Second Schedule of the Customs Tariff) for the 8-digit line at quotation **and again on the expected LEO date** | The policy on the LEO date governs. Notifications usually carve out only goods already handed to customs / under LEO, or backed by an irrevocable LC opened before the date, under conditions; read the transitional clause in each notification |
| Watch DGFT notifications and the APEDA trade notices for the product | Bans/MEP changes are not announced in advance |
| Put a **government-action / export-ban force-majeure clause** in the sales contract (price and delivery adjustment or cancellation without penalty if India bans or restricts the export) | Without it, the buyer can claim damages for non-delivery (sales_contract template) |
| Do not accept long-dated forward contracts at a fixed price for policy-sensitive commodities without the clause | MEP or export duty can make the price unworkable |

Warning **W-08** (COMMON_MISTAKES.md).

## Merchant and third-party exports

- A **merchant exporter** trades in goods without manufacturing them. It needs IEC, GSTIN, AD code and, for the 0.1% GST route and most FTP benefits, an **RCMC** from the relevant EPC/Commodity Board.
- **Third-party exports** are permitted under the FTP (see the FTP definitions chapter and the HBP para on third-party exports; confirm the current para numbers): the export is made by a third party (the exporter on the SB) on behalf of the manufacturer or merchant, with the **manufacturer's/third party's name shown on the invoice and SB** as required. Use it to keep AA/EPCG export obligations and benefits with the right entity `[VOLATILE]`.
- Workflow → `workflows/merchant_export.md`; GST 0.1% → GST_AND_TAXATION.md §3A.

## Key FTP instruments

| Instrument | What it does | Who it suits | Key conditions |
|---|---|---|---|
| **Advance Authorisation (AA)** | Duty-free import of inputs physically used in export products | Manufacturer-exporters, or merchant exporters tied to a supporting manufacturer | Export obligation (EO) within the stipulated period; SION or self-declared norms; actual-user condition; value-addition norm `[VOLATILE]` |
| **DFIA** | Duty-free import entitlement for inputs, transferable after EO | Exporters of SION-covered products | Not available for all products |
| **EPCG** | Import capital goods at zero customs duty | Manufacturers / service providers buying capital goods | EO = **6× the duty saved within 6 years** (lower for some sectors/regions) `[VOLATILE]`; average EO maintenance. **On EO default (AA or EPCG): duty saved + interest, bond/BG enforced, possible Denied Entity listing** → EXPORT_INCENTIVES.md §AA/EPCG default liability |
| **Deemed exports** | Supplies that don't leave India but count as exports (e.g. to EOU, AA holders, projects) | Domestic suppliers | Benefits are category-specific |
| **EOU / EHTP / STP / BTP** | Units that export their entire output, with duty-free procurement | Committed exporters | Positive NFE requirement; bonding |
| **SEZ** | Governed by the SEZ Act 2005, not just the FTP | Units in SEZs | Separate law; DTA sales attract duty |
| **SCOMET** | Export control on dual-use items (Appendix 3 of Schedule 2) | Exporters of chemicals, electronics, software or tech with dual use | **Authorisation required**; some items are prohibited. Check before quoting the buyer. |
| **Merchanting trade (MTT)** | Goods move between two foreign countries; an Indian entity buys and sells | Traders | Allowed under FTP subject to conditions; FEMA conditions → RBI_FEMA_AND_FOREX.md §MTT |
| **E-commerce exports** | Simplified procedures for courier/postal e-commerce exports (FTP 2023 Ch. 9 and related) | Small exporters | Value caps and procedures `[VOLATILE]` |
| **Towns of Export Excellence, Status Holders** | Recognition based on export performance | Established exporters | Thresholds in the FTP |

Export incentives (RoDTEP, RoSCTL, drawback) → EXPORT_INCENTIVES.md.

## IEC rules (summary)
- One IEC per PAN. Covers all branches.
- **Annual update between April and June is mandatory**; otherwise the IEC is deactivated (it can be reactivated by updating).
- Changes to address, partners/directors or bank must be updated on DGFT.
- Details and exemptions → BUSINESS_ESTABLISHMENT.md §IEC.

## Second-hand goods (import)
- FTP 2023 has a dedicated para on second-hand goods `[VOLATILE]`. Summary of the usual position:
  - **Second-hand capital goods** (machinery, plant, equipment) are generally importable **Free**, *except* items listed as restricted. Examples of restricted items are certain refurbished/used PCs, laptops, photocopiers, air-conditioners and diesel generating sets, which need an authorisation.
  - **Other second-hand goods** (not capital goods) are generally **Restricted**.
  - **Customs requires a Pre-Shipment Inspection Certificate (PSIC)** or a chartered-engineer certificate covering residual life and valuation; CBIC/DGFT procedures specify the format `[VOLATILE]`.
  - **MoEFCC Hazardous & Other Wastes Rules** can apply to used electrical/electronic equipment, which may be treated as e-waste.
  - Valuation: customs can challenge the declared value; the CE certificate supports it.
- Always confirm the current FTP para and the restricted list for the specific HS code.

## Where to look things up
- ITC(HS) policy by HS code: DGFT → Regulatory Updates → ITC(HS) / "Import Policy Search".
- Authorisation applications: DGFT portal (ANF forms).
- Notifications archive: content.dgft.gov.in.
