# EXPORT INCENTIVES & DUTY-NEUTRALISATION

*Last verified: 2026-12-15 (skill-wide source pass). Facts tagged `[VOLATILE]` must still be re-checked live before quoting.*

**Every rate and validity here is `[VOLATILE]`.** Before you tell a user they can claim a benefit, check: (a) the scheme is in force on the **Let Export Order (LEO) date**, (b) the product's HS line is eligible, (c) the rate/cap, and (d) any exclusions.

**LEO date, not SB filing date.** CBIC **Circular 55/2026-Customs dated 10-12-2026** clarifies that the **LEO date** decides RoDTEP/RoSCTL eligibility and the applicable rate (per secondary source; **confirm on cbic.gov.in**). A shipping bill filed in December 2026 whose LEO is given in January 2027 is treated as a 2027 export. Drawback follows the schedule in force on the LEO date as well (s.16 read with the Drawback Rules) `[VOLATILE]`.

> 🛑 **URGENT (as of 2026-12-15): RoDTEP lapses on 31-12-2026.** No notification extending it into 2027 has been issued (last checked: DGFT Notif. 54/2026-27). **Re-check dgft.gov.in after 25-12-2026** and before quoting RoDTEP for any shipment whose LEO may fall on or after 01-01-2027 (W-09). Price 2027 shipments **without** RoDTEP unless an extension is notified.

## Scheme status table (as of 2026-12-15)

