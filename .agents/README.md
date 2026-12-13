# Repository skills

These 14 Codex skills are local to this repository. Use a skill by name, for example `$grilling` or `$to-spec`. The project agreement governs permissions. No account, external service, installation hook or background process is required for discovery.

| Source and pinned revision | Skills | License |
|---|---|---|
| [Cursor pstack](https://github.com/cursor/plugins/tree/67f6abcbeaa4b549c30f7fd7074424b3f747dcab/pstack) | in-your-own-words, reframe, create-verification-skill, bro, sharpen, correct, no-prose | [MIT, Lauren Tan](pstack.LICENSE) |
| [Matt Pocock](https://github.com/mattpocock/skills/tree/8497ce434abe59d36dc159ef47d46b4f84912c4f/skills) | grilling, to-spec, to-tickets, improve-codebase-architecture, tdd, handoff, retro | [MIT, Matt Pocock](mattpocock.LICENSE) |

The installer fetched source folders into a temporary review directory. Upstream files were checked against the pinned Git tree blob IDs. For updates, repeat the comparison outside the checkout and preserve these local adaptations.

- Preserve explicit-only settings with Codex metadata. Only grilling and tdd allow implicit use.
- Generate verification skills under `.agents/skills`. Use the existing backlog for approved tickets and keep specifications local by default.
- Bundle evaluation and structural guidance for no-prose. Keep shared design, modeling and writing guides as reference Markdown under `references/`. Use offline report assets. Access to model services, agents and publication remains subject to the project agreement.

To check the installation from the repository root, run `ruby .agents/check.rb`. This validates names, YAML metadata, invocation settings and local Markdown targets without activating any workflows.
