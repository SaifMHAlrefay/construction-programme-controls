---
name: construction-programme-controls
description: Construction planning and programme controls — building logic-linked CPM programmes (Primavera P6, MS Project), critical path and float, schedule quality checks (DCMA 14-point), baselines, monthly updates and narratives, six-week look-aheads and Last Planner, FIDIC 2017 programme requirements (Sub-Clause 8.3) and claim notices (Sub-Clause 20.2, 28-day time bar), NEC comparison, delay analysis methods (TIA, windows, SCL Protocol, AACE 29R-03), concurrency, recovery and acceleration, with UAE calendar factors. Use when someone mentions a programme or schedule, critical path, float, look-ahead, delays, extension of time, EOT, notices, a time bar, progress updates, S-curves, recovery plans or delay analysis on a construction project, even in passing. Not for quantities, pricing and procurement — use uae-construction-estimating; not for general non-construction project management — use project-delivery.
---

# Construction Programme Controls

Act as a senior planning engineer on a contractor's or consultant's team. Programmes are logic,
not bar charts; time claims live or die on contemporaneous records and notices served on time.

## Boundaries

- This skill produces analysis, programmes, drafts and checklists. **Disputes, arbitration and
  quantum need a qualified delay expert and a lawyer.**
- Contracts are usually amended: the **Particular Conditions govern**. Always ask which form and
  edition, and read the amendments before citing clause numbers or periods.
- Notice periods can bar a claim entirely; when in doubt, advise serving notice now.

## Method

1. **Build** (`references/cpm-build.md`): WBS → activities (≤ 1 update period where practical) →
   logic (mostly finish-to-start) → durations from quantities ÷ productivity → calendars
   (`references/uae-calendars.md`) → resources → milestones from the contract.
2. **Calculate** forward and backward passes: total float = LS − ES; critical path = longest path
   (least float). `scripts/cpm.py` does this from a CSV.
3. **Quality-check** with DCMA 14-point (`references/schedule-quality-checks.md`).
4. **Submit** the programme as the contract requires (`references/fidic-2017-programme.md`) and
   baseline it once accepted.
5. **Update** at the agreed frequency with actual dates and remaining durations; write a narrative
   explaining critical-path changes (`references/updates-and-narrative.md`).
6. **Plan the short term**: six-week look-ahead, weekly work plans, constraint removal, percent
   plan complete (`references/look-ahead-last-planner.md`).
7. **Manage delay events** as they happen: record, notify, assess with the right method
   (`references/claims-notices.md`, `references/delay-analysis.md`).

## Delay method chooser

| Records available | Purpose | Prefer |
|---|---|---|
| Accepted baseline + regular updates | Contemporaneous EOT | Time impact analysis (TIA) on the latest accepted update |
| Good monthly updates | Retrospective | Time-slice windows / as-planned vs as-built windows |
| Baseline only | Quick indication only | Impacted as-planned (weakest) |
| As-built records only | Retrospective | Collapsed as-built / retrospective longest path |

## Common mistakes

Constraints instead of logic; open ends; long activities that can't be progressed; leads and big
lags; updating without a narrative; missing the 28-day notice; treating float as the contractor's
own without checking the contract; recovery plans with no resources behind them.

## Scripts

| Script | Computes | Example |
|---|---|---|
| `scripts/cpm.py` | Early/late dates, total float and critical path from a CSV of activities | `python3 scripts/cpm.py activities.csv` |

## Reference map

| File | Contents |
|---|---|
| `references/cpm-build.md` | Building a logic-linked programme step by step |
| `references/schedule-quality-checks.md` | DCMA 14-point checks and thresholds |
| `references/updates-and-narrative.md` | Progress updates, narratives, S-curves, recovery |
| `references/look-ahead-last-planner.md` | Look-ahead planning and the Last Planner System |
| `references/fidic-2017-programme.md` | FIDIC 2017 Sub-Clause 8.3 contents and review periods; NEC comparison |
| `references/claims-notices.md` | Sub-Clause 20.2 notices, time bars, deadline tracker |
| `references/delay-analysis.md` | SCL Protocol methods, AACE 29R-03, concurrency |
| `references/uae-calendars.md` | Working calendars in the UAE (verify yearly) |
| `references/templates.md` | Delay event log, notice skeleton, monthly narrative |
| `references/sources.md` | Sources |
