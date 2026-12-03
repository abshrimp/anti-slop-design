# Visual contract

Use this after viewing references, before production implementation. The contract records a chosen composition, not a generic mood board. Keep it short enough to apply while coding. Existing DESIGN.md or a user-approved system takes precedence; extend only where the task requires it.

## Extract and adapt

| Dimension | Observe from the primary anchor | Decide for the target |
|---|---|---|
| Geometry | Content width relative to viewport, alignment rails, region widths, focal point, fold, density | Actual max width, grid/columns, order, responsive behavior |
| Typography | Text roles, line height, weight, contrast, wrap, language coverage | Family/fallbacks, title/body/label sizes, line height and weight |
| Spacing | Distances within and between groups, baseline, padding, optical centering | Specific spacing scale and role-based values |
| Color | Canvas/surfaces, ink/muted, action/status, relative contrast | Semantic color tokens, accessible state pairs; own brand |
| Controls | Proportions, labels, borders, icon treatment, hierarchy and interaction affordances | Actual target dimensions, states, focus, touch behavior |
| Content | What is visible before action, visual substance, imagery or data | Real copy/data/assets, placement, explicit unavailable states |
| Behavior | Navigation, sequence, feedback, responsive differences | Target tasks and states, destructive-action safeguards |

Use CSS computed values from an authorized live page where feasible; don't invent exact fonts or pixel measurements from images. Label values **observed**, **estimated**, or **chosen**. Transfer the relationships and roles rather than mechanically copying another brand. Check CJK text metrics and responsive requirements separately. Do not adopt third-party fonts/assets without appropriate licenses.

## Minimal record

- Primary job, primary visual anchor (source and image), supporting references.
- Existing identity and explicit user preferences; required features/content to preserve.
- Composition: first viewport focal point, alignment and grouping; desktop and phone layout.
- Type/spacing/color/control roles with concrete values.
- Three observable, task-specific design decisions linked to evidence.
- Candidate image paths, selected target image paths, reasons for selection, deliberate departures.
- Unverified items.

For a larger project, use the project's existing design specification; [Google DESIGN.md](https://github.com/google-labs-code/design.md) is one possible format. A temporary note is sufficient for a one-page utility. A visual target does not replace a working interface.

## Example of concrete reasoning (illustrative, not a universal design)

Weak: "Clean, modern UI, muted blue, generous spacing, rounded cards."

Better: "This is an installation action, not a marketing page. Anchor A's actual install control and the immediately adjacent instructions dominate the first viewport; anchor B supplies a concise compatibility selector. In our candidate the control and copy occupy one alignment rail, the warning is directly before the affected action, secondary setup methods follow the first action, and mobile becomes a single task sequence. The target screenshot fixes the relative sizes; choose exact dimensions to fit our real Japanese labels."

Do not turn this example into a compulsory layout. It is an illustration of evidence-based decisions, not a style recipe.
