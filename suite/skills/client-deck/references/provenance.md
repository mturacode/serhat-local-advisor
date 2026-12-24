# Provenance ledger and visible label (R16)

One ledger per project: `<project>/provenance.json`. It sits outside every stage folder, so recording provenance
never changes an approved stage's scope. Script: `client-deck/scripts/provenance.mjs`. Lint runs it in the
`storyboard` and `deck` stages.

## What it records

| Field | Meaning |
|---|---|
| `path`, `sha256` | Project-relative file and its hash when recorded. A changed file is an error until recorded again |
| `source` | `capture` (screenshot of real UI), `generated` (image or video model), `procedural` (code, e.g. web-3d shaders), `client`, `stock`, `human` |
| `tool`, `from` | What made it (`shoot.mjs`, `build-deck.mjs --shoot`) and the file it was copied from, if any |
| `model` | Required for `generated`: model name and version |
| `date` | YYYY-MM-DD |
| `humanEdit` | `true`, `false` or `"unknown"`. The script never guesses; default is `"unknown"` |
| `depicts` | Realistic `person`, `place` or `event`. Empty for UI screenshots |
| `label` | The visible disclosure text. Required when `source` is `generated` and `depicts` is not empty |

`drafts[]` collects every "Ajan taslağı" / "ajan tarafından yazıldı" label in one place: path, label, date,
`reviewedBy`. The label may only disappear from the file after a named person reviewed it
(`provenance.mjs review <project> <path> --by "Ad"`); tool names are rejected.

## Rules (errors unless noted)

- A visual under `05c-storyboard/` or `09-deck/` that is not in the ledger. Without a ledger: one warning.
- Unknown `source` or `depicts`, missing `date` or `sha256`, `generated` without `model`, invalid `humanEdit`.
- `generated` + realistic person, place or event without `label`, or the label is not visible where the visual is
  shown: the same `<section>` (slide) of every HTML page in the stage that references the file, or the same/adjacent
  line in Markdown. Text inside `hidden`, `aria-hidden="true"` or `display:none` does not count.
- A draft whose label was removed without `reviewedBy`. A draft label found but not recorded is a warning.
- Warnings: `from` missing on disk; `generated` with `humanEdit: "unknown"`.

## Commands

```bash
P=plugins/cx-studio/skills/client-deck/scripts/provenance.mjs
node $P scan <project>                                   # what is not recorded
node $P add <project> 09-deck/shots --source capture --tool "build-deck.mjs --shoot" --date 2026-12-03
node $P add <project> <file> --source generated --model "<model x.y>" --human-edit false --depicts person --label "Yapay zekâ ile üretildi"
node $P drafts <project>                                 # record agent-draft labels
node $P check <project>
```

## Why

EU AI Act Article 50(4): deployers of AI-generated or manipulated image, audio or video that resembles existing
persons, places or events (deep fake) must disclose it; 50(2) asks providers for machine-readable marking. EDPS
TechSonar notes that watermarks and metadata are stripped by platforms, so a visible label stays the primary signal.
C2PA signing is out of scope until a measurable need appears (a client or platform asks for Content Credentials).
UI screenshots of our own prototypes are `capture`, not generated content; they still enter the ledger so that a
generated visual cannot hide among them.
