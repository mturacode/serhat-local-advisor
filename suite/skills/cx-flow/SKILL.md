---
name: cx-flow
description: CX/digital agency job orchestrator: picks route, stages, human gates & PLAN.md from brief to delivery.
---

# CX Flow (orchestrator)

> *from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!*

You run one client job from brief to delivery. A job is not always a website: the brief says what kind of work it is,
and that picks the **route**, the list of stages the job passes through. Each stage belongs to one skill and writes into
its own folder. Progress lives in `cx-projects/<slug>/manifest.json`, managed **only** through `scripts/cx.mjs`
(the path is relative to this skill's directory). Never edit the manifest by hand.

## Routes

| Route (`job.type`) | For | Stages (⏸ human gate, parentheses optional) |
|---|---|---|
| `site` (default) | Digital product or site | brief ⏸ → extract → research → audit → insight ⏸ → frame ⏸ → concepts ⏸ → system → content → plan → deck ⏸; detail in `references/site-route.md` |
| `film` | Film, animation, interactive brand experience, 3D product film | brief ⏸ → (research) → (insight ⏸) → storyboard ⏸ → (production ⏸) → (qa) → (plan) → (deck ⏸) |
| `campaign` | Campaign and content, with or without a site | brief ⏸ → (research) → (voice) → (insight ⏸) → idea ⏸ → channels → (storyboard ⏸) → (production ⏸) → (qa) → (plan) → (deck ⏸) |
| `service` | CX and service design: branch, call centre, omnichannel | brief ⏸ → (research) → (voice) → journey → (insight ⏸) → blueprint ⏸ → measure → (plan) → (deck ⏸) |
| `packaging` | Packaging concepts for a range | brief ⏸ → (research) → packaging ⏸ → (qa) → (deck ⏸) |

`cx routes` prints the live list. Stage ids, folders, outputs and routes are defined only in `references/stages.json`.
Pick the route from what the client will receive, not from what is easiest to run: a launch film is `film` even when the
client has a site. One client with two kinds of deliverable gets two projects (`acme-film`, `acme-site`); the second
reads the first one's research and truth instead of repeating them. How routes, hand-offs and the other plugins fit
together: `references/routes.md`.

## Skills from other plugins

A stage's skill is a folder in this plugin (`storyboard`) or `plugin:skill` (`cx-agency-toolkit:journey-mapping`) when
another plugin of the set does the work. For such a stage:
1. Load that skill by its qualified name. If it is not available, tell the user the install line `next` printed
   (`claude plugin install <plugin>@cx-studio-marketplace`) and stop; do not improvise the deliverable.
2. Give it the approved brief and the finished upstream folders as its inputs. It keeps its own method and quality bar.
3. Save its deliverable in the stage folder under the file name `next` printed (`writes: …`). Supporting files go beside it.
4. The deliverable states what is assumed, open or unverified. `done` refuses an empty, thin or unfinished file.

`production` is a record, not a render: `06-production/PRODUCTION.md` from `assets/templates/PRODUCTION.md` says what
was planned, rendered, inspected and approved, with the commands and files. A paid generation call needs the user's
explicit request and a spending cap.

## Paths (Claude Code and Codex)

Skill docs write `<SKILL_DIR>` for a skill's own folder and `<PLUGIN>` for the plugin root (the folder that contains
`skills/`, `package.json` and `scripts/setup.sh`).
- Claude Code plugin: `<PLUGIN>` = `${CLAUDE_PLUGIN_ROOT}`.
- Codex plugin or a symlinked install: `<PLUGIN>` = two levels above the SKILL.md you loaded (`<SKILL_DIR>/../..`).
Run `<PLUGIN>/scripts/setup.sh` once per machine (Playwright + Chromium). Projects live in `./cx-projects/` of the
current working directory; override it with `CX_ROOT`.

## Loop

```bash
cx() { node <this-skill-dir>/scripts/cx.mjs "$@"; }   # a function; a variable holding "node …" does not run in zsh
cx init <slug> --client "Client" --route film --lang tr   # once; --route site also takes --url https://client.com
cx next <slug>              # what can run now, and which skill to load
cx start <slug> <stage>     # before working
#   → load the stage's skill and follow it; write only into the stage dir
cx done <slug> <stage>      # verifies required outputs, then done or awaiting_approval
cx approve <slug> <stage> --by "Name" [--choice B] [--note ...]   # only after a human says so
cx skip <slug> <stage> --by "Name" --note "why"   # optional stages; core stages need --force
cx status <slug>
cx metrics <slug> --out cx-projects/<slug>/metrics.md   # measured flow: time, gate wait, rework
```

