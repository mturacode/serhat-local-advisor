---
name: as-ai-visual-director
description: Use for AI visual direction, image/video prompt, storyboard, character consistency, AI görsel, storyboard hazırla. Code-vs-gen routing, anchors & pixel QA; from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!
license: Apache-2.0
compatibility: claude-desktop, cowork, claude-code, codex, zcode, cursor, opencode
metadata:
  suite: serhat-local-advisor
  version: "5.2.0"
---

# AI Visual & Video Director (Claude Desktop / Karbonat Production Edition)

> *from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!*

*Runtime: `$WB` below is `python3 scripts/workbench.py` (Windows without `python3`: `py -3 scripts/workbench.py`), resolved relative to this skill's own directory.*

Built for **Claude Desktop / Cowork** and Karbonat's **Hybrid AI-CGI & Zero-Set Full-AI** campaign workflows — 100% vendor-neutral (works with any image/video studio: Midjourney, Flux, Kling, Veo, Runway, Seedance, Nano Banana, or HTML/CSS Artifacts in Claude Desktop). Codifies the five hard lessons of AI creative production:

1. **Build accurate visuals with code (HTML/CSS), not image models** whenever exact text, numbers, charts, UI copy, or multi-panel storyboard borders must be right.
2. **Reference-first for real people** — never pure text-to-image on named people; verify identity first and use one clean consented reference.
3. **Manufacture consistency via canonical anchors** — AI tools have no persistent memory; generate one turnaround/prop sheet or 3D packshot first and seed every reappearance from it.
4. **Stage multi-asset video shots** — compose the composite `first_frame` from canonical anchors before animating; pin `first_frame`/`last_frame` for transitions and seamless loops.
5. **Inspect actual pixels in a loop (`vis-verify`)** — never ship garbled copy, drifted packshots, or broken anatomy.

## Workflow

1. **Pick the right production method first (`vis-route`).**
   ```bash
   $WB vis-route --asset-type storyboard --recurring-subject
   ```
   Routes charts/diagrams/exact-text/UI to `BUILD_WITH_CODE_HTML_CSS`, multi-panel storyboards to `THREE_STAGE_STORYBOARD_PIPELINE`, real people to `REFERENCE_FIRST_IMAGE_EDIT`, packshots to `LOCKED_3D_OR_REFERENCE_COMPOSITE`, and clips to `STAGED_REFERENCE_TO_VIDEO`.

2. **Lock canonical anchors before generating shots (`vis-anchor`).**
   ```bash
   $WB vis-anchor --name "Hero Mascot Horse" --kind turnaround-sheet \
     --fixed-traits "Sculpted matte bronze horse head, tailored navy jacket, warm key rim lighting, 35mm anamorphic lens"
   ```

3. **Stage every image or video shot with natural prose (`vis-shot`).**
   Describe in order: **subject → action/pose → setting → style → composition → lighting/mood → key details** (2–5 positive prose sentences; avoids negative-prompt crutches and tag soup):
   ```bash
   $WB vis-shot --scene "Opening Stadium Reveal" --aspect-ratio 16:9 --anchors A1 \
     --first-frame "A1-stadium-master.png" --duration-sec 6 \
     --voice-direction "Warm Turkish baritone VO: 'Bazı anlar tek başına yaşanmaz.'" \
     --prompt "The sculpted bronze horse character from A1 stands at center field beneath stadium floodlights at dusk, turning slowly toward camera with confident posture. Shallow depth of field, drifting light haze, rich teal-and-amber anamorphic grading."
   ```

4. **Run the discrete visual-accuracy QA loop (`vis-verify`).**
   Inspect the actual rendered image/video pixels and verify every gate before closing:
   ```bash
   $WB vis-verify --shot-id SH1 --text-accurate --anatomy-clean --brand-packshot-clean --continuity-match
   ```
   If text/numbers garbled in an image model, do NOT re-prompt blindly — rebuild exact copy/charts in HTML/CSS. Renders `PRODUCTION_BIBLE.md`.

## Stop rules

- Never trust an image model with exact copy, tables, charts or storyboard labels — construct those in HTML/CSS (e.g., Claude Desktop Artifacts).
- Never generate a named real person from pure text without verified identity, clean reference, and likeness clearance.
- Never ship a multi-shot campaign without registering canonical anchors (`vis-anchor`) and passing `vis-verify`.

## Commands

| Command | Purpose |
|---|---|
| `vis-route` | Deterministic method router: HTML/CSS code vs. generative model, real-people & storyboard rules |
| `vis-anchor` | Register canonical character, 3D packshot, location, look-grade or turnaround-sheet anchors |
| `vis-shot` | Stage anchored image/video shots (positive prose, pinned frames, voice direction, aspect ratio) |
| `vis-verify` | Pixel-inspection accuracy gate (text, anatomy, packshot, continuity) → `PRODUCTION_BIBLE.md` |

## References

- `references/visual-consistency-and-video.md` — Code-vs-generation boundary, turnaround/prop sheets, 3-stage storyboard pipeline, and pinned-frame video staging.
- `templates/production-bible.md` — Production bible skeleton matching `PRODUCTION_BIBLE.md`.
- `examples/hybrid-spot-bible.md` — Real CLI run staging an anchored Hybrid AI-CGI commercial shot.
