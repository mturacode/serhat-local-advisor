# Audit checklist

## Heuristics (Nielsen 10, the ones we use most)
| Id | Heuristic | Look for |
|---|---|---|
| H1 | Visibility of system status | Progress in multi-step flows, loading feedback, saved-state confirmation |
| H2 | Match with the real world | Insurance or bank jargon vs. user words; units, currency and dates in the locale |
| H3 | User control and freedom | Back without losing data, undo, cancel, edit a previous step |
| H4 | Consistency and standards | Button styles (extractor DF findings), link styles, the same term for the same thing |
| H5 | Error prevention | Input masks, inline validation, sensible defaults, confirmation before irreversible actions |
| H6 | Recognition over recall | Visible options, persistent summaries in checkout or quote flows |
| H7 | Flexibility and efficiency | Autofill, saved details, shortcuts for returning users |
| H8 | Aesthetic and minimalist design | One primary action per screen, noise around the CTA |
| H9 | Error recovery | Error text that says what happened and how to fix it, next to the field |
| H10 | Help | Contextual help at the moment of doubt; reachable support channels |

## Four lenses: questions per journey step
- **Functional**: Can I find it? Can I do it? How many steps, fields and seconds? Does it work on mobile?
- **Emotional**: Where does anxiety spike (price, commitment, data)? Is there reassurance at that moment? Any delight?
- **Personal**: Does it recognize me (returning user, prior choices, location)? Is the content relevant to *my* situation?
- **Collective**: Is it inclusive (language, disability, low bandwidth, older users)? Does it use social proof honestly?

## Trust signals (critical in regulated sectors)
Licences and regulator info, transparent pricing, clear data-use (KVKK/GDPR) wording at the point of collection,
real contact options, and security cues at payment.

## WCAG 2.2 AA quick pass
1.1.1 alt text · 1.3.1 headings and labels · 1.4.3 contrast · 1.4.10 reflow at 320 px · 1.4.11 non-text contrast ·
2.1.1 keyboard · 2.4.7 focus visible · 2.4.11 focus not obscured · 2.5.8 target size (24 px minimum) ·
3.3.1 error identification · 3.3.7 redundant entry · 3.3.8 accessible authentication.
Quick DOM checks in Playwright: `img:not([alt])`, `input:not([id])` without a label, tab through the page and screenshot focus.

## Microcopy
Specific verbs on CTAs, no blame in errors, empty states that suggest the next action, consistent terms,
and reading level that suits the audience. Rewrite 5–10 examples in the house voice.

## Performance (light-touch)
Note the extractor capture's load time and any heavy hero media. If needed, run Lighthouse on mobile once and
report LCP, INP and CLS. Do not tune; just flag.
