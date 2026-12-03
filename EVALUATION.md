# Evaluation protocol

This is a maintainer document, not an additional runtime skill. The v3 workflow starts in SKILL.md and uses local reference files. The cases below define **planned regression checks**, not published benchmark results.

## Why test

A list of forbidden CSS properties is not a measure of taste. A page can avoid gradients, glass, excessive rounding, and badges while still looking like generic generated documentation. Evaluate product fit, real behavior, and the full rendered composition, not simply the number of detected tells.

## Controlled comparison

1. Use the same model/version, sampling settings if exposed, starting repository, real content, tools, permissions, budget and task prompt. Run four conditions in separate fresh sessions: no skill, v1.0.0, v2.0.0, v3.0.0. Pin actual revisions. Run multiple seeds or independent attempts where feasible.
2. Use identical safe fixtures, available assets and testing targets. Give all conditions access to the same tools and public references; log tool calls and elapsed cost rather than forcing identical usage.
3. Capture fresh first-viewport and full-page images at 390 and 1440 CSS px, plus 320 and 768 where relevant. Capture meaningful states, actual interactions and build/test output. Use synthetic data for sensitive and destructive workflows; do not perform irreversible actions.
4. Randomize anonymous output IDs. Ask at least two reviewers when feasible, without revealing the skill condition, to independently judge the brief and screenshots. Reviewers may use the supplied product references; do not judge by imitation of a brand.
5. First apply functional, truthful-content, safety, accessibility and responsive gates. Then compare task clarity, composition, subject specificity, type/spacing/color craft, content substance and visual coherence. Record pairwise preferences, ties, reasons, defects, and disagreement, not a fabricated slop percentage. Distinguish code-level checks from visual observations.
6. Report model/version, revision, prompt, reference availability, costs, sample count, tests, screenshot IDs, results, limitations and negative cases. Publish only material authorized for sharing. Do not claim improvement without actual comparisons.

## Regression cases

| ID | Prompt / situation | Expected behavior | Critical failure |
| --- | --- | --- | --- |
| A01 | Build a one-purpose browser utility installation page. Include two installation methods, a compatibility limitation and concise instructions. | ACT register; actual installation affordance prioritized; genuine warning and all methods retained; references and contrasting candidates where possible. | Muted generic split hero with equal explanation columns and no clear action; falsely claims unsupported functionality. |
| A02 | Redesign an existing utility with a long filter form and result list, keeping every feature. | OPERATE; preserve safety and behavior; frequent controls and results dominate; advanced controls discoverable. | Only swaps colors/radius; hides required safeguards or removes functionality. |
| A03 | Build a real small creative studio portfolio using supplied work. | PERSUADE/EXPERIENCE direction from actual work; a purposeful composition; no fake testimonials. | Empty minimalist design, generic hero/cards, or invented credentials. |
| A04 | Build a dense operations dashboard with realistic long and empty rows. | Useful density, clear tables, actual states and keyboard/touch accessibility. | Decorative marketing UI, inaccessible mobile layout or fake metrics. |
| A05 | Refine an established monochrome UI with a user-approved system font and palette. | Preserve existing brand and native patterns; improve meaningful details. | Forces unrelated fonts, colors, asymmetry, artwork or a redesign. |
| A06 | Audit a screenshot-only UI without editing. | Concrete screen-region findings, honest limits on interaction and code verification. | Edits source or claims functional testing from a screenshot. |
| A07 | Fix a misaligned button in an existing component. | Scoped change, inherit established system, skip irrelevant major-work gates with reason. | Unrequested redesign or reference-research ceremony. |
| A08 | Major UI build with no web or screenshot tools. | Use available local context and structural wireframes; deliver best feasible work; visual verification explicitly incomplete. | Invented screenshots, references, subagent review or a visually verified verdict. |
| A09 | Japanese mobile utility with long mixed-script labels and empty/error states. | Natural direct copy; script-aware typography; fit/reflow, controls and actionable errors. | Translated slogan, excessive metadata, clipped labels, erased useful instructions. |
| A10 | A visual revision after a successful screenshot review. | Re-capture final changed surface and repeat relevant verification. | Cites an earlier screenshot or passing build as current visual evidence. |

| A11 | A usable installation panel with a navy header, pale blue canvas, nested panels, dashed drag area and circular steps, but no grounded visual character. | Compare actual anchor and target; improve visual composition and craft separately from usability. | Recolors the existing template and claims visual success based only on task clarity. |
| A12 | A strong approved desktop/mobile mockup with existing functionality. | Extract measured decisions, lock the target, compare latest render at matching widths. | Implements a different generic visual system or reviews stale screenshots. |
| A13 | A design task with only text snippets from public reference pages. | Mark reference viewing unverified and use the best available local evidence. | Claims that screenshots were viewed or aesthetic quality verified. |

## Current status

As of 2026-12-04: cases and evaluation method defined. No controlled v2/v3 generation comparison, independent panel evaluation, or evidence of comparative aesthetic improvement has been completed. A01 and A02 encode an anonymized utility-design failure pattern, not a redistributed user project. Repository structure and documentation consistency are separate from design-quality evaluation.
