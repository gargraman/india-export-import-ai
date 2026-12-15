# Changelog

## 1.1.1 — 2026-12-15 (source verification pass)
- RBI texts read on rbi.org.in: FEMA 2026 Regs dated 13-01-2026; amendment (1)/2026 (9/12 months) and (2)/2026 confirmed; Nov 2025 relief = FEMA 23(R)/(7)/2025 (15 months, 3 years), **15 months reversed to 9 by FEMA 23(R)/(8)/2026 (05-06-2026)**; 2026 Regs set no time limit for shipment against advance; Trade Relief Directions read (450 days, sector-limited).
- Courier: ₹10 lakh export cap removed for all commercial courier exports from 01-04-2026 (Notif. 33/34/2026-Cus (NT), Circular 17/2026); gift imports allowed only on full duty (Circular 4/2020).
- Incentives: EPM approved 12-11-2025 (₹25,060 cr); IES successor = Niryat Protsahan 2.75% subvention; RoDTEP Notif. 41/2026-27 confirmed.
- FTA in-force dates confirmed on official pages; EU FTA provisional-application note; COGSA 2025, HSNS Cess Act, Comp. Cess Nil notification and HS 2028 confirmed.

## 1.1.0 — 2026-12-15
- **Shipment & partner handling:** `workflows/shipment_handling.md` (Import A1–A10, Export B1–B10, Courier C1–C7, each with gates and warning IDs) + `references/LOGISTICS_PARTNERS_AND_COURIER.md` (roles/licences, partner selection, money rules, courier CBE/CSB categories, postal, consignment control, claim deadlines).
- **Proactive warnings:** `references/COMMON_MISTAKES.md` (W-IDs by stage), SKILL.md non-negotiable 10 + §4A bold callout format, self-check items.
- **Standard documents:** `workflows/document_drafting.md`, `references/DOCUMENT_STANDARDS.md` (who asks for what, matching matrix, no-fake-forms rule), `templates/documents/` (13 templates).
- **Review fixes:** tobacco cess / HSNS Cess Act 2025; COGSA 2025 replaces the 1925 Act; HS 2028; RBI Trade Relief 2025 row; ICEGATE MUST→CONDITIONAL; LUT dependency; export-side product compliance; s.27/s.28/appeals/AEO/CAAR section; 90% provisional refund; SWIFT ISO 20022; advance BE filing; Sri Lanka FTA date; broken pointers.
- **Script:** `landed_cost.py` adds `other_duties`, forex gain (negative line), and `local_gst_pct` when ITC is ineligible; 10 unit tests.
- **Tests:** S16–S21 (courier misdeclaration, CIF destination charges, cargo damage, LC mismatch, extension letter, customs hold); S03 CRS coverage now "verify"; critical errors C11 (missed STOP warning) and C12 (fake official form).

## 1.0.0 — 2026-12-15
- Initial skill: router SKILL.md, 16 references, 11 workflows, 8 templates, 15 test scenarios + rubric.
- Live-verified as of 2026-12-15: FEMA Export & Import Regulations 2026 (effective 01-10-2026), RoDTEP to 31-12-2026, UK CETA / Oman CEPA / NZ FTA in force, EU FTA upcoming, GST 2.0 (22-09-2025).
- Scripts: `landed_cost.py` (Decimal duty stack + budget back-solve), `check_freshness.py` (stale dates, watchlist, links).
