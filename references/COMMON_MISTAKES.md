# COMMON MISTAKES & PROACTIVE WARNINGS CATALOGUE

*Last verified: 2026-12-15 (skill-wide source pass). Facts tagged `[VOLATILE]` must still be re-checked live before quoting.*

This is the skill's **early-warning system**. Before answering anything about a shipment, a payment or a document, scan the *Trigger* column. Surface every triggered warning using the format in SKILL.md §4A, **most severe first, at most 5**. Group the rest under "Other things to watch" as one-liners.

Severity: 🛑 **STOP** = illegal, irreversible, or likely confiscation / total loss · ⚠️ **WARNING** = significant money loss, penalty, or delay · 💡 **TIP** = cheap prevention.

Each entry gives **Trigger** (when to raise it) → **Mistake** → **Consequence** → **Prevention**.

---

## A. Setup & registrations

| ID | Sev | Trigger | Mistake | Consequence | Prevention |
|---|---|---|---|---|---|
| W-01 | ⚠️ | Any IEC holder, Apr–Jun or "IEC inactive" | IEC not updated annually | IEC deactivated, so shipments can't be filed | Update on DGFT every April–June, even with no changes |
| W-02 | ⚠️ | First export | AD code not registered at the port/ICD/courier terminal | SB can't be filed; cargo misses the vessel | Register the AD code on ICEGATE for **each** port before the cargo moves |
| W-03 | ⚠️ | Entity name/address variants | Name/address on invoice, B/L, BE differs from IEC/GSTIN | BE amendment, ITC mismatch, bank rejection | Use the **exact** IEC name and address on every document |
| W-04 | ⚠️ | Export without IGST | LUT not renewed for the new FY | Exports technically need IGST payment; refund trouble | File RFD-11 at the start of each FY |
| W-05 | 🛑 | Product regulated (BIS/CRS, WPC, FSSAI, CDSCO, EPR) | Goods shipped before the certification/licence is in hand | Detention, re-export or destruction at your cost | No booking until the licence/registration number exists for **that model + manufacturer** |
| W-06 | ⚠️ | Export of goods under LUT where the invoice is raised well before shipment, or the vessel/production slips | Goods not exported within **3 months of the invoice date** (Rule 96A) | IGST + interest payable within 15 days of the lapse; LUT can be withdrawn until paid | Raise the export invoice close to shipment; diarise the 3-month date (`scripts/exim_dates.py`); seek an extension before expiry or pay IGST + interest promptly (GST_AND_TAXATION.md §3) |
| W-07 | ⚠️ | Importing steel, aluminium/copper/other non-ferrous metals, coal, or paper/paperboard | No **SIMS / NFMIMS / CIMS / PIMS** registration before the BE | BE cannot be filed/assessed; demurrage while you register; possible penalty for a non-compliant import | Register on the DGFT portal before the BE (₹500 each; PIMS valid 75 days) `[VOLATILE]` (PRODUCT_COMPLIANCE.md §1) |
| W-08 | ⚠️ | Exporting rice, wheat, sugar, onion or other policy-sensitive agri goods | Assuming the export policy at quotation still applies on the LEO date | Ban, MEP, export duty or STE route imposed overnight; cargo stuck at port; buyer damages claim | Re-check ITC(HS) Schedule II on the expected LEO date; government-action force-majeure clause in the contract (DGFT_AND_FTP.md §Agri) |
| W-09 | ⚠️ | Export priced with RoDTEP near a scheme end date (now: LEO on/after 01-01-2027) | Quoting RoDTEP for a shipment whose **LEO** falls after the scheme's end | Benefit not available; the margin was built on money that never comes | Eligibility and rate follow the **LEO date** (Circular 55/2026-Cus); price without RoDTEP unless an extension is notified; re-check dgft.gov.in after 25-12-2026 (EXPORT_INCENTIVES.md) |

## B. Contracting & suppliers

