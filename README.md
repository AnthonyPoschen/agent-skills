# Agent Skills

Reusable Agent Skills for coding agents that support the open `SKILL.md`
format. This repository is arranged so skills can be installed with the
`skills` CLI:

```bash
npx skills add anthonyposchen/agent-skills --list
npx skills add anthonyposchen/agent-skills --skill coding
npx skills add anthonyposchen/agent-skills --skill act-within-scope
npx skills add anthonyposchen/agent-skills --skill context-management
npx skills add anthonyposchen/agent-skills --skill create-verification-skill
npx skills add anthonyposchen/agent-skills --skill build-files
npx skills add anthonyposchen/agent-skills --skill domain-modeling
npx skills add anthonyposchen/agent-skills --skill docx
npx skills add anthonyposchen/agent-skills --skill frontend-design
npx skills add anthonyposchen/agent-skills --skill git
npx skills add anthonyposchen/agent-skills --skill encode-lessons
npx skills add anthonyposchen/agent-skills --skill handoff
npx skills add anthonyposchen/agent-skills --skill experience-first
npx skills add anthonyposchen/agent-skills --skill eyes-on
npx skills add anthonyposchen/agent-skills --skill flux
npx skills add anthonyposchen/agent-skills --skill grill-with-docs
npx skills add anthonyposchen/agent-skills --skill renderdoc-gpu-debug
npx skills add anthonyposchen/agent-skills --skill security-audit
npx skills add anthonyposchen/agent-skills --skill in-your-own-words
npx skills add anthonyposchen/agent-skills --skill investigation
npx skills add anthonyposchen/agent-skills --skill lint-rules
npx skills add anthonyposchen/agent-skills --skill maintain-verification-skill
npx skills add anthonyposchen/agent-skills --skill skill-authoring
npx skills add anthonyposchen/agent-skills --skill skill-evaluation
npx skills add anthonyposchen/agent-skills --skill writing
npx skills add anthonyposchen/agent-skills --skill test-audit
npx skills add anthonyposchen/agent-skills --skill test-behavior-not-implementation
npx skills add anthonyposchen/agent-skills --skill performance
npx skills add anthonyposchen/agent-skills --skill scripted-verification
npx skills add anthonyposchen/agent-skills --skill pdf
npx skills add anthonyposchen/agent-skills --skill xlsx
```

## Available Skills

