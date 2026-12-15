# EXPORT INCENTIVES & DUTY-NEUTRALISATION

**Every rate and validity here is `[VOLATILE]`.** Before you tell a user they can claim a benefit, check: (a) the scheme is in force on the **shipping bill date**, (b) the product's HS line is eligible, (c) the rate/cap, and (d) any exclusions.

## Scheme status table (as of 2026-12-15)

| Scheme | What it is | Status | Validity | Source |
|---|---|---|---|---|
| **RoDTEP** | Refund of embedded central, state and local taxes not otherwise refunded, as transferable e-scrips (duty credit) | CURRENT (extended for DTA, AA, SEZ, EOU exports) | **Up to 31-12-2026**; rates/caps as on 30-09-2026 (Appendix 4R/4RE). **Post-31-12-2026: NOT notified as of 2026-12-15**. Do not promise it for 2027 shipments. | DGFT Notif. 41/2026-27 dt 30-09-2026 (verified on dgft.gov.in 2026-12-15; no later RoDTEP notification as of Notif. 54/2026-27) |
| **RoSCTL** | Rebate of State and Central Taxes and Levies on apparel/made-ups (Ch. 61, 62, 63) | Check `[VOLATILE]` | Extended in tranches; verify current end date | Ministry of Textiles / DGFT |
| **Duty Drawback (AIR / brand rate)** | Refund of customs (and certain central excise) duty on inputs used in exported goods | CURRENT (statutory, Customs Act s.75) | AIR schedule revised periodically by CBIC; use the schedule in force on the SB date | cbic.gov.in |
| **Advance Authorisation** | Duty-free inputs for export production | CURRENT (FTP Ch. 4) | Per authorisation | DGFT |
| **EPCG** | Zero-duty capital goods against export obligation | CURRENT (FTP Ch. 5) | Per authorisation | DGFT |
| **GST refund (LUT/IGST route)** | Zero-rating | CURRENT (IGST Act s.16) | Statutory | GST |
| **Interest Equalisation Scheme** | Interest subvention on export credit | **EXPIRED 31-12-2024**. Do not present as active. Its successor is the EPM interest subvention below. | — | — |
| **Export Promotion Mission / successor support schemes** | Umbrella export support (Budget 2025-26) consolidating IES, MAI and others | CURRENT: Cabinet approved 12-11-2025, ₹25,060 crore for FY2025-26 to 2030-31 ([PIB](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2189381)). **Niryat Protsahan interest subvention** (DGFT Trade Notice 20/2025-26, 02-01-2026): **2.75% p.a.** on export credit for MSMEs, capped at ₹50 lakh/yr, positive HSN list only, pilot run via RBI/banks. Other components: check the operational guidelines `[VOLATILE]` | Your bank (eligible HSN) | dgft.gov.in |
| **Market Access Initiative (MAI)** | Grants for market development through EPCs | Check `[VOLATILE]` | — | commerce.gov.in |

## Key interactions and exclusions (check every time)
- **Drawback vs. RoDTEP**: generally both can be claimed (they neutralise different taxes), subject to the conditions on the SB. Some RoDTEP exclusions apply, e.g. items in restricted/prohibited lists, certain SEZ/EOU conditions historically, deemed exports, and goods exported under transhipment or re-export `[VOLATILE]`.
- **Drawback + IGST refund**: the "higher rate of drawback" (customs + central excise portion) can conflict with claiming an IGST refund on the same export. The drawback schedule notes govern this.
- **AA/EOU/SEZ exports**: RoDTEP was extended to them in specific notifications. Confirm coverage for the period of the SB.
- **Claim mechanics**: you have to declare the claim **on the shipping bill** (scheme code / RoDTEP declaration). If you miss it at filing, recovery is hard or impossible.
- **Realisation**: benefits may be recovered if the proceeds are not realised within the FEMA period → EDPMS_IDPMS_EBRC.md.

## How to verify RoDTEP for a product (procedure)
1. Get the 8-digit HS code of the export product.
2. DGFT → RoDTEP → **Appendix 4R** (DTA) / **4RE** (AA/SEZ/EOU) → find the HS line: rate % of FOB, and a cap per unit if any.
3. Confirm the scheme is valid on the planned SB date (watchlist → SOURCE_REGISTRY.md).
4. Check the exclusion list (e.g. Appendix 4RD/excluded categories) `[VOLATILE]`.
5. Compute: benefit = min(FOB × rate, qty × cap). Present it as an **estimate**, and state that scrips trade at a discount when sold.
