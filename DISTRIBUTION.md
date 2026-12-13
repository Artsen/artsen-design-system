# Installation and sharing

Distribution 0.5.5 bundles two provider-neutral Agent Skills and the unchanged v0.5.3 brand contract. Install only the skills relevant to the user's authorized work. Do not install the historical `brand/SKILL.md` separately. Avoid duplicate copies in multiple discovery locations.

## Complete release

Clone the repository, then run `python build_agent_packages.py` in the root folder. The canonical brand files are under `brand/`. The build creates `skills/`, `dist/` and `portable/`. Both portable skills are in `skills/`. Platform-specific artifacts are under `dist/`. A plugin is only a container for the two workflows; neither skill uses an MCP server, hooks, credentials or paid APIs. No automatic installation or upload is performed.

## OpenAI / Codex

- **Codex project skill:** copy the complete `skills/artsen-design-implement/` and `skills/artsen-design-review/` directories into `<project>/.agents/skills/`. For user-wide use, copy to `~/.agents/skills/` instead. Restart the agent session and explicitly invoke ` $artsen-design-implement ` or ` $artsen-design-review `, or describe the task in natural language. Keep supporting files intact.
- **ChatGPT / Codex plugin packaging:** `dist/artsen-design-system-openai-v0.5.5.zip` is a skills-only portable Agent Plugins package with a root `plugin.json` and both skills. Use the applicable private upload, marketplace or plugin-authoring flow where available; actual account/workspace installation and platform validation have not been performed. Repository publication does not register a marketplace plugin. Follow the provider’s listing and review requirements before submitting a plugin. The square plugin utility icon is derived from an existing motif; it is not an approved Artsen logo or public brand identifier.
- **OpenAI API:** each individual skill ZIP is also prepared as a standalone Agent Skill bundle (one skill folder at the root). Follow the current Skills API upload/version and shell-tool or sandbox configuration instructions. No API requests or paid calls are made by this package.

## Claude / Claude Code

- **Claude regular chat or project knowledge:** attach the portable Markdown file in `portable/`. This avoids ZIP support entirely. The text contains both workflow definitions plus the portable brand reference. Ask the model to follow the implementation or review workflow explicitly. This is context, not native skill registration.
- **Claude custom skills:** use the separate `dist/artsen-design-implement-v0.5.5.zip` and `dist/artsen-design-review-v0.5.5.zip` via the custom-skill upload feature (the Plugins/Add or Customize/Skills entry, depending on UI and organization permissions). These are not ordinary chat attachments. Enable file/code capabilities if the host requires them.
- **Claude Code:** copy the two complete skill directories from `skills/` to `<project>/.claude/skills/` or `~/.claude/skills/`. Use the relevant skill by name; do not copy only SKILL.md. A Claude plugin-shaped bundle containing both is also available as `dist/artsen-design-system-claude-v0.5.5.zip` for the plugin workflow where supported.

## Upgrades

Pin design contract and distribution version separately. Replace the installed directory/bundle as a unit; do not merge old and new token references. Verify a project's current pinned release before changing it. Local installation and live host invocation are user actions and remain untested here. For an implementation request use the implementation skill; for independent audit use the review skill. Explicit user/project instructions govern both.

## Reference documentation (checked December 2026)

- Agent Skills specification: https://agentskills.io/specification
- OpenAI skill authoring: https://developers.openai.com/plugins/build/skills
- OpenAI plugin packaging: https://developers.openai.com/plugins/build/plugins
- OpenAI plugin submission: https://developers.openai.com/plugins/deploy/submission
- OpenAI API skills: https://developers.openai.com/api/docs/guides/tools-skills
- OpenAI CLI skill directory guidance: https://developers.openai.com/api/reference/cli
- Claude custom skills: https://support.claude.com/en/articles/12512198-how-to-create-custom-skills
- Claude skill installation: https://support.claude.com/en/articles/12512180-use-skills-in-claude
- Claude API/Code skills: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview

These references inform package structure, not a guarantee of eligibility or approval. No live install, publication, provider-side validation or activation evaluation has been performed.