| ID | Sev | Trigger | Mistake | Consequence | Prevention |
|---|---|---|---|---|---|
| W-11 | 🛑 | Supplier sends "new bank details" | Paying changed details from an email | Business-email-compromise fraud; money unrecoverable | Verify by phone on a known number; the beneficiary name must match the supplier |
| W-12 | ⚠️ | New supplier, advance requested | 100% advance to an unknown supplier | Non-shipment or substandard goods with no recourse | Partial advance + balance against B/L copy/inspection, LC, or SBLC |
| W-13 | ⚠️ | No written contract | PI-only deal with no specs, quality, delivery, dispute terms | Disputes unwinnable; bank may question the transaction | Use the sales contract template; attach the spec sheet |
| W-14 | ⚠️ | Incoterm vague ("CIF" with no port/version) | Incoterm without named place and "Incoterms 2020" | Cost and risk disputes | Write it like "FOB Ningbo, Incoterms® 2020" |
| W-15 | ⚠️ | Supplier says "we'll declare lower value to save duty" | Under-invoicing | Confiscation, penalty, criminal exposure; FEMA breach; customs rejects the value anyway | Refuse. Declare the true transaction value. |
| W-16 | 🛑 | Buyer sends an LC/SBLC by e-mail or PDF, or someone offers an "MT760 lease/monetisation" | Shipping against an **unauthenticated LC/SBLC**, or paying a fee for a "leased" instrument | Goods shipped with no payment security; fee lost to fraudsters | Accept only LCs/SBLCs **advised and authenticated through your bank via SWIFT**; "MT760 leasing" offers are scams (TRADE_FINANCE.md §5) |
| W-17 | ⚠️ | Merchant export buying at **0.1% GST** | Export more than **90 days** after the supplier's invoice, supplier's GSTIN/invoice no. missing from the SB, goods not moved directly to the port/registered warehouse, no RCMC, or SB/EGM copy not sent to the supplier | Supplier loses the concession and is liable for **full GST + interest**; it recovers from you; supplier relationship and dispute | PO with the 0.1% conditions; supplier GSTIN + invoice no. on the SB; track the 90-day date; send SB + EGM copy to the supplier (`workflows/merchant_export.md`, GST_AND_TAXATION.md §3A) |

## C. Freight & logistics partners

| ID | Sev | Trigger | Mistake | Consequence | Prevention |
|---|---|---|---|---|---|
| W-21 | ⚠️ | Import bought on CIF/CFR, especially from China | Ignoring **destination charges** charged by the supplier's nominated forwarder | Cheap freight upfront, then inflated DO/THC/"handling" bills that must be paid to get the goods | Prefer FOB with your own forwarder, or get destination charges quoted in writing before you agree to CIF |
| W-22 | ⚠️ | Quote comparison | Comparing freight quotes that don't itemise local charges/free days | "Cheapest" quote ends up most expensive | Use the all-inclusive quote checklist |
| W-23 | ⚠️ | Import arrival | BE filed late / docs not ready at arrival | Port/CFS demurrage + container detention per day; late-filing charges | Advance BE filing; pre-alert docs **before** the vessel arrives |
| W-24 | ⚠️ | Forwarder issuing HBL | Unregistered NVOCC/forwarder issuing B/L | B/L worthless in a dispute or insolvency | Check MTO registration; use a known forwarder |
| W-25 | ⚠️ | Export FCL | VGM not declared | Container not loaded (SOLAS) | Get a weighbridge certificate; declare VGM before cut-off |
| W-26 | ⚠️ | Wooden pallets/crates | Non-ISPM-15 wood | Fumigation/rejection at destination or in India | Use ISPM-15 stamped wood or plastic pallets |
| W-27 | 🛑 | Batteries, perfumes, aerosols, chemicals, magnets | Undeclared dangerous goods | Fines, carrier bans, safety incidents, liability | Classify by UN number; provide MSDS + DG declaration; DG-accepted carrier |
| W-28 | ⚠️ | Container deposit paid | Not tracking the empty return and deposit refund | Deposit lost or deducted | Get the empty-return receipt; diarise the refund claim |
| W-29 | ⚠️ | Moving imported goods port/CFS → warehouse/factory, or export goods factory → port | No **e-way bill** (import leg: document type "Bill of Entry" with BE no./date) | Truck detained; goods seized with penalty (CGST s.129); missed vessel or demurrage | Generate the e-way bill before the truck moves; give the transporter the BE/invoice copy (GST_AND_TAXATION.md §3B) |

## D. Customs broker & clearance

