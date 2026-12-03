---
name: anti-slop-design
description: Build, redesign, refine, and audit distinctive, usable interfaces. Activate for frontend UI, websites, utilities, apps, dashboards, games, visual design, or complaints about generic AI slop. Require reference-grounded composition, visible alternatives for major work, rendered critique, and evidence-based revision; reject bland minimalism as well as decorative templates.
metadata:
  version: "2.0.0"
  researched: "2026-12-03"
---

# Anti-Slop Design

## Mission — read before designing

Produce an interface that would belong to this product even without its name or logo. Good design is a useful, coherent visual composition with a point of view; it is not the absence of gradients, cards, colors or decoration.

**Non-negotiable:** Do not solve AI slop by making the screen empty, timid, gray/green, beige, documentation-like, or generically "premium." A restrained design still requires excellent proportion, optical alignment, editorial judgment, meaningful density, and a decisive focal point. A familiar native utility can be excellent without novelty. A distinctive marketing surface can be expressive without becoming a component showcase.

**Execution contract for substantial UI work:** Context → observed precedents → contrasting visual candidates → chosen direction → implementation → rendered comparison → revision → fresh final evidence. Do not jump from a verbal brief straight to CSS or treat compliance with the anti-pattern list as completion. The procedure scales to the task; small fixes inherit the system and do not require new art direction.

This is a single standalone skill. Use existing browser, image-viewing, web, design, or subagent tools where available; none is a required installation. Missing capabilities change what can honestly be verified, not the quality standard. Do not fabricate research, tests or visual evidence.

## 1. Authority and scope

- Follow the user's explicit requirements, accessibility, functional correctness, and established product conventions before aesthetic preferences in this skill. Do not compromise accessibility for style.
- For existing products, inspect the relevant screens, repository, components, assets, tokens, DESIGN.md, and project instructions. Preserve navigation, functionality, contracts, and brand unless changing them is in scope. A local fix is not permission to redesign the application.
- For a new design, infer safe, reversible decisions from the brief. Ask only when a missing fact materially blocks the work; otherwise state assumptions and proceed.
- Select the appropriate mode: **BUILD** (new UI), **REFINE** (existing UI), **AUDIT** (findings only), or **EXTRACT** (derive design principles from a reference). Do not edit in audit-only mode.
- Do not treat these heuristics as proof of AI authorship. Ordinary components, typography and color can be correct choices. Identify harm or a repeated, unmotivated visual pattern rather than declaring a style objectively bad.

## 2. Required workflow (gates G0–G6)

Keep a short private working record or a project design note for substantial work: gate status, evidence, decisions and unresolved items. Use PASS / FAIL / UNVERIFIED / N/A, with a reason. Do not render this record as UI. Treat the user's explicit scope as binding; do not redesign an unrelated page.

### G0 — Identify the actual job; predict and refuse the default

Read the current interface, relevant source, design tokens, product requirements, content, asset inventory, and platform conventions. For a redesign, capture the existing screen before editing; record functionality and content that must survive. Distinguish the user's stated taste from your assumptions.

Identify the surface's visitor mode: ACT (install, download, transact), OPERATE (repeated tool use), READ (documentation/content), EXPLORE (catalog/discovery), or PERSUADE/EXPERIENCE (marketing/brand/game). A product can have several surfaces; classify each independently. Ask: what has the visitor already come here to do, what must they understand first, and what can wait? High-intent installation is ACT, not automatically marketing.

Write a one-line job and a short predicted generic output before styling. Name its likely layout, palette, components and copy, plus the likely overcorrection if those elements are banned. Refuse the predicted structure when it does not serve the job, not just its styling. Choose 2–3 concrete differences in the new design (e.g., primary action above instructions; persistent result list; controls grouped by decision), not adjectives such as "clean, elegant, premium."

### G1 — Inspect actual visual precedents

