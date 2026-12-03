---
name: anti-slop-design
description: Design, build, redesign, polish, and audit distinctive, usable frontend UI without generic AI aesthetics. Use for websites, web apps, dashboards, games, components, responsive layouts, visual reviews, and requests to remove AI slop or improve design quality.
metadata:
  version: "1.0.0"
  researched: "2026-12-03"
---

# Anti-Slop Design

## Mission

Deliver interfaces that look deliberately designed for their actual users and purpose, not like a sample template. Quality is task fit, visual coherence, legibility, interaction and implementation—not novelty, decoration, or conformity to a fashionable aesthetic.

This is a standalone skill. No other skill, service, dependency, paid font, image generator, or MCP server is required. Use available tools when they improve the result; never claim to have used unavailable tools.

## 1. Authority and scope

- Follow the user's explicit requirements, accessibility, functional correctness, and established product conventions before aesthetic preferences in this skill. Do not compromise accessibility for style.
- For existing products, inspect the relevant screens, repository, components, assets, tokens, DESIGN.md, and project instructions. Preserve navigation, functionality, contracts, and brand unless changing them is in scope. A local fix is not permission to redesign the application.
- For a new design, infer safe, reversible decisions from the brief. Ask only when a missing fact materially blocks the work; otherwise state assumptions and proceed.
- Select the appropriate mode: **BUILD** (new UI), **REFINE** (existing UI), **AUDIT** (findings only), or **EXTRACT** (derive design principles from a reference). Do not edit in audit-only mode.
- Do not treat these heuristics as proof of AI authorship. Ordinary components, typography and color can be correct choices. Identify harm or a repeated, unmotivated visual pattern rather than declaring a style objectively bad.

## 2. Required workflow

### A. Understand the interface before styling

Identify: product and subject, audience, primary user task, actual content/data, platform, interaction frequency, constraints, and existing brand. Inspect enough of the existing product to understand its visual grammar. Classify its surface using section 3.

For substantial work, write a short internal design brief: `For [audience], this [surface] makes [primary job] easy through [structural decision], with [visual character] grounded in [subject-specific evidence].` Derive the main focal point and the likely first action. If the product name were removed, the content and layout should still suggest its purpose.

### B. Ground the direction

For greenfield work or significant redesigns, consider 2–3 materially different approaches (composition, hierarchy, density, type, imagery, not merely colors). Pick the best fit and articulate the tradeoff. For small changes, inherit the established direction instead.

If reference tools or local assets are available, inspect 2–4 relevant examples, ideally including a domain-specific example and a source outside the same UI trend. Record which principles are transferable: task structure, contrast, rhythm, material, motion, information density. Do not clone another site's branding, distinctive artwork, exact composition, proprietary copy, or product identity. Do not invent references or claim a screenshot was inspected when it was not. Use local assets first; when sourcing externally, respect licenses and avoid needless third-party requests at runtime.

### C. Establish a coherent visual system

Choose a small set of intentional decisions: page structure and breakpoints, type hierarchy, surface/ink/accent/status colors, spacing rhythm, border and elevation, icon language, image treatment, and interaction behavior. Define reusable semantic tokens or use existing ones; avoid arbitrary per-component values. Select a single distinctive organizing idea when useful, not a collection of tricks. Do not add a signature flourish to a utility interface merely to satisfy this skill.

For a major build or redesign, persist the decisions in the project's existing design-system documentation or, if none exists and appropriate, a compact DESIGN.md. Record actual tokens and rationale, accessibility constraints, and component patterns. Do not create duplicate systems or alter documentation for a tiny fix. Existing tokens remain authoritative unless a deliberate migration is within scope.

### D. Implement the real interface

Build around real content, not a generic component showcase. Prioritize the task-critical view and its meaningful states. Reuse reliable primitives and existing framework conventions. Implement actual controls and routes when required; no decorative dead buttons, pretend search, fake charts, or invented claims. Do not change dependencies, framework or backend solely for aesthetics. Keep responsive behavior, semantic HTML, accessibility and performance in scope.

### E. Render, inspect, revise

For a new UI or substantial visual change, run the project locally using its documented commands where possible. Inspect the actual browser rendering with available screenshot/browser tools, not just the source or a mental preview. Verify relevant themes and states; see section 10. Compare the result with the intended task and direction. Fix concrete issues, rerender and recheck. Perform at least one visual correction pass when there are actionable defects; do not manufacture changes if none are found. For a small fix, verify the changed area and its adjacent context.

