# Commercial Invoice (Export Invoice cum Tax Invoice)

*Commercial document. Many exporters issue a single "Export Invoice cum Tax Invoice" that meets both customs/bank needs and CGST Rule 46. If you issue separate GST and commercial invoices, **the invoice number, date and value must be identical** wherever the SB and GSTR-1 link them (W-62).*

```
                                   EXPORT INVOICE CUM TAX INVOICE
Invoice No.: {{EXP/2026-27/001}}            Date: {{DD-MM-YYYY}}
Exporter (legal name as per IEC): {{}}
Address: {{}}                                 State & code: {{}}
IEC: {{}}   GSTIN: {{}}   PAN: {{}}   AD Code: {{}}   RCMC: {{if any}}
Buyer (if different from consignee): {{name, address, country, tax ID}}
Consignee: {{name, address, country}}          Notify party: {{}}
Buyer's order no./date: {{}}                  Contract ref: {{}}
Country of origin of goods: INDIA             Country of final destination: {{}}
Pre-carriage by: {{}}    Place of receipt: {{}}
Vessel/Flight: {{}}      Port of loading: {{}}   Port of discharge: {{}}   Final destination: {{}}
Terms of delivery: {{FOB Nhava Sheva}}, Incoterms® 2020
Terms of payment: {{e.g. 30% advance, 70% D/P at sight through {{bank}}}}
Currency: {{USD}}        Place of supply: Outside India (export)

| # | Marks & Nos | Description of goods (technical) | HS (8-digit) | Qty | UQC | Unit price | Amount |
|---|-------------|----------------------------------|--------------|-----|-----|------------|--------|
| 1 | {{1-20}}    | {{}}                              | {{}}         | {{}}| {{}}| {{}}       | {{}}   |
                                                         FOB value: {{}}
                                                         Freight (if CFR/CIF): {{}}
                                                         Insurance (if CIF): {{}}
                                                         TOTAL ({{currency}}): {{}}
Amount in words: {{}}
Total packages: {{}}   Net weight: {{}} kg   Gross weight: {{}} kg

GST: {{Choose ONE endorsement (CGST Rule 46):}}
   "SUPPLY MEANT FOR EXPORT UNDER BOND OR LETTER OF UNDERTAKING WITHOUT PAYMENT OF INTEGRATED TAX"
        LUT ARN: {{}}  valid FY {{}}
   — OR —
   "SUPPLY MEANT FOR EXPORT ON PAYMENT OF INTEGRATED TAX"
        Taxable value (INR @ {{rate}}): {{}}  IGST @ {{}}%: {{}}

Export benefit intent (for SB declaration): {{RoDTEP / Drawback / AA no. / None}}
LC no. & date (if any): {{}}   Issuing bank: {{}}
Payment instructions: Beneficiary {{exact legal name}}, Bank {{}}, A/c {{}}, SWIFT {{}}
   → "Please quote invoice no. {{}} in the payment reference."

Declaration: We declare that this invoice shows the actual price of the goods described and
that all particulars are true and correct.
For {{Exporter}}                                         Authorised Signatory: {{name, designation}}
```

## Notes
- Description must match the PL, SB and (if any) LC wording (DOCUMENT_STANDARDS §3).
- The INR value for GST uses the exchange-rate rules under GST valuation `[VOLATILE]`. Confirm with your CA.
- **Import side:** send this field list to your supplier as "what our invoice must contain". The minimum is IEC name/address as consignee, HS, origin, Incoterm, itemised values, and freight/insurance split.

> ⚠️ **WARNING:** Put the payment reference instruction on the invoice. Unreferenced remittances are the most common cause of open EDPMS entries (W-54).
