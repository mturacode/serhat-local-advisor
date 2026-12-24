# Agency Pitch Deck & Client Document Visual QA Craft

## 1. Pitch Narrative Arc (12–18 Slides for CMO / New-Business Rooms)

1. **Hook (1)**: One bold visual truth that wakes the room up in 10 seconds.
2. **Real Business Problem (2–3)**: Prove you understood their commercial P&L, not just the RFP buzzwords.
3. **Consumer Tension / İçgörü (4–5)**: The human truth rivals missed (logo-swap comparison).
4. **Platform Idea (6–7)**: One unmistakable creative territory that stretches across ATL, digital, social, and AI production.
5. **Creative Routes & Hero Frames (8–11)**: Visualized with `as-ai-visual-director` (clean aspect ratios, zero garbled copy).
6. **Production Tier & Craft Bar (12)**: Why Full-Shoot, Hybrid AI-CGI, or Full-AI gives the highest craft per lira/euro.
7. **Commercial Impact, Marka Takımı & Fee (13–15)**: Who runs the brand year-round, KPI measurement, timeline, and clear CTA.

## 2. Ruthless Visual QA Checklist (Assume Defects Exist)

Never trust your first `.pptx`, `.pdf`, `.docx`, or HTML slide render. Visually inspect every page as an image and hunt for:
- **Overlaps & overflows**: Text colliding with shapes, decorative rules built for 1-line titles when the title wrapped to 2 lines, footers colliding with body content.
- **Margins & breathing room**: Keep `>= 0.5"` from slide edges and `>= 0.3"` between cards/columns; avoid cramped corners paired with awkward empty voids.
- **Aspect Ratio Lock**: Always compute `target_h = target_w / (orig_w / orig_h)` — never set width and height independently or squash brand visuals/logos.
- **Contrast & Legibility**: No light-gray copy on cream backgrounds, no dark icons on dark surfaces without a contrasting badge, no micro-fonts below 14pt on pitch slides.
- **Placeholder Sweep**: Search exported text for `xxxx`, `lorem ipsum`, `TBD`, `TODO`, or `{{...}}` (`deck-check --file`).
- **Word Density**: Keep executive pitch slides `<= 65` words; put nuance in speaker notes or a `.docx`/`.pdf` leave-behind appendix.