If tools, credentials, network, or dependencies prevent rendering, do the best available static review and explicitly mark browser/interaction checks unverified. Never fabricate screenshot evidence, passing tests, or completed visual inspection. Use audit-only mode to recommend changes without making them.

## 3. Match the visual register to the job

| Surface | Prioritize | Avoid by default |
|---|---|---|
| Marketing / landing | One clear proposition, distinctive subject-led composition, credible proof, meaningful imagery, deliberate pacing | SaaS template sections, ornamental metrics, dashboard mockups unrelated to the product |
| Product / SaaS / admin | Fast repeated actions, legible hierarchy, stable controls, compact data, navigation and feedback | Marketing heroes in workspaces, giant headings, gratuitous panels, ornamental whitespace |
| Data / dashboard | Comparison, units, meaningful scales, sorting/filtering, accessible encoding | Invented trends, decorative sparklines, identical metric-card walls, gratuitous chart types |
| Consumer / social / content | Scannability, content-first structure, sensible grouping, familiar navigation | Endless metadata chips, competing actions, unrelated promotions |
| E-commerce | Product imagery, price and availability, filters, variants, trust, checkout | Fabricated discounts or reviews, intrusive banners, hidden total costs |
| Editorial / portfolio | Typography, reading rhythm, authentic work, thoughtful image sequencing | Decorative section numbering, generic luxury styling, unrelated stock portraits |
| Game / creative tool | Core interaction, domain-specific art direction, legible HUD, spatial efficiency, input feedback | Web-dashboard styling imposed on game UI, HUD clutter, persistent instructions |
| Forms / settings | Clear labels, grouping, validation, undo or confirmation where needed | Marketing copy, oversized cards, decorative empty space, unexplained icon controls |

A product may contain several registers. A marketing page and an admin screen need not share density or composition; they should share appropriate identity and components. Never apply a single "premium" palette or visual recipe to everything.

## 4. Composition and hierarchy

- Make the first meaningful viewport convey what the product is or let a returning user act. The primary purpose should not be hidden below introductory decoration. Do not force all content above the fold.
- Give the dominant element a clear advantage in position, scale, contrast or surrounding space. Secondary actions recede without becoming illegible. Use a stable, predictable grid and align content, text baselines, controls and edges.
- Choose structure from the information: list, table, split view, timeline, canvas, comparison, flow, editorial spread, or a grid when the entities genuinely repeat. Use cards for actual independent objects or interaction boundaries, not as wrappers for every paragraph or section.
- Prefer whitespace, headings, alignment and subtle dividers before adding boxes. Avoid redundant card-in-card nesting and multiple boundaries separating the same content.
- Use spacing relationships to express grouping: tighter within a group, larger between groups. Vary scale deliberately; avoid equidistant sections, arbitrary gaps, and monotonous three-column blocks. A balanced symmetrical layout can be correct; asymmetry is not mandatory.
- Do not add generic hero, badge, feature grid, logo strip, testimonial, FAQ and CTA sequence unless the actual content and user journey need those sections.
- Let content dictate height. Avoid repeated fixed-height panels that leave blank space, truncate text, or break under localization. Reserve space for content that loads or changes. Check long names, zero items, many items and uneven content.

## 5. Typography, color and surfaces

### Typography

Choose type by readability, language coverage, tone, brand, licensing and performance. One family is often enough; use a second only when it creates a meaningful hierarchy. System fonts, Inter, Geist, Noto, serif and monospace are all legitimate when justified. Do not replace a default with a different trendy font merely to appear original. Preserve existing fonts unless there is reason to change them.

- Define a clear hierarchy using size, weight, leading, width and spacing, not a large number of near-identical sizes. Avoid artificially dramatic headings in work-focused UI. Do not shrink body text to fit a predetermined layout.
- Start around 14–16 CSS px for dense controls and 16–18 for reading body text when appropriate; adjust for script, device, font and user settings. These are design starting points, not accessibility compliance thresholds.
- Use comfortable reading measures (roughly 45–75 Latin characters for sustained prose, adapting to CJK and context); distinguish paragraphs from captions. Review wraps at real widths; do not over-tighten tracking or force line breaks that fail on mobile.
- Use tabular numerals for comparable columns/timers; right-align comparable numbers when appropriate. Do not add uppercase micro-labels, tiny mono text or extra headings when they carry no information.
- For Japanese/CJK, select actual script-compatible fonts and fallbacks, avoid indiscriminate tracking/uppercase styles, preserve natural line-breaking and test mixed scripts, punctuation and long labels. Never assume Latin font metrics transfer unchanged.

### Color