| ID | Sev | Trigger | Mistake | Consequence | Prevention |
|---|---|---|---|---|---|
| W-31 | ⚠️ | CB asks for cash/personal transfer "for duty" | Paying duty outside ICEGATE | Money lost; no proof for ITC | Pay via ICEGATE e-payment; keep the challan |
| W-32 | 🛑 | CB files without showing you a checklist | Letting the CB choose HS/value/notification without your approval | **You** (the importer/exporter) bear the penalty for misdeclaration | Approve the **checklist** (draft BE/SB) in writing before filing |
| W-33 | ⚠️ | Claiming an exemption/FTA rate | Claiming a benefit without the documents (CoO, end-use, IGCR) | Duty demand + interest + penalty, possibly years later | Hold the documents before claiming; CAROTAR Form I data ready |
| W-34 | ⚠️ | Examination ordered | Nobody attends; goods repacked carelessly | Delays, damage, shortage disputes | CB or your representative attends; photos |
| W-35 | ⚠️ | Error found after filing | Ignoring a wrong BE/SB | EDPMS/refund/ITC mismatches forever | Apply for amendment (Customs Act s.149) quickly, with supporting docs |
| W-36 | 💡 | Goods rejected/unsellable after arrival | Not knowing the options | Ongoing storage charges | Options: re-export (s.74), abandonment (s.23), warehousing, return-to-origin. Decide fast (CUSTOMS_AND_TARIFF.md §11; W-37). |
| W-37 | ⚠️ | Imported goods lying uncleared (dispute, missing licence, funds, buyer backs out) | Letting the goods sit **beyond 30 days from unloading** without an extension | Custodian may **sell the goods by auction after notice** (s.48); charges keep running | Clear, warehouse, abandon (s.23) or seek an extension of time **before day 30** (CUSTOMS_AND_TARIFF.md §11) |
| W-38 | 💡 | Air import with high actual freight | Loading the full air freight into the AV | Overpaying duty | Freight in AV is capped at **20% of FOB** for air (CVR Rule 10(2) proviso); show cash freight separately (CUSTOMS_AND_TARIFF.md §2) |

## E. Courier & postal

| ID | Sev | Trigger | Mistake | Consequence | Prevention |
|---|---|---|---|---|---|
| W-41 | ⚠️ | Courier export | Courier files without your IEC/GSTIN/AD code, or in the wrong CSB category | No EDPMS entry, no proof of export, GST refund/realisation problems | Instruct in writing: CSB-V (commercial), your IEC/GSTIN/AD code, LUT/IGST status; check the filed CSB copy |
| W-42 | 🛑 | "Send it as a gift/sample" for a sale | Misdeclaring commercial goods | Confiscation/penalty; FEMA/GST non-compliance | Declare as commercial with an invoice |
| W-43 | ⚠️ | Courier import > ₹1 lakh or regulated goods `[VOLATILE]` | Expecting courier clearance | Goods held; moved to regular BE clearance with extra cost | Plan regular cargo + CB; or keep within the courier categories honestly |
| W-44 | ⚠️ | High-value courier | No declared-value cover | Courier liability capped low | Buy declared-value cover or cargo insurance |

## F. Money & banking

