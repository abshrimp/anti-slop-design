# Visual review protocol

Use screenshots, not source code alone. Compare candidate(s), locked target and final screenshot with the same screen/state, width and scale. Open the full images after inspecting the overview.

## Separate three verdicts

1. **Task and correctness:** Are real tasks, labels, warnings, interactions, mobile and keyboard behavior usable and honest? This is a mandatory floor, not an aesthetic score.
2. **Fidelity:** Is the latest implementation visually consistent with the chosen target? Compare top/left positions, width ratios, type roles, wrapping, grouping, whitespace, controls and color. Record accidental changes with a region and correction. Pixel-perfect reproduction is only needed for an authorized exact-reference task.
3. **Visual craft:** Does the target itself stand up to the primary anchor and user's taste? Compare silhouette, proportions, optical alignment, visual rhythm, type, density, content and details. Identify specific advantages or shortcomings. A usable design may still be visually undistinguished.

For explicit anti-slop work, inspect the failed previous version beside the new one. Ask whether the composition has improved or merely been recolored/reboxed. Check both decorative and bland clusters in craft.md. Do not equate the absence of flagged properties with a pass.

## Review questions

- At a glance, does the primary object/action dominate appropriately? Is there a meaningful design choice beyond a stock component stack?
- Are type scale and spacing visibly intentional, including Japanese/CJK text when applicable? Is the relative scale close to the target?
- Does the implementation look like the selected visual direction, or did it drift into framework defaults?
- Does the result use the content, controls and identity of this specific product, rather than a shell reusable for any product?
- Would a user reasonably prefer the new screen for both craft and task fit? What visible evidence supports this? Avoid claims of universal taste.

## Rejection conditions

Return to composition if the reference comparison shows generic structure, bland overcorrection, unrelated visual language, a weak focal point or a merely cosmetic reskin. Fix visual drift, clipped or unreadable elements, misleading controls, missing safeguards and usability regressions. If both candidates look mediocre, create a better candidate. Do not hide defects with score averaging. Don't fabricate problems when the actual evidence is strong.

For major work, independent critique if available: provide brief, reference images, target and final images (and baseline for a redesign), not your own ratings. Ask the reviewer to cite visible regions, compare alternatives and give a rework/accept judgment. If not available, use a fresh comparative self-review and label it as such. After any consequential edit capture and inspect the final state again.

Check representative widths and relevant states. For web, 390 and 1440 CSS px are useful starting points; check 320/reflow, tablets, landscape and long/empty/error/loading states as appropriate. Use relevant build/tests, accessibility checks, and safe mock data; screenshots cannot prove interaction behavior. Never claim external tests, live operation or independent review that did not happen.

## Final evidence

Report source links and actually viewed images, chosen target, latest captures and widths/states, changes made after comparison, checks and unresolved limitations. Use the SKILL.md verdict labels. Record missing screenshots, tooling or design evidence as incomplete, not as an aesthetic success.
