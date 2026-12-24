# Flow metrics (R14)

Felt speed and measured speed differ. In [METR's 2025 trial](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/)
experienced developers took 19% longer with AI tools while believing they had been 20% faster, and
[DORA 2025](https://dora.dev/research/2025/dora-report/) finds that AI amplifies a team's existing strengths and
weaknesses. So the flow is measured from what `cx.mjs` recorded, not from memory.

```bash
node <SKILL_DIR>/scripts/cx.mjs metrics <slug> --out cx-projects/<slug>/metrics.md   # also writes metrics.json
node <SKILL_DIR>/scripts/cx.mjs metrics <slug> --json
```

## Events

`cx.mjs` appends to `manifest.events` on every transition: `{ type, stage, at, ... }`.

| Type | When | Extra |
|---|---|---|
| `start` / `reopen` | `start`; `reopen` when the stage was done, awaiting approval or approved | `from` |
| `lint_fail` | `done` refused (or forced) because lint found errors | `errors` |
| `force` | any `--force` that bypassed a rule (requirements, outputs, lint, critique, status, core skip) | `cmd`, `note` |
| `done`, `approve`, `reject`, `skip` | the transition itself | `by` for human steps |

`cx-flow lint … all` checks the list (known type and stage, ISO time, error count) and warns on `--force` without
`--note`.

## Table

| Column | From |
|---|---|
| Çalışma | `startedAt` → `finishedAt` (wall clock, includes pauses; the last round only) |
| Kapıda bekleme | `finishedAt` → first approval (gated stages) |
| Onay / Ret | approvals including history; `rejections` |
| `--force` | `force` events; older projects: DECISIONS.md lines with `--force` |
| Lint turu | `lint_fail` events; older projects have no record and show "kayıt yok", never 0 |
| Geri açılma | `reopen` events plus every approval after the first (each follows a change) |
| Yeniden iş payı | share of stages with a rejection, a lint round or a reopening |

Limits: a stage closed by a script in one go shows sub-second time and the table says so; that is not effort.
The metrics describe this project's flow; they are not a benchmark across projects or people.
