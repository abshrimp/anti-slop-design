# Anti-Slop Design

A reference-first [Agent Skill](https://agentskills.io/) for frontend design without generic AI aesthetics.

[日本語](README.ja.md) · [Skill](SKILL.md) · [Changelog](CHANGELOG.md) · [Evaluation](EVALUATION.md) · [MIT License](LICENSE)

## Version 3

V3 changes the method rather than adding more anti-pattern rules. A clean, usable UI can still look generic. Start from actual visual references, derive a concrete design contract, lock a rendered target, then compare the implemented screen against the target and references. Functional correctness and visual craft are assessed separately.

The short core skill loads relevant supporting material on demand. One skill, no mandatory additional software or external service.

## Installation

Claude Code:

```sh
git clone https://github.com/abshrimp/anti-slop-design.git ~/.claude/skills/anti-slop-design
```

Codex:

```sh
git clone https://github.com/abshrimp/anti-slop-design.git ~/.agents/skills/anti-slop-design
```

For project-local installation, clone into `.claude/skills/anti-slop-design` or `.agents/skills/anti-slop-design`. Other compatible agents: use their skill directory. Keep the whole repository; v3 references additional local files. Update an existing clone with `git pull --ff-only` in that directory.

## Usage

Ask your agent to use anti-slop-design. For major UI design and redesign, use available image/browser tools.

| Mode | Example |
| --- | --- |
| BUILD | Use anti-slop-design to design and implement this interface. Inspect real task-relevant screens and lock a visual target first. |
| REFINE | Use anti-slop-design to improve the current UI. Preserve behavior; compare it to relevant visual references and the previous screen. |
| AUDIT | Audit the screenshots without editing code. Separate functionality and visual craft. |
| EXTRACT | Derive a concrete design contract from the supplied screenshots. |

## Workflow

1. Identify the job and actual constraints.
2. Inspect visual references and choose a primary anchor.
3. Extract a measurable contract from observed design choices.
4. Render and compare contrasting compositions; retain a locked target.
5. Implement the chosen target, preserving real features and accessibility.
6. Compare fresh screenshots with the target and references; revise and report evidence.

Small fixes do not require the full design process. Without visual tools, the agent should deliver useful work but explicitly mark visual verification incomplete.

## Repository

- [SKILL.md](SKILL.md): short operational core.
- [Visual reference guide and starting catalog](references/visual-references.md)
- [Visual contract](references/visual-contract.md)
- [Craft and anti-patterns](references/craft.md)
- [Review protocol](references/review.md)
- [Research and credits](references/research.md)
- [Optional local comparison board](scripts/board.py): Python 3.9+, standard library only; builds a local HTML board from existing images and a JSON manifest. No downloads or aesthetic scoring.

## Limitations

This is not an AI-authorship detector or a guarantee of aesthetic quality. No third-party screenshots, design systems, or external skills are bundled. Reference links are discovery leads; the agent must actually view the relevant images. V3 comparative generation benchmarks have not yet been run. See [EVALUATION.md](EVALUATION.md).

See [CONTRIBUTING.md](CONTRIBUTING.md). Original material is under the [MIT License](LICENSE); referenced projects and images retain their own rights.
