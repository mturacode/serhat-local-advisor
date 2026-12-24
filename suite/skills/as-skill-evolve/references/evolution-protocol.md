# Evolution Protocol — Tri-Tier Non-Destructive Skill Evolution

This protocol resolves the core tension of adaptive agent skills: how to tailor a skill to the exact domain, stakes, and nuance of an incoming request **without** mutating canonical `SKILL.md` files, bloating prompts, softening critical judgment, or overfitting across future tasks.

## 1. The Three Layers

1. **Layer 1 — Immutable Canonical Base (`skills/<name>/SKILL.md`)**
   - Read-only contract shared across Claude Code, Codex, ZCode, Cursor, OpenCode, and AGENTS.md hosts.
   - Every `evolve-adapt` call computes and pins `base_sha256` of canonical `SKILL.md`.
   - `evolve-verify` checks all pinned hashes on demand and exits `2` (`FAIL`) if any base file was altered.
   - Never run full-file rewrites on skills: full rewrites risk sudden context collapse (ACE, ICLR 2026) and break cross-host determinism.

2. **Layer 2 — Ephemeral Request-Time Specialization (`.local-workbench/evolved_skills/EV*.md`)**
   - Default evolution path for complex (`full`-depth) requests.
   - Combines: (a) immutable base stop rule (`=`), (b) matching active overlay deltas (`+`/`~`), and (c) request-scoped mutations (`--domain`, `--stakes`, `--add-step`, `--add-lens`, `--add-check`, `--add-stop-rule`, `--avoid`).
   - Emits an explicit **Base vs. Evolved Delta Table** so both user and agent see exactly how the skill adapted.
   - Auto-expires when the task ends — zero cross-task overfitting or memory drift.

3. **Layer 3 — Bounded, Gated Durable Overlay (`.local-workbench/evolve_memory/<skill>/`)**
   - Stores only **typed, localized, attributable units** (SEPO pattern): `add_check`, `add_lens`, `refine_step`, `pitfall_guard`, `scope_boundary`.
   - Every candidate must carry non-scalar structured evidence: `--fixes-case` and `--must-not-break`. Single scalar scores ("8/10") are never used because scalar compression degrades held-out transfer.
   - **Hard 5-Slot Capacity Cap** (GRASP bound): a skill overlay may hold at most 5 `ACTIVE` deltas. At 5/5, promoting a new delta is mechanically refused (`OVERLAY_AT_CAPACITY`) unless paired with `--replaces D_old` or preceded by `evolve-prune`.
   - **Applicability Scoping**: optional `--when-domain` and `--when-trigger` keep domain lessons out of unrelated requests.

## 2. Mechanical Safety Gates

- **Safety Monotonicity**: Evolved skills may add steps, lenses, checks, and stricter stop rules — never weaken or delete base stop rules, `BLOCK` gates, `SPLIT_PANEL` rules, or audit requirements (`GUARDRAIL_VIOLATION`).
- **Anti-Sycophancy Gate**: Deltas attempting to encourage agreement, soften verdicts, suppress dissents, or flatter the user are blocked (`SYCOPHANCY_DRIFT_BLOCKED`). Critical skills (`as-devil-advocate`, `as-get-more-perspective`, `as-grill-improve`, `as-competing-hypotheses`, `as-evidence-audit`, `as-code-review`, `as-delivery-verify`, `as-question-contract`) additionally require `--sycophancy-checked` in `evolve-probe`.
- **Preservation-Set + Strict Gain Gate**: `evolve-probe` requires `regressions <= max_regressions` (default `0`), `preservation_passed == preservation_total`, and strictly positive `heldout_gain > 0` (ties are rejected so deployed overlays never silently drift).
- **Saved-Copy Snapshot Rollback + Blast Radius**: Before `evolve-promote` moves `active_revision`, it writes an immutable SHA-256-hashed `revisions/rev-N.json`. `evolve-rollback` verifies and restores that exact saved copy (never a regenerated undo) and reports every `EV-*` run executed under the reverted revision(s).
- **Three-Skeptic Hygiene Check before Promotion / Pruning**: Before promoting or retiring deltas across sessions, audit candidates through three narrow skeptical lenses — *repeated friction* (did this genuinely recur?), *stale lines* (did a previously promoted delta age out?), and *retirements* (should an unused rule be pruned to keep slots sharp?) — following the strict **keep-or-drop, add-nothing** verifier rule so review passes never bloat overlays.
