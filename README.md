# india-exim-intelligence — developer guide

A Claude skill that acts as a senior Indian EXIM (export–import) consultant. This file is for **maintainers**; Claude reads `SKILL.md`.

## Install

```bash
# user-level (all projects)
ln -s "$(pwd)/india-exim-intelligence" ~/.claude/skills/india-exim-intelligence
# or project-level
mkdir -p .claude/skills && ln -s "$(pwd)/india-exim-intelligence" .claude/skills/india-exim-intelligence
```

Restart Claude Code. Then ask something like *"I want to import networking switches from China, where do I start?"*.

## What it helps with

For Indian traders, first-time exporters and importers, MSMEs, merchant exporters, CAs and customs brokers.

| Area | Typical questions |
|---|---|
| Starting an import/export business | how to get an IEC code, GST registration for export, AD code registration on ICEGATE, RCMC, LUT filing, which business structure |
| Importing into India | import from China / UAE / USA to India, customs duty calculator, landed cost, HS code and BCD/IGST rates, BIS / QCO / WPC / FSSAI licence, Bill of Entry, demurrage |
| Exporting from India | how to start an export business, export pricing and FOB costing, RoDTEP and duty drawback, merchant export at 0.1% GST, Shipping Bill and LEO, export to USA / EU / UAE, FTA and certificate of origin |
| Payments and banking | letter of credit (LC) checks, D/P vs D/A, advance payment to a supplier, EDPMS / IDPMS, e-BRC, export realisation deadline under RBI FEMA |
| Shipping and documents | Incoterms (FOB, CIF, EXW, DDP), commercial invoice and packing list templates, bill of lading, freight forwarder and CHA, courier export, cargo insurance claims |
| Beginners | plain-language glossary of trade terms with analogies, and coloured step-by-step flow diagrams of each process |

**Keywords:** India import export, EXIM, foreign trade policy, DGFT, CBIC, ICEGATE, customs clearance, HS code, landed cost, IEC, GST, RBI, FEMA, LC, trade finance, RoDTEP, Incoterms, export documentation, MSME exporter, Claude skill, AI trade consultant.

## Design

```
SKILL.md            ← short router + non-negotiables (always loaded when triggered)
workflows/*.md      ← HOW: step sequences per user intent; each names the references it needs
references/*.md     ← WHAT: domain facts, one topic per file, no duplication
templates/*.md      ← deliverable skeletons (checklists, reports, costing sheet, registers, calendar)
templates/documents/ ← fill-in drafts for third parties, indexed by trade phase 0–8 in its README:
                       invoices, POs, LC data sheets, bill of exchange, CoO/CAROTAR sheets, PSI order,
                       VGM, high-seas sale, DO/LOI, bank letters (L1–L10), customs letters (C1–C9), claim notices
references/GLOSSARY.md ← plain-language meaning + analogy for ~140 trade terms (beginner layer)
references/INDIA_EU_FTA.md ← India–EU FTA (signed 16-12-2026): staging, origin, non-tariff limits, opportunity map
references/MARKET_INTELLIGENCE.md ← niche finder: TIA portal / Comtrade sources, gap metric, 2022→2025 export & import niche snapshot
scripts/            ← deterministic code: landed_cost, export_cost, exim_dates, doc_check, render_flow, check_freshness
scripts/examples/flows/ ← steps JSON samples for render_flow (onboarding, sea import, LC export)
scripts/schema/     ← shared shipment JSON (doc_check input; same facts feed the documents)
tests/              ← scenarios + scoring rubric (LLM-judged) + unit tests for scripts
```

How the layers are meant to work:

