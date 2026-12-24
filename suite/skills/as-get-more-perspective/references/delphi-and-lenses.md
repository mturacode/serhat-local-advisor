# Adaptive Lens Presets, Delphi Round-2 Revisions & Blindspot Audits (v2)

A corporate five-seat board (`operator`, `skeptic`, `visionary`, `customer-advocate`, `finance`) is great for business decisions — and wrong when you are testing a raw idea, a competitive strategy, or a 5-year architectural bet. `as-get-more-perspective` v2 adds three disciplines that turn a static board into an adaptive perspective engine.

## 1. Domain Lens Presets (`panel-open --preset`)

Pick the preset that fits the problem, or define custom lenses via `--roles` + `--lens "role:one-line lens"`:

| Preset | Seats Convened | Best For |
|---|---|---|
| `board` *(default)* | `operator`, `skeptic`, `visionary`, `customer-advocate`, `finance` | Product, org, budget and launch decisions |
| `strategy` | `competitor`, `regulator`, `operator`, `customer-advocate`, `skeptic` | Competitive positioning, market entry, policy/platform risk |
| `idea` | `first-principles`, `contrarian`, `end-user`, `builder`, `timing` | Raw ideas, startup concepts, research directions |
| `temporal` | `horizon-30d`, `horizon-1y`, `horizon-5y`, `historian`, `skeptic` | Short-term vs. compounding path-dependence trade-offs |
| `hats` | `facts-white`, `risks-black`, `upside-yellow`, `creative-green`, `process-blue` | Broad creative/lateral exploration (Six Thinking Hats) |

### Extra Role-Mandated Flags
- `competitor` requires `--countermove` (min 20 chars): the concrete counter-move an awake rival executes.
- `first-principles` requires `--axiom` (min 20 chars): the fundamental constraint or truth this rests on.
- `horizon-30d` / `horizon-1y` / `horizon-5y` require `--horizon-shift` (min 20 chars): what concretely shifts or breaks at that horizon.
- `regulator` / `contrarian` require `--risk`; `end-user` requires `--impact`; `builder` requires `--path`; `timing` requires `--trigger`.

## 2. Delphi Round-2 Revisions (`panel-revise`)

Cross-examination (`panel-cross`) is theater if nobody is allowed to change their mind when confronted with stronger evidence. After cross-examination:

- Any seat that shifted stance or confidence runs `panel-revise --role <seat> --stance ... --confidence N --changed-by "<peer argument or evidence>"`.
- Round-1 opinions stay intact on the record; `panel-synth` counts the **effective latest stance**, renders a dedicated **Delphi Round-2 revisions** section in `PANEL.md`, and reports `round2_revisions` and `round2_shifts`.

## 3. Blindspot & Groupthink Audit (`panel-blindspot`)

Before closing with `panel-synth`, ask: *Who wasn't in the room, and what assumption did ALL five seats silently share?*

Log concrete gaps via `panel-blindspot --category missing-stakeholder|shared-assumption|missing-horizon|incentive-gap --description "..." --impact "..."`. If a panel reaches `UNANIMOUS_SUPPORT` with **zero** blindspots logged, `panel-synth` mechanically emits `groupthink_warning` so false consensus never goes unchallenged.
