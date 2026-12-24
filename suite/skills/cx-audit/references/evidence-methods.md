# Evidence methods: automated, manual, assistive tech, measured

From manupriv `cx-accessibility-audit` and `cx-responsive-design-review`. Every `CX-` finding records its
`method`; a finding with two methods (axe and a keyboard pass agree) is stronger and says so in `confidence`.

## Accessibility
1. **Scope first.** Routes and components, viewport and browser, the standard and version (default target
   WCAG 2.2 AA, stated as a target, not a certification), the tools available, the journeys, audit-only or
   with fixes. List routes or assistive technologies that cannot be tested before testing.
2. **Automated** (`a11y-scan.mjs`). Save the real output. Group duplicates by rule without losing which
   routes they occur on. A clean scan is a lead, not a clean audit.
3. **Manual.** Keyboard-only navigation, visible focus, focus order, skip link and landmarks, headings and
   names, links versus buttons, form labels and error recovery, status announcements, zoom and reflow at
   320 CSS px, contrast where measurable, reduced motion.
4. **Assistive tech** only when one is actually run: record its name, version and browser. Otherwise the
   criterion is `status: "unverified"`, never pass.
5. **Record** each issue with `assets/templates/a11y-finding.md`: locator, reproduction steps, expected and
   observed, task impact, criterion, severity (impact) apart from confidence (evidence strength), evidence
   path, smallest fix, retest steps.
6. **Fix and retest** only when authorized: rerun the exact failing interaction and the scan, check
   neighbouring states and breakpoints, then `fixed-and-retested` with before and after evidence.
   Automated fixes go through `scripts/a11y-retest.mjs` (R10): scan before and after with `--dom` on the same
   URLs; the repair passes only when the target rule closed, no new violation appeared (a new rule, or more
   elements for an old one) and the DOM changed less than the threshold (default 0.10: share of elements
   added, removed or retagged). `--findings --id` writes `retestResult` and the status; never set
   `fixed-and-retested` by hand. A FAIL stays in `retest.json` history: it is evidence that the first fix was
   wrong. LLM repairs fully resolve a minority of issues and often change structure, so trust the rescan, not the patch.
7. **Boundary.** Never claim WCAG conformance, legal compliance (including the European Accessibility Act or
   Turkish regulation) or certification from a partial or automated review.

## Responsive
1. **Conditions.** Routes, widths in CSS px (baseline 375, 768, 1280, 1920 plus the product's real
   breakpoints), browser, zoom, emulation, scroll position, loaded state. Test widths are not device coverage.
2. **Measure** with `responsive.mjs`: horizontal overflow (document `scrollWidth` against the viewport), the
   outermost elements running past the right edge, tap targets under 24×24 px. A `FAIL` is a measured defect.
3. **Look** at every capture for what the script cannot see: clipped or covered content, hierarchy and
   reading order, wrapping (Turkish words run long: check headings and buttons at 375), image crops, sticky
   bars covering inputs, hover-only controls, empty, loading and error states.
4. **Log** with `assets/templates/responsive-review.md`: route, width, scroll, element, steps, evidence,
   observed versus expected, severity, confidence, concrete fix. "Looks off" is not a finding. A preference is
   labelled as one.
5. **Recheck** under the same route, width, scroll and state; confirm adjacent widths still pass.