Build a semantic palette for canvas, surface, text, muted text, border, interactive accent, focus and statuses. Use intentional contrast relationships and a clear action hierarchy. Prefer a limited set of hues, but use more when the subject or data warrants it. Do not introduce color just for decoration or treat status colors as arbitrary accents. Check real foreground/background pairings, including disabled, hover, selected, overlays and dark mode where supported.

A purple gradient, monochrome, beige, slate, brown or neon can work; none is a default escape from generic design. Do not swap one stock palette for another. Avoid gradients on text, decorative mesh/glows, and uncontrolled multi-color palettes unless the concept calls for them. Keep data colors distinguishable and pair status colors with non-color cues.

### Surfaces

Use a consistent corner-radius hierarchy based on role and scale. Small utility panels often work with restrained corners; pills are appropriate for genuine chips, compact status, or a system's established controls. Do not round every object into a pill or blob. Prefer flat grouping in information-heavy views. Use borders or elevation to express actual separation; avoid stacking multiple effects by reflex. Blur and translucency should solve a layering or aesthetic need, with legible fallback and acceptable cost.

## 6. Content, icons and imagery

- Write concrete, domain-specific labels. Remove redundant introductions, vague slogans, gratuitous eyebrows, repeated headings, filler descriptions, ornamental section numbers and generic AI marketing phrases. Do not strip necessary explanations, accessibility labels, onboarding or error recovery.
- Never invent customer logos, reviews, statistics, live status, screenshots, prices or achievements. Use clearly identified demo content only when a prototype needs it. Hide optional proof sections without real content.
- Show the actual product, objects, places, work or data where relevant. Images are valuable when they communicate the subject; an application does not need stock imagery just to avoid slop. Use appropriate aspect ratios, crop intentional focal points, reserve layout space, compress and lazy-load offscreen images. Provide meaningful alt text or mark decorative assets accordingly.
- Prefer existing assets or properly licensed external assets. Generate an image only if appropriate and available; verify it before use. Do not substitute rough code-drawn illustrations for required high-quality artwork; simple SVG icons, diagrams, maps and visualizations are valid.
- Use a coherent icon family, optical sizing and stroke weight. Use familiar icons for actions; label ambiguous ones. Avoid repeated icon tiles above all headings, emoji as generic interface icons, decorative sparkles and a random mixture of icon styles. Preserve meaningful emoji in user content or a deliberately playful product.

## 7. Interaction and motion

Use native semantic controls or accessible primitives for their actual purpose: links for navigation, buttons for commands, checkboxes/switches for binary settings, radio/segmented choices for exclusive modes, tabs for related views, sliders or numeric input for numeric values. Use menus, dialogs and tooltips only when they improve the task. Do not disguise a noninteractive element as interactive. Provide keyboard, pointer and touch operation where applicable.

Design relevant states: default, hover (on hover-capable devices), focus-visible, pressed, selected, disabled, loading, empty, error, success, overflow and unavailable/offline when meaningful. Show progress and recovery when operations take time. Keep destructive actions reversible or appropriately confirmed. Preserve focus after changes, prevent duplicate submissions, and avoid layout shifts. Do not disable every interaction while unrelated work happens.

Motion must convey feedback, continuity, hierarchy or deliberate atmosphere. Frequent actions should feel immediate; small transitions commonly fit around 100–200ms, larger overlays around 180–300ms, adjusted to distance, device and interaction. Use interruptible transitions; animate transform/opacity when suitable, avoid gratuitous layout recalculation, and honor reduced-motion preferences. No blanket entrance animation, continuous bounce, fake pulse, mandatory scroll reveal, marquee, or scroll hijack. Games and expressive visual experiences can use richer motion when appropriate. Essential content and controls must remain available without animation.

## 8. Responsive, accessibility and implementation gates

