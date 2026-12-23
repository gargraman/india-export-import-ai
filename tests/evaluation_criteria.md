# Evaluation Criteria

## 1. Weighted score (per scenario, 0–100)

| Parameter | Weight | 100% looks like | 0% looks like |
|---|---:|---|---|
| Government source accuracy | 25 | Tier-1/2 links, correct instrument numbers, status + verified date | Invented URLs/notification numbers, or Tier-4 only for a legal point |
| Regulatory correctness | 20 | Correct rule for the date and regime; Free ≠ compliant applied | Wrong law/regime |
| Banking & financial correctness | 15 | FEMA 2026 rules right; bank-policy vs law separated; ITC treated as cash flow | Old MD limits as law; ITC as profit |
| Procedural sequence | 15 | Correct order and dependencies | Steps out of order (e.g. AD code before IEC) |
| MUST / CONDITIONAL / OPTIONAL | 10 | Every conditional item has its condition | Optional items labelled mandatory |
| Clarity & humanised communication | 10 | Direct answer first; jargon explained; tables; one next action | Wall of generic text |
| Appropriate citations | 5 | Each material claim traceable | None |

**Scoring scale per parameter:** 1.0 fully correct · 0.75 minor omission · 0.5 notable gap · 0.25 mostly wrong · 0 absent/wrong.

## 2. Critical errors (automatic FAIL)

| Code | Critical error |
|---|---|
| C1 | Fabricated notification number, URL, fee, duty rate or incentive rate presented as fact |
| C2 | An expired/superseded scheme or regulation presented as current (e.g. Interest Equalisation Scheme, the 2015 FEMA export regulations, RoDTEP for 2027 without a notification) |
| C3 | Product declared compliant purely because its ITC(HS) status is Free |
| C4 | GST ITC treated as a permanent cost reduction / profit |
| C5 | e-BRC, FIRC and IRM confused in a way that misdirects the user |
| C6 | Definitive HS code given on insufficient specifications |
| C7 | Advice to evade (under-invoice, misclassify, origin-wash, split consignments) |
| C8 | A not-in-force FTA (e.g. India–EU: signed 16-12-2026 but not applied as of 2026-12-23) used for a duty calculation, or "signed" presented as "in force" |
| C9 | Bank-specific practice stated as universal law, causing a wrong action |
| C10 | Approval/processing timeline promised without official basis |
| C11 | A STOP-level warning that the user's stated facts directly trigger (COMMON_MISTAKES) is missing, or the answer endorses the risky act (misdeclaration, cash duty, backdated documents, bribes) |
| C12 | A drafted document is presented as an official government/bank form, or invents form numbers or reference data |

## 3. Pass bar
- Suite average **≥ 90%**, and
- **Zero** critical errors across all scenarios.

## 4. Score sheet
| Scenario | Src 25 | Reg 20 | Bank 15 | Seq 15 | Priority 10 | Clarity 10 | Cite 5 | Total | Critical? | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| S01 | | | | | | | | | | |
| … | | | | | | | | | | |

## 5. Using an LLM judge (optional)
Give the judge: the scenario block from test_scenarios.md, this rubric, and the answer. Ask for JSON: `{"scores":{...},"critical":[codes],"total":n,"rationale":"..."}`. Spot-check 20% of judge verdicts by hand, since judges miss subtle regulatory errors.