| Skill | Description |
| --- | --- |
| `act-within-scope` | Make reversible progress within scope without waiting on ordinary execution decisions. |
| `coding` | Coding, refactor, review, debugging, and design-task guardrails for clean, idiomatic, maintainable code. Includes comment audits (no-comments) and type-system discipline. |
| `context-management` | Choose targeted reads, commands or subagents. Assign limits, check evidence and keep one owner for delivery. |
| `create-verification-skill` | Create a project-local verification skill and feature map to launch, drive, and prove UI, CLI, or service behavior. |
| `build-files` | Build files: secure multi-stage Dockerfiles (scratch-first, non-root, Docker as CI source of truth) and Makefile targets that validate required variables. |
| `docx` | Create or edit Word files (`.docx`, `.dotx`). Vendored Anthropic skill, Apache-2.0. |
| `domain-modeling` | Sharpen domain terminology and ADRs; optionally refresh short living alignment docs when the repo declares them. |
| `frontend-design` | Product-fit frontend design and implementation workflow for polished, usable web interfaces. |
| `git` | Manage commits, worktrees, release notes, versions and tags. The parent commits each independently verified unit locally unless user or project instructions specify otherwise. |
| `encode-lessons` | Choose the strongest reliable safeguard and make the right path easy to find. Investigate repeated violations and reassess stale rules and guidance. |
| `handoff` | Transfer work to another session with a short brief or resume a named handoff. |
| `experience-first` | Keep product, interface, and API decisions focused on the consumer's core workflow. |
| `eyes-on` | Look at a rendered change the way a person would before calling it done; save and read screenshots of the running surface. |
| `flux` | FluxCD GitOps: GitHub Actions to GHCR image automation (tags, policies, rollout diagnostics) and Kustomize base/overlay repo layouts. |
| `grill-with-docs` | Relentless design interview that drives domain-modeling so GLOSSARY.md/ADRs (and declared living shorts) stay current. |
| `renderdoc-gpu-debug` | **Manual only** (`/renderdoc-gpu-debug`). Vulkan frame capture and shader, pipeline, and pixel-history debugging with RenderDoc and `rdc-cli`. Capture and replay run only on zanven-pc (RTX 4070). |
| `security-audit` | **Manual only** (`/security-audit`). Vendored Cloudflare six-phase security audit; agents must not auto-load it. |
| `in-your-own-words` | Restate the user goal, problem, constraints and done check on request or when intent is unclear. |
| `investigation` | Explain current behavior, trace a decision, test an assumption or diagnose a live symptom or saved trace. Stop at findings for a read-only request. |
| `lint-rules` | Select and verify static checks, from compiler settings to custom rules. Includes Go, Rust, Kubernetes and CSS examples with fixtures and CI guidance. |
| `maintain-verification-skill` | Keep a project's verification skill and feature map honest with a source pass and one live drive. |
| `performance` | Check benchmark claims, locate measured costs and optimize one bottleneck or iterate toward a target. |
| `scripted-verification` | Turn repeated agent judgement into deterministic PASS, FAIL, or UNSURE scripts with exit codes and evidence on disk. |
| `skill-authoring` | Create or improve a skill, route work to existing guides and audit duplicated instructions. |
| `skill-evaluation` | Check discovery separately from task outcomes with matched trials and blinded review. |
| `writing` | Prose for people: ASD-STE100 Simplified Technical English for every reply, plus plain English guidance for docs, READMEs, RFCs, PR descriptions, and release notes. |
| `test-behavior-not-implementation` | Write assertions that catch distinct observable failures and survive refactoring. Identify checks that add no protection. |
| `pdf` | Merge, split, fill forms, and extract from PDFs. Vendored Anthropic skill, Apache-2.0. |
| `test-audit` | Decide whether to add, keep, repair, replace, consolidate or delete tests. Verify that each contract stays covered before removing its last proof. |
| `xlsx` | Spreadsheets and `.xlsx` formulas. Vendored Anthropic skill, Apache-2.0. |

## Install

List installable skills:

```bash
npx skills add anthonyposchen/agent-skills --list
```

Install a specific skill:

```bash
npx skills add anthonyposchen/agent-skills --skill coding
npx skills add anthonyposchen/agent-skills --skill act-within-scope
npx skills add anthonyposchen/agent-skills --skill context-management
npx skills add anthonyposchen/agent-skills --skill create-verification-skill
npx skills add anthonyposchen/agent-skills --skill build-files
npx skills add anthonyposchen/agent-skills --skill domain-modeling
npx skills add anthonyposchen/agent-skills --skill docx
npx skills add anthonyposchen/agent-skills --skill frontend-design
npx skills add anthonyposchen/agent-skills --skill git
npx skills add anthonyposchen/agent-skills --skill encode-lessons
npx skills add anthonyposchen/agent-skills --skill handoff
npx skills add anthonyposchen/agent-skills --skill experience-first
npx skills add anthonyposchen/agent-skills --skill eyes-on
npx skills add anthonyposchen/agent-skills --skill flux
npx skills add anthonyposchen/agent-skills --skill grill-with-docs
npx skills add anthonyposchen/agent-skills --skill renderdoc-gpu-debug
npx skills add anthonyposchen/agent-skills --skill security-audit
npx skills add anthonyposchen/agent-skills --skill in-your-own-words
npx skills add anthonyposchen/agent-skills --skill investigation
npx skills add anthonyposchen/agent-skills --skill lint-rules
npx skills add anthonyposchen/agent-skills --skill maintain-verification-skill
npx skills add anthonyposchen/agent-skills --skill skill-authoring
npx skills add anthonyposchen/agent-skills --skill skill-evaluation
npx skills add anthonyposchen/agent-skills --skill writing
npx skills add anthonyposchen/agent-skills --skill test-audit
npx skills add anthonyposchen/agent-skills --skill test-behavior-not-implementation
npx skills add anthonyposchen/agent-skills --skill performance
npx skills add anthonyposchen/agent-skills --skill scripted-verification
npx skills add anthonyposchen/agent-skills --skill pdf
npx skills add anthonyposchen/agent-skills --skill xlsx
```

