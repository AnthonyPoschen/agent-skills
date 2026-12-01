# Claude Code plugin (`apstack`)

Install `apstack` as a Claude Code plugin. Skills stay in this repository's
`skills/` directory. `.claude-plugin/plugin.json` sets `"skills": "./skills/"`.
`.claude-plugin/marketplace.json` lists the plugin with `"source": "./"`, the
repository root. There is no second copy of the skills, and other repositories
should not vendor them.

Field names follow the Claude Code plugin manifest and marketplace references:
<https://code.claude.com/docs/en/plugins/manifest-reference> and
<https://code.claude.com/docs/en/plugins/marketplace-reference>.

## Install

In a Claude Code session (v2.1.x):

```text
/plugin marketplace add AnthonyPoschen/agent-skills
/plugin install apstack@apstack
```

`/plugin marketplace add` registers the marketplace from this GitHub
repository. The marketplace `name` in `.claude-plugin/marketplace.json` is
`apstack`. `/plugin install apstack@apstack` opens the plugin details so you
can review the description and choose a scope before enabling it. `apstack`
before `@` is the plugin name; `apstack` after `@` is the marketplace name.

The same sources work from the shell:

```bash
claude plugin marketplace add AnthonyPoschen/agent-skills
claude plugin install apstack@apstack
```

## Check description cost with `/context`

Claude Code puts each model-invocable skill's name and description into the
prompt on every turn. The skill body loads only when that skill runs. Run
`/context` in a session to see how much of that text is in the window.

Read the Skills row under estimated usage by category. That row is the skill
names and descriptions Claude can choose from. Scroll to the per-skill
breakdown for each skill's estimate. In fullscreen mode the breakdown is
collapsed; run `/context all` to expand it.

On zanven-pc, `~/.claude/skills` held 64 skills whose descriptions added up
to about 20,000 characters. That listing crowds out the skills that matter:
Claude Code keeps a description budget, and descriptions that do not fit are
dropped for the skills used least often. A skill whose description is dropped
is still invocable by name.

`claude plugin details apstack@apstack` prints an Always-on token line for an
installed plugin and a row per component.

## Trim `~/.claude/skills`

This is a recommendation list for zanven-pc. Do the steps by hand. This
repository does not ship a script that edits `~/.claude/skills`.

User skills and symlinks in `~/.claude/skills` load beside the plugin. After
`apstack` is installed, the same skill name from both places competes for the
description budget. Trim the directory so the plugin is the copy that reaches
the model.

For each skill below, either make it manual-only or unlink it.

Manual-only keeps the slash command and keeps the description out of the
prompt. In a skill you maintain, set `disable-model-invocation: true` in the
`SKILL.md` frontmatter. For a skill you do not maintain, set `skillOverrides`
in Claude Code settings to the same effect and leave the file unchanged.
Unlink removes the entry from `~/.claude/skills` (the file it points at stays
where it is).

### Clerk skills

Make these six manual-only, or unlink them from `~/.claude/skills`:

- `clerk`
- `clerk-cli`
- `clerk-setup`
- `clerk-custom-ui`
- `clerk-migrate`
- `clerk-backend-api`

### Omarchy extras

Keep the core `omarchy` skill linked. Make the other `omarchy-*` skills
manual-only, or unlink them. They come from
`/usr/share/omarchy/default/agents/skills`:

- `omarchy-make-game`
- `omarchy-make-plugin`
- `omarchy-make-app`
- `omarchy-make-theme`
- `omarchy-contribute`
- `omarchy-diagnose-crash`

Also remove these three broken entries. `diagnose-crash` and `omarchy-app`
are leftover names (the current skills are `omarchy-diagnose-crash` and
`omarchy-make-app`). `test` has no `SKILL.md`, so Claude Code cannot load it.

```bash
ls -l ~/.claude/skills/diagnose-crash ~/.claude/skills/omarchy-app ~/.claude/skills/test
unlink ~/.claude/skills/diagnose-crash
unlink ~/.claude/skills/omarchy-app
unlink ~/.claude/skills/test
```

Confirm the directory afterward with `ls -l ~/.claude/skills` and a fresh
`/context`.
