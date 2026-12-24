---
name: as-skill-evolve
description: Use for skill evolve, skilli evrimleştir, orijinali kalsın. Specializes skills ephemerally (base SKILL.md SHA-256 immutable) with gated 5-slot overlays & rollback.
license: Apache-2.0
compatibility: claude-code, codex, zcode, cursor, opencode
metadata:
  suite: serhat-local-advisor
  version: "5.1.0"
---

# Skill Evolve

> *from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!*

*Runtime: `$WB` below is `python3 scripts/workbench.py` (Windows without `python3`: `py -3 scripts/workbench.py`), resolved relative to this skill's own directory — an `install.py` install records the same path in the host's rules file (CLAUDE.md / AGENTS.md), and a plugin install carries this copy with it.*

Never execute a complex request by mechanically parroting a static `SKILL.md` — and never mutate the canonical `SKILL.md` either. This skill implements **non-destructive, evidence-hardened skill evolution**:

1. **Request-time ephemeral specialization (`evolve-adapt`)**: keeps canonical `SKILL.md` strictly read-only (pinned by SHA-256), hydrates matching domain overlay deltas, injects request-specific lenses, steps, checks, and stricter stop rules, and writes an executable brief with an explicit **Base vs. Evolved Delta Table**. It expires when the task ends — zero persistent drift.
2. **Gated durable delta-memory (`evolve-reflect` → `evolve-probe` → `evolve-promote`)**: captures repeatable failure fixes as typed localized units (never full rewrites), bounded to **5 active slots per skill**, gated by a preservation-set 0-regression budget and anti-sycophancy checks, with **byte-for-byte snapshot rollback** and blast-radius auditing.

## When to use

- `load-skills` returned `suggested_depth=full` or an `evolution_hint` (Mode A auto-evolve on complex, strategic, or cross-domain requests).
- The user explicitly asks to adapt/evolve a skill to their exact request while preserving the original skill ("talebe göre skilli evrimleştir", "orijinali kalsın", "skill evolve").
- After a skill run reveals a repeatable failure mode or domain blindspot worth recording as a bounded, gated overlay delta.

Do NOT use when:

- The request is a quick single-fact lookup (`core` depth) where adapting the skill would cost more context than answering.
- Someone asks to bypass or soften a skill's `BLOCK`, `FAIL`, or `SPLIT_PANEL` gate — Safety Monotonicity and Anti-Sycophancy mechanically refuse that.

## Workflow

1. **Specialize ephemerally before executing (`evolve-adapt`).** Pin canonical `SKILL.md` SHA-256, name the domain and stakes, and add the lenses/steps/checks this specific request demands:
   ```bash
   $WB evolve-adapt --skill as-get-more-perspective \
     --prompt "Evaluate launching a B2B usage-based pricing tier in EU fintech" \
     --domain eu-fintech --stakes high \
     --add-lens "eu-regulator: PSD2/GDPR billing transparency friction" \
     --add-check "Verify downgrade cliff for top 20% enterprise accounts" \
     --avoid "Do not treat US SaaS WTP benchmarks as EU fintech base rates"
   ```
   Execute the routed skill using the generated brief in `.local-workbench/evolved_skills/EV*.md`. Canonical `SKILL.md` never changes a byte.

2. **Reflect only on repeatable, localized insights (`evolve-reflect`).** If execution uncovered a concrete, repeatable failure mode (not a one-off typo), log a **typed SEPO unit** (`add_check | add_lens | refine_step | pitfall_guard | scope_boundary`) with non-scalar evidence (`--fixes-case` and `--must-not-break`):
   ```bash
   $WB evolve-reflect --skill as-get-more-perspective --unit-type add_lens \
     --delta "Always include a regional compliance lens when pricing crosses EU/UK borders" \
     --fixes-case "EU billing launch missed PSD2 notice-period constraint" \
     --must-not-break "Keep board panel concise on internal non-regulated tooling decisions" \
     --when-domain fintech --evidence-level L2
   ```

3. **Gate promotion honestly (`evolve-probe` → `evolve-promote`).** Unconditional edits destroy out-of-distribution quality. Probe against a preservation set (0 regressions, strictly positive held-out gain — ties are rejected) and, for critical/adversarial skills, pass `--sycophancy-checked`:
   ```bash
   $WB evolve-probe --skill as-get-more-perspective --delta-id D1 \
     --preservation-passed 5 --preservation-total 5 --regressions 0 \
     --heldout-gain 0.12 --sycophancy-checked
   $WB evolve-promote --skill as-get-more-perspective --delta-id D1
   ```
   If no held-out probe exists yet, explicit human approval (`--human-approved`) is allowed only when zero regressions were recorded — and visibly marks the delta `HELD_OUT_UNVERIFIED`. At **5/5 active slots**, promotion refuses ADD unless `--replaces <D_old>` retires an older delta.

4. **Verify immutability & roll back cleanly (`evolve-verify`, `evolve-rollback`, `evolve-prune`).**
   - `$WB evolve-verify` verifies every pinned `base_sha256` and saved snapshot hash.
   - `$WB evolve-rollback --skill <name> [--to-revision N]` restores the **exact saved snapshot** (never a regenerated undo) and reports the **blast radius** (`affected_evolutions`) of tasks run under the reverted revision.
   - `$WB evolve-prune --skill <name> --delta-id D1 --reason "..."` retires stale deltas to free a slot.

## Stop rules

- **Canonical `SKILL.md` is strictly immutable.** Never edit `skills/*/SKILL.md` during runtime evolution; all state lives under `.local-workbench/` (or `--memory-dir`).
- **Safety Monotonicity & Anti-Sycophancy.** Never weaken base stop rules, soften `BLOCK`/`SPLIT_PANEL` gates, or add user-pleasing agreement biases (`SYCOPHANCY_DRIFT_BLOCKED` / `GUARDRAIL_VIOLATION`).
- **Bounded capacity.** Never exceed 5 active deltas per skill (`OVERLAY_AT_CAPACITY`); swap via `--replaces` or prune first.
- **No silent unverified promotion.** Ties and regressions are rejected; human-approved promotions without a held-out probe stay visibly labeled `HELD_OUT_UNVERIFIED`.

## Commands

| Command | Purpose |
|---|---|
| `evolve-adapt` | Ephemerally specialize a routed skill to the current request (pins base SHA-256, emits Delta Table) |
| `evolve-reflect` | Log a typed, localized SEPO candidate delta with non-scalar `--fixes-case` and `--must-not-break` |
| `evolve-probe` | Evaluate candidate against preservation set (0-regression budget, ties rejected, sycophancy check) |
| `evolve-promote` | Promote eligible candidate into versioned overlay (max 5 slots, saves immutable `rev-N.json` snapshot) |
| `evolve-rollback` | Restore exact byte-for-byte saved snapshot and report blast radius of affected runs |
| `evolve-prune` | Retire an active delta to free a slot while keeping history |
| `evolve-status` | Inspect active revisions, slot usage (`X/5`), deltas and recent adaptations |
| `evolve-verify` | Mechanically verify all canonical `SKILL.md` SHA-256 pins and revision snapshots |

## References

- `references/evolution-protocol.md` — Tri-tier immutability, ephemeral-first adaptation, 5-slot cap, anti-sycophancy gate, and snapshot rollback.
- `references/evidence-and-limits.md` — Honest L1/L2/L3 epistemic map of what empirical studies prove vs. leave unverified.
- `templates/evolved-skill-brief.md` — Fillable evolved execution brief skeleton.
- `examples/strategy-panel-evolution.md` — Real CLI lifecycle run (adapt → reflect → probe → promote → verify → rollback).