Install all skills:

```bash
npx skills add anthonyposchen/agent-skills --all
```

Install globally for a specific agent:

```bash
npx skills add anthonyposchen/agent-skills --skill coding --global --agent codex
```

## Cursor plugin (`apstack`)

This repository is a Cursor plugin named `apstack`. Skills stay in `skills/`.
`.cursor-plugin/plugin.json` sets `"skills": "./skills/"`. There is no second
copy. `npx skills add` is unchanged.

Import this repository as a marketplace (it has
`.cursor-plugin/marketplace.json`). The plugin entry `source` is `.`, which
resolves to `.cursor-plugin/plugin.json` at the repository root.

### Enable on your account

1. Open **Customize** in the Cursor sidebar.
2. Choose **From GitHub Repository** and import
   `https://github.com/AnthonyPoschen/agent-skills`.
3. Find the `apstack` plugin, select **Install**, and choose **user** scope.

User scope is the account install. It syncs to the Cursor CLI. There is no
non-interactive `plugin install` command. In the CLI, `/plugin` → Marketplace
can install the same plugin and also offers user scope.

### Cloud Agents

A Cloud Agent installs marketplace plugins from your account when the run
starts, and it keeps those versions for the whole run. GitHub-imported
marketplaces are the ones Cloud Agents load. After you install or update
`apstack`, start a **new** Cloud Agent and ask it to list its skills.

Team distribution is separate. On Teams or Enterprise, an admin imports the
same GitHub URL under **Dashboard → Plugins & MCPs → Add Marketplace**, then
sets `apstack` to Default Off, Default On, or Required. Enterprise admins are
the only people who can add team marketplaces.

Listing `apstack` on the public Cursor Marketplace
(`cursor.com/marketplace/publish`) is a manual review. This repository is
installable from GitHub without that listing.

`disable-model-invocation: true` stays in each skill's `SKILL.md`
(`security-audit`, `grill-with-docs`, `renderdoc-gpu-debug`). Cursor honours it: the model does not
auto-load those skills, and `/security-audit`, `/grill-with-docs`, or `/renderdoc-gpu-debug` still
works. The plugin manifest includes every skill. There is no exclude list.

## GitHub Copilot plugin (`apstack`)

The same `skills/` tree is the Copilot plugin. Two manifests point at it:

- Root `plugin.json` is an Agent Plugins 1.0 manifest
  (`$schema`: `https://agent-plugins.org/schemas/1.0.0/plugin.schema.json`).
  That format does not allow a `skills` path. Skills load only from `skills/`
  next to `plugin.json`.
- `.github/plugin/marketplace.json` lists the plugin with `"source": "."` and
  `"skills": "./skills/"` for legacy Copilot clients that read the marketplace
  path.

### Copilot CLI

```bash
copilot plugin marketplace add AnthonyPoschen/agent-skills
copilot plugin install apstack@apstack
```

`apstack@apstack` is the plugin name and the marketplace name from
`marketplace.json`. Direct install of the repository root also works:

```bash
copilot plugin install AnthonyPoschen/agent-skills
```

### Copilot cloud agent

In the repository that should run the plugin, set
`.github/copilot/settings.json`:

```json
{
  "extraKnownMarketplaces": ["AnthonyPoschen/agent-skills"],
  "enabledPlugins": {
    "apstack@apstack": true
  }
}
```

Do not commit that file in this skills repository unless you want this repo's
own cloud agent to load `apstack`.

### Copilot app and VS Code

In the Copilot app, open **Customize → Plugins**, add the marketplace
`AnthonyPoschen/agent-skills`, and install `apstack`. In VS Code, use the
agent-plugin marketplace commands and install the same repository.

### Manual-only skills on Copilot

