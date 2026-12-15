# Import Purchase Order (to foreign supplier)

*Commercial document from the Indian importer to the foreign supplier (Phase 2). Use with `sales_contract.md` for first or high-value deals. The PO turns Indian compliance requirements into supplier obligations before production starts.*

```
PURCHASE ORDER No. {{PO/2026-27/001}}                  Date: {{DD-MM-YYYY}}
Buyer/Importer: {{legal name as per IEC}}, {{address}}  IEC: {{}}  GSTIN: {{}}
Supplier: {{legal name}}, {{address, country}}, Reg. no. {{}}
Ref: Proforma Invoice No. {{}} dated {{}} / Contract No. {{}}

1. Goods: {{technical description, model, brand}} — HS (indicative) {{}} — spec sheet Annex A (signed)
   Qty: {{}} {{UQC}} ± {{%}}   Unit price: {{currency}} {{}}   Total: {{}}
   Incoterm: {{FOB Ningbo}}, Incoterms® 2020
2. Indian regulatory requirements (supplier to comply BEFORE shipment):
   BIS/CRS registration no. {{R-xxxxxxx}} for manufacturer {{}} / model {{}} — marked on product & pack
   WPC ETA no. {{}} (radio equipment)   EPR / other: {{}}
   Goods not to be shipped until these numbers are confirmed in writing (W-05).
3. Labelling (retail packs, Legal Metrology (Packaged Commodities) Rules): importer name & address,
   common/generic name, net quantity, month & year of manufacture/import, MRP (incl. taxes),
   country of origin, consumer-care details — artwork Annex B, approved by us before printing (W-63).
4. Packing & marking: per `packing_marking_instruction` Annex C; ISPM-15 wood only (W-26);
   carton marks/numbering identical on cartons, packing list and B/L.
5. Inspection: pre-shipment inspection by {{agency}} at supplier's premises, AQL {{General II, 0/2.5/4.0}};
   shipment and balance payment only after PASS report (Annex D).
6. Origin: goods originate in {{country}}. If preferential duty is claimed under {{FTA}}, supplier will provide
   the certificate of origin AND, on request, the origin information (process, materials, cost data)
   needed by the importer under CAROTAR 2020 Rule 4 / Form I, within {{10}} days of request (W-33).
7. Documents required (originals/copies, by courier/email before vessel arrival):
   commercial invoice (itemised FOB/freight/insurance), packing list, full set B/L / AWB,
   certificate of origin {{pref./non-pref.}}, test reports, PSI report, {{insurance cert if CIF}}, MSDS (if any chemical/battery).
8. Payment: {{30% advance by TT, 70% against copy B/L + PSI pass / LC at sight}} to:
   {{beneficiary name = supplier legal name, bank, account/IBAN, SWIFT}}.
9. BANK-DETAIL CHANGE PROTOCOL: any change in beneficiary bank details is valid only if confirmed by
   signed letter AND by a call-back from us to {{pre-agreed phone no./contact}}. We will not pay
   to changed details received by email alone (W-11).
10. Latest shipment date: {{}}; partial {{allowed/not}}; transhipment {{allowed/not}}; delay LDs {{% per week, cap}}.
11. Warranty {{months}}; non-conforming goods: replacement / refund / re-export at supplier's cost.
12. Governing terms: Sales Contract No. {{}} / if none — governing law {{}}, arbitration {{rules, seat}}.
Please sign and return as acceptance within {{3}} working days.
For {{Buyer}}                                    Accepted for {{Supplier}}
Authorised Signatory: {{name, designation}}      {{name, designation, date, stamp}}
```

## Notes
- BIS/CRS and WPC registrations are per manufacturer + model; a different factory or model needs its own number `[VOLATILE]`.
- Declare the true transaction value; refuse "lower invoice" offers (W-15).
