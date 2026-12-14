---
name: lint-rules
description: >
  Create, configure, review or improve lint rules and static checks. Use
  directly for requests to set up linting, enforce a pattern with a linter
  or contribute a rule. For defect prevention, use when encode-lessons has
  selected static enforcement. For repeated violations, use encode-lessons
  to investigate why they recur. Includes Go, Rust, Kubernetes and CSS
  examples, fixtures and CI integration.
---

# Lint Rules

Work on the requested pattern. Keep reviews read-only. Reserve a full lint
setup for projects that need one.

## Choose A Static Check

Name the pattern to reject and a similar valid case to preserve. Choose the
first option that reliably distinguishes them.

1. A compiler, type checker or built-in language check.
2. A setting or rule in the project's linter. Tighten an existing rule first.
3. A maintained shared rule or plugin, including the rules below.
4. A custom repo-local lint rule.
5. A dedicated schema validator or script.

Try the project's tools first. If none fits, follow the same order to
introduce a suitable tool or rule. Add the minimum configuration needed
to run it locally and in CI. A missing lint setup is no reason to settle
for prose. Keep unrelated rules and migrations out of the change.

## Rules Explain Themselves

State what failed, why it matters and what to use instead. Link to a working
example for non-obvious fixes. For fixed tool messages, put any missing
context in the project's lint output or rule catalog.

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

## Apply Selected Rules To A Repo

1. Check for `go.mod` (Go), `Cargo.toml` (Rust), Kubernetes YAML
   (`kind:` + `apiVersion:`, kustomize or Helm output) and CSS (`*.css` or a
   Stylelint config).
2. For Go, merge the relevant [golangci-lint settings](rules/go/golangci.yml).
   Copy selected [Semgrep rules and fixtures](rules/go/semgrep/) together
   into `lint/semgrep/testdata/` so Go tooling skips the intentional violations.
   Run the [two checks](#give-fast-feedback) from the project root.
3. For Rust, merge selected [Cargo lints](rules/rust/Cargo-lints.toml) into
   `[workspace.lints]` and opt in library crates only, as its header says.
   Merge the relevant [Clippy settings](rules/rust/clippy.toml) into
   `clippy.toml`. Run `cargo clippy --all-targets -- -D warnings`. Watch for
   existing `as` casts when introducing cast lints.
4. For Kubernetes, run [kubeconform](rules/k8s/README.md)
   and copy selected [rules and fixtures](rules/k8s/semgrep/) together.
   Run them on rendered output (`kustomize build`), so placeholder image names
   are already replaced.
5. For CSS, copy [rules/css/](rules/css/) (or merge
   [rules/css/create-config.cjs](rules/css/create-config.cjs)). Set `themeFile`,
   `prefix`, and `deprecated` for your palette. Install `stylelint@16.23.1`
   and `postcss-html`, and run Stylelint as in
   [rules/css/README.md](rules/css/README.md).
6. If existing violations block adoption, check new code first with
   golangci-lint `new-from-rev` or Semgrep `--baseline-commit`. Reduce the
   backlog under [Baselines Only Shrink](#baselines-only-shrink).
   Fix genuine violations in the code. Correct a faulty rule with the valid
   case it rejected, then rerun the check.
7. Run [rules/test.sh](rules/test.sh) for changes to this collection or the
   project's own rule tests for local changes.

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

1. Follow the [static check order](#choose-a-static-check). Options include
   Semgrep or ruleguard for Go, Clippy `disallowed_methods`/`disallowed_types`
   or Dylint for Rust, Stylelint for CSS and Semgrep for YAML.
2. Write a failing fixture first and a similar passing one. For Semgrep use
   `// ruleid: <id>` and `// ok: <id>` in Go, or `#` comments in YAML. Pair
   `<id>.yml` with `<id>.go`, `<id>.test.yaml` or `<id>.gomod`. For Clippy
   update [the fixture](rules/rust/fixture/src/lib.rs) and the `want` list
   in [rules/test.sh](rules/test.sh).
3. Run the rule on the repositories in scope. Count hits and inspect a
   sample. Turn false positives into passing fixtures and refine the rule
   before blocking valid code. Keep the original failing case.
4. Ship the rule, fixtures and catalog row together. Record the reason, bad
   example, date, origin and measured hits. Point to the preferred replacement
   in the diagnostic or passing fixture. Preserve guidance that shows how to
   avoid the mistake before the check runs.
5. Verify [both the fixtures and the project command](#give-fast-feedback).
   Report what the rule catches, what it allows and where it runs. Flag
   any missing coverage.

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

When asked to contribute a general rule, prepare the rule file, its fixtures
and a [CATALOG.md](CATALOG.md) row. Open a PR only when requested.
Strip work or employer-specific code, names, paths and identifiers. Rewrite the
example from scratch rather than copying work code. Set origin to a generic
description, never the employer or internal repo name.