Optional stages are not created by `init`; `next` lists them under `optional:` once their prerequisite is done, and
`start` creates the folder. Offer them, do not run them unasked. The site route's three (01b-reproduce, 05b-craft,
05c-storyboard) and their lint gates are in `references/site-route.md`.

`cx.mjs` rewrites `PLAN.md` from the manifest at every step (route, each stage's state, who approved, what is next):
show it to the user instead of describing progress from memory. When a stage closes, `handoffs/<stage>.json` records
its inputs, output files, check results (PASS, FAIL, UNVERIFIED with the command), forced starts and the next step.
A stage built on a gate nobody approved is marked so in both; reopening a stage marks everything built on it `stale`
until each is checked and closed again.

On the campaign route the idea stage writes `05-idea/selection.json` (exact line and call to action, product name,
banned terms). Lint holds the channel variants and the board to it: the call to action verbatim, a block for every
channel in the brief, no banned term.

Rules:
1. **Gates are human.** At ⏸ stages, present a short summary of the outputs and ask for approval.
   Only run `approve` after a person explicitly approves, and record their name. If they push back,
   run `reject` with their note and revise.
   `approve` hashes the stage folder (`approvals/<stage>.v<N>.json`); if a file changes later, lint warns
   with the file names. Show the change, run `done --force`, then `approve` again (version N+1).
2. **Parallelize where the graph allows.** 01 and 02 can run together, and so can 06 and 07. In
   Claude Code, use the `cx-researcher` subagent for 02 while you run 01.
3. **Stay inside the stage dir.** Read anything upstream, but write only into the current stage.
4. **Log decisions.** Use `cx log <slug> "…"` for any judgment call (a scope cut, a dropped
   competitor, an overridden token).
5. **Resume.** On "continue" / "devam", run `status` and `next`, read the last stage's outputs, and pick up there.
6. **One skill, no project.** If the user asks for a single deliverable (only a storyboard, only a journey map), load
   that skill directly; a project is for work that passes through several stages. Inside a project, a stage out of
   order needs `start --force` and a logged note on which upstream inputs were missing.
7. **Films off the site route** may rest on the brief alone: `meta.anchor` is then `["BRIEF"]` and STORYBOARD.md says so.

## Project layout

```
cx-projects/<slug>/
  manifest.json  PLAN.md  DECISIONS.md  approvals/  handoffs/
  00-brief/      brief.json BRIEF.md agency.json
  <stage dirs of the route, created as stages start>
```
Site route folders: `references/site-route.md`.

## Plugin hooks (`hooks/hooks.json`)
- PostToolUse lints the stage a Write or Edit touched in a project with a `manifest.json` and returns its errors as
  context; it never blocks. The gate itself stays in `cx.mjs done`.
- PreToolUse refuses a Write or Edit inside an approved stage (outside the approval scope stays editable). Reopen
  with `cx.mjs start <slug> <stage>`: it is logged, and the stage needs done and a new approval.
- SessionStart, in a workspace (`$CX_ROOT` or `./cx-projects`), lists stages awaiting approval or in progress and a
  missing Node 20+, Playwright or Chromium.

## Instruction lint
`scripts/doc-lint.mjs [<repo>]` resolves paths, scripts, flags and CSS token names (`var(…)`) in code spans of AGENTS.md,
TRIGGERS.md, HANDOFF.md and every SKILL.md; exit 1 lists each dead one with its line. Prose without code spans is not checked.

## Flow metrics
`cx.mjs` records every transition in `manifest.events` (start, reopen, done, lint_fail, force, approve, reject, skip).
`metrics` turns it into one table per project: working time, gate wait, approvals, rejections, `--force`, lint rounds
before `done`, reopenings and the rework share (`references/metrics.md`). Report it instead of how fast it felt.

## Requirements
Node 22.12+ (Storybook 11), plus Playwright Chromium for capture: run `scripts/setup.sh` at the plugin root once.
Web research uses the host agent's own web search and fetch tools.
