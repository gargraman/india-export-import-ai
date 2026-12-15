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

## Design

```
SKILL.md            ← short router + non-negotiables (always loaded when triggered)
workflows/*.md      ← HOW: step sequences per user intent; each names the references it needs
references/*.md     ← WHAT: domain facts, one topic per file, no duplication
templates/*.md      ← deliverable skeletons (checklists, reports)
templates/documents/ ← fill-in drafts for third parties: invoices, packing list, SLI, CB authorisation,
                       bank letters (L1–L8), customs letters (C1–C5), claim notices (N1–N3)
scripts/            ← deterministic code (calculations, maintenance checks)
tests/              ← scenarios + scoring rubric (LLM-judged) + unit tests for scripts
```

How the layers are meant to work:

1. **Progressive disclosure.** SKILL.md stays small. A workflow pulls in only the 2–4 references it needs, which keeps the context cheap and the answers focused.
2. **Single source of truth.** Each fact lives in exactly one reference. Other files link to it with `→ FILE.md §section` and don't copy it. When a rule changes, you edit one place.
3. **Facts carry freshness metadata.** Volatile facts are tagged `[VOLATILE]` and have a `Last verified: YYYY-MM-DD`. SKILL.md tells Claude to re-verify them live before calling them current.
4. **Arithmetic happens in code, never in the LLM.** `scripts/landed_cost.py` does the duty math in Decimal.
5. **Proactive warnings.** `references/COMMON_MISTAKES.md` is a catalogue of stable IDs (W-01…W-73), each with Trigger / Mistake / Consequence / Prevention. Every answer scans it against the user's facts and shows up to 5 bold callouts (🛑 STOP / ⚠️ WARNING / 💡 TIP) using the format in SKILL.md §4A. Add a new mistake as a new W-ID; never renumber.
6. **No fake official forms.** Government/bank-prescribed forms (BE, SB, EDF, Form A1/A2, BL) are never reproduced. The document templates produce *data sheets* and *covering letters* that feed the official portal or form (`references/DOCUMENT_STANDARDS.md`).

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
python3 -m unittest discover -s tests -p 'test_*.py'   # script unit tests
python3 scripts/landed_cost.py scripts/examples/china_switch.json   # sample calculation
```

**When a regulation changes:**

1. Update the fact in its single home reference, then bump `Last verified`.
2. Add a row to `references/SOURCE_REGISTRY.md`, and mark the old instrument `SUPERSEDED`.
3. Log the change in `templates/regulatory_change_log.md` (that file is also the live log).
4. If behaviour changes, add or adjust a scenario in `tests/test_scenarios.md`.

**Upcoming dates on the watchlist** (as of 2026-12-15) are tracked in `references/SOURCE_REGISTRY.md §Time-critical watchlist`.

## Evaluating

Run each scenario in `tests/test_scenarios.md` in a fresh Claude session with the skill installed, then score it with `tests/evaluation_criteria.md`. The bar is ≥90% weighted, with **zero critical errors**; any critical error fails the scenario.
