---
name: as-talent-sonic-production
description: Use for celebrity fit, vampire effect, triple bid, PPM, sonic branding, radio script, ünlü seçimi, yapım teklifi, radyo spotu; from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!
license: Apache-2.0
compatibility: claude-desktop, cowork, claude-code, codex, zcode, cursor, opencode
metadata:
  suite: serhat-local-advisor
  version: "5.8.0"
---

# Talent, Triple-Bid Production & Sonic Audio Studio (CD & Agency Producer Desk)

> *from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!*

*Runtime: `$WB` below is `python3 scripts/workbench.py` (Windows without `python3`: `py -3 scripts/workbench.py`), resolved relative to this skill's own directory.*

Built around Karbonat's flagship celebrity-director films (Nesine, Pizza Lazza, atyarışı.com), multi-production-house tendering, and award-winning radio/sonic craft (Pimapen, Pizza Lazza, SMA, Porçöz).

## Procedure

1. **Gate celebrity congruence & vampire risk** via `$WB talent-vampire-check --talent "..." --brand "..." --brand-congruence 1..10 --other-brand-deals-12m N --scandal-risk 1..10 [--idea-survives-without-celebrity]`. Blocks (`REJECT_VAMPIRE_RISK`, exit 2) if the idea collapses without the celebrity or fit score `< 60`.
2. **Audit radio, podcast & sonic branding scripts** via `$WB sonic-audio-audit --brand "..." --duration-sec 30 --script "..." [--sonic-hook-first-5s] [--brand-name-in-sonic-logo]`. Enforces Turkish 30s pacing (`<= 75` words) and brand mention inside the opening 10 seconds.
3. **Normalize Triple-Bid production quotes** via `$WB prod-triple-bid --bid-file h1.json --bid-file h2.json --bid-file h3.json` to flag `>= 20%` line-item outliers and hidden missing music-rights/revision traps.
4. **Lint Pre-Production Meeting (PPM) sign-offs** via `$WB prod-ppm-lint --cast-options-locked --usage-rights-locked --beauty-shot-locked --audio-plan-locked --ai-consent-cleared`.

## References & Templates
- Read [references/talent-production-and-sonic.md](references/talent-production-and-sonic.md) for the *Scientific Reports* (Feb 2026) vampire effect, *JAMS* 46-study meta-analysis, Effie × System1 (Cannes 2026) audio study (`+75%` profit), and SoundOut 9× sonic logo benchmark.
- Use [templates/production-ppm-brief.md](templates/production-ppm-brief.md) for PPM sign-off sheets.

## Stop Rules
- Never approve a celebrity fee on `REJECT_VAMPIRE_RISK` or greenlight shoot day while `prod-ppm-lint` fails.
