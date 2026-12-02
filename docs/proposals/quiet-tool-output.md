# Proposal: quiet tool output (agents prefer small context)

**Status:** Stage 1 (agent-skills) implementing 2 Dec 2026 after Anthony
signed off on the refreshed direction. genos-engine stays deferred.
`flag-big-tool-output.py` is not in this change: transcript schemas are
not small and stable enough to land a trustworthy parser yet. Stage 2
(genos `*-quiet` targets) follows in a separate draft PR.
**Owner:** Skills / agent-skills
**Repos:** shared wrapper and skill rule in agent-skills first; then
genos; genos-engine deferred while the fleet hold lasts
**Constraint:** no third-party output proxies (RTK rejected). Skills reach
agents by plugin install, never by vendoring into product repos. Follow
the trust pyramid: repo structure and defaults → CI/static checks → short
skill prose → human review.

## Refresh (1 Dec 2026)

The idea is still worth doing. Cutting noisy tool output so later turns
pay less is still standing policy (`fleet-rules.md` § Cloud agent token
habits, 15 Oct 2026, and the usage-pacing rule).

Nothing proposed here has landed on agent-skills `master`: there is no
`docs/proposals/` tree besides this draft, no `scripts/quiet-run`, no
coding quiet-output rule, and no `flag-big-tool-output.py`.

Related skills overlap in prose, not in repo defaults:

- `context-management` already says targeted reads and “do not paste a
  long transcript into later work”.
- `scripted-verification` already says print `PASS` / `FAIL` / `UNSURE`
  with the evidence path, and write the full log to disk. `quiet-run`
  should follow that verdict convention, not invent a new one.
- The fleet rule already: “Scripts print short summaries and write full
  evidence to files that are opened only when needed.”

The gap is the same as in October: nothing in **repo config** or a
**shared wrapper** makes the quiet path the default for build and test,
so agents still invent ad-hoc redirects that regress.

What else changed since 19 Oct:

- The `apstack` plugin landed for Cursor, Claude Code, and Copilot (#36).
  `CLAUDE.md` imports `AGENTS.md`, and a SessionStart hook nudges Claude
  Code to load skills (#42). Cursor Cloud Agents install GitHub-imported
  marketplaces from the account when a run starts. Open question 3 is
  partly answered: do not put a skill under product-repo
  `.agents/skills/` to paper over a missing plugin. In-repo `AGENTS.md`
  bullets and `*-quiet` make targets are still the structural half.
- genos-engine still has no `.cargo/config.toml`. Its Makefile still runs
  bare `cargo` with no `*-quiet` targets (rechecked 1 Dec 2026). genos
  still has no `test-quiet`. Engine remains the largest cargo win, but
  the fleet is off genos-engine (paused since 20 Nov), so it is not the
  first build-out target.
- Fixed `/tmp/...` paths are forbidden on the shared box (fleet-rules S3,
  2 Nov; `docs/per-agent-tmpdir.md`). Logs go under `$TMPDIR` / agent-tmp,
  not a fixed `/tmp/genos-engine-logs`.
- The git skill gained PR-update and merge-CI guidance (#33, #41) but
  still has no “don’t dump `git show` of a huge file” one-liner.

## Why

Every cloud-agent step re-sends the full history (`fleet-rules.md` § Cloud
agent token habits, 15 Oct 2026). Verbose `cargo` / `go test` / `git show`
output is paid for again on every later turn. Agents already sometimes
redirect by hand (`make test` into a temp file, then `tail`); that habit
is not structural, so it regresses.

## Light evidence (19 Oct 2026)

Sources: shallow clones of `AnthonyPoschen/genos-engine` (`master`) and
`AnthonyPoschen/genos`; cloud-agent transcripts under
`/workspace/cloud-agent-transcripts` (schema: `role=tool`,
`tool_name=run_terminal_cmd`, `tool_result.value.output`). Quiet-default
recheck on 1 Dec 2026 (no `.cargo/config.toml`; no `*-quiet` targets)
did not repeat the transcript count.

### Repo defaults today

| Repo | Quiet defaults? | Agent-facing targets |
|---|---|---|
| genos-engine | No `.cargo/config.toml`. `Makefile` runs bare `cargo run` / `cargo` via `scripts/lint.sh` with no `--quiet`. Semgrep uses `--quiet` already. Engine now also has `scripts/verdict/` for other checks; that does not quiet cargo. | `make lint`, `make verify`, `make lighting` print full cargo chatter |
| genos | No quiet `go test` / stylelint defaults in `makefile`. Sparse agent targets (`e2e-dev`, `run`, …). `.agents/skills` holds Stripe docs skills, not a vendored copy of this repo. | Agents invent ad-hoc redirects; no shared `make test-quiet` |

### Transcript sample (cargo)

Across ~45 transcripts:

- **900** `cargo …` shell calls, **~473k** chars of tool output total.
- **142** of those show `Compiling` / `Checking` spam (**~139k** chars).
- Rough quietable share of cargo text ≈ **207k chars (~52k tokens)** of
  *raw* output across the corpus — small per call, large once re-sent.

Cumulative re-send proxy on one heavy engine agent (`bc-5925cb44`, 207
shell calls, 265k raw shell chars): if each shell result is re-included
in every later step, proxy cost ≈ **24.8M chars**. Capping each shell
result at **800 chars** drops that proxy by **~63%**. That is not a
billing meter; it shows why early quieting compounds.

### What actually dumps (ranked)

1. **`read_file` of large sources** — dominates tool chars (often 70%+).
   Out of scope for quiet-run; already covered by `context-management`.
2. **`git show` / `git diff` / `git grep` of big files** — often 10–35k
   chars per call. Skill rule: prefer `sed -n`, `rg`, path-scoped diff,
   or write to a file and read ranges.
3. **`cargo build` / `cargo test` / `cargo clippy`** — usually 1–7k when
   green; Compiling lines are pure waste. Failures need the error block
   kept.
4. **`go test ./...`** — seen at ~5k in genos-related runs; less noisy
   than cargo but still uncapped.

### Existing habits worth encoding

- Fleet rule already: “Scripts print short summaries and write full
  evidence to files.”
- `context-management` already: targeted reads, don’t paste long
  transcripts.
- `scripted-verification` already: verdict line plus evidence on disk.
- Some genos agents already: redirect `make test` to a temp file, print
  EXIT, then `tail`.

Gap: nothing in **repo config** or a **shared wrapper** makes the quiet
path the default.

---

## 1) Repo structure (trust pyramid: code first)

### 1a. Quiet defaults in each project

**genos (first product repo, after the shared wrapper):**

- `make test-quiet` / `make lint-style-quiet` wrapping `go test` and
  stylelint the same way as below.
- Prefer `go test -count=1 ./…` with `-json` piped through a tiny filter
  that prints only fail events + summary (optional later; start with
  quiet-run + `go test` exit code).
- One `AGENTS.md` bullet: agents use `*-quiet` targets when they exist.

**genos-engine (deferred until the fleet hold lifts):**

```toml
# .cargo/config.toml
[term]
quiet = true          # suppress Compiling/Downloading progress; errors still print
# optional later: [build] jobs = N — not required for quieting
```

Makefile (additive targets; keep today’s targets for humans who want
noise). Log directory is `$TMPDIR` or an agent-tmp dir, never a fixed
`/tmp/<name>` path:

```make
LOGDIR ?= $(TMPDIR)/genos-engine-logs
$(LOGDIR):
	mkdir -p $(LOGDIR)

# Full log on disk; stdout is verdict + path only.
test-quiet: $(LOGDIR)
	@./scripts/quiet-run --label test --log $(LOGDIR)/test.log -- \
	  cargo test --workspace --quiet -- --test-threads=8

lint-quiet: $(LOGDIR)
	@./scripts/quiet-run --label lint --log $(LOGDIR)/lint.log -- \
	  ./scripts/lint.sh

build-quiet: $(LOGDIR)
	@./scripts/quiet-run --label build --log $(LOGDIR)/build.log -- \
	  cargo build --workspace --quiet
```

CI (`.github/workflows/lint.yml`): keep full logs as job artifacts;
console step can use the quiet wrapper so the Actions UI stays short.
Artifacts are free for humans; agents rarely scrape the full CI log.

### 1b. Shared wrapper in agent-skills: `scripts/quiet-run`

Auditable, ~30 lines, no network, no deps beyond bash. Interface:

```text
quiet-run --label <name> --log <path> [--keep-tail N] -- <command...>
```

Behaviour (aligned with `scripted-verification`):

1. Run `command` with stdout+stderr teed to `--log` (create parent dirs).
2. Capture exit code.
3. Print exactly:
   - `PASS <label>` or `FAIL <label> exit=<code>` (map to
     `scripted-verification` exit codes: `0` pass, `1` fail)
   - up to `--keep-tail` lines (default 40) that match
     `error|Error|FAILED|panic|FAIL:` from the log (or last 20 lines on
     failure if no match)
   - `log: <absolute-path>`
4. Exit with the command’s status.
5. Never rewrite arguments; never fetch; never strip secrets specially
   (log file stays local — same trust as the command itself).

Sketch:

```bash
#!/usr/bin/env bash
set -euo pipefail
# parse --label --log --keep-tail; require -- then cmd
mkdir -p "$(dirname "$log")"
set +e
# portable form: full output on disk only
"$@" >"$log" 2>&1
ec=$?
set -e
if [[ $ec -eq 0 ]]; then echo "PASS $label"; else echo "FAIL $label exit=$ec"; fi
# print matched error lines or tail on failure
echo "log: $(cd "$(dirname "$log")" && pwd)/$(basename "$log")"
exit "$ec"
```

Ship under `agent-skills/scripts/quiet-run`, with a test (fake
failing/passing commands). Do not vendor a skill into product repos.
For hermetic CI, each product repo may carry a short `scripts/quiet-run`
*script copy* with a comment pointing back to this repo as source of
truth. A `$TMPDIR` / agent-tmp log path is required so `npm run check-tmp`
stays green (no fixed `/tmp/<name>` in scripts).

**Why not RTK / npm proxies:** any opaque interceptor that rewrites tool
I/O is a supply-chain and “what did the agent actually see?” risk. A
30-line bash tee is reviewable in one screen.

---

## 2) Coding skill rule (minimal prose)

Add under `skills/coding/references/principles.md` (or a 10-line
`references/quiet-output.md` linked from Routing) — **exact proposed
text (≤4 lines of rule body):**

```markdown
## Quiet tool output
Prefer quiet flags and repo `*-quiet` / `quiet-run` targets. Filter with `rg`/`jq` before reading; open log files at specific lines. Never paste a full build, test, or `git show` log into the chat — print PASS/FAIL, the error slice, and the log path.
```

Trigger stays on the existing `coding` description (already ALWAYS for
build/CI/debug). Do **not** lengthen the skill listing description for
this.

`context-management` already overlaps; keep one sentence there pointing
at the coding rule so the two don’t drift (“build/test logs: coding
quiet-output rule”). Same for `scripted-verification` if the wrapper
lands as a sibling of its verdict skeleton.

A one-liner in the `git` skill (range / `rg` / path-scoped diff; never
`git show` a multi-kLOC file into the chat) belongs in the agent-skills
phase, not a later product-repo PR.

---

## 3) Self-correction (agents fix the source)

### Problem

Cloud agents notice huge tool results mid-task, then keep going without
changing Makefile / cargo config / CI, so the next agent pays again.

### Mechanism (low listing cost)

**Do not** add a new always-on skill to the global listing if avoidable.
Prefer:

**Option A (recommended): reference from `coding`, loaded on demand**

If a thin skill is needed at all, keep it in *this* repo and ship it
through the `apstack` plugin. Description that fires on *what the agent
is doing now*:

```yaml
description: >
  Use when a shell/build/test/lint command just returned a large or repetitive
  transcript (Compiling/Downloading spam, hundreds of pass lines, multi-page
  git show), when the same noisy command was run twice this task, or when
  editing Makefile/cargo/CI to reduce agent log noise. Fix the repo default or
  wrapper; do not only re-run with ad-hoc redirects.
```

Listing cost: ~40–60 tokens if global; **zero extra** if it stays a
coding reference only. Do not copy the skill into genos or genos-engine
`.agents/skills/`.

**Closing step in `coding` / review** (one line, mirrors lint-habit):

> After a command dumps large repetitive output, add or fix a quiet
> default (`*-quiet`, `.cargo/config.toml`, CI flag) in the same PR when
> the repo is yours; note `quiet-output: fixed|skipped (reason)` in the
> end summary.

### What “fix the source” means

| Symptom | Fix (structure, not prose) |
|---|---|
| `Compiling` walls on every `cargo test` | `.cargo/config.toml` `[term] quiet=true` + `--quiet` on agent targets |
| Full `make lint` in chat | `make lint-quiet` via quiet-run; AGENTS.md says agents use `*-quiet` |
| Agent re-runs `git show whole.rs` | coding / git rule: range/`rg` only; optional repo script `scripts/show-slice` |
| CI log floods Actions UI | quiet console + upload full log artifact |

---

## 4) Measurement (Monday weekly agent-history review)

Extend the existing Monday review (`cloud-agent-runs.csv` + transcript
dump) with a **big-output flag**.

**Threshold (starting point):**

- Any single `run_terminal_cmd` result with `len(output) >= 8_000` chars,
  **or**
- Any command matching `cargo |go test|go build|make |npm |clippy` with
  `len(output) >= 4_000`, **or**
- Same command prefix (first 80 chars) appearing **≥3 times** in one
  transcript with total output ≥ 10_000 chars.

**Report (per noisy agent, top 15/week):**

```text
date | agent_id | repo | cmd_prefix | max_chars | times | quietable? (cargo/go/make) | notes
```

**Action:** Skills bot opens or updates issues/PRs on the active product
repos when the same cmd_prefix repeats across ≥2 agents in a week. No
auto-commit. Skip genos-engine while the fleet hold lasts.

Script location (post-sign-off build-out):
`agent-skills/scripts/flag-big-tool-output.py`, reading the current
transcript layout (October evidence used
`/workspace/cloud-agent-transcripts/*.jsonl`; confirm the path when
building).

---

## Phased plan

| Phase | When | Work | Est. savings (evidenced) |
|---|---|---|---|
| **0. This PR** | now | Refreshed proposal only; stay draft | — |
| **1. agent-skills** | after Anthony signs off | Land `scripts/quiet-run` + coding rule + git one-liner + optional thin skill; flag script for Monday review | Listing +~0 if rule is reference-only; +~50 tokens if new skill description |
| **2. genos** | after the wrapper exists | `make test-quiet` / stylelint-quiet; AGENTS.md bullet; copied `quiet-run` script | Smaller absolute win than engine; stops ad-hoc temp redirects from diverging |
| **3. genos-engine** | after the fleet hold lifts | `.cargo/config.toml` quiet; `make {build,test,lint}-quiet` + copied `quiet-run`; AGENTS.md bullet | ~40–60% of cargo tool chars on green builds; on heavy agents, large cut to cumulative resend (proxy ~63% if shell capped ~800 chars) |
| **4. Measurement** | first Monday after land | Flag report in weekly review; tune thresholds | Feedback loop |

Estimated token savings are **per continued turn after a noisy
command**, not a one-shot discount. Biggest later win is structural
quiet early in long engine agents (gi / lighting PRs), once engine work
resumes.

---

## Open questions

1. **`.cargo/config.toml` `[term] quiet=true` for humans too?** Or only
   agent `*-quiet` targets so interactive `make lighting` stays chatty?
   (Recommend: repo quiet term + verbose opt-in via
   `CARGO_TERM_QUIET=false`, so agents inherit quiet without remembering
   flags.) Still needs Anthony’s preference before engine work resumes.
2. **Should `quiet-run` live only in agent-skills, or be copied into
   each repo for hermetic CI?** (Recommend: source of truth in
   agent-skills, *script* copy into product-repo `scripts/` with a
   comment pointing back. Do not vendor the skill.)
3. **Plugin status.** The Cursor / Claude / Copilot `apstack` plugin has
   landed. Cloud Agents load GitHub-imported marketplaces from the
   account when the run starts, but only if `apstack` is installed at
   user scope. Confirm that install rather than vendoring skills into
   product repos. In-repo make targets and `AGENTS.md` bullets are still
   needed so the quiet path exists even when a skill is missed.
4. **Git dumps vs build dumps:** the git one-liner is now in phase 1
   (agent-skills). Build/test quieting in product repos stays later.
5. **Threshold 8k/4k:** confirm after one Monday report whether false
   positives (intentional `gh pr view --json body`) need an allowlist.
6. **First product-repo target.** This refresh recommends genos, with
   engine deferred. Prefer a different active repo instead?

## Non-goals

- Third-party output proxies / npm interceptors.
- Truncating tool output inside Cursor itself (we don’t control the
  harness).
- Replacing `context-management`, `scripted-verification`, or fleet
  token-habits prose.
- Changing model/effort tiers.
- Starting genos-engine build-out while the fleet hold lasts.
- Vendoring skills into product repositories.

## Decision asked of Anthony

Approve the refreshed direction (agent-skills wrapper + coding/git rule
first, then genos `*-quiet` targets, engine deferred, Monday flag) and
stay draft until that sign-off? Any preference on questions 1, 3, and 6?
