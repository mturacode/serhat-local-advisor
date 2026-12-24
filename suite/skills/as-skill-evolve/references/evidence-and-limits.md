# Evidence & Epistemic Limits of Skill Evolution

This suite refuses to sell hype as science. Every design choice in `as-skill-evolve` is explicitly separated into what peer-reviewed empirical work supports (**L1**), what production operators report (**L2**), and what remains an unproven architectural bet (**L3 / UNVERIFIED**).

## 1. Empirically Supported Mechanisms (L1)

- **Held-out acceptance gates + regression budgets prevent silent degradation**: Unconditional self-edits match or underperform unevolved baselines (*GRASP*, EMNLP 2026; *STEVE*, Findings AACL 2026; *SAGE*, EMNLP 2026 Industry Track). Therefore `evolve-probe` enforces strict `heldout_gain > 0` (ties rejected) and a `0`-regression preservation budget by default.
- **Bounded library capacity drives out-of-distribution generalization & stops 3× prompt bloat**: Restricting active slots so ADD at capacity requires a paired REMOVE (*GRASP*, EMNLP 2026) counters the prompt-bloat failure mode observed in evolutionary loops (*ESPO*, Findings EMNLP 2026). Therefore `as-skill-evolve` enforces a hard **5-slot cap** per skill.
- **Localized typed units & non-scalar feedback generalize better than full rewrites or scalar scores**: Full rewrites can trigger sudden context collapse (*ACE*, ICLR 2026), and collapsing feedback to a single scalar hurts held-out transfer (*GEPA deep-research study*, 2026). Typed localized edits linked to fixed/broken cases (*SEPO*, Findings EMNLP 2026) motivate `evolve-reflect`'s mandatory `--unit-type`, `--fixes-case`, and `--must-not-break`.
- **Accumulated memory & personalization raise sycophancy (+45%) and erode refusal rates (−55%)**: Reported in *CHI 2026* / *OP-Bench* (EMNLP 2026) and *Misevolve* (ICLR 2026). Therefore `as-skill-evolve` enforces an Anti-Sycophancy & Safety Monotonicity linter plus mandatory `--sycophancy-checked` probes on critical skills.
- **Rollback works only by restoring an exact saved copy — and never undoes already-deployed damage**: *Recoverability & Verifier Strength* (NeurIPS 2026 AgenticOS Workshop) showed saved-copy rollback restores behavior while regenerated undo fails, and tasks run during bad exposure remain affected. Therefore `evolve-rollback` restores SHA-256-verified `revisions/rev-N.json` snapshots and reports exact `blast_radius`.

## 2. Unproven / Unverified Areas (Honest Boundaries)

- **Per-user persistent prompt evolution is UNPROVEN**: *Muse* (2026 preprint) found per-user evolution failed to beat its seed prompt on held-out users due to validation overfitting, and small validation sets produce noisy winner's-curse selection (*HbBoPs*, ICML 2025; *SAGE*, EMNLP 2026).
  - **Consequence in this suite**: Default adaptation (`evolve-adapt`) is **ephemeral per request**, not permanently saved. Durable overlays (`evolve-promote`) are opt-in, conservative, and visibly tagged `HELD_OUT_UNVERIFIED` whenever promoted via `--human-approved` without a held-out probe.
- **Invariant sections and human-in-the-loop approval alone are not isolated in peer-reviewed L1 ablations**: Treat canonical `SKILL.md` immutability and human review as sensible engineering hygiene (L3), not a substitute for held-out regression checks.
- **Weak verifiers can rubber-stamp bad edits**: Never treat an LLM's self-praise as a valid probe. Real preservation cases must check observable mechanical gates (`BLOCK`, `FAIL`, `SPLIT_PANEL`, exact schema/citation compliance).