| Surface | `disable-model-invocation: true` |
| --- | --- |
| VS Code Copilot | Supported. The skill stays a slash command and is not auto-loaded. |
| Copilot SDK | Supported. Map the frontmatter field through; do not strip it. |
| Copilot CLI | Not reliable. Current CLI builds omit flagged skills from the skill tool, so an explicit invoke can return "Skill not found" even though `copilot skill list` shows the skill ([github/copilot-cli#4438](https://github.com/github/copilot-cli/issues/4438)). The flag stays in `SKILL.md` so Cursor and VS Code keep the skills manual-only. |

Publishing `apstack` into `github/awesome-copilot` or another org marketplace
is manual. Registering this repository with
`copilot plugin marketplace add` is enough for CLI and cloud-agent installs.

## Claude Code plugin (`apstack`)

The same `skills/` tree is the Claude Code plugin. Claude Code scans
`skills/` on its own. `.claude-plugin/plugin.json` leaves `skills` unset,
because that field is added to the default scan and listing `./skills/`
registers every skill a second time.
`.claude-plugin/marketplace.json` lives beside it and lists the plugin with
`"source": "./"`.

```text
/plugin marketplace add AnthonyPoschen/agent-skills
/plugin install apstack@apstack
```

Install steps, `/context` checks, and trimming `~/.claude/skills` are in
[docs/claude-code.md](docs/claude-code.md).

## Shared MCP config

Cross-machine MCP server definitions live in `config/mcp/`. Cua Driver is
`config/mcp/cua-driver.json`: the `cua-driver` command with the `mcp` argument.

After Cua Driver is installed on a machine, register it with the local agents:

```bash
npm run install-cua-mcp
```

The script resolves `cua-driver` on that machine and writes the user-level
Grok, Codex, Claude Code, OpenCode, Cursor, and Gemini entries. Run it again
after moving or upgrading the binary.

## Repository Layout

```text
skills/
  act-within-scope/
    SKILL.md
  coding/
    SKILL.md
    examples/
    references/
  context-management/
    SKILL.md
    references/
  create-verification-skill/
    SKILL.md
    references/
  build-files/
    SKILL.md
    references/
  docx/
    SKILL.md
    LICENSE.txt
    NOTICE
    scripts/
  domain-modeling/
    SKILL.md
    GLOSSARY-FORMAT.md
    ADR-FORMAT.md
  frontend-design/
    SKILL.md
    references/
  git/
    SKILL.md
    references/
    scripts/
  encode-lessons/
    SKILL.md
  handoff/
    SKILL.md
  experience-first/
    SKILL.md
  eyes-on/
    SKILL.md
    references/
    scripts/
  flux/
    SKILL.md
    references/
  grill-with-docs/
    SKILL.md
  renderdoc-gpu-debug/
    SKILL.md
    LICENSE-UPSTREAM
    references/
  security-audit/
    SKILL.md
    LICENSE-UPSTREAM
    *.md reference files, validators, report-schema.json
  in-your-own-words/
    SKILL.md
  investigation/
    SKILL.md
    references/
  lint-rules/
    SKILL.md
    CATALOG.md
    references/
    rules/
    scripts/
  maintain-verification-skill/
    SKILL.md
  pdf/
    SKILL.md
    LICENSE.txt
    NOTICE
    forms.md
    reference.md
    scripts/
  writing/
    SKILL.md
    references/
  performance/
    SKILL.md
    references/
  scripted-verification/
    SKILL.md
    references/
    scripts/
  skill-authoring/
    SKILL.md
    references/
  skill-evaluation/
    SKILL.md
  xlsx/
    SKILL.md
    LICENSE.txt
    NOTICE
    scripts/
  test-behavior-not-implementation/
    SKILL.md
  test-audit/
    SKILL.md
    references/
```

Each skill lives in `skills/<skill-name>/` and must include a `SKILL.md` file
with YAML frontmatter containing `name` and `description`.

Optional skill resources:

- `scripts/` for deterministic helper scripts.
- `references/` for supporting docs loaded only when needed.
- `assets/` for templates, images, fonts, or other reusable output resources.
- `agents/openai.yaml` for Codex-facing UI metadata.

## Add A Skill

1. Create `skills/<new-skill-name>/SKILL.md`.
2. Use lowercase kebab-case for the folder and `name` field.
3. Keep triggering context in the frontmatter `description`. At a workflow
   checkpoint, name the next skill and the evidence it needs.
4. Keep shared decisions in `SKILL.md`. Link to each `references/*.md`
   guide at the decision it supports. Prefer an existing command for
   deterministic checks. Bundle a script for repeated or fragile steps
   that need one. See the [skill rules](AGENTS.md#skill-rules).
5. Link local agent skills:

```bash
npm run link-skills
```

The same command links each entry in `~/.agents/skills` into `~/.claude/skills`.
A symlink there is updated. A real directory with the same name stays in place.
Set `CLAUDE_SKILLS_DIR` empty to skip the Claude links.

6. Install the Python validation dependency in your development environment
   and run validation. The sync script uses the same YAML parser.

```bash
python3 -m pip install -r requirements-dev.txt
npm run validate
npm run test-skills
```

## Local Development

Install Git hooks that relink skills after `git pull` updates the working tree:

```bash
npm run install-git-hooks
```

This installs `post-merge` and `post-rewrite` hooks so both merge-based pulls
and rebase-based pulls refresh local links.

## Two-Way Skills Sync With The Bot Box

**Intent.** The skills in `skills/` and the shared bot skills on the box
(`/home/box/agent-data/workflows`) should stay one set. An edit on either
side, whether from a bot, a person or a cloud agent, should reach the other. This
repo's `master` is canonical, so box edits arrive here as PRs for review and are
never pushed straight to `master`.

**How it decides.** `scripts/sync-skills.sh` compares each skill on both sides
against the last synced version, recorded in a state file on the box (outside
this repo). If only the repo changed, the change is copied to the box. If only
the box changed, the sync opens or updates a `skills-sync/<skill>` PR. Deletions
follow the same rule. Skills listed in `sync-exclude.txt` are bot-only and are
never touched. A PR does not count as synced until it is merged, so the sync
never triggers itself.

**Run it.** `scripts/sync-skills.sh --help` lists the options and defaults. Add
`--dry-run` to print the plan without changing anything. Tests run offline with
`bash tests/sync-skills-test.sh`.

**Conflicts.** If both sides changed the same skill, or one side deleted it
while the other edited it, the sync prints a `FLAG conflict` line, opens a PR
carrying the box version with the conflict noted in its body, and leaves both
sides as they are. Resolve it in that PR, or close the PR and fix one side. The
skill settles once both sides match.

**Routine (add after merge).** Run the script every 15 minutes on the box as a
Grok Bot routine. Surface `FLAG` lines to Anthony.

## Manual-only skills

Some skills set `disable-model-invocation: true` so agents do not auto-load them.
Invoke them by name (for example `/security-audit` or `/grill-with-docs`).

| Harness | Honours manual-only? | How |
| --- | --- | --- |
| Cursor (Agent Skills / plugin) | Yes | Top-level `disable-model-invocation: true`. Still available via `/security-audit` and `/grill-with-docs`. The `apstack` manifest points at all of `skills/`; there is no separate exclude list. |
| Claude Code | Yes | Same frontmatter field. Description is kept out of the auto-listing; `/security-audit` still works. |
| OpenCode | Yes (via metadata) | OpenCode ignores `disable-model-invocation`. This skill sets `metadata.opencode/autoinvoke: "false"` and `metadata.opencode/slash: "true"` so it stays out of `<available_skills>` but remains a `/security-audit` slash command. |
| Grok Build / this repo's link and sync scripts | No equivalent flag | `scripts/link-agent-skills.sh`, `scripts/sync-skills.sh`, and `scripts/validate-skills.py` still link, sync, and validate every skill folder, including manual-only ones. Grok has no documented `disable-model-invocation` or `opencode/autoinvoke` equivalent, so the skill may still appear in a Grok skill listing after `npm run link-skills`. Prefer explicit `/security-audit` (or an equivalent ask) rather than relying on auto-routing. |

`security-audit` is vendored from [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill) at commit `c1c8a8c1471069fb0e188eeaff69b8e8db6564a8` (MIT). See `skills/security-audit/LICENSE-UPSTREAM`.

`renderdoc-gpu-debug` is adapted from [rudybear/renderdoc-skill](https://github.com/rudybear/renderdoc-skill) at commit `7b66b7bcbee20eab66c3971f49dba2edd3cc3300` (MIT, Copyright (c) 2025 Alexey Medvedev). `references/commands-quick-ref.md` is verbatim. `SKILL.md` and `references/debugging-recipes.md` are edited: manual-only invocation, capture and replay only on zanven-pc (RTX 4070), `rdc-cli==0.7.0`, no MCP server, and Windows-only paths and module names removed or marked. The edit list is in `skills/renderdoc-gpu-debug/LICENSE-UPSTREAM`.

`handoff` is adapted from [EveryInc/compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin) `skills/ce-handoff` at commit `8e5d1c87613f484a5bdfeacedf86a7aaaccfa264` (MIT).

`docx`, `xlsx`, and `pdf` are vendored from [anthropics/skills](https://github.com/anthropics/skills) at commit `2c5958ecac7cee2b583967a2c4981d0f4a75c579` (Apache-2.0). Each skill keeps upstream `LICENSE.txt` and records the pin in `NOTICE`. `pptx` is not vendored; deck work stays with the managed office skill.

## Pinned Trail of Bits plugins

`rust-review` and `differential-review` are approved for the fleet. Their
upstream licence is CC-BY-SA-4.0, so this MIT repository does not vendor them.
`security-audit` is copied only because that upstream is MIT. These two are
pinned and linked.

The pin record is `third-party/pins.json`:

| Plugin | Path | Commit | Licence |
| --- | --- | --- | --- |
| `rust-review` | `plugins/rust-review` | `e4dd0bb5b15535f7c5a0834187dffba6ac37e4ff` | CC-BY-SA-4.0 |
| `differential-review` | `plugins/differential-review` | `e4dd0bb5b15535f7c5a0834187dffba6ac37e4ff` | CC-BY-SA-4.0 |

Upstream repository: [trailofbits/skills](https://github.com/trailofbits/skills).
Attribution is in the pin file. `rust-review` is by Andrea Cappa (Aptos Labs)
and Paweł Płatek (Trail of Bits). `differential-review` is by Omar Inuwa
(Trail of Bits).

Install the upstream plugins at that commit. Do not follow `main`.

### skills CLI

This copies the upstream skill onto the machine that runs the command. It does
not add those files to this repository.

```bash
npx skills add trailofbits/skills@e4dd0bb5b15535f7c5a0834187dffba6ac37e4ff \
  --skill rust-review --skill differential-review --full-depth
```

### Cursor

Add the Trail of Bits marketplace at the pinned commit, then install
`rust-review` and `differential-review` from the `trailofbits` marketplace at
user scope:

```bash
agent plugin marketplace add https://github.com/trailofbits/skills \
  --git-ref e4dd0bb5b15535f7c5a0834187dffba6ac37e4ff
```

Leave auto-refresh off for this import. A refresh that tracks `main` drops the pin.

### Claude Code

A marketplace `ref` is a branch or tag. Passing this SHA as that ref fails,
because Claude Code clones it with `git clone --branch`. The pin file
`third-party/claude/marketplace.json` points each plugin at the commit with a
`git-subdir` source and a `sha` field. From a checkout of this repository:

```bash
claude plugin marketplace add ./third-party/claude
```

Then install `rust-review` and `differential-review` from the
`trailofbits-pins` marketplace. The plugin `sha` is the commit in
`third-party/pins.json`.

### GitHub Copilot

`third-party/copilot/marketplace.json` is a Copilot marketplace whose plugin
sources set `sha` to the same commit. From a checkout of this repository:

```bash
copilot plugin marketplace add ./third-party/copilot
copilot plugin install rust-review@trailofbits-pins
copilot plugin install differential-review@trailofbits-pins
```

`copilot plugin marketplace add trailofbits/skills` tracks the default branch.
Use the pin marketplace above when the install must stay on this commit.

## License

MIT, unless a skill directory includes its own `LICENSE.txt` or `LICENSE-UPSTREAM`.
Trail of Bits `rust-review` and `differential-review` are not in this tree.
They remain upstream under CC-BY-SA-4.0.