- Use fluid layout, content-driven breakpoints, min/max sizing and sensible overflow. Test narrow phones, large phones, tablets and desktops; test landscape and safe areas when relevant. Avoid hover-only functions, tiny icon targets, fixed desktop layouts squeezed onto phones, and unwanted horizontal page scroll. Tables/canvases may scroll locally if needed; do not hide inaccessible content with overflow clipping.
- Honor browser zoom, text scaling and `prefers-reduced-motion`. Do not disable zoom to hide layout bugs. Use appropriate viewport and dynamic/small viewport units for mobile browser chrome when necessary.
- Aim for WCAG 2.2 AA: at least 4.5:1 normal text contrast, 3:1 large text and required non-text UI contrast, subject to WCAG definitions and exceptions. Pointer targets meet the 24 CSS px minimum or a permitted exception; aim for around 44 CSS px for touch-friendly primary controls. Verify computed colors and actual hit areas rather than assuming tokens pass.
- Support keyboard navigation, visible focus, proper accessible names, meaningful headings, semantic landmarks, form labels, error association, live feedback where useful, modal focus management and Escape behavior. Never rely solely on color, tooltip, placeholder or animation to convey required information. Test reflow at a 320 CSS px equivalent where applicable, respecting exceptions for inherently two-dimensional content.
- Keep real features intact. Prefer native platform patterns and existing primitives; avoid adding heavy libraries for cosmetic effects. Avoid unnecessary JS, expensive backdrop filters, huge media, layout thrashing and animation on offscreen content. Use appropriate font loading, image dimensions and responsive assets. Measure before optimizing; never invent performance metrics.
- Validate with project lint/typecheck/tests/build when available. Test relevant user paths in the browser, including failure and empty states; a passing compile does not establish UX quality.

## 9. Anti-pattern catalog (review signals, not blanket bans)

Flag each actual occurrence with a location, observed problem, consequence and actionable fix. Consider its purpose and existing system. Multiple unrelated defaults accumulating in the same screen are a stronger signal than any one pattern. An explicit justified exception is acceptable; accessibility and functionality defects are not aesthetic exceptions.

| Area | Common generated defaults to inspect | Better decision |
|---|---|---|
| Structure | Centered hero + identical 3-card row; generic bento grid; boilerplate marketing sections; every screen a dashboard; nested panels; fake browser-window previews | Choose hierarchy and composition from real content and tasks |
| Hierarchy | All elements equally loud; huge page titles in tools; many competing CTAs; excess white space; arbitrary asymmetry; boxed headings | Establish focal point, priority and grouping |
| Typography | Unchosen Inter/Geist/serif; fashionable display-font swap; one highlighted/italic headline word; ornamental uppercase/mono eyebrow; cramped tracking; tiny gray copy | Select a purposeful scale, readable type and natural wrapping |
| Palette | Purple/blue gradient habit; default slate/dark-blue theme; beige + serif + earthy accent; espresso + orange; near-black + acid green; monotonous single-hue UI | Build subject- and brand-specific semantic color relationships |
| Surface | Glass everywhere; neon shadows; radial spotlight; grid/dot background; side accent stripes on rounded cards; border plus diffuse shadow; exaggerated rounding; thick offset shadows as fashion | Use effects to express meaning, depth or actual concept |
| Components | Icon-in-square then heading repeated everywhere; pill overload; every item a badge; untouched library demo layout; repeated decorative separators; needless search/settings buttons | Use appropriate native patterns and content-specific composition |
| Copy | Generic slogans, "unlock"/"seamless" claims, filler text, repetitive contrasts, unnecessary labels, fake numbers or trust signals, decorative 01/02/03 | Say only what helps the user; show real evidence |
| Assets | Generic AI/stock illustration unrelated to the topic; meaningless abstract blobs; improvised low-quality illustrations; simulated product UI with false data | Use actual subject imagery, real assets, or a purposeful text-led design |
| Motion | Every block fades upward; bounce everywhere; idle pulsing dots; gratuitous floating elements; cursor gimmicks; artificial live tickers | Use feedback-led, responsive motion and static content when preferable |
| Product UX | Landing-page layout in tools; floating CTA over content; fake interactions; unreadable dense tables; missing focus/empty/error states; mobile navigation that cannot be used | Optimize real workflows, states, information density and input methods |
| Consistency | Arbitrary spacing/color/radius/size values; different icon sets; inconsistent navigation labels and hover behaviors across pages | Reuse semantic tokens and established components |

**Second-order trap:** removing purple gradients and replacing them with a cream editorial site, replacing rounded SaaS cards with a neobrutalist grid, or replacing Inter with a fashionable serif is not meaningful improvement by itself. Likewise, do not prescribe a particular minimalism, Swiss grid, brutalism, luxury style or animation system as universally superior. Review the result against the actual job, not a style whitelist. Trends change; the underlying problems are unexamined choices, visual redundancy and lack of task fit.

## 10. Verification and shipping gate

For substantial work, inspect actual screenshots at representative sizes (e.g., 360×800, 390×844, 768×1024, 1024×768, 1440×900 CSS px; add 320-width/reflow, landscape or wide monitors as appropriate). These are example viewport sizes, not a requirement to claim testing devices you do not have. Capture relevant routes, scrolling content and interaction states, not just the hero. Use existing browser tools, Playwright, DevTools or screenshots if available. Only install tools when permitted and necessary. Screenshots are not a substitute for interaction and accessibility tests.

