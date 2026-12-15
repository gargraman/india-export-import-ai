# Courier Shipment Pack (authority letter + declaration + checklist)

*Letters and a checklist. Couriers (DHL, FedEx, UPS, Aramex, Blue Dart etc.) have their own KYC forms and online declarations, and **their format takes precedence**. Use this pack to make sure nothing is missed. Categories and value limits are `[VOLATILE]` → LOGISTICS_PARTNERS_AND_COURIER.md §4.*

## A. Authority letter to the courier (on letterhead)
```
To: {{Courier company}}, {{station}}                                  Date: {{}}
Subject: Authority to file courier declaration — AWB No. {{}}

We, {{legal name as per IEC}} (IEC {{}}, GSTIN {{}}, PAN {{}}), authorise {{Courier}}, an Authorised
Courier, to file the {{Courier Shipping Bill (CSB-V, commercial export) / Courier Bill of Entry ({{category}})}}
on our behalf for the above AWB.

Shipment details: Invoice No. {{}} dated {{}}, value {{currency amount}}, {{packages}} pkgs, {{gross kg}} kg.
For exports: AD Code {{}}; GST: {{under LUT ARN {{}} without payment of IGST / with payment of IGST}};
Export benefit claimed: {{None / as per law}}.
The goods are {{commercial goods sold to {{buyer}} / samples free of charge / gift}} and are correctly
described in the attached invoice. They {{do not}} contain dangerous goods.

Please provide a copy of the filed {{CSB/CBE}} for our records.
Authorised Signatory: {{}}
```

## B. Checklist before handing over
- [ ] KYC submitted (entity PAN, GSTIN, IEC, address proof, signatory ID)
- [ ] Commercial invoice (`commercial_invoice.md`) + packing list, **3 copies** taped in a document pouch
- [ ] Category correct: **commercial sale = commercial** (CSB-V for exports). Never "gift/sample" (W-42)
- [ ] Exports: AD code registered for the courier terminal `[VOLATILE]`; LUT valid
- [ ] Imports: value within the CBE-XIII limit, or plan regular clearance (W-43)
- [ ] DG check: lithium batteries / liquids / aerosols / magnets → DG declaration + MSDS, or a non-DG declaration (`non_dg_declaration.md`)
- [ ] Declared value / insurance purchased (W-44)
- [ ] Filed CSB/CBE copy received and checked (IEC, value, category) (W-41)
