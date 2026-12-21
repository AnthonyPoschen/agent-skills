# Claude Code plugin (`apstack`)

Install `apstack` as a Claude Code plugin. Skills stay in this repository's
`skills/` directory, which Claude Code scans by default. Do not set `skills`
in `.claude-plugin/plugin.json`. That field adds directories to the default
scan, so `"skills": "./skills/"` registers every skill twice and doubles the
always-on description cost. `.claude-plugin/marketplace.json` lists the plugin
with `"source": "./"`, the repository root. There is no second copy of the
skills, and other repositories should not vendor them.

When you work in this repository, the root `CLAUDE.md` imports
`@AGENTS.md`, which is the source of truth for project instructions
([How Claude remembers your project](https://code.claude.com/docs/en/memory)).
The plugin delivers a [skill reminder](../hooks/session-start-context.md)
through its SessionStart hook. It covers skill selection and when to delegate
independent work. The project guide links to the same reminder for sessions
without the hook.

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

`/context` breaks the window down by category, including skills, and shows
whether skill descriptions are present. The skills section includes bundled
skills. In fullscreen mode the per-item breakdown is collapsed; run
`/context all` to expand it
([Debug your configuration](https://code.claude.com/docs/en/debug-your-config)).

On zanven-pc, `~/.claude/skills` held 64 skills whose descriptions added up
to about 20,000 characters. That listing crowds out the skills that matter.

For an installed plugin, `claude plugin details apstack@apstack` prints a
component inventory and a projected token cost. The `Always-on` line under
`Projected token cost` is the tokens the plugin's skill, agent, and command
names and descriptions add to every session where it is enabled. The
per-component rows split that always-on share from the on-invoke cost
([Measure plugin cost and usage](https://code.claude.com/docs/en/plugins/measure),
[Plugin commands reference](https://code.claude.com/docs/en/plugins/cli-reference)).

## Trim `~/.claude/skills`

This is a recommendation list for zanven-pc. Do the steps by hand. This
repository does not ship a script that edits `~/.claude/skills`.

User skills and symlinks in `~/.claude/skills` load beside the plugin. After
`apstack` is installed, the same skill name from both places competes for the
description budget. Trim the directory so the plugin is the copy that reaches
the model.

For a skill whose `SKILL.md` you maintain, set `disable-model-invocation: true`
in its frontmatter. That keeps the slash command and keeps the description
out of the prompt.

`skillOverrides` is a documented Claude Code setting for a skill whose file
you leave unchanged. A value of `"user-invocable-only"` hides that skill from
Claude and keeps it in the `/` menu. It applies to personal and project
skills. It does not apply to skills a plugin provides
([Extend Claude with skills](https://code.claude.com/docs/en/skills),
[Settings reference](https://code.claude.com/docs/en/settings-reference)).
Clerk and Omarchy skills linked under `~/.claude/skills` are third-party
copies. Unlink those entries. Leave their files in place.

### Clerk skills

List every Clerk entry, then unlink each one:

```bash
ls -d ~/.claude/skills/clerk*
```

### Omarchy extras

Keep the core `omarchy` skill. Unlink every other `omarchy-*` entry:

```bash
ls -d ~/.claude/skills/omarchy ~/.claude/skills/omarchy-*
```

The extra `omarchy-*` skills come from
`/usr/share/omarchy/default/agents/skills`.

### Broken entries

`diagnose-crash`, `omarchy-app`, and `test` are known broken entries. `test`
has no `SKILL.md`. Run `ls -l` first. Unlink an entry only when its target is
missing or it has no `SKILL.md`.

```bash
ls -l ~/.claude/skills/diagnose-crash ~/.claude/skills/omarchy-app ~/.claude/skills/test
```

Confirm the directory afterward with `ls -l ~/.claude/skills` and a fresh
`/context`.
