# Cognitive Bias Audit & Red-Team Rival Counter-Thesis (v3)

Generic red-teaming catches surface bugs while missing the psychological traps that make smart teams fall in love with bad plans — and misses how an awake competitor or simpler rival strategy would beat the plan outright.

## 1. Evidence-Backed Cognitive Bias Audit (`devil-bias`)

Never throw bias labels around as insults ("sounds like confirmation bias"). `devil-bias` enforces **textual/behavioral evidence** (`--evidence`, min 20 chars) and a **concrete debiasing test** (`--debias-test`, min 15 chars) across 10 canonical failure patterns:

| Bias | Signal in a Plan / Idea | Debiasing Test |
|---|---|---|
| `sunk-cost` | Justifying forward spend by citing past months/money already spent | Ask: "If we started today with zero code written, would we pick this?" |
| `confirmation-bias` | Only citing supportive anecdotes; zero disconfirming checks | Run `as-competing-hypotheses` (`ach-report`) hunting for `-`/`--` ratings |
| `planning-fallacy` | Inside-view best-case timeline with zero reference-class base rate | Compare timeline against `devil-outside` median of past 5 similar projects |
| `survivorship-bias` | Copying a famous winner while ignoring 99 failures with the same tactic | Find 3 failed attempts using the exact same approach and compare context |
| `narrative-fallacy` | Smooth causal story connecting unrelated data points | Strip adjectives; check whether raw numbers support the causal arrow |
| `local-maximum` | Incrementally tuning a declining paradigm instead of questioning the frame | Run `devil-counter` with a clean-slate rival design |
| `authority-bias` | Deferring to title/vendor/hype instead of verifiable evidence | Replace author name with "anonymous junior" and re-read the proof |
| `scope-neglect` | Treating a 10× cost or risk jump with the same weight as a 1.1× jump | Put exact unit math and denominator on the table |
| `optimism-bias` | Claiming "we are different" against a <50% reference-class base rate | State the specific structural advantage with observable evidence |
| `status-quo-bias` | Overweighting switching pain while ignoring the compounding cost of inaction | Score "do nothing for 12 months" explicitly as an option |

## 2. Red-Team Rival Counter-Thesis (`devil-counter`)

Real red teams don't just criticize — they **play the opponent**. Run:

```bash
$WB devil-counter \
  --rival-strategy "A rival offers free self-serve migration scripts plus transparent flat pricing" \
  --advantage "Zero sales-cycle drag and attacks our highest-friction switching seam directly" \
  --vulnerability-exposed "Our plan assumes 6-week enterprise onboarding is a moat rather than a churn trigger"
```

Every `devil-counter` entry renders directly into `CHALLENGE.md` under **Red-Team Rival Counter-Thesis** and should feed either a `devil-challenge` or a hardened v2 synthesis in `as-grill-improve`.