Mandatory for greenfield UI, full redesign, or explicit "looks AI-generated" work if a way to view references exists. Search for the same user task first, then adjacent products with relevant craft. Inspect at least 3 relevant rendered screens when feasible: 2 task/interaction analogues and 1 contrasting composition or visual system. User-provided/approved reference and incumbent brand come first. Product UI should use real app screens, not only gallery landing pages; download pages should use real installation flows. Browse official product pages/docs and legitimate design galleries as appropriate. Look at the image or actual page, not merely a URL, title, snippet, or imagined brand. Local assets, screenshots, and existing project pages count. Never assume that a famous product name proves visual research.

For each reference record source (URL/path), screen viewed, 2 concrete transferable choices (layout, density, hierarchy, interaction, typography, scale or material), and what NOT to copy. Compare different references rather than cloning one. No copied proprietary assets, brand marks, exact compositions, false claims or private-data uploads. For a strong incumbent design or small scoped change, relevant current screens may suffice.

If access is unavailable, use real local/incumbent screens or user references, state precisely what could not be viewed, and continue with a reference-limited direction. Do not mark G1 passed on imaginary screenshots. A text-only analogy is weaker evidence and must be labeled.

### G2 — Produce and compare real composition candidates

For new surfaces or major redesign, render at least two materially different candidate compositions before committing to the production design. Use the same real copy/data, constraints, and representative desktop/mobile sizes. Use a lightweight HTML/CSS prototype, existing component preview, design tool, or sketch/image tool if available. Put alternatives in temporary or isolated files, not production navigation. No mandatory image generation, decorative artwork, or user approval unless requested. When visual tooling is genuinely unavailable, make two concrete structural wireframes and mark visual comparison UNVERIFIED.

Candidates must differ in information order, primary task placement, grouping, density, silhouette or navigation—not just color, font, radius, or decoration. For an installation utility, compare action-led and step-led flows, not two marketing heroes. For a dashboard, compare list-first and filter-first only if both fit real workflows. Include important mobile behavior and long/empty states in the reasoning.

Compare the candidate screens (not code) at actual size and reduced thumbnail size. Which communicates its job fastest? Which best fits references without imitation? Which has convincing hierarchy, content substance, useful density, type treatment, and a credible mobile layout? Reject the template-looking or merely de-decorated candidate even if it checks every style rule. Select one and record concrete reasons and tradeoffs. If neither works, make a third rather than polishing a weak structure. An exact approved comp replaces exploration; preserve it and verify fidelity. For small edits skip G2 with scope justification.

### G3 — Lock design decisions and content

Define a compact direction contract: surface/job, primary action and focal point, content order, layout and mobile behavior, type family and actual sizes/weights/line heights, spacing relationships, surface/ink/accent/status roles, control shapes, imagery or image-free rationale, interaction states, and existing brand constraints. Use real values or existing tokens, not a vague vibe. Explain how 2–3 visible decisions follow from the task or observed references. A palette is not the concept. If you could reuse this exact direction for a random product without changing its structure, refine it.

Set a clear positive composition goal: e.g., a compact installation panel with genuine drag affordance and concise adjacent instructions; a real product preview dominating a low-intent marketing page; a data table whose column alignment and selection behavior carry the hierarchy. No obligation to invent a visual gimmick for a utility. Preserve user copy and brand unless changes are in scope; remove generated filler, not required content.

Use an existing design spec/tokens, or document a major new system in DESIGN.md when appropriate. Do not create competing documents, duplicate systems or permanent artifacts for small fixes. Check type/asset feasibility, licensing, script coverage, and responsiveness before choosing a direction. Use existing components and assets where appropriate.

### G4 — Build the real interface

Implement the chosen composition with meaningful content and functional controls. Establish macro hierarchy and responsive layout first, then type and component craft, then fine details. Do not add framework dependencies solely to achieve a visual effect. Preserve agreed features, security boundaries, data contracts, and destructive-action safeguards. Use fixtures or mocked states for sensitive/inaccessible operations; never execute destructive or externally consequential actions just to produce screenshots. No fake metrics, trust claims, functionality, or fake UI presented as live. See sections 3–9 for craft requirements.

