# Anti-Slop Design

An [Agent Skill](https://agentskills.io/) for designing, building, refining, and auditing frontend interfaces without generic AI aesthetics.

[Japanese / 日本語](README.ja.md) · [Skill](SKILL.md) · [Changelog](CHANGELOG.md) · [MIT License](LICENSE)

Anti-Slop Design treats visual quality as a combination of product fit, hierarchy, coherence, usability, and implementation quality. It is not a preset aesthetic or a blanket ban on popular UI patterns.

## What's new in v2.0

Version 2 treats bland, documentation-like minimalism as a failure mode too. For substantial new UI and redesign work, the skill requires observed references, rendered composition alternatives, a direction contract, adversarial or independent visual review, and fresh final evidence wherever the necessary tools exist. It distinguishes action-first installation and utility pages from promotional websites.

## Features

- Product-specific design direction and visual systems.
- A catalog of recurring AI design anti-patterns, including both conventional gradient-heavy UI and newer formulaic editorial and technical aesthetics.
- Context-aware guidance for landing pages, applications, dashboards, content sites, commerce, portfolios, games, and forms.
- Typography, color, layout, imagery, motion, copy, accessibility, and responsive design guidance.
- Seven evidence-based design gates, with structural rework when a new skin does not solve the problem.
- Whole-screen cluster diagnosis, including the bland anti-slop overcorrection.
- Two review passes for major work, with independent critique when available and explicit unverified states.
- One self-contained skill, with no required scripts, package installation, or external services.

## Installation

### Claude Code

```sh
git clone https://github.com/abshrimp/anti-slop-design.git ~/.claude/skills/anti-slop-design
```

For a project-local installation, clone into `.claude/skills/anti-slop-design` instead.

### Codex

```sh
git clone https://github.com/abshrimp/anti-slop-design.git ~/.agents/skills/anti-slop-design
```

For a project-local installation, clone into `.agents/skills/anti-slop-design` instead.

### Other Agent Skills-compatible agents

Place this repository in the agent's skill directory, or copy [SKILL.md](SKILL.md) into an `anti-slop-design` directory. Consult your agent's documentation for its skill discovery paths.

### Update

Run `git pull --ff-only` inside the installed directory.

## Usage

Ask your agent to use `anti-slop-design` explicitly, or let it discover the skill when working on relevant frontend tasks.

| Mode | Example prompt |
| --- | --- |
| BUILD | Use anti-slop-design to implement a responsive interface for this product. |
| REFINE | Use anti-slop-design to improve this UI while preserving its functionality and brand. |
| AUDIT | Use anti-slop-design in AUDIT mode. Report prioritized findings without modifying the code. |
| EXTRACT | Use anti-slop-design to derive transferable design principles from these reference screenshots. |

The skill requires real visual evidence for visual verification. When reference, browser, or review tools are unavailable, it continues with the best feasible work and explicitly reports unverified gates. Small scoped edits inherit the existing design instead of triggering a full redesign.

## How it works

1. Identify the visitor's actual job, constraints, and likely default design.
2. Inspect relevant real reference screens.
3. Render and compare structurally distinct candidates for major work.
4. Commit to a direction and implement the functional UI.
5. Critique the rendered result, compare against references, and revise.
6. Capture the final state after the last edit and report the evidence-based verdict.

## Scope and limitations

This is guidance for coding agents, not an AI-authorship detector, linter, or guarantee of visual quality. Results depend on the model, the brief, and available tools. No third-party skills, datasets, or detection scripts are bundled. Comparative generation benchmarks have not yet been run for v2. See [EVALUATION.md](EVALUATION.md) for the regression cases and reproducible comparison protocol.

## Research and credits

This skill independently synthesizes public design guidance, including Anthropic frontend-design, Impeccable, Taste Skill, UI/UX Pro Max, Vercel Web Interface Guidelines, and OpenAI frontend guidance. See the research provenance section in [SKILL.md](SKILL.md) for the full list of references.

Referenced projects remain subject to their respective licenses. They are not redistributed by this repository.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for the scope and review criteria.

## License

The original material in this repository is released under the [MIT License](LICENSE).