| ID | Sev | Trigger | Mistake | Consequence | Prevention |
|---|---|---|---|---|---|
| W-51 | 🛑 | Export on DP/DA/open account | Sending **original B/L** directly to the buyer before payment | Buyer takes the goods without paying | Originals through the bank (DP/DA) or after payment; use seaway bill/telex release only after payment |
| W-52 | ⚠️ | Air export on DP terms | AWB consigned to the buyer | Air cargo is delivered to the consignee, so DP gives no control | Consign to the buyer's bank (with its consent) or take advance/LC |
| W-53 | ⚠️ | LC received | Accepting an LC without checking the terms | Unpayable discrepancies (dates, descriptions, documents you can't produce) | Check the draft LC against the contract and logistics reality; amend before shipping |
| W-54 | ⚠️ | Export realisation | Buyer pays without the invoice/SB reference, or to another bank | EDPMS stays open; e-BRC delayed | Payment instructions on the invoice: bank, SWIFT, account, "quote invoice no." |
| W-55 | ⚠️ | Advance received from buyer / paid to supplier | Different AD bank for the advance vs the shipment | EDPMS/IDPMS matching problems (FEMA 2026 Reg 10 same-AD rule) | One AD for each transaction |
| W-56 | ⚠️ | Overdue export receivable | No extension request before the due date | Caution-list risk; Reg 13 consequences | Request an extension from the AD with reasons before the due date. The due date depends on the regime: 9 months for goods, 12 for INR exports, possibly 15 for pre-01-10-2026 shipments made during the Nov 2025–Jun 2026 relief window (confirm with the AD) (RBI_FEMA_AND_FOREX.md §0, §2) |
| W-57 | ⚠️ | Import advance, goods not coming | Not recovering the advance | Reg 12: future advances need an SBLC | Recover/repatriate; get the AD closure |
| W-58 | ⚠️ | Landed cost | Treating IGST ITC as profit, or forgetting IGST cash at the port | Cash crunch at clearance; inflated margin | Fund IGST upfront; show it as recoverable |
| W-59 | 💡 | Big FX exposure | Unhedged long payment terms | Margin wiped out by INR moves | Forward cover for contracted exposure |
| W-60 | ⚠️ | Export proceeds received through a payment gateway / cross-border payment aggregator (PA-CB) | Receipt not mapped to the SB in **EDPMS** (no transaction-level data), or a transaction above the **₹25 lakh** PA-CB cap `[VOLATILE]` | EDPMS stays open; no e-BRC; GST refund and incentives blocked; realisation-default risk | Use an RBI-authorised PA-CB; tag every receipt with invoice + SB/CSB no.; send the settlement report to the AD monthly (EDPMS_IDPMS_EBRC.md §6) |

## G. Documents

| ID | Sev | Trigger | Mistake | Consequence | Prevention |
|---|---|---|---|---|---|
| W-61 | ⚠️ | Any shipment | Mismatches across invoice / PL / B/L / SB-BE / LC / GST invoice (quantity, weight, value, description, HS, marks) | Customs queries, LC refusal, refund failure | Run the matching matrix (DOCUMENT_STANDARDS.md §3) before release |
| W-62 | ⚠️ | Export with IGST refund | SB invoice ≠ GSTR-1 Table 6A invoice | IGST refund stuck | Same invoice number, date and value on both |
| W-63 | ⚠️ | Retail-packed imports | Labels without the mandatory Legal Metrology declarations | Seizure/penalty; customs may not clear | Label before import or at the permitted stage |
| W-64 | 💡 | All | No document archive | Can't answer a customs/GST/bank query years later | Keep a digital archive per shipment; customs/GST record periods apply `[VOLATILE]` |

## H. Delivery & claims

| ID | Sev | Trigger | Mistake | Consequence | Prevention |
|---|---|---|---|---|---|
| W-71 | ⚠️ | Cargo delivered damaged | Signing a "clean" delivery receipt | Claim rejected | Write the damage on the receipt; photos; call the surveyor |
| W-72 | ⚠️ | Damage/loss discovered | Missing the notice deadline (sea 3 days if hidden, air 14 days damage / 21 days delay) | Claim time-barred | Send the notice immediately (claim templates) |
| W-73 | ⚠️ | Incoterm shifts risk to you | No cargo insurance (relying on carrier liability) | Recover only a small per-kg amount | Insure at ~110% of CIF, warehouse-to-warehouse |
| W-74 | ⚠️ | Export on **D/P** (or D/A) to a new or weak buyer | Buyer does not take up documents and **abandons the cargo** at destination | Demurrage, return freight, re-import duty/benefit repayment or distress sale; total loss if the destination auctions it | Ship CIF/CIP with your own carrier; take an advance; ECGC cover; plan re-import/resale options in advance (TRADE_FINANCE.md §5, CUSTOMS_AND_TARIFF.md §11) |

---

## How to phrase a triggered warning (example)

> ⚠️ **WARNING: Hidden destination charges on CIF imports (W-21)**
> **Why it matters:** On China CIF deals, the supplier's nominated forwarder often recovers its "cheap freight" through inflated DO and handling charges in India, and you can't take delivery without paying them.
> **Do this:** Ask for the destination charges in writing before confirming CIF, or buy FOB with your own forwarder.