### G5 — Visual critique that can actually fail the build

Render the real interface using the project's existing tools. Inspect current screenshots at narrow phone and desktop, plus additional relevant widths, states and themes. For major UI, open the chosen candidate/reference and final screenshots side by side at comparable sizes. Verify the overall silhouette first; then inspect typography, alignment, density, boundaries, optical details, controls, text and interaction. Code inspection alone cannot pass visual quality.

For substantial redesign and explicit anti-slop work, obtain an independent critique if a capable review subagent is available: provide the brief, constraints and rendered screens, omit your rationale and self-rating, request concrete screen evidence and a ship/rework verdict. Do not claim independence if the same agent reviews its work. Otherwise do a separate adversarial pass: hide your earlier rationale, inspect the screenshots cold, compare with the rejected/default candidate and references, and argue for rejecting the result. See section 10 for the rubric and hard stops.

For major work perform two distinct review passes, with a revision between them when any meaningful problem exists. Fix the highest-impact structure, hierarchy, content or usability defect first; do not spend the iteration adjusting border radius while composition is weak. If the design is still a template with a new skin, return to G2. Do not invent edits or defects to meet a quota; if both passes find no concrete issue, document the observed evidence. Re-review after each visual change.

### G6 — Fresh evidence and final verdict

Capture the latest rendered state after the last change; old screenshots, a successful build, static scan, or a review of an earlier variant cannot close the visual gate. Compare the complete surface against the chosen direction and baseline, including responsive and interaction states. Run relevant build/type/lint and functional checks where available. Report what was actually viewed and tested and any remaining blocker. Mark the result VISUALLY VERIFIED only when all applicable visual gates pass; otherwise use IMPLEMENTED — VISUAL VERIFICATION INCOMPLETE or REWORK NEEDED. Deliver the best feasible implementation even when a capability is missing; never assert aesthetic success without evidence. Audit mode reports findings and does not edit.

## 3. Match the visual register to the job

| Surface | Prioritize | Avoid by default |
|---|---|---|
| Installation / download / one-purpose utility | Immediate action, compatibility, concise steps next to the control, explicit prerequisites and limitations, genuine interaction affordance | Inflated promotional hero, detached instruction columns, unexplained decorative palette, equal-weight installation choices, README prose disguised as product UI |
| Marketing / landing | One clear proposition, distinctive subject-led composition, credible proof, meaningful imagery, deliberate pacing | SaaS template sections, ornamental metrics, dashboard mockups unrelated to the product |
| Product / SaaS / admin | Fast repeated actions, legible hierarchy, stable controls, compact data, navigation and feedback | Marketing heroes in workspaces, giant headings, gratuitous panels, ornamental whitespace |
| Data / dashboard | Comparison, units, meaningful scales, sorting/filtering, accessible encoding | Invented trends, decorative sparklines, identical metric-card walls, gratuitous chart types |
| Consumer / social / content | Scannability, content-first structure, sensible grouping, familiar navigation | Endless metadata chips, competing actions, unrelated promotions |
| E-commerce | Product imagery, price and availability, filters, variants, trust, checkout | Fabricated discounts or reviews, intrusive banners, hidden total costs |
| Editorial / portfolio | Typography, reading rhythm, authentic work, thoughtful image sequencing | Decorative section numbering, generic luxury styling, unrelated stock portraits |
| Game / creative tool | Core interaction, domain-specific art direction, legible HUD, spatial efficiency, input feedback | Web-dashboard styling imposed on game UI, HUD clutter, persistent instructions |
| Forms / settings | Clear labels, grouping, validation, undo or confirmation where needed | Marketing copy, oversized cards, decorative empty space, unexplained icon controls |

