# Workflow: Business onboarding (zero → first shipment)

**Load:** references/BUSINESS_ESTABLISHMENT.md, SOURCE_REGISTRY.md. Add BANKING_DOCUMENTATION.md for Phase 4 and PRODUCT_COMPLIANCE.md for Phase 3.

**Visual:** render the steps you give as a coloured flow with `scripts/render_flow.py` (SKILL.md §4 flow rule). Starting point: `scripts/examples/flows/onboarding.json`; change it to the user's facts and triggered W-IDs.
**Output template:** templates/onboarding_checklist.md. Data to collect before filing: `templates/documents/registration_data_prep_sheet.md`. Recurring dates: `templates/compliance_calendar.md` (`scripts/exim_dates.py compliance --fy YYYY`).

## Step 0 — Discovery (if not already known)
Ask about: Q1 purpose, Q2 structure, Q3 product, Q5 size, Q6 readiness (SKILL.md §1). Skip anything already answered. **Start the plan at the user's readiness level** (e.g. if they already have an IEC, begin at Phase 2 ICEGATE).

## Step 1 — Recommend the entity (only if not yet registered)
Use the comparison in BUSINESS_ESTABLISHMENT §1. Give 2–3 options, recommended first, with a one-line reason each. Flag that the IEC is PAN-linked, so changing the entity later means redoing the registrations.

## Step 2 — Produce the phased plan
For each phase give: MUST / CONDITIONAL / OPTIONAL · dependency · expected cost (verified or "check portal") · authority · official link.

| Phase | MUST | CONDITIONAL (state the condition) | OPTIONAL |
|---|---|---|---|
| 1 Foundation | PAN; entity registration (if Co/LLP); current account at an AD bank; accounting setup | TAN (if TDS applies); DSC (Co/LLP filings) | Udyam |
| 2 EXIM onboarding | IEC; AD code at port (**exports**) | ICEGATE registration (exporters / self-filers; strongly recommended for all); GSTIN (trading: practically MUST; see the nuance); RCMC (if claiming FTP benefits); LUT (exports without IGST) | — |
| 3 Product readiness | HS code (candidates → confirmed); ITC(HS) policy check | Product licences/certifications per PRODUCT_COMPLIANCE matrix; Legal Metrology registration (retail packs); EPR | Advance ruling for high-stakes classification |
| 4 Financial readiness | Choose the AD bank; get its EXIM document checklist; agree payment terms | LC/BG limits (if using LC); SBLC arrangement for advances (if the bank requires it) | ECGC cover; forex hedging; trade credit |
| 5 Operational readiness | Supplier/buyer contract; Incoterm; customs broker; logistics | Pre-shipment inspection (strongly advised for new suppliers); insurance (per Incoterm) | Freight-forwarder contract |
| 6 Ongoing | IEC annual update (Apr–Jun); EDPMS/IDPMS reconciliation; GST returns; record keeping | LUT renewal each FY; RCMC renewal; EPR annual returns; incentive claims | Policy-change monitoring subscription |

## Step 3 — Show the critical path
Use the dependency graph in BUSINESS_ESTABLISHMENT §3. Call out that **product certifications (BIS/CRS) can take the longest**, so start them in parallel with Phase 1 if the product is known.

## Step 4 — Cost summary
Only government fees you have verified, plus "professional fees vary: typical CA/CS fees should be quoted by the provider". Don't make up numbers.

## Step 5 — One next action
For example: "Apply for IEC on dgft.gov.in today. You'll need the PAN, a cancelled cheque and address proof."
