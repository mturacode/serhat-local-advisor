# Benchmark protocol (client vs competitors)

A benchmark is only fair if every site gets the same instrument. Same mode, same pack options
(`--crawl --nav` or one page for all), same journey intent adapted per site, same day, and a
**new critic per site** so no site is scored relative to the one before.

## Steps
1. Pick 3 to 5 sites from `02-research/COMPETITORS.md` (or ask). Include one aspirational
   reference from outside the category if the brief asks for a step change; label it as such.
2. Write one journey per site with the same goal ("get a kasko price for a 2021 car"). Steps
   differ, the goal does not. `stopBefore` always covers payment and final submit.
3. `pack.mjs` per site into `jury/<host>/`. Discard and say so for any site that is not scoreable.
4. Anonymise for the critic when the brand is famous enough to bias it: copy the pack to
   `jury/site-B/` and blur the logo only if it dominates the hero; otherwise keep it, since brand
   recognition is part of real experience. Record the choice in `BENCHMARK.md`.
5. One fresh `cx-jury-critic` per site. Then `scorecard.mjs bench jury/*/critic.json --out BENCHMARK.md`.

## Reading it
- Differences under 0.5 on one criterion are within one critic's noise. Under 0.3 on the overall,
  call it a tie.
- The useful output is not the ranking; it is the fix list of the leader turned into "what they do
  that we don't", each with a file from their pack. Put that next to the client's own fixes.
- Journey totals (steps, fields, required) compare objectively and need no critic: lead with them.
- Never publish competitor scores outside the client team; they are an internal instrument.
