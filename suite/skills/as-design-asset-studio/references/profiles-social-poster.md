# Visual Asset Authoring Profiles (Social, Posters, Infographics, Packshots)

Authoring in **HTML/CSS at exact pixel dimensions** or **inline SVG** gives pixel-precise typography, brand color fidelity, and native preview inside **Claude Desktop Artifacts** — while keeping source files editable and reproducible.

## 1. Social Media Content (`instagram-4x5` 1080×1350, `story-9x16` 1080×1920, `square-1x1` 1080×1080)
- **Thumb-stop hierarchy**: One dominant headline or visual focal point visible at 20% thumbnail scale; keep safe zones clear of Reels/Story UI chrome (top 14% and bottom 20% on `9:16`).
- **Carousel rhythm**: Slide 1 hooks tension; slides 2–6 carry one assertion per frame with consistent grid anchors; final slide delivers one sharp CTA.
- **No micro-copy**: Body font >= 28px on 1080px-wide canvases so text stays readable on mobile feeds.

## 2. Campaign Posters (`poster-a3` 1754×2480)
- **Asymmetric Swiss / Editorial Tension**: Prefer 3:7 or 2:8 spatial splits, bold scale contrast (display title 4×–6× body size), and disciplined paper whitespace (35–55% open breathing room) over boxed card grids.
- **Single dominant color accent**: Let 70–85% stay neutral background, 10–20% anchor text, and 5–12% carry the vivid brand accent.

## 3. Packshot & Commodity Cards
- Never let an image generator hallucinate product labels or packaging typography. Composite locked studio/3D packshots inside clean HTML/CSS layout frames with exact Turkish/English copy and price/legal supers.

## 4. Export & Portability Hygiene
- Keep CSS inlined inside `<style>` tags; avoid external CDN links that break offline or inside sandboxed previews.
- Always declare `viewBox="0 0 W H"` on SVGs so vectors scale losslessly into decks and print PDFs.
