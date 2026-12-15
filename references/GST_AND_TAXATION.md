# GST & TAXATION (EXIM view)

Instrument metadata → SOURCE_REGISTRY.md. Rates `[VOLATILE]`.

## 1. Current structure (since 22-09-2025, "GST 2.0")
- Main slabs **5% / 18% / 40%**, plus 3% for gold/silver/jewellery and a few special rates. The 12% and 28% slabs were removed.
- **Compensation cess removed for most goods** from 22-09-2025, and nil for tobacco/pan masala from 01-02-2026. Those goods moved to 40% GST plus central excise / Health Security se National Security Cess `[VOLATILE]`.
- Import IGST follows the domestic rate for the same goods.
- Always check the current rate for the exact HSN in the CBIC rate notifications. Do not rely on old slab tables.

## 2. Imports
| Point | Rule |
|---|---|
| Tax | IGST + (cess, if applicable), collected by customs with the BE |
| ITC | Available to a registered person if the goods are used in the course of business for taxable supplies; the BE is the eligible document; claimed through GSTR-2B/ICEGATE data in GSTR-3B |
| ITC blocked | Under s.17(5) (e.g. certain motor vehicles, personal use) and where the outward supply is exempt |
| Cash-flow impact | IGST is paid upfront at import and recovered only when set off against output tax. **That is working capital, not a saving.** |
| Unregistered importer | IGST becomes a sunk cost |

## 3. Exports (zero-rated supplies, IGST Act s.16)
Two routes. Pick one per shipment:

| Route | How | Refund | Best when |
|---|---|---|---|
| **A. Under LUT, without IGST** | File LUT (RFD-11) each FY; invoice marked "supply meant for export under LUT without payment of IGST" | Refund of **accumulated ITC** via RFD-01 | Most exporters; avoids blocking cash in IGST |
| **B. With payment of IGST** | Charge IGST on the export invoice, paid via ITC or cash | **Automatic refund** via SB + GSTR-1 Table 6A + GSTR-3B match | When ITC is large and the auto-refund flow is reliable for you |

Common refund failures: mismatched invoice numbers or values between the SB and GSTR-1, a missing EGM, a wrong bank account in ICEGATE, PFMS validation failures, or an IGST/drawback rate-choice conflict. → EDPMS_IDPMS_EBRC.md §4 (troubleshooting) and `templates/documents/customs_letters.md` C5.

**Provisional refund:** for zero-rated supplies (LUT route), CGST s.54(6) provides a **provisional refund of 90%** of the claim, subject to conditions and risk-based processing `[VOLATILE]`.
**AA/EPCG exporters:** inputs imported duty-free under AA/EPCG have historically restricted the IGST-paid refund route (the Rule 96(10) history). Check the current position with your CA before choosing the IGST-paid route.

**Services exports:** export of services needs **payment received in convertible foreign exchange or INR where RBI permits** (IGST Act s.2(6)). Place-of-supply rules decide whether it is an export at all.

## 4. Direct-tax touchpoints (flag only, then refer to a CA)
- TDS/TCS on foreign remittances (Income Tax Act; Form 15CA/15CB where applicable) `[VOLATILE]`. Many import-of-goods payments fall outside 15CA/CB by RBI/CBDT exclusion lists, but banks may still ask for declarations.
- TDS on domestic freight, broker or professional payments within India.
- Transfer pricing for related-party EXIM.

## 5. Common errors to prevent
- Treating IGST ITC as a cost reduction in landed cost. Show it as **recoverable**.
- Export invoice in the wrong currency or with wrong details, so the SB and GSTR-1 don't match.
- Forgetting to renew the LUT on 1 April. Exports then technically require IGST payment.
