# LC Scrutiny Checklist (exporter, received LC): {{LC no.}}

*Checklist for the Indian exporter (Phase 3). Run it on the **draft** LC if possible, and always on the LC as advised, **before** production or booking. Governed by UCP 600; banks examine documents per ISBP 821 (W-53).*

**Issuing bank:** {{}} · **Country:** {{}} · **Advised through:** {{your bank}} · **Amount:** {{}} · **Received on:** {{}}

| # | Check | Result | Action if failed |
|---|---|---|---|
| 1 | **Authenticated**: received from your advising bank via SWIFT (MT700/MT710), not a PDF/email/"MT760 copy" from the buyer | | 🛑 Treat as not an LC; do not ship (see COMMON_MISTAKES: unauthenticated LC/MT760) |
| 2 | Issuing bank standing & country risk (rating, sanctions, FX transfer delays) | | Ask for confirmation (field 49) by a bank you accept |
| 3 | Irrevocable; governed by UCP 600 (field 40E) | | Amend |
| 4 | Beneficiary name/address exactly as yours (IEC) | | Amend |
| 5 | Amount, currency and tolerance (39A) cover the contract qty/price | | Amend |
| 6 | Latest shipment date (44C) achievable: production + inland + vessel cut-off + buffer | | Amend before shipping |
| 7 | Expiry (31D) place in India / at your bank; presentation period (48) ≥ 21 days and realistic for document turnaround | | Amend |
| 8 | Ports/places (44A–44F) match the contract and Incoterm; partial/transhipment (43P/43T) allowed if your route tranships | | Amend |
| 9 | Goods description (45A) matches your invoice wording exactly; Incoterm + "Incoterms® 2020" | | Amend |
| 10 | **Every document in 46A is one you can actually produce**, from an issuer you control or can get on time (e.g. CoO, inspection cert, legalisation) | | Amend / delete |
| 11 | **Soft clauses** — red flags: inspection cert "signed by applicant", "payment after goods approved", "LC operative only on further amendment", documents issued by the buyer's nominee | | 🛑 Amend; otherwise it is not a payment guarantee |
| 12 | Additional conditions (47A) compliant with Indian rules (e.g. no boycott clauses, B/L consigned to order) | | Amend |
| 13 | Availability (41a) / tenor (42C) match agreed terms (sight vs usance); usance interest borne by {{}} | | Amend |
| 14 | Charges (71D): outside-India charges for applicant if agreed; confirmation charges | | Amend or price in |
| 15 | Insurance requirements consistent with Incoterm (CIF/CIP only) | | Amend |
| 16 | Consistent with sales contract and proforma in every field | | Amend |

## Decision
☐ Accept as is · ☐ **Request amendment before shipment** (list: {{}}) · ☐ Reject / revert to advance payment

Amendment request sent to buyer on {{date}}; amendment received via advising bank on {{date}}.

## Notes
- Amend **before** shipping. Once shipped, a discrepancy means payment depends on the buyer's waiver and you lose the protection of the LC.
- Under UCP 600 Art. 16, the bank has 5 banking days to examine. Under Art. 14(h), conditions with no document attached are disregarded. Under Art. 18(c), the invoice must match the LC description.
- Never backdate a B/L or alter documents to fit the LC. That is fraud.
- Draft the bill of exchange with `documents/bill_of_exchange.md` (LC "drawn under" clause).
