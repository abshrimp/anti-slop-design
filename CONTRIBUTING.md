# Contributing

Contributions that improve real interface quality, clarity, or reliability are welcome.

## Scope

Keep the skill self-contained and useful across models, frameworks, and product categories. Avoid turning subjective preferences into universal rules. Do not add dependencies or third-party skill bundles unless a clear need has been established.

## Changes to design guidance

- Describe the problem, its impact, and the contexts in which it matters.
- Include a concrete improvement and meaningful exceptions where applicable.
- Prefer evidence from real UI examples, relevant standards, or repeatable evaluations.
- Attribute external references and respect their licenses. Do not paste third-party skill text or proprietary assets.
- Avoid redundant instructions and preserve the distinction between implementation and audit-only modes. Reference catalog entries must be traceable; never redistribute third-party screenshots without permission.

## Review checklist

- The YAML frontmatter is valid and the skill name matches the directory name.
- The skill remains readable and actionable; core instructions stay short and local referenced files are included.
- Changes do not conflict with accessibility, user requirements, or existing product constraints.
- Documentation and version metadata remain consistent.
- Any empirical claim is supported; report what was actually tested and what remains unverified.

For behavioral changes, add or update a case in [EVALUATION.md](EVALUATION.md), and when practical include before/after screenshots or reproducible evaluation results. Never mark an unexecuted generation comparison as passing. Submit changes via a pull request.
