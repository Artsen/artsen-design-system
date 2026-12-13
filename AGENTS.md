# Repository instructions

Read [README.md](README.md), [documentation style](docs/WRITING.md) and [brand/AGENTS.md](brand/AGENTS.md) before making changes. The canonical design contract is v0.5.3. The public distribution is v0.5.5.

- Keep token generation in `brand/build_tokens.py`. Do not edit generated token files by hand. Change a token only for a documented consumer need.
- Keep skill sources under `agents/skill-source/`. Run `python build_agent_packages.py` to create installable skills, provider packages and the portable reference. Do not maintain different copies by hand.
- Inspect the actual rendered interface before claiming a visual improvement. Preserve host behavior, scope and accessible interaction. See `brand/REVIEW-TEMPLATE.md` for evidence.
- Report observed defects, their consequences, and how the fix was checked. Do not infer AI authorship from writing style or visual conventions.
- Keep private project data, credentials, internal reviews and third-party font files out of public commits. Retain asset licenses.
- Run the checks in README.md. State what could not be tested. Do not change the release status without evidence and owner approval.
