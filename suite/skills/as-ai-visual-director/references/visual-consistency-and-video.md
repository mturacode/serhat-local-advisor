# Visual Consistency, Code-vs-Generation & Staged Video Direction

## 1. Build Accurate Visuals With Code, Not Image Models

Image models excel at mood, lighting, photography, illustration, and stylized worlds — and reliably fail at exact spelling, real chart numbers, diagram arrows, UI screens, and multi-panel storyboard grids.
- **Use HTML/CSS (ideal in Claude Desktop Artifacts)**: charts from real numbers, campaign matrices, architecture/funnel diagrams, social UI mockups with exact Turkish/English copy, and storyboard grids (borders, shot numbers, VO labels).
- **Use Image/Video Generation**: photography, character art, surreal CGI worlds, stylized product environments.
- **Hybrid rule**: generate clean text-free artwork, then overlay exact Turkish/English brand typography and packshots in HTML/CSS or compositing.

## 2. Consistency Across Shots & Multi-Panel Storyboards

Generative models have zero persistent memory — independent generations of "the same" character or product always drift.
1. **Anchor every recurring element (`vis-anchor`)**: build one canonical turnaround sheet (front/side/back), prop sheet, locked 3D product render, or scene master first; derive every subsequent shot from that reference and restate its fixed traits.
2. **Generate shared-style sets as one sheet**: when multiple props or characters must share palette, line weight, and proportion, generate them together on one flat-background sheet, then isolate individually.
3. **Three-stage storyboard pipeline**: never ask one image generation to draw a 6-panel storyboard. Instead: (a) build canonical anchors, (b) generate and visually verify each panel individually, (c) assemble the grid, borders, shot numbers, and VO lines in HTML/CSS.

## 3. Prompt-Craft & Video Shot Staging

- **Order**: `Subject → Action/Pose → Setting → Style → Composition → Lighting/Mood → Key Details` in 2–5 natural prose sentences. Describe positively what IS there (avoid comma-separated tag soup and negative-prompt crutches).
- **Staging multi-asset video**: compose a clean `first_frame` containing the character + prop + setting from their canonical anchors, then animate from that pinned `first_frame` while passing asset references so identities hold through motion. Pin identical `first_frame` and `last_frame` for seamless social loops.
- **Discrete inspection loop (`vis-verify`)**: read the actual generated image/video back; if text or numbers are garbled, switch to HTML/CSS code rather than retrying the same prompt.