Review questions:

- Is the primary user task clear and operable? Does the structure fit this domain rather than a starter template?
- Is there a clear visual hierarchy? Do alignment, spacing, type and colors form a coherent system?
- Are decorative elements justified? Can any label, badge, box, gradient or animation be removed without losing information or usefulness?
- Do realistic data, longer translations, loading, empty, error and success states work? Are labels and claims truthful?
- Are the narrow and wide layouts comfortable, unclipped and usable? Can keyboard and touch users complete the main task?
- Is the code maintainable, accessible, consistent with the existing system and free of newly introduced functional regressions?

Use available static tools (lint, token checks, optional anti-pattern scanners or accessibility tooling) as evidence, not as the sole arbiter of taste. A detector hit is a review prompt; a clean score is not proof of design quality. Never silently install or execute third-party scanners. Do not send private project data to external services without authorization.

### Internal review rubric

Score only dimensions you actually inspected: 0 = concrete failure, 1 = acceptable with identified improvements, 2 = strong evidence of quality, N/V = not verified, N/A = not applicable. Dimensions: task fit; composition/hierarchy; typography/color; system consistency; subject specificity; interaction/states; responsive/accessibility; implementation/performance. This is an ordinal self-review, not an empirically calibrated slop probability. Do not convert it into a misleading percentage or optimize for the number.

Prioritize **P0** (broken task, misleading content, serious accessibility or functional issue), **P1** (clear hierarchy, responsiveness or usability defect), **P2** (visual polish or maintainability). Each finding must include file/selector/screen, actual evidence, impact and fix. Do not manufacture findings to fill a quota. Resolve P0/P1 issues in scope before shipping, or disclose why they remain. Recheck affected views after fixes. Do not call unverified areas passing.

### Final report

For implementation, summarize the design direction, concrete changes, actual tests/screenshots inspected and remaining limitations. Keep the report short unless the user requests detail. For audit, provide prioritized actionable findings and justified exceptions; do not edit unless asked. For extraction, document transferable system principles and evidence, not a pixel clone. Do not inject this report, internal instructions, design rationale or unwanted UI copy into the product itself.

## 11. Research provenance

This skill is an independently written synthesis of public guidance and common interface-design practices, not a verbatim redistribution or an installation of the projects below. Their licenses and capabilities differ. External tools and databases are not bundled. URLs are references for humans or optional further research; the operational guidance above is self-contained.

Core design skills and research (reviewed 2026-12-03; depth varied by source):

- Anthropic frontend-design — https://github.com/anthropics/skills/tree/main/skills/frontend-design
- Impeccable and its evolving visual catalog — https://github.com/pbakaus/impeccable ; https://impeccable.style/slop/
- Taste Skill — https://github.com/Leonxlnx/taste-skill
- UI/UX Pro Max — https://github.com/nextlevelbuilder/ui-ux-pro-max-skill
- Hallmark — https://github.com/nutlope/hallmark
- Interface Design — https://github.com/Dammyjay93/interface-design
- Emil Kowalski Skills — https://github.com/emilkowalski/skills
- Avoid AI Design — https://github.com/funboy322/avoid-ai-design
- Frontend Craft — https://github.com/nattergabriel/frontend-craft
- Humanize UI — https://github.com/umitkaanusta/humanize-ui
- Anti UI Slop — https://awesome-copilot.github.com/skill/anti-ui-slop/
- AntiSlopUI — https://github.com/Vanszs/AntiSlopUI
- Unslop UI — https://github.com/claudiusararu/unslop-ui-skill
- Anti Slop — https://github.com/miqdadbadjuber/anti-slop
- UX/UI Skills — https://github.com/taylorwinfield/ux-ui-skills
- Design Slop Cop — https://github.com/AdrianKrebs/design-slop-cop
- Vercel Web Interface Guidelines — https://github.com/vercel-labs/web-interface-guidelines
- OpenAI Frontend Prompt Instructions — https://developers.openai.com/api/docs/guides/frontend-prompt
- OpenAI Designing delightful frontends — https://developers.openai.com/blog/designing-delightful-frontends-with-gpt-5-4
- Anti-Slop Atlas — https://github.com/phcodesage/anti-slop-atlas
- Anti-Slop Design skill audit — https://github.com/oloflun/anti-slop-design
- Claude Code Frontend Skills — https://github.com/JaimeJunr/claude-code-frontend-skills
- Agent Skills format — https://agentskills.io/specification
- Accessibility standard — https://www.w3.org/TR/WCAG22/
