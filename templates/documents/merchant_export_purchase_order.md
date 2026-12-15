# Merchant Export Purchase Order (to Indian manufacturer, GST @ 0.1%)

*Commercial document from a merchant exporter to a registered Indian supplier (Phase 2), for procurement at concessional GST under Notif. 40/2017-Central Tax (Rate) and 41/2017-Integrated Tax (Rate). **Every condition below is mandatory**. If any one fails, the supplier's concession is lost and the merchant ends up paying the differential tax with interest (see COMMON_MISTAKES: merchant 0.1% breach). Confirm current text with your CA `[VOLATILE]`.*

```
PURCHASE ORDER FOR SUPPLY MEANT FOR EXPORT (0.1% GST)   PO No. {{}}   Date: {{}}
Merchant exporter: {{legal name}}, {{address}}
  GSTIN: {{}}   IEC: {{}}   RCMC No. {{}} issued by {{EPC / Commodity Board}} valid to {{}}   ← mandatory
Supplier (registered person): {{legal name}}, {{address}}   GSTIN: {{}}   ← mandatory
Export order ref: {{buyer, PO no., destination country}}

1. Goods: {{description}}  HSN: {{}}  Qty: {{}} {{UQC}}  Rate: ₹{{}}  Value: ₹{{}}
2. Tax: supplier to charge GST @ 0.1% ({{CGST 0.05% + SGST 0.05% / IGST 0.1%}}) under
   Notif. 40/2017-CT(Rate) / 41/2017-IT(Rate). Tax invoice to show merchant exporter's GSTIN.
3. Delivery (mandatory): goods to move DIRECTLY from the supplier to
   {{ Port / ICD / Air cargo complex / Land customs station: ______ }}  OR
   {{ registered warehouse ______ (GSTIN ______) for aggregation before export }}
   — NOT to the merchant's own premises. Supplier to generate e-way bill showing the above
   place of delivery (see COMMON_MISTAKES: missing e-way bill).
4. Merchant exporter's undertakings:
   (a) Goods will be exported within 90 days of the date of the supplier's tax invoice.
   (b) The supplier's GSTIN and tax invoice no. will be quoted on the Shipping Bill.
   (c) Where goods are aggregated in a registered warehouse, they will move from there to the port
       under the conditions of the notification, with the warehouse receipt/acknowledgement.
   (d) A copy of the Shipping Bill / bill of export with EGM details and proof of export will be
       given to the supplier and to the supplier's jurisdictional officer within the time allowed.
5. If export does not take place within 90 days, the merchant exporter will reimburse the supplier
   the differential GST (normal rate − 0.1%) {{and interest}} — supplier may then issue the
   corresponding debit note / tax liability is settled as advised by CA.
6. Documents from supplier: tax invoice, e-way bill, packing list, {{test/quality certificate}}.
7. Payment: ₹{{}} within {{}} days of {{delivery at port / LEO}}.
8. A copy of this PO is being provided to the supplier's jurisdictional tax officer: {{office, date}}.
For {{Merchant Exporter}}                         Accepted for {{Supplier}}
Authorised Signatory {{}}                         {{name, designation, date}}
```

## Tracker (one row per supplier invoice)
| Supplier invoice no./date | 90-day deadline | SB no./date (supplier GSTIN quoted? Y/N) | LEO date | EGM | Copy sent to supplier & officer (date) |
|---|---|---|---|---|---|
| {{}} | {{}} | {{}} | {{}} | {{}} | {{}} |

## Notes
- Conditions as summarised: merchant registered with EPC/Commodity Board; export within 90 days of supplier invoice; goods direct to port/ICD/registered warehouse; SB shows supplier GSTIN + invoice no.; proof of export to supplier.
- The merchant exports under LUT (or IGST paid) on its own invoice; the separate 3-month Rule 96A clock applies to the merchant's export invoice under LUT.
- Workflow: `workflows/merchant_export.md`. Deadlines → `templates/compliance_calendar.md`.
