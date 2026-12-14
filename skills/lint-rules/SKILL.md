---
name: lint-rules
description: >
  Use when fixing a bug, the user corrects the same mistake twice or says
  "you missed some", a review comment or gotcha recurs, or you are about to
  write a "don't do X"/"always do Y" into AGENTS.md, docs, a skill or a
  comment: the default answer is a repo-local lint rule. Also use when setting
  up or tightening linting, or contributing a rule back. Detects languages,
  wires shared rules into the linter and CI, and turns patterns into custom
  rules with failing examples.
---

# Lint Rules

Stock linters are the baseline. Custom rules catch the patterns that keep
coming back. Every rule ships with a failing example and a catalog entry.

If a linter can check it, it is a lint rule, not prose. Prose (AGENTS.md,
docs, skills, comments) holds only the why and what no linter can check.
Rules break the build; prose gets skipped.

## Rules Explain Themselves

Every message states the problem, why it matters (one line, or a link to the
catalog row or decision note) and the fix, so an agent hitting it can act
without reading anything else.

```yaml
message: >-
  Do not branch on error text. Messages change and wrapping breaks the match.
  Compare with errors.Is against a sentinel, or errors.As into a typed error.
```

```toml
{ path = "std::thread::sleep", reason = "fixed sleeps waste time when fast and flake when slow; wait on an event or a bounded deadline" },
```

## Give Fast Feedback

Prefer the earliest reliable feedback available. Surface diagnostics in the
editor or language server, offer safe automatic fixes, then provide a fast
local check for changed files where accurate. Include the check in project
validation or pre-commit and run the same rule in CI to block regressions.
Use the stages the project supports. Verify the actual command exits nonzero
on a violation and succeeds on the valid alternative.

Test the rules separately from the application. With Semgrep, keep paired
rules and fixtures in `lint/semgrep/`. The fixture test verifies expected
matches. The project scan must fail on findings and skip its own fixtures.

```sh
semgrep --test lint/semgrep &&
  semgrep --error --config lint/semgrep --exclude vendor --exclude lint/semgrep
```

## Apply The Rules To A Repo

1. Detect languages: `go.mod` (Go), `Cargo.toml` (Rust), Kubernetes YAML
   (`kind:` + `apiVersion:`, kustomize or Helm output), CSS (`*.css` or a
   Stylelint config).
