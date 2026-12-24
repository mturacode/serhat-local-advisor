# Cookie panel check (R4)

Source: [KVKK, Çerez Uygulamaları Hakkında Rehber](https://www.kvkk.gov.tr/SharedFolderServer/CMSFiles/fb193dbb-b159-4221-8a7b-3addc083d33f.pdf).
The script measures; it does not interpret the law. Each result says "the guide's page N, measured difference".
A missing GAP is not a conformity statement.

```bash
node <SKILL_DIR>/scripts/consent-check.mjs cx-projects/<slug>/03-audit/consent <url> \
  [--banner "#cookie-panel"] [--width 1280] [--offline] [--write cx-projects/<slug>/03-audit/findings.json --journey "<journey>"]
```

A fresh browser context (no stored consent) loads the page, waits for load + 1.5 s and records every request without
clicking. The panel is found from `id`, `class` or `aria-label` (cookie, consent, çerez, kvkk, cmp…) or a dialog that
mentions çerez/cookie; pass `--banner` when the guess is wrong. If preferences hold the toggles, the script opens
them once. `--offline` aborts third-party requests after recording them (tests). Exit 2 when any check is a GAP.

| Check | Guide | Measured |
|---|---|---|
| C1 | p. 30, 55: "eşit derecede (renk, büyüklük, punto açısından) 'kabul et', 'reddet' ve 'tercihler'" | reject and preferences vs accept: background, text colour, font size (±0.5 px), weight, height (±2 px), width ratio ≥ 0.8 |
| C2 | p. 55: both accept and reject on the first layer | a visible reject button; a reject that only exists out of sight is "gizli ret" |
| C3 | p. 30, 55: a preferences button for separate consent | a visible preferences button |
| C4 | p. 31: "ilk elde pasif" | checked toggles that the user can change; locked, checked "necessary" boxes are allowed |
| C5 | p. 29: consent before cookies are placed | requests to another site before any click; the consent tool's own CDN (OneTrust, Cookiebot, Usercentrics…) is not counted |

Labels: reject is matched first ("Kabul etmiyorum", "Yalnızca zorunlu"), then preferences ("Tercihler", "Ayarlar",
"Yönet"), then accept. Width tolerance exists because labels differ in length; colour and font have none.

`consent.json` keeps the computed values, the toggles, the request count and the cookies set before consent.
NOT_MEASURED means no panel or no button to compare; with no panel only C5 is measured.

## Findings and lint

`--write` turns each GAP into a `CX-` row: lens `personal`, category `trust`, `method: "measured"`, `status: "open"`,
evidence `consent/consent.json C#: <values>; … s. N ile ölçülen fark (uygunluk beyanı değildir)` and a retest
command. Running again replaces the earlier consent-check rows. Lint (audit stage):

- E: a consent-check row whose method is not `measured`, that cites no `consent.json`, or whose file is missing.
- E: any finding that states KVKK/cookie conformity ("uyumlu", "compliant"); write the gap and the page instead.
- W: a GAP in `03-audit/consent/consent.json` with no finding.
