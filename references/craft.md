# Craft and failure patterns

Use these detailed rules to implement the chosen visual target or diagnose a real screen. They are subordinate to SKILL.md v3 and user constraints; none of these styles is categorically banned.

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

## Repeated failure: the clean install panel

An action-first flow can still look generic. A navy masthead, gray-blue page, outer white panel, inner tinted dashed drag zone, blue button and circular numbered steps may make the task clearer without solving visual quality. Reject the combination when it is unmotivated, not because any color or component is inherently wrong. Compare the anchor and chosen target at matching scale: control proportions, text contrast, grouping, negative space, alignment, and first-view substance. Fix the composition, then the details. Do not simply invert colors or remove the panel.