**ACT / OPERATE craft:** A small page can be a complete product interface. Give the first viewport to the action or task, not a slogan. Put prerequisites and instructions where they are needed; a short truthful warning belongs before the affected action, not necessarily in a full-width banner. Separate frequent controls from advanced filters and help. Use compact toolbars, clear selected/disabled states, meaningful result counts, aligned rows, and progressive disclosure when the data warrants them. If two installation methods exist, make their platform fit and recommended path explicit when evidence supports it; don't force equal columns by default. Support genuine drag/drop, copy and keyboard alternatives as appropriate. A familiar OS/browser idiom or host application convention may be more credible than an invented palette.

**READ craft:** Optimize reading measure, navigation and landmarks. Do not impose a landing-page layout on documentation, or use a documentation layout as a reflex for an action-first product.

**PERSUADE / EXPERIENCE craft:** Express the actual subject through layout, type, material, genuine product visuals, art or a working demo. A strong first impression requires a concrete idea and content, not empty luxury styling. Don't force photos or huge type on utilitarian surfaces; do not omit meaningful imagery simply to avoid AI tells.

A product may contain several registers. A marketing page and an admin screen need not share density or composition; they should share appropriate identity and components. Never apply a single "premium" palette or visual recipe to everything.

## 4. Composition and hierarchy

### Positive visual craft (not subtraction)

- Start with a content map and spatial priorities. Choose the dominant action, object, result, or visual idea; establish clear supporting and quiet zones. At thumbnail scale the intended focal point must still be evident. At actual size the eye should have a natural next step.
- Design relationships, not sections: shared alignment rails, deliberately varied group spacing, meaningful changes of scale, coherent foreground/background separation, useful reading measure, and consistent optical alignment. Do not automatically place one heading plus paragraph on the left, a bordered note on the right, then symmetrical two-column instructions. Let the actual task justify each region.
- Inspect edge cases: button width and label fit, text baseline next to icons, line wrapping, nested padding, crowded vs vacant regions, truncation, and optical centering. Tighten weak spacing relationships; don't just add global padding.
- Choose a deliberate treatment of type, color, texture, imagery, or density that advances the concept. Use enough visual substance to make the result feel resolved. Real product data, actual controls, thoughtful type composition and native interaction cues can be that substance without adding decoration.
- No obligatory logo invention, random style roulette, mandatory asymmetry, hard-coded fashionable fonts, arbitrary accent color or signature ornament. A conventional composition is correct when the reference and task support it; precise execution is then the differentiator.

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

- Treat copy as part of the layout. For action-led pages, label the tool and the action directly. Prefer concrete verbs and nouns over a clipped slogan such as "Organize with confidence." Japanese copy should sound like natural product UI: explicit actions (e.g., 「ブックマークに追加」「候補を確認」 when accurate), no gratuitous noun-ending tagline, translated advertising rhythm, or repeated reassurance. A terse title is legitimate if it communicates the job; don't mechanically ban punctuation or sentence fragments.
- Distinguish UI label, instruction, limitation, explanation, and promotional claim. Place each at its moment of use; don't restate the same concept as heading, subheading, badge and note. Do not silently remove consent, safety, compatibility, or limitations to make the page visually cleaner.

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

### Cluster diagnosis — combinations, not a banned-property count

Inspect the actual screen for the following families. Flag a cluster when several unrelated choices co-occur without a task-specific explanation; no single CSS value or family proves slop. Fix the structure and lost substance, then the styling. Do not substitute one cluster for another.

