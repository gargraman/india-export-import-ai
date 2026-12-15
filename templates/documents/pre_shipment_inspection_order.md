# Pre-Shipment Inspection (PSI) Order

*Commercial document — instruction from the buyer/importer to a third-party inspection agency, copied to the supplier (Phase 4). **The agency's booking form takes precedence**; attach this as the scope. Link the PSI result to payment in the PO/contract.*

```
INSPECTION ORDER No. {{}}                              Date: {{}}
Client: {{importer legal name, IEC, contact}}
Agency: {{name, office}}                               Inspection type: ☐ DUPRO  ☐ Final random (FRI)  ☐ Loading supervision
Supplier / factory: {{name, address, contact}}         PO / contract no.: {{}}
Product: {{description, model, colour/size breakdown}}  Order qty: {{}}  Ready-for-inspection date: {{}}
Specification reference: Annex A (signed spec), approved golden sample {{ref}}

1. Sampling: ISO 2859-1, General Inspection Level {{II}}; AQL critical {{0}} / major {{2.5}} / minor {{4.0}}
   Final inspection only when ≥ {{80/100}}% of goods are packed.
2. Checks:
   a) Quantity: packed vs ordered; carton count
   b) Workmanship / visual defects against defect list (Annex B)
   c) Dimensions, weight, materials, colour vs spec
   d) Function / safety tests: {{e.g. hi-pot, run test, drop test}}
   e) Marking & labelling: BIS/CRS R-no. and standard mark {{}}, WPC, Legal Metrology declarations,
      country of origin, carton marks per packing instruction
   f) Packing: carton strength, ISPM-15 stamp on wood, palletisation, moisture
   g) Documents: test reports, certificates valid for this factory/model
3. Loading supervision (if ordered): container condition, count, sealing; record container & seal nos.
4. Report (within 24 h of inspection) must state: order details, sample size, defects found by class
   with photos, test results, label/marking photos, carton and container photos, seal nos.,
   overall result PASS / FAIL / PENDING with reasons.
5. Result rule: FAIL if defects exceed AQL in any class, any critical defect, or any regulatory
   marking missing. FAIL → supplier re-works and pays re-inspection.
6. Payment link: balance payment / LC document (inspection certificate in field 46A) only against a
   PASS report signed by the agency. A FAIL may not be overridden by the supplier.
Invoice to: {{client}}   Report to: {{emails}}
```

## Notes
- Name the agency and the certificate wording exactly in the LC if paying by LC (`lc_application_data_sheet.md`). Never accept an LC inspection certificate "signed by the applicant" when you are the exporter.
- PSI checks only a sample. Keep contractual remedies for latent defects (`quality_rejection_notice.md`).
