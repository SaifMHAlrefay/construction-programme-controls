# Construction Programme Controls

**CPM programmes, schedule quality checks, updates and look-aheads, FIDIC 2017 programme and claim notices, and delay analysis.**

A [Claude Agent Skill](https://docs.claude.com/en/docs/agents-and-tools/agent-skills/overview)
(Construction). Built from current primary sources — standards bodies, official documentation,
peer-reviewed research and recognised practitioners — and checked in December 2026.
Time-sensitive facts are dated inside the files; re-verify anything you rely on.

Analysis and drafts only; disputes need a qualified delay expert and lawyer. Contracts are usually amended — check the Particular Conditions.

## What's inside

```
construction-programme-controls/
├── SKILL.md        # when to use it, method, rules (loaded first)
├── scripts/        # small standard-library Python calculators (run with --help)
└── references/     # detailed reference files, loaded only when needed
```

| File | Contents |
|---|---|
| `references/claims-notices.md` | Claims and notices (FIDIC 2017 Sub-Clause 20.2) |
| `references/cpm-build.md` | Building a CPM programme |
| `references/delay-analysis.md` | Delay analysis |
| `references/fidic-2017-programme.md` | FIDIC 2017 programme requirements (Red/Yellow/Silver, 2nd ed., reprinted 2022) |
| `references/look-ahead-last-planner.md` | Look-ahead planning and Last Planner |
| `references/schedule-quality-checks.md` | DCMA 14-point schedule assessment |
| `references/sources.md` | Sources |
| `references/templates.md` | Templates |
| `references/uae-calendars.md` | UAE calendar factors (verify each year) |
| `references/updates-and-narrative.md` | Updates, narratives, recovery |

| Script | What it does |
|---|---|
| `scripts/cpm.py` | Critical path method: early/late dates, total float and critical path from a CSV (finish-to-start links). |

Every script uses only the Python standard library, makes no network calls and has a `--selftest` flag.

## Install

**Claude Code (all projects)**
```bash
git clone https://github.com/SaifMHAlrefay/construction-programme-controls ~/.claude/skills/construction-programme-controls
```

**Claude Code (one project)**
```bash
git clone https://github.com/SaifMHAlrefay/construction-programme-controls .claude/skills/construction-programme-controls
```

**Claude.ai / Claude desktop app**: download [`dist/construction-programme-controls.skill`](dist/construction-programme-controls.skill) (a ready-made
skill package) and upload it under Settings → Capabilities → Skills (the exact menu may change).

## Example prompts

> Build a logic-linked programme for a G+4 building.

> Run a DCMA 14-point check on this P6 schedule.

> What must my FIDIC 2017 Sub-Clause 8.3 programme contain?

> Which delay analysis method fits the records we have?

> Draft a monthly progress narrative.

## Sources

Every claim traces to `references/sources.md`. Corrections and updates are welcome via issues
or pull requests.

## License

MIT © 2026 SaifMHAlrefay
