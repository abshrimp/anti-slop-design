---
name: anti-slop-design
description: Design, build, refine, and audit frontend UI using real visual references, measurable design decisions, a locked composition, and rendered comparisons. Use for websites, apps, tools, dashboards, games, UI redesigns, or complaints about generic AI aesthetics.
metadata:
  version: "3.0.0"
  researched: "2026-12-04"
---

# Anti-Slop Design

**Design from evidence, not from adjectives.** Do not start a substantial interface by inventing a palette, applying a component library, or writing production CSS from a vague brief. First establish what a good answer actually looks like. A functional, tidy, responsive template can still be visually mediocre.

User requirements, real functionality, safety, accessibility, and established product identity override aesthetic preferences. Never erase safeguards, fake content, clone another product's identity, or redesign outside scope. A familiar native UI may be better than an original-looking one.

## 1. Route the task

- **BUILD / REFINE (major):** follow the visual-first workflow below. Explicit complaints about AI-looking output count as major work unless the requested fix is narrow.
- **REFINE (small):** preserve the existing visual system; inspect the affected region, make the smallest good change, and verify it. Do not run a full discovery exercise.
- **AUDIT:** inspect the actual screen; report findings and evidence without editing.
- **EXTRACT:** derive a design contract from supplied or approved references; no unrelated implementation.

Read the relevant product files, screenshots, requirements and real content before making decisions. Find the visitor's primary job: ACT (install/download/transact), OPERATE (repeated tasks), READ, EXPLORE, PERSUADE, or EXPERIENCE. An installation screen is not automatically a marketing site.

## 2. Acquire visual references before designing

For major work, read [reference acquisition](references/visual-references.md). Use user-approved imagery and incumbent product screens first. Otherwise search for actual shipped interfaces with the same job, then inspect adjacent examples for visual craft. Collect at least two task-relevant screens and one contrasting example where possible. Open the actual screenshots or rendered pages with an image-capable tool. A URL, snippet, imagined screenshot, code, or brand name is not visual evidence.

Save or retain access to the reference images for comparison. Record source, screen/state, viewport when known, why each fits, and what to borrow or avoid. References are research material, not production assets. Do not publish third-party screenshots, private data or copyrighted assets without permission.

**Select one primary visual anchor** and use the others only for specific supporting decisions. Do not average several unrelated aesthetics into a neutral design. Choose the anchor for task fit, user's taste, and visual execution, not popularity. If the user supplied an exact approved design, it is the anchor.

If visual tools or access are absent, use available local screens and user references; otherwise create a reference-limited proposal, disclose the missing evidence, and never claim visual verification. Do not stop useful work merely because a tool is absent.

## 3. Extract an actual visual contract

Read [visual contract](references/visual-contract.md). From the anchor, extract layout geometry, relative scale, type roles, spacing relationships, alignment, control proportions, surfaces, color roles, and content/interaction patterns. Use computed styles where authorized; otherwise label measurements as screenshot estimates or inferred decisions. Record concrete values for the target, not just adjectives. Keep observed and chosen values separate.

Map each decision to the target content, platform and identity. Adopt the useful design grammar, not the reference's logo, distinctive artwork, proprietary copy, or exact composition. Respect supplied brand assets, language and native conventions. If the design can be swapped to an unrelated product by changing a name and color, identify what content or workflow-specific choices are missing. A utility can be distinctive through precise task-specific interaction instead of ornamental styling.

## 4. Lock a visible target before production code

For major work, create **two visually distinct compositions** using actual target content and representative viewport sizes. Render disposable HTML/CSS previews, design-tool frames, or mockups with available tools. Use image generation only if explicitly appropriate and available; never substitute an image for functional code. Do not polish production code before choosing a target. An exact user-approved design can replace exploration.

Compare the candidates beside the reference images, at full size and thumbnail size. Judge visual hierarchy, type/spacing craft, useful density, content substance, platform fit and the user's stated taste separately from functional correctness. Reject both if they merely look like component-library defaults or alternate generic AI templates. Select the stronger candidate; improve it before implementation. Record why, and retain its image as the **locked target** (desktop and mobile as relevant).

A sketch or text wireframe is a fallback, not a visual pass. In scope-limited work the existing screen is the target. Do not force design exploration when the user wants a tiny fix. Do not require user approval unless the user requests it or a material decision truly cannot proceed.

## 5. Implement the chosen design

Treat the locked target and contract as constraints, not inspiration to abandon. Build macro layout first, then type and real controls, then details. Reuse existing code and platform primitives; avoid unnecessary dependencies. Use actual content, functional interactions, appropriate feedback, long/empty/error/loading states, keyboard and touch, accessible contrast and reflow. Preserve all required instructions, compatibility information, safety warnings and feature behavior. Use mock data for sensitive/destructive flows; never perform irreversible actions for a screenshot.

Read [craft and failure patterns](references/craft.md) for detailed guidance when implementing or auditing. Do not replace purple gradients with a bland gray/green README, then replace it with a navy header, gray-blue canvas and nested white/blue panels. Removing ornaments, choosing a safe palette, or adding a large CTA and numbered steps is not design quality. No universal palette, font, radius, image, hero or asymmetry is mandatory.

## 6. Compare renders, not promises

Capture the implemented screen and the target at matching viewport sizes. Put them beside the actual references. Open every relevant image. Use a local contact sheet or the optional [comparison board script](scripts/board.py) if Python 3 is available (see [instructions](references/visual-references.md)).

- **Fidelity:** compare macro geometry, alignment, type size/weight, color, spacing and control size; fix unintended drift from the chosen target.
- **Visual quality:** compare the overall silhouette, hierarchy, finish and useful substance to the anchor; a faithful implementation of a mediocre mockup is still mediocre.
- **Function:** separately verify the primary task, relevant states, keyboard, responsive layout and existing build/tests. A functional pass cannot compensate for a weak visual result.

A capable separate reviewer is preferred for major work: provide brief, anchor, target and final screenshots without revealing your self-assessment; ask for visible reasons to prefer or reject the result. If unavailable, do a fresh comparative critique, not a claim of independence. Fix consequential defects, re-render after the last edit, and re-open the images. If the target itself is weak, reopen step 4 rather than tweaking radius or changing colors again.

Read [review protocol](references/review.md) for concrete rejection conditions and reporting. A scanner, clean CSS, self-assigned score or build success is not evidence of taste.

## 7. Report evidence, not a perfect score

For substantial work report, briefly: references actually viewed (with links/paths), locked target image or preview, final screenshot paths and widths, what changed after comparison, functional checks and limits. Keep evidence in temporary/local output unless asked to persist it. Never insert workflow notes into the product UI.

Verdict: **VISUALLY VERIFIED** only if real reference/target comparison (or exact approved target), fresh final screenshots, and relevant visual checks were actually performed and no consequential visual defects remain. Otherwise **VISUAL VERIFICATION INCOMPLETE** or **REWORK NEEDED**. These verdicts describe evidence and judgment, not objective proof of non-AI authorship or guaranteed design quality.

No new runtime dependency is mandatory. Detailed prior guidance is in the references. Research and attribution: [sources](references/research.md).
