# Interpretation Rules — reading fast, scattered writing

Support file for `as-prompt-fixer`. The patterns below come from real messy
prompts (mostly Turkish, the primary language of this suite's users) but apply
to any language. Rule one: **read through, never correct-through** — mental
auto-correction is enough; never produce a spelling lecture.

## 1. Typo and phonetic-writing patterns

| Written | Read as |
|---|---|
| "arrastir", "arastir", "araştır" | "araştır" (research) |
| "bnm", "benm" | "benim" (my) |
| "yapver", "yapiversen" | "yapıver" (go ahead and do it) |
| "bi", "bisi", "bşy" | "bir", "bir şey" (something) |
| "sonrasnda", "snrsnde" | "sonrasında" (afterwards) |
| "cikart", "ckrt" | "çıkar" (produce/extract) |
| "olucak", "olcak" | "olacak" (will be) |
| "icin", "için" missing diacritics anywhere | fold mentally; `prompt-fix` already folds TR diacritics |
| Mixed: "bi brief lazım ama solid olsun" | goal in Turkish, quality bar in English — both stand |

## 2. Intent signals in thought-dumps

Scattered messages still carry structure:

- **The deliverable usually appears near the end.** "…investorlere gidecek" →
  the output constraint is investor-facing, even though it was the last fragment.
- **Question marks set the frame; imperative verbs set the task.** "büyük mü?"
  frames, "girsek mi?" decides, "özet çıkar" tasks.
- **Repeated nouns are the real subject.** If "pazar" appears three times, the
  report is about the market — not the drones mentioned once.
- **Audience hints change everything**: "investorlere", "müşteriye", "ekibe",
  "hocaya" — each picks a different tone, format and depth. Default when
  unspecified: professional but plain.
- **Urgency hints compress scope**: "acil", "bugün", "hemen", "yarın sunum" —
  prefer a chat answer or quick turn over a full report.
- **Casual tone ≠ low stakes.** "bakiver" can precede an investor decision;
  treat the content seriously regardless of tone.

## 3. Context completion order

When the message references something unspecified, complete context in this
order and stop at the first hit:

1. The current conversation (previous turns, artifacts already produced).
2. The suite knowledge base — `$WB kb-search --query "<the referenced thing>"`.
3. Files the user named or recently attached (read only what the task needs).
4. Still unresolved → this is a candidate critical gap (Step 3 of SKILL.md),
   not an excuse to guess when the choice changes the deliverable.

## 4. Assumption ledger

Keep implicit assumptions in a short mental ledger; surface the important ones
in one closing line:

- **Language**: match the user's message language unless told otherwise.
- **Tone**: professional-plain by default; playful only if the user's own tone
  clearly is.
- **Length**: "özet/brief" → 1-2 pages; "rapor" → full structure; "kısa" →
  chat answer.
- **Format**: canvas/report for deliverables; chat for quick answers and lists.
- **Locale**: the user's locale (Türkiye: TRY, dd.mm.yyyy) unless stated.

## 5. When to actually ask

Ask — maximum the questions that change the output, always with options — ONLY
when the answer materially changes the result:

- Which of several files/sources/documents the task refers to.
- Where the output is going (private note vs client vs investor vs public post).
- Hard constraints: budget, deadline, legal/compliance boundary, confidentiality.
- Two readings of the same sentence that lead to genuinely different
  deliverables.

Everything else → assume, mark `[not sure: ...]`, proceed. The spirit: ask
little, solve much.