2. For Go, merge the relevant [golangci-lint settings](rules/go/golangci.yml).
   Copy selected [Semgrep rules and fixtures](rules/go/semgrep/) together
   into `lint/semgrep/testdata/` so Go tooling skips the intentional violations.
   Run the [two checks](#give-fast-feedback) from the project root.
3. Rust: merge [rules/rust/Cargo-lints.toml](rules/rust/Cargo-lints.toml) into
   `[workspace.lints]` and opt in library crates only, as its header says, and
   merge [rules/rust/clippy.toml](rules/rust/clippy.toml) into `clippy.toml`.
   Run `cargo clippy --all-targets -- -D warnings`. On an existing crate, gate
   new code first: the cast lints alone hit hundreds of existing `as` casts.
   Land the config with the current hits allowed at crate level, block new
   ones in CI, then remove the allows as you burn them down.
4. For Kubernetes, run [kubeconform](rules/k8s/README.md)
   and copy selected [rules and fixtures](rules/k8s/semgrep/) together.
   Run them on rendered output (`kustomize build`), so placeholder image names
   are already replaced.
5. CSS: copy [rules/css/](rules/css/) (or merge
   [rules/css/create-config.cjs](rules/css/create-config.cjs)). Set `themeFile`,
   `prefix`, and `deprecated` for your palette. Install `stylelint@16.23.1`
   and `postcss-html`, and run Stylelint as in
   [rules/css/README.md](rules/css/README.md).
6. Wire each linter into CI so a failure blocks merge. On an existing codebase,
   gate only new code first (golangci-lint `new-from-rev`, semgrep
   `--baseline-commit`), then burn down the backlog. A baseline or allowlist
   file may only shrink: see [Baselines Only Shrink](#baselines-only-shrink).
   Land rules on the default branch on a best-effort basis; if a PR stays
   red only because a rule is clearly wrong, fix the rule in its own
   reviewed change, then re-run (see the git skill). Real failures are
   fixed in the code.
7. Run [rules/test.sh](rules/test.sh) here (or `semgrep --test` on the repo's
   rule directory) so every rule's failing example still fails.

### File size

Tracked files over a byte ceiling fail the build. Check them with
[scripts/max-file-size.sh](scripts/max-file-size.sh). Files this large are
re-read in pieces by agents dozens of times per run; split by responsibility.
A baseline entry is `<path> <bytes>`, with `<path>` relative to the repository
root. It may list a file over the ceiling only up to that recorded size, and
that recorded size may only shrink
([Baselines Only Shrink](#baselines-only-shrink)). A path that is absent from
the baseline at the merge base is a new path key. Replacing one path with
another, or renaming a path, is a new key even when the entry count stays the
same, and it needs `baseline-growth-approved` plus a `# owner: <who> — <why>`
line directly before that entry. The generic count check does not approve a
new path key on its own.

The byte count is the working-tree file for each tracked path. It is not the
staged index blob and not the blob at HEAD. `--baseline` is a work-tree path;
the merge-base object is that file from the repository root, including when
the script runs from a subdirectory.

```bash
skills/lint-rules/scripts/max-file-size.sh --max-bytes 150000 --baseline path/to/max-file-size.txt .
```

## Write A New Rule

1. A problem happens: a bug, a gotcha, a review comment, or a "don't do X"
   you were about to write down. One occurrence is enough for a repo-local
   rule when a linter can catch it.
2. Pick the cheapest tool that can express it: a linter setting, then semgrep
   or ruleguard for Go, Clippy `disallowed_methods`/`disallowed_types` or a
   dylint lint for Rust, Stylelint for CSS, semgrep for YAML.
3. Write the failing example first (`// ruleid: <id>` lines for semgrep, a
   fixture for others) and one passing example (`// ok: <id>`). One rule per
   file: `<id>.yml` plus `<id>.go`, `<id>.test.yaml`, or `<id>.gomod`. Clippy
   rules get a line in [rules/rust/fixture](rules/rust/fixture/src/lib.rs)
   and in the `want` list in `rules/test.sh`.
4. Measure: run it over the repo (every repo you can reach for a global
   rule), count hits and read a sample. Keep it only if most hits are real.
5. Add the rule, its failing example and a catalog row (rule, why, bad
   example, date, origin, hits) in the same PR as the fix. If the repo has no
   `lint/` yet, scaffold the minimum: `lint/semgrep/` plus one CI step running
   [both Semgrep checks](#give-fast-feedback), or
   a `[lints.clippy]` table plus `clippy.toml`.
6. Wire it into CI so a violation fails the build.
7. Delete any AGENTS.md, doc, skill or comment text the rule now enforces.
8. When you later hit a rule, read its message and fix the code. Propose
   loosening the rule only if it is wrong, with the hits that show it.
9. When the same rule recurs across repos, promote it here (see below).

## Baselines Only Shrink

A lint baseline or allowlist (suppression file, ignored-path list, generated
finding snapshot) may only shrink. Adding an entry hides a new violation
behind a file that CI already trusts. Fix the code. Do not grow the file to
make the build green.

CI compares entry counts with the merge base using
[scripts/baseline-only-shrinks.sh](scripts/baseline-only-shrinks.sh). Growth
passes only when both are true: the pull request has the exact label
`baseline-growth-approved`, and the line directly before each added entry is
`# owner: <who> — <why>`. The dash is an em dash. `<who>` and `<why>` are
non-empty. A label whose name merely contains `owner` does not approve
growth. One owner comment covers only the next entry. A blank line or a
hyphen does not count. The failure text says why: growing the baseline hides
new violations, so fix the code instead.

```bash
PR_LABELS=baseline-growth-approved \
  skills/lint-rules/scripts/baseline-only-shrinks.sh \
  --base "$(git merge-base HEAD origin/master)" \
  path/to/lint-baseline.txt
```

Pass `--labels` (or `PR_LABELS`) as a comma-separated list from the pull
request. Shrinking, reordering, or leaving the count unchanged always passes.

## Global Versus Repo-Local

- **Global** (lives here): true in any codebase, names no product, employer,
  internal package or domain type. Example: no bare `TODO`.
- **Repo-local** (lives in the repo's `lint/` and `docs/lint-rules.md`):
  mentions the repo's own types, packages, APIs or business rules. Example:
  "use `billing.Cents`, not `int64`, for money".

## Contribute A Rule Back

When a repo-local rule turns out to be general, open a PR to agent-skills that
adds the rule file, its failing example and a [CATALOG.md](CATALOG.md) row.
Strip work or employer-specific code, names, paths and identifiers. Rewrite the
example from scratch rather than copying work code. Set origin to a generic
description, never the employer or internal repo name.
