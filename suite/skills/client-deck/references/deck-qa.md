# Deck QA checklist

Run after `build-deck.mjs --shoot` and read every slide image at full size.

## Story
- [ ] Ghost deck test passes: titles alone tell the story.
- [ ] Every title is an assertion of ≤ 15 words.
- [ ] The truth has its own slide; the recommendation is explicit; the last slide asks for decisions.

## Idea and work scale (`build-deck.mjs --check`, exit 1 on an error)
- [ ] An idea slide (`data-role="idea"`) follows the truth and cites the `IDEA-NN` of `05-concepts/IDEA.md` (DECK_IDEA,
      DECK_IDEA_REF). The storyboard and the routes cite the same id.
- [ ] Every concept route with screens has its own slide (`data-role="route" data-route="<folder>"`); its signature
      moment fills at least 60% of the slide (DECK_ROUTE_SLIDE, DECK_ROUTE_SCALE).
- [ ] No `client` or `competitor` image is larger than our largest `ours` image anywhere in the deck (DECK_WORK_SCALE).
      Label every image `data-source="ours|client|competitor"` (DECK_IMG_SOURCE warns on a missing label).
- [ ] No slide other than a statement, cover or quote is more than 50% empty, measured from the shot (DECK_EMPTY).
- [ ] No routes or comparison title says the routes are alike ("aynı", "same") (DECK_ROUTES_ALIKE, warning).
- [ ] A fresh critic, not the builder, scores the shots on the award bar; below 3 on any axis the deck is labelled
      "çalışan taslak".

## Evidence
- [ ] Every number and claim has a footer source with an id that exists (lint checks ids).
- [ ] Screenshots are ours (captures, concept screens, Storybook), dated where relevant. No stock imagery.

## Layout (per slide image at 1920×1080)
- [ ] No text overflow, clipping, or words split across lines in titles.
- [ ] No overlapping elements; safe margins respected.
- [ ] Body text ≥ 24 px equivalent; statement slides ≤ 30 words.
- [ ] Contrast AA for all text, including text on screenshots.
- [ ] Consistent type and color from agency.json; one accent.

## Craft
- [ ] Client logo only if provided; no reference-site assets.
- [ ] Language is `brief.language` with correct diacritics, number and date formats.
- [ ] Embeds load offline (relative paths) and the `?print` layout exports cleanly to PDF.

## Hand-off
- [ ] DECK_NOTES.md has talking points and likely questions for every slide.
- [ ] The deck folder runs from a file share without a server (or the README says how to serve it).
