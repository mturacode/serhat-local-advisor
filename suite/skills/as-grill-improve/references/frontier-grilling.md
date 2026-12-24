# Frontier Grilling & Double Crux Protocol

## 1. Work the Design Tree in Frontier Rounds

Every non-trivial idea branches into a tree of dependent decisions. Asking a leaf question before its root decision is settled forces guesswork and wastes turns.

- **The Frontier**: Every `OPEN` node whose `--depends-on` prerequisites are all `SETTLED` (and none `KILLED`). `grill-frontier` computes this deterministically and orders `DANGER_ZONE` nodes first.
- **Ask the whole frontier in one clean round**: Number each question, state the assumption under test, and offer a **concrete recommended answer** worded so "yes" accepts your recommendation.
- **Probe for mechanisms, not slogans**: When the user answers a `DANGER_ZONE` question with a wish ("users will organically share it"), ask *by what concrete mechanism?* and record the verified mechanism in `grill-answer --mechanism`.
- **Facts vs. Decisions**: Looking up verifiable external or codebase facts is the agent's job — never grill the user on facts you can check yourself. Reserve frontier questions for genuine trade-offs, beliefs, constraints, and strategic bets.
- **Prune dead branches**: If an upstream premise fails (`--status KILLED`), `grill-frontier` automatically marks dependent child nodes as `pruned_by_killed_dependency` so you never waste time optimizing a dead branch.

## 2. Double Crux Identification

Once the frontier exposes the core tension, isolate the **Double Crux** (`grill-crux`): the single empirical or logical hinge belief where:

- **If true (`--if-true`)**: the strategy/idea is worth committing resources to.
- **If false (`--if-false`)**: you pivot or abandon it — no moving the goalposts.
- **Falsification test (`--falsification-test`)**: the cheapest, fastest real-world probe (days, not quarters) that settles the hinge belief with observable evidence.

An idea without a Double Crux cannot fail cleanly — which means it will quietly burn runway until cash or morale runs out.