1. **Progressive disclosure.** SKILL.md stays small. A workflow pulls in only the 2–4 references it needs, which keeps the context cheap and the answers focused.
2. **Single source of truth.** Each fact lives in exactly one reference. Other files link to it with `→ FILE.md §section` and don't copy it. When a rule changes, you edit one place.
3. **Facts carry freshness metadata.** Volatile facts are tagged `[VOLATILE]` and have a `Last verified: YYYY-MM-DD`. SKILL.md tells Claude to re-verify them live before calling them current.
4. **Arithmetic happens in code, never in the LLM.** `landed_cost.py` (import duty stack), `export_cost.py` (export margin and incentives), `exim_dates.py` (regime-aware deadlines) and `doc_check.py` (cross-document matching) are stdlib-only, Decimal/`datetime` based and unit-tested.
5. **Proactive warnings.** `references/COMMON_MISTAKES.md` is a catalogue of stable IDs (W-01…W-74), each with Trigger / Mistake / Consequence / Prevention. Every answer scans it against the user's facts and shows up to 5 bold callouts (🛑 STOP / ⚠️ WARNING / 💡 TIP) using the format in SKILL.md §4A. Add a new mistake as a new W-ID; never renumber.
6. **Beginner layer.** `references/GLOSSARY.md` gives each term a full form, a one-line meaning, an everyday analogy and a link to its home reference. It deliberately holds **no rates, dates or limits** (those stay in the home reference), so it rarely goes stale. SKILL.md §4B tells Claude to explain terms on first use for new users and to give the analogy on request.
7. **Pictures for procedures.** Any answer with 3+ sequential steps is also emitted as a steps JSON and rendered by `render_flow.py` into one self-contained HTML page. Colour shows who acts (you / bank / customs / govt / broker / buyer / supplier / carrier), shape shows the kind of step (gate, decision fork, trap, finish), and badges link to W-IDs. Glossary terms show their meaning on tap/hover. The page follows the artifact contract (tokens, light/dark, phone width, escaped input), so it can be published as-is.
8. **No fake official forms.** Government/bank-prescribed forms (BE, SB, EDF, Form A1/A2, BL) are never reproduced. The document templates produce *data sheets* and *covering letters* that feed the official portal or form (`references/DOCUMENT_STANDARDS.md`).

## Tag conventions (used in references)

| Tag | Meaning |
|---|---|
| `[VOLATILE]` | Changes by notification (rates, fees, validity, thresholds). Must be re-verified live before stating it as current. |
| `Status: CURRENT / AMENDED / UPCOMING / EXPIRED / SUPERSEDED / WITHDRAWN / UNVERIFIED` | Lifecycle of a legal instrument |
| `Last verified: YYYY-MM-DD` | Date a maintainer or Claude checked the primary source |
| `Tier 1–4` | Source authority (see SOURCE_REGISTRY) |

## Maintenance

```bash
python3 scripts/check_freshness.py            # stale `Last verified` dates (>90 days), expiring items, broken internal links
python3 scripts/check_freshness.py --days 30  # stricter
python3 -m pytest tests/                      # script unit tests (or: python3 -m unittest discover -s tests -p 'test_*.py')
python3 scripts/landed_cost.py scripts/examples/china_switch.json --scenarios   # import sample
python3 scripts/landed_cost.py scripts/examples/air_spares.json             # air: capped freight in AV
python3 scripts/export_cost.py scripts/examples/export_cif_engineering.json --min-price 10
python3 scripts/exim_dates.py realisation --shipment-date 2026-03-10        # regime-aware due date
python3 scripts/doc_check.py scripts/examples/shipment_with_errors.json     # exits 1: planted mismatches
python3 scripts/render_flow.py scripts/examples/flows/export_lc.json -o /tmp/flow.html --standalone  # coloured flow
```

**When a regulation changes:**

1. Update the fact in its single home reference, then bump `Last verified`. If the fact is hard-coded in a script (e.g. `RODTEP_VALID_UNTIL`, FEMA regime dates in `exim_dates.py`), update the constant and its test.
2. Add a row to `references/SOURCE_REGISTRY.md`, and mark the old instrument `SUPERSEDED`.
3. Log the change in `templates/regulatory_change_log.md` (that file is also the live log).
4. If behaviour changes, add or adjust a scenario in `tests/test_scenarios.md`.
5. New term in the references? Add one row to `references/GLOSSARY.md` (5 columns, no numbers in the meaning). `tests/test_glossary.py` checks the format and links.

**Upcoming dates on the watchlist** (as of 2026-12-15) are tracked in `references/SOURCE_REGISTRY.md §Time-critical watchlist`.

## Evaluating

Run each scenario in `tests/test_scenarios.md` in a fresh Claude session with the skill installed, then score it with `tests/evaluation_criteria.md`. The bar is ≥90% weighted, with **zero critical errors**; any critical error fails the scenario.
