# Agent Skills Repository Guide

This repository publishes reusable Agent Skills. Keep the repo easy for
installers and agents to scan.

## Structure

- Put every public skill in `skills/<skill-name>/`.
- Use lowercase kebab-case for skill folders.
- Every skill must contain `SKILL.md`.
- Optional supporting resources belong in `scripts/`, `references/`, `assets/`,
  or `agents/`.
- Do not add README files inside individual skill directories; put public docs
  in the repo README and agent instructions in `SKILL.md`.

## Skill Rules

- `SKILL.md` frontmatter must contain `name` and `description`. Extra fields are
  allowed when a consuming tool needs them. For manual-only skills use
  `disable-model-invocation: true` (Cursor, Claude Code) and, for OpenCode,
  `metadata.opencode/autoinvoke: "false"` plus `metadata.opencode/slash: "true"`.
- The `name` value should match the folder name.
- Put activation and task routing in `description`. At a workflow checkpoint,
  name the skill that owns the next decision. State what evidence to pass
  and what result to expect. Keep the procedure with its owner.
- A skill cannot expand the user's request or a subagent's assignment.
  State any shared resource or tighter limit at the relevant step.
  Keep the general delegation procedure in `context-management`.
- Keep the common decisions, scope limits and completion checks in the body.
  Use concise, imperative instructions.
- Put specialised procedures in `references/`. Link directly from `SKILL.md`
  to each top-level guide with a label that names the task it helps with.
  Keep nested examples with their guide.
- Reuse an existing command for deterministic work. When a repeated or
  fragile step needs automation, put it in `scripts/` and document the inputs,
  result and evidence location. Leave judgement to the agent.
- Check a common task and a specialised one. The common task should need
  only the relevant instructions. The specialised one must find its guide
  without searching the directory.
- For a new handoff, check a task that needs it without naming the skill
  and a similar task that must skip it.
- When adding a new skill folder, run `npm run link-skills` so the local
  `~/.agents/skills/<skill-name>` entry exists before validation. The same
  command links `~/.agents/skills` into `~/.claude/skills`.

## Validation

Run this before publishing changes:

```bash
npm run validate
```

The validator checks skill folder names, frontmatter boundaries, required
fields, duplicate names, direct links to `references/*.md`, missing local
Markdown links in skills and guides, and local entries in `~/.agents/skills`
for every `skills/<skill-name>/` directory.

## Releases

- Always prepare release notes when cutting a release unless the user explicitly
  says to skip release notes.
- If changelog or release-note evidence exists (`CHANGELOG.md`,
  `docs/releases/`, `docs/changelog/`, `releases/`, or `.github/releases/`),
  update it before tagging.
- In-repo changelog or release-note updates must be committed before tagging.
- Tag the commit that includes required release-note updates.
