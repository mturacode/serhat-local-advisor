---
name: as-thought-leader-social-studio
description: LinkedIn 210-char hook gate, AI-slop linter, newsletter A/B & GEO repurposing.
license: Apache-2.0
compatibility: claude-code, codex, zcode, cursor, opencode
metadata:
  suite: serhat-local-advisor
  version: "4.0.0"
---

# Executive Thought Leadership, Newsletter & GEO Studio

> *from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!*

*Runtime: `$WB` below is `python3 scripts/workbench.py`, resolved relative to this skill's directory.*

Built for **Dr. Serhat Akkılıç**'s editorial voice (PhD rigor on AI representation in media + P&G/founder pragmatism + Havas Creative & CX leadership + gaming/tech startup advisory). Turns one sharp thesis into a **GEO-citable authority pack** across LinkedIn, executive newsletters, `serhatakkilic.com`, and short social threads.

## When to use

- Reviewing a LinkedIn post, Substack/newsletter draft, or conference essay before publishing.
- Eliminating AI-slop phrasing and low-status engagement bait (*"agree?"*, *"drop a comment"*, *"katılıyor musunuz?"*).
- Generating schema-ready **`FAQPage` JSON-LD** so AI answer engines cite your essays accurately.
- Repurposing one flagship essay into 4 coordinated executive channels.

Do NOT use this skill for paid ad copy or regulated product claims — use `as-turkish-copy-verbal-studio` and `as-eu-us-compliance-shield`.

## Workflow

1. **Audit argument rigor & editorial voice** with `thought-post-lint`:
   ```bash
   $WB thought-post-lint --topic "AI Agents & Meaningful Brands" --text "..."
   ```
   Verifies 5 rigor signals: 210-char hook tension, numeric stat anchor, primary source hint, counterclaim/nuance marker, and scannable paragraph pacing.
2. **Fix every issue** until `gate` returns `READY_TO_PUBLISH` (`authority_score >= 75`, zero AI-slop hits, zero engagement-bait hits).
3. **Generate the 4-channel pack** with `newsletter-repurpose`:
   ```bash
   $WB newsletter-repurpose --topic "AI Agents & Meaningful Brands" \
     --thesis "AI exposes brands with no meaningful equity." \
     --audience "EU & US CMOs" \
     --proof "Havas Meaningful Brands: ~78% apathy baseline"
   ```

## Guardrails

- **No engagement bait:** Never close executive posts with `"agree?"`, `"thoughts?"`, or `"drop a comment"`.
- **No one-sided hype:** Include at least one counterclaim/nuance marker (`however`, `yet`, `ancak`, `değil`) to preserve academic & CEO credibility.
- **No uncited claims:** Anchor every flagship essay with at least one concrete stat and named source.

## Commands

| Command | Purpose |
|---|---|
| `thought-post-lint` | 5-signal argument rigor audit, 210-char hook preview, AI-slop & bait detection, ready-to-paste `FAQPage` JSON-LD |
| `newsletter-repurpose` | 1 thesis → LinkedIn post + Newsletter A/B + GEO JSON-LD block + 3-post social thread |

## Output expectation

`READY_TO_PUBLISH` or `REVISE_DRAFT`, `authority_score` (0–100), `rigor_checks`, exact line-level issues, schema-ready `geo_faq_jsonld`, and a 4-channel publishing pack.

## References, Templates & Examples

- `references/executive-social-geo.md` — LinkedIn 210-char hook fold, anti-slop list & GEO citability rules.
- `templates/newsletter-and-social-pack.md` — fillable 4-channel executive publishing pack.
- `examples/ai-agents-linkedin-pack.md` — worked AI Agents & Meaningful Brands pack example.

## Real AISocialGEO Reference Library

Bundled directly from `aisocialgeo` (scan -> competitor gap -> brand-voice claim guard -> LinkedIn/X draft -> before/after measurement):
- `references/aisocialgeo/GLOBAL-GTM.md` — global go-to-market positioning across EU/US markets.
- `references/aisocialgeo/DAGITIM-ILKELERI.md` — distribution principles & editorial trust guardrails.
- `references/aisocialgeo/DAGITIM-OLCUMU.md` — pre/post scan attribution & measurement caveats.
- `references/aisocialgeo/DIFFERENTIATION.md` — category differentiation against legacy tools.
- `references/aisocialgeo/PLATFORM-DIAGNOSIS.md` — platform-level diagnostics.
- `references/aisocialgeo/STRATEGY-ECOSYSTEM.md` — broader GEO & social ecosystem map.

## Standalone Script (Real `aisocialgeo` ClaimGuard)

Verify every numeric claim in a LinkedIn/newsletter draft against a verified facts file using canonical EU/US number normalization (`1.234,5` / `1,234.5` / `1,5` / `3.5`):

```bash
python3 scripts/claimguard.py --draft assets/draft.example.md --facts assets/facts.example.md
```

- Exits `0` (`CLAIMS_VERIFIED`) only when **every** numeric token is backed by `--facts`.
- Exits `2` (`UNBACKED_NUMERIC_CLAIMS`) and locks unbacked tokens with `[DOĞRULANMALI]`.