| Cluster | Visual pattern | Structural correction |
|---|---|---|
| Starter SaaS | Centered slogan, eyebrow pill, gradient, uniform benefit cards, fake proof | Show the actual offer/product and its natural content order |
| Faux editorial | Warm off-white, fashionable serif, tiny uppercase metadata, hairlines, repeated numbered sections | Use a genuine reading rhythm and a subject-specific content concept |
| Bland anti-slop / README UI | Washed neutrals or muted green, generic system heading, alternating horizontal rules, arbitrary two-column explanations, side-stripe notices, no compelling action or content focus | Rebuild around the first task and real affordances; align density and type to observed product precedents |
| Terminal cosplay | Near-black, acid accent, mono labels, grid backdrop, fake telemetry | Keep only real technical information and choose an appropriate utility/brand register |
| Component-library collage | Every object boxed, repeated icon tiles/pills, identical weights, large vacant interiors | Group by actual workflow and distinguish repeated data from navigation/actions |
| Fashionable minimalism | Removal of useful controls, thin lines and weak type, excessive air, no product-specific content | Restore essential substance and contrast; use deliberate density and hierarchy |
| Generic admin | Permanent wall of equally important filters, oversized header, sparse results, no selection or state feedback | Prioritize frequent actions/results, use progressive disclosure and meaningful state feedback |

**Second-order trap:** removing purple gradients and replacing them with a cream editorial site, replacing rounded SaaS cards with a neobrutalist grid, or replacing Inter with a fashionable serif is not meaningful improvement by itself. Likewise, do not prescribe a particular minimalism, Swiss grid, brutalism, luxury style or animation system as universally superior. Review the result against the actual job, not a style whitelist. Trends change; the underlying problems are unexamined choices, visual redundancy and lack of task fit.

## 10. Verification and shipping gate

Use current screenshots of the actual product at representative widths: typically 390 and 1440 CSS px, plus 768 and 320/reflow for substantial web work; choose additional landscape, wide or native sizes when relevant. Inspect full-page and initial-viewport captures, not only the hero. Capture relevant empty, loaded, error, selected, disabled, overflow and interaction states. Use safe synthetic data for destructive or account-sensitive workflows. Use existing browser tools, Playwright, DevTools, or user-supplied screenshots; install tools only when permitted and necessary. Do not claim real-device testing from viewport emulation.

### Review protocol

1. **Cold read:** In a few seconds, what is this, who is it for, and what would you do next? Where does the eye actually go? If it reads as a generic page or explanation before the actual job, rework.
2. **Reference comparison:** Put rendered alternatives, chosen direction and final screen side by side. Compare task hierarchy, silhouette, density, scale, real content, and craft. Explain observable differences, not "looks premium." Use references for principles, not pixel cloning unless explicitly asked and authorized.
3. **Positive quality:** Identify what the screen does well that cannot be achieved by stripping styling alone. Are type and spacing deliberate? Is there a useful visual organizing principle? Does each region carry its weight? Is the result rich enough for its purpose and efficient enough for its task?
4. **Cluster and swap test:** Inspect section 9. Imagine replacing product name, nouns and accent with those of an unrelated product. If the whole layout and copy could be reused unchanged, identify what structural decision should be product-specific. For familiar utility patterns, specificity may come from task and states, not novel styling. Check the bland overcorrection as well as decorative slop.
5. **Detail and behavior:** Inspect real control sizes, baseline alignment, margins, line breaks, color contrast, icon treatment, borders, focus, touch, loading, errors, long content and mobile behavior. Test key user paths and compare against the keep list. Don't trade functionality or safety for aesthetics.

### Verdict rubric (not a slop probability)

For each relevant dimension assign FAIL (specific consequential weakness), ADEQUATE (works but undistinguished), STRONG (concrete evidence of quality), UNVERIFIED, or N/A. Assess: task/interaction fit; information hierarchy/composition; subject-specific concept; type/spacing/color craft; content/imagery substance and truth; responsive/accessibility; system consistency and implementation. Cite a screenshot region or observed behavior for each critical judgment. In independent review, don't disclose the author's desired scores. No average, total score, or aesthetic percentile can compensate for a failing critical dimension.

**Hard stops:** primary task obscured or unusable; false content or misleading controls; required safety, accessibility or responsive failure; structure remains generic or merely re-skinned in an explicit anti-slop redesign; unresolved blandness/empty composition evident against selected references; final captures missing or stale for an asserted visual pass. In marketing/experience work, a strong concept and composition are essential; in ACT/OPERATE, strong task fit and detailed interface craft are essential, not novelty. A clean static scanner and lack of banned colors never override a hard stop.

