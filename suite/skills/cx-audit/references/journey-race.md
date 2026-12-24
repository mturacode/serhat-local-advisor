# Competitor race (journey-race.mjs)

Run the same task, from the same starting conditions, on the client and on every competitor in the brief, then
show the result side by side. It answers the question a kickoff always starts with ("how far behind are we, and where
exactly?") with screenshots instead of opinions. There is no journey file to write. It takes a task phrase and the
brief's URLs.

```bash
node <PLUGIN>/skills/cx-audit/scripts/journey-race.mjs --task "kasko teklifi al" \
  --brief cx-projects/<slug>/00-brief/brief.json --out cx-projects/<slug>/03-audit/race [--with-inspiration]
# or explicit sites:   --site "Biz=https://…" --site "Rakip=https://…" --client Biz
# options:             --viewport mobile|desktop (default mobile) · --max-steps 7 · --wpm 200 · --stop "Satın al,Öde"
```

## What it does per site
1. Opens the start URL in a fresh context (first-time visitor, `tr-TR`, Istanbul time zone, 390 px iPhone by default).
2. Takes a viewport screenshot and measures the screen (below).
3. Stops if the screen shows a price, a personal-data field, a bot wall, or the step limit has been reached.
4. Otherwise it closes a cookie banner once, choosing "reject" or "necessary only" before "accept". Then it clicks
   the visible link or button that best matches the task. Candidates are scored by task words in the text and href,
   the quote vocabulary (teklif, fiyat, hesapla, quote…), whether the element looks primary, and whether it is in
   view. Footer, login, cookie, privacy, career, blog and contact links score zero. Ties are broken by viewport, then
   size, then DOM order, so the same page always gives the same choice.
5. On mobile, if nothing matches, it opens the menu button once and looks again. A new tab is followed.

It never types into a field, never submits a form, and never clicks anything that matches the stop words
(Satın al, Öde, Gönder, Onayla, Buy, Pay, Submit…).

## Outcomes
| Code | Turkish label | Meaning |
|---|---|---|
| VALUE | Fiyat görüldü | A price appeared in the viewport: the visitor got value before giving anything. |
| DATA_WALL | Fiyattan önce kişisel veri istendi | A visible field asks for TC kimlik, phone, e-mail, name, birth date, plate, ruhsat, address or card data. |
| DEAD_END | Görevi sürdürecek bir bağlantı bulunamadı | No candidate left. Often an information page with no next step. |
| MAX_STEPS | Adım sınırına ulaşıldı | Still wandering after N clicks. |
| BLOCKED | Site otomatik erişimi engelledi | Bot wall or 4xx/5xx. **Not a UX finding.** Do not retry with evasion. |
| ERROR | Sayfa açılamadı | Network or navigation failure. |

Ranking: VALUE first (fewest clicks), then DATA_WALL, MAX_STEPS, DEAD_END. Ties go to fewer personal-data types,
then fewer words.

## Metrics and why they matter
- **Clicks to outcome.** Steps a first-time visitor needs. Measured.
- **Personal data asked before value.** Classified from label, aria-label, placeholder, name, id and `autocomplete`.
  Asking for identity before showing value is a known drop-off and a trust cost. In Turkey, plate + TCKN is the usual
  first ask for motor insurance, which is why "who shows a price first" is a sharp question there.
- **Words in view.** Text nodes that intersect the viewport, summed over the path. This is reading load. Reading
  minutes are this divided by `--wpm` (default 200), and they are an assumption, not a measurement.
- **Choices in view (median).** Visible clickable elements per screen. The Hick–Hyman law says decision time grows
  with the number of equally likely options. We report the count, not a predicted time.
- **Cookie banner.** Whether a fixed or sticky consent layer above 60 px covered the first screen, and its share of
  the viewport.
- **Unlabeled fields.** Visible fields with no label and no aria-label. This is an accessibility hint, so confirm it
  with `a11y-scan.mjs`.

## Outputs
- `race.html` is a self-contained replay. It shows a scoreboard, then one lane per site. Press "Oynat" and all sites
  advance one step per beat: a finish flag marks a price, a red wall marks a data ask. Click a frame for its URL, h1,
  what was clicked and why (score), its fields with their personal class, and its prices. Screenshot paths are
  relative, so zip the whole `race/` folder.
- `RACE.md` holds the same table in Turkish, with the path per site and the method limits.
- `race.json` holds the raw steps and summaries.
- `race-findings.draft.json` has `status: "draft"` and `reviewedBy: null`. It lists `RACE-NN` drafts for the client
  versus the competitors (outcome, personal data, words, choices, cookie banner). Drafts state measurements, never
  causes.

## From draft to finding
1. Open each draft's evidence screenshots. Check that the path is one a real visitor would take. If the tool picked
   a sidebar link, re-run with a more specific `--task` or use `journey-walk.mjs` for that site.
2. Rewrite it as a `CX-` finding: add lens, heuristic, severity (severity-scale.md), recommendation and effort, and
   cite `race/<site>/NN.png` as evidence with `method: "automated"`.
3. Write your name in `reviewedBy`. A draft that nobody reviewed does not go into CX_AUDIT.md or the deck.

## Honesty rules
- Status is `LOCALLY_TESTED`: one machine, one network, one date. Timings (`atMs`) can only be compared within the
  same run.
- The path is a heuristic visitor, not a user study. Say "the shortest path the tool found", never "users cannot".
- A/B tests, geo and logged-in states can change what is shown. Note the date and viewport in any quote.
- Never enter real or invented personal data to get past a wall. The wall is the finding.