| Scheme | What it is | Status | Validity | Source |
|---|---|---|---|---|
| **RoDTEP** | Refund of embedded central, state and local taxes not otherwise refunded, as transferable e-scrips (duty credit) | CURRENT (extended for DTA, AA, SEZ, EOU exports) | **Up to 31-12-2026**; rates/caps as on 30-09-2026 (Appendix 4R/4RE). **Post-31-12-2026: NOT notified as of 2026-12-15**. Do not promise it for 2027 shipments. | DGFT Notif. 41/2026-27 dt 30-09-2026 (verified on dgft.gov.in 2026-12-15; no later RoDTEP notification as of Notif. 54/2026-27) |
| **RoSCTL** | Rebate of State and Central Taxes and Levies on apparel/made-ups (Ch. 61, 62, 63) | Check `[VOLATILE]` | Extended in tranches; verify current end date | Ministry of Textiles / DGFT |
| **Duty Drawback (AIR / brand rate)** | Refund of customs (and certain central excise) duty on inputs used in exported goods | CURRENT (statutory, Customs Act s.75) | AIR schedule revised periodically by CBIC; use the schedule in force on the **LEO date**. **Merchant exporters** can claim AIR drawback (with the supplier's disclaimer certificate where required); brand rate needs manufacturer cost data | cbic.gov.in |
| **Advance Authorisation** | Duty-free inputs for export production | CURRENT (FTP Ch. 4) | Per authorisation | DGFT |
| **EPCG** | Zero-duty capital goods against export obligation | CURRENT (FTP Ch. 5) | Per authorisation | DGFT |
| **GST refund (LUT/IGST route)** | Zero-rating | CURRENT (IGST Act s.16) | Statutory | GST |
| **Interest Equalisation Scheme** | Interest subvention on export credit | **EXPIRED 31-12-2024**. Do not present as active. Its successor is the EPM interest subvention below. | — | — |
| **Export Promotion Mission / successor support schemes** | Umbrella export support (Budget 2025-26) consolidating IES, MAI and others | CURRENT: Cabinet approved 12-11-2025, ₹25,060 crore for FY2025-26 to 2030-31 ([PIB](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2189381)). **Niryat Protsahan interest subvention**: **2.75% p.a.** on export credit, **MSME exporters only**, capped at ₹50 lakh/yr, positive HSN list only, run via RBI/banks; the bank must obtain a **UIN (unique identification number) within 15 days** of the disbursement for the claim. Citation: the earlier "DGFT Trade Notice 20/2025-26 (02-01-2026)" **could not be verified (UNVERIFIED)**; the trade notices found are **TN 03/2026-27 dated 13-05-2026** and a **July 2026 clarification**. Confirm both on content.dgft.gov.in. Other components: check the operational guidelines `[VOLATILE]` | Your bank (eligible HSN) | dgft.gov.in |
| **Market Access Initiative (MAI)** | Grants for market development through EPCs | Check `[VOLATILE]` | — | commerce.gov.in |

## Key interactions and exclusions (check every time)
- **Drawback vs. RoDTEP**: generally both can be claimed (they neutralise different taxes), subject to the conditions on the SB. Some RoDTEP exclusions apply, e.g. items in restricted/prohibited lists, certain SEZ/EOU conditions historically, deemed exports, and goods exported under transhipment or re-export `[VOLATILE]`.
- **Drawback + IGST refund**: the "higher rate of drawback" (customs + central excise portion) can conflict with claiming an IGST refund on the same export. The drawback schedule notes govern this.
- **AA/EOU/SEZ exports**: RoDTEP was extended to them in specific notifications. Confirm coverage for the LEO date.
- **Claim mechanics**: you have to declare the claim **on the shipping bill** (scheme code / RoDTEP declaration). If you miss it at filing, recovery is hard or impossible.
- **Realisation**: benefits may be recovered if the proceeds are not realised within the FEMA period → EDPMS_IDPMS_EBRC.md.

## How to verify RoDTEP for a product (procedure)
1. Get the 8-digit HS code of the export product.
2. DGFT → RoDTEP → **Appendix 4R** (DTA) / **4RE** (AA/SEZ/EOU) → find the HS line: rate % of FOB, and a cap per unit if any.
3. Confirm the scheme is valid on the expected **LEO date** (Circular 55/2026-Cus; watchlist → SOURCE_REGISTRY.md). If the LEO could slip past a scheme end date, price without it.
4. Check the exclusion list (e.g. Appendix 4RD/excluded categories) `[VOLATILE]`.
5. Compute: benefit = min(FOB × rate, qty × cap), with the FOB converted at the **CBIC export exchange rate** (CUSTOMS_AND_TARIFF.md §2). Present it as an **estimate**, and state that scrips trade at a discount when sold. Use `scripts/export_cost.py`.

## RoDTEP e-scrip: how it can be used

| Point | Rule `[VOLATILE]` |
|---|---|
| Where the credit lands | Issued as an **e-scrip** in the exporter's **Electronic Duty Credit Ledger (EDCL)** on ICEGATE, after the SB/EGM is processed and the claim is generated |
| What it pays | **Basic Customs Duty only** on imports (FTP para 4.56). **Not** IGST, compensation cess, SWS, AIDC, ADD/CVD/safeguard, or GST on domestic supplies |
| Transfer | Transferable to another IEC holder on ICEGATE, **only as a whole scrip** (no partial transfer). Sold in the market at a discount to face value |
| Validity | **2 years from the date of generation**, per a 2022 amendment to the RoDTEP/EDCL Regulations (notification number **UNVERIFIED**, reported as 79/2022-Cus (NT); confirm on cbic.gov.in). Some secondary sources still say 1 year, so check the validity printed on the scrip |
| Practical | If you do not import yourself, plan to sell the scrip; budget the realisation at a discount (e.g. 90–98% of face value, market-dependent) in `scripts/export_cost.py` |

## AA / EPCG: export obligation and default liability

| Point | Advance Authorisation | EPCG |
|---|---|---|
| Export obligation (EO) period | Generally **18 months** from the date of issue, extendable on request with a composition fee `[VOLATILE]` | **6× duty saved within 6 years**, in blocks; average EO maintenance `[VOLATILE]` |
| Closure | Apply to DGFT for **EODC / redemption** with SB, e-BRC and consumption data; the customs bond/BG is then cancelled | EODC after full EO; bond/BG released |
| On default | Pay the **customs duty saved on the unutilised inputs + interest** (15%/yr from the date of import is the usual condition) `[VOLATILE]`, and the IEC can be placed in the **Denied Entity List** until regularised | Pay the **duty saved proportionate to the unfulfilled EO + interest** |
| Enforcement | Customs enforces the **bond and bank guarantee** given at import; recovery under s.142 | Same |
| Relief | **Regularisation/amnesty schemes** have been announced periodically (e.g. one-time settlement for AA/EPCG defaults) `[VOLATILE]`; check DGFT for any current scheme before paying the full interest |

Diarise the EO deadlines from day one; a merchant exporter linked to a supporting manufacturer shares the AA risk. → DGFT_AND_FTP.md (AA/EPCG rows).
