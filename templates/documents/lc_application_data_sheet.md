# Import LC Application: Data Sheet (MT700 field map)

*Preparation sheet for the Indian importer (Phase 3). It is **not** the bank's LC application form: **your bank's application form / trade portal takes precedence**. Fill this first, agree it with the supplier as a draft, then key it into the bank's form. LC governed by UCP 600; document examination per ISBP 821.*

| MT700 field | Meaning | Your entry | Tip to avoid discrepancies |
|---|---|---|---|
| 40A | Form of credit | {{Irrevocable}} | Add "Transferable" only if the supplier really needs it |
| 31D | Expiry date and place | {{date}} / {{India — issuing bank counters}} | Expiry at your bank's counters protects you; supplier will want expiry in their country |
| 50 | Applicant | {{legal name, address as per IEC}} | Exactly as IEC/GSTIN (W-03) |
| 59 | Beneficiary | {{supplier legal name, address}} | Must match supplier's bank account name |
| 32B | Currency, amount | {{USD 50,000.00}} | |
| 39A | Tolerance (%) | {{±5/5}} | Match the qty tolerance in the contract; UCP Art. 30 "about" = ±10% |
| 41a | Available with … by … | {{any bank / advising bank}} by {{payment / acceptance / deferred payment / negotiation}} | Sight = payment; usance = acceptance/deferred |
| 42C / 42a | Drafts at … / drawee | {{sight / 90 days from B/L date}} on {{issuing bank}} | Omit drafts if not needed |
| 43P | Partial shipments | {{allowed / not allowed}} | Same as contract |
| 43T | Transhipment | {{allowed / not allowed}} | Most container routes tranship; "not allowed" invites discrepancies |
| 44A / 44E | Place of receipt / port of loading | {{}} | Name a port or "any port in China" consistent with the Incoterm |
| 44F / 44B | Port of discharge / final destination | {{Nhava Sheva, India}} | |
| 44C | Latest shipment date | {{}} | Realistic: production + vessel schedule + buffer |
| 45A | Goods description | {{short description, qty, unit price, Incoterm FOB Ningbo, Incoterms® 2020, PI no.}} | Short and exact; long specs belong in the contract, not the LC |
| 46A | Documents required | {{signed commercial invoice ×3; packing list; full set clean on-board B/L to order of issuing bank, notify applicant, freight {{collect/prepaid}}; CoO; inspection certificate by {{agency}}; insurance (if CIF/CIP, 110%)}} | Only documents that someone controls and can issue; name the issuer of the inspection cert |
| 47A | Additional conditions | {{documents must show LC no.; third-party documents acceptable; BIS R-no. on invoice}} | No conditions without a document to evidence them (UCP Art. 14(h) ignores them) |
| 48 | Period for presentation | {{21}} days after shipment, within validity | |
| 49 | Confirmation instructions | {{without / may add / confirm}} | Confirmation cost usually beneficiary's |
| 71D | Charges | {{All charges outside India for beneficiary's account}} | |
| 78 / 57a | Instructions to bank / advise through | {{supplier's bank SWIFT}} | |

## Incoterm alignment
| Incoterm | B/L freight notation | Insurance document in 46A? |
|---|---|---|
| FOB / FCA | Freight collect | No — you insure in India (open policy) |
| CFR / CPT | Freight prepaid | No — you insure |
| CIF / CIP | Freight prepaid | Yes, 110% CIF/CIP value, institute cargo clauses as agreed |

## Notes
- After shipment: retire documents, file the BE, and submit the BE to the bank for IDPMS closure (`bank_letters.md` L3).
- Margin, limits and LC commission are bank-specific `[VOLATILE]`.
- An LC protects payment terms, not quality: pair it with a pre-shipment inspection certificate in 46A (`pre_shipment_inspection_order.md`).
