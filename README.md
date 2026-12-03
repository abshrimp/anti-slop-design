# Anti-Slop Design

An [Agent Skill](https://agentskills.io/) for designing, building, refining, and auditing frontend interfaces without generic AI aesthetics.

[Japanese / 日本語](README.ja.md) · [Skill](SKILL.md) · [Changelog](CHANGELOG.md) · [MIT License](LICENSE)

Anti-Slop Design treats visual quality as a combination of product fit, hierarchy, coherence, usability, and implementation quality. It is not a preset aesthetic or a blanket ban on popular UI patterns.

## Features

- Product-specific design direction and visual systems.
- A catalog of recurring AI design anti-patterns, including both conventional gradient-heavy UI and newer formulaic editorial and technical aesthetics.
- Context-aware guidance for landing pages, applications, dashboards, content sites, commerce, portfolios, games, and forms.
- Typography, color, layout, imagery, motion, copy, accessibility, and responsive design guidance.
- A render–inspect–revise workflow with prioritized findings and honest verification.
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

The skill adapts to available tools. Browser screenshots and interaction checks are encouraged where supported; it must not claim tests it cannot perform.

## How it works

1. Understand the audience, actual content, primary task, and existing product.
2. Choose a design direction appropriate to the context rather than a generic template.
3. Establish consistent visual rules and implement real interactions.
4. Inspect the rendered UI, review anti-patterns and usability, and fix issues.
5. Report the verification performed and any limitations.

## Scope and limitations

This is guidance for coding agents, not an AI-authorship detector, linter, or guarantee of visual quality. Results depend on the model, the brief, and available tools. No third-party skills, datasets, or detection scripts are bundled. Comparative generation benchmarks have not yet been published.

## Research and credits

This skill independently synthesizes public design guidance, including Anthropic frontend-design, Impeccable, Taste Skill, UI/UX Pro Max, Vercel Web Interface Guidelines, and OpenAI frontend guidance. See the research provenance section in [SKILL.md](SKILL.md) for the full list of references.

Referenced projects remain subject to their respective licenses. They are not redistributed by this repository.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for the scope and review criteria.

## License

The original material in this repository is released under the [MIT License](LICENSE).