Prioritize P0 (broken task, serious accessibility, false content, safety/regression), P1 (clear design, hierarchy, usability or responsive defect), P2 (polish). Report location, visible evidence, effect, and concrete fix. Fix in-scope P0/P1 before asserting completion; if blocked state exactly why. Reopen the relevant gates after changes. Do not manufacture issues or use "all checks passed" without actual evidence. When visual tools are unavailable, provide a useful source-level review with the honest incomplete verdict.

### Regression calibration: a small utility page

A single-purpose browser tool with installation instructions is not automatically a promotional website. A generic split heading and privacy paragraph, muted green accent, parallel method columns, side-stripe warning, and long instructions can be syntactically clean yet still fail G5: its dominant visible structure is explanatory copy, not the user's task. A better direction might put the genuine installation control first, the specific next step directly beside or beneath it, compatibility and safety limitations at the relevant decision, and secondary methods in clearly labeled sections. An in-app companion should prioritize the actual list/results and the most frequently used controls, not equal visual weight for every filter. Preserve every required warning, feature and platform alternative; don't claim unavailable capabilities. These are examples of task-fit choices, not a universal layout or requirement to use a particular color.

### Final report

For implementation, report selected direction, structural changes, references actually viewed, alternatives compared, latest rendered widths/states, review method, checks run and remaining limitations. Keep it proportionate. Use VISUALLY VERIFIED, IMPLEMENTED — VISUAL VERIFICATION INCOMPLETE, or REWORK NEEDED as appropriate. For audit, report actionable findings and justified exceptions without editing. For extraction, identify transferable principles and observed evidence. Never expose internal design notes, review scores, or unnecessary process prose inside the delivered interface.

## 11. Research provenance

This skill is an independently written synthesis of public guidance and common interface-design practices, not a verbatim redistribution or an installation of the projects below. Their licenses and capabilities differ. External tools and databases are not bundled. URLs are references for humans or optional further research; the operational guidance above is self-contained.

V2 follow-up (2026-12-03): compared source guidance and project documentation on precedent selection, explicit direction, alternative compositions, whole-screen critique, visual freshness, positive craft and evaluation. The workflow and wording are an independent synthesis, not a redistribution or claim of measured efficacy.

- Impeccable skill entry — https://github.com/pbakaus/impeccable/blob/main/.agent/skills/impeccable/SKILL.md (register-specific ambition, existing context, rendered QA)
- Taste Skill family — https://github.com/Leonxlnx/taste-skill ; https://github.com/AthenDrakomin-hub/agent-skills/blob/main/skills/design-taste-frontend/SKILL.md (external art direction, comparison, substance after removing ornaments; the latter is a separate repository)
- mblode UI design — https://github.com/mblode/agent-skills/blob/main/skills/ui-design/SKILL.md (audit scope, screenshots, structural fixes)
- Web Design Skill — https://github.com/max0821/web-design-skill (target fidelity and final render evidence)
- Frontend Design Deslop — https://github.com/samber/cc-skills/tree/main/skills/frontend-design-deslop (strategy before style)
- Design Skill — https://github.com/gabros20/design-skill (product registers, evaluation fixtures)
- Anti-AI-Slop Design — https://github.com/jalaalrd/anti-ai-slop-design (iterative review and overcorrection)
- Polishkit — https://github.com/1LunarVeil/polishkit (separate measured and visual evidence)
- AI Design Skills — https://github.com/elayadesign/ai-design-skills (conversion/task priority; fixed landing-page formulas not adopted)
- Review Design — https://github.com/grahama1970/agent-stack-public/tree/main/skills/review-design (isolated comparisons and screenshot evidence)
- Frontend Skills Benchmark — https://github.com/leoisadev1/skills-gpt-bench (comparative evaluation example; not independent evidence for this skill)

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
