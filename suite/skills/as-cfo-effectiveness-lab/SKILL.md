---
name: as-cfo-effectiveness-lab
description: Use for CFO budget, 60/40, eSOV, Going Dark, System1, Cost of Dull, marka bütçesi, reklam ön testi. IPA splits, eSOV share model & System1 pre-test; from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!
license: Apache-2.0
compatibility: claude-desktop, cowork, claude-code, codex, zcode, cursor, opencode
metadata:
  suite: serhat-local-advisor
  version: "5.5.0"
---

# CFO Effectiveness Lab (IPA 60/40 · eSOV · Going Dark · System1 Pre-Test)

> *from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!*

*Runtime: `$WB` below is `python3 scripts/workbench.py` (Windows without `python3`: `py -3 scripts/workbench.py`), resolved relative to this skill's own directory.*

Win the **CFO & CMO budget room** — especially during Turkey's macro/inflation squeeze (83% of Turkish marketing leaders report budget pressure) — using empirical **IPA / Les Binet & Peter Field**, **Ehrenberg-Bass**, and **System1 / Orlando Wood** pre-testing benchmarks.

## Procedure

1. **Benchmark Brand vs. Activation split & Going Dark decay** with `$WB eff-budget --brand "..." --category finance|online-subscription|leader|durables|retail|fmcg|offline|b2b|startup --current-brand-pct N --going-dark-years 0..3`.
2. **Model Excess Share of Voice (eSOV)** with `$WB eff-esov --sov N --som N --brand-tier average|leader|challenger --creative-multiplier 1..10`.
3. **Pre-test the creative concept before committing shoot/media budget** via `$WB eff-pretest --concept "..." --right-brain ... --left-brain ... [--early-dba-3s] [--cep-visible]`. Flags `COST_OF_DULL_RISK` (Star `< 2.5`) and `LATE_BRANDING_LEAK` (exit 2 on FAIL).
4. **Run the peer-reviewed Consumer Neuroscience & Anti-Pseudoscience Audit** via `$WB eff-neuro-audit --concept "..." --active-attention-sec 2.0 [--strong-dba-early] --branding-timing peak-integrated|early-continuous|post-resolution-endcard --visual-clutter LOW|MED|HIGH [--sonic-cue-present] [--pitch-claims "..."]` (enforces 2.5s/1.5s active attention, blocks `FC5` Conceptual Closure end-card branding & blocks discredited "reptilian brain" / "buy button" hype).
5. **Emit the boardroom CFO memo** via `$WB eff-memo` (`CFO_EFFECTIVENESS_MEMO.md`).

## References & Templates
- Read [references/ipa-system1-benchmarks.md](references/ipa-system1-benchmarks.md) for verified IPA category splits, eSOV coefficients, *When Brands Go Dark* decay, and Orlando Wood's Right-Brain vs. Left-Brain audit.
- Use [templates/cfo-effectiveness-memo.md](templates/cfo-effectiveness-memo.md) for executive presentations.

## Stop Rules
- Never approve full shoot/media spend if `eff-pretest` triggers `COST_OF_DULL_RISK` or `LATE_BRANDING_LEAK`.
- Reframe brand spend strictly as **CapEx & pricing-power defense**, never vague awareness fluff.
