# Bill of Exchange (Draft): Sight / Usance, D/P / D/A / LC

*Commercial document drawn by the exporter on the buyer (collection) or on the bank named in the LC (Phase 3). Issued in two originals ("First" and "Second of Exchange"); paying one cancels the other. **The bank's format or pre-printed draft takes precedence**. Under an LC, follow fields 42C/42a exactly.*

### A. Sight draft (D/P, URC 522)
```
No. {{EXP/BOE/001}}                                Place & date: {{Mumbai, DD-MM-YYYY}}
Exchange for {{USD 25,000.00}}
At SIGHT of this FIRST of Exchange (SECOND of the same tenor and date being unpaid)
pay to the order of {{our bank: name, branch}} the sum of {{US Dollars twenty-five thousand only}}
for value received.
Documents against PAYMENT.   Invoice No. {{}} dated {{}}
To (drawee): {{buyer legal name, address}}
For {{Exporter legal name}}                         Authorised Signatory {{name}}
```

### B. Usance draft (D/A)
```
No. {{}}                                           Place & date: {{}}
Exchange for {{currency amount}}
At {{90}} DAYS AFTER {{SIGHT / B/L DATE dd-mm-yyyy}} of this FIRST of Exchange (SECOND of the same
tenor and date being unpaid) pay to the order of {{our bank}} the sum of {{amount in words}}
for value received.  Documents against ACCEPTANCE.  Invoice No. {{}} dated {{}}
To (drawee): {{buyer}}
For {{Exporter}}                                    Authorised Signatory {{}}
[Acceptance space for drawee: "Accepted payable on {{maturity date}} at {{bank}}" — signature]
```

### C. Under a Letter of Credit
```
No. {{}}                                           Place & date: {{}}
Exchange for {{amount ≤ LC balance}}
At {{SIGHT / xx DAYS AFTER B/L DATE — as per LC field 42C}} of this FIRST of Exchange (SECOND
unpaid) pay to the order of {{negotiating/our bank}} the sum of {{amount in words}}
for value received.
DRAWN UNDER {{issuing bank name}}, Documentary Credit No. {{}} dated {{}}
To (drawee): {{bank named in LC field 42a — NOT the applicant, unless the LC says so}}
For {{Exporter}}                                    Authorised Signatory {{}}
```
The SECOND of Exchange is identical except "At sight of this SECOND of Exchange (FIRST of the same tenor and date being unpaid)".

## Notes
- Amount in figures and words must agree and must not exceed the invoice or LC amount. Tenor must match the contract or LC.
- Under UCP 600 Art. 6(c), an LC must not be available by a draft drawn on the applicant. If it is, flag it in `lc_scrutiny_checklist.md`.
- Stamp duty on bills of exchange is governed by Indian stamp law `[VOLATILE]`; follow your bank's practice.
- Lodge with the collection instruction (`bank_letters.md` L9). D/A gives up control of the goods on acceptance only, so consider ECGC cover.
