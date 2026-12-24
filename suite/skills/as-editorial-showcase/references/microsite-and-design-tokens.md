# Campaign Microsite Scaffold & Reference Design-Token Extraction

Adapted from `landing-page-scaffold` and `design-system-builder` (MIT License):

## 1. Five-Section Campaign Microsite Architecture
1. **Hero**: Brand kicker, unmistakable platform headline, concise sub-proposition, single primary CTA.
2. **Social Proof / Credibility Band**: Hard numbers, award/press markers, or client trust anchors.
3. **Three-Pillar Story / Features**: Sharp numbered pillars (`01 / 02 / 03`) with zero filler adjectives.
4. **Offer / Activation / Participation Mechanics**: Clear rules, dates, or tier comparison when applicable.
5. **Closing CTA Band**: Re-anchors the primary action cleanly above a disciplined footer.

## 2. Extracting Design Tokens From a Client Brand Screenshot
When a client sends an existing website screenshot, brand manual page, or campaign KV:
- Extract **5 exact hex colors**: `bg` (70–85%), `surface`, `text`, `accent` (5–12%), `muted` (dividers/captions).
- Identify **typographic tension**: Display serif vs. geometric sans, headline tracking, body line-height, and corner radius language (`0px` sharp editorial vs. soft tactile).
- Audit **forbidden mismatches**: never mix soft rounded cards into a sharp Swiss/editorial brand, and never inject generic AI blue-purple gradients into a client's real brand identity.
