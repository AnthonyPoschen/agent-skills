---
name: lint-rules
description: >
  Create, configure, review or improve lint rules and static checks. Use for
  direct lint requests or static enforcement selected by encode-lessons.
  Use the relevant reference for Go, Rust, Kubernetes or CSS setup, baseline
  checks, file-size limits or sharing rules. For repeated violations, use
  encode-lessons to investigate why they recur.
---

# Lint Rules

Work on the requested pattern. Keep reviews read-only. Reserve a full lint
setup for projects that need one.

## Choose A Static Check

Name the pattern to reject and a similar valid case to preserve. Choose the
first option that reliably distinguishes them.

1. A compiler, type checker or built-in language check.
2. A setting or rule in the project's linter. Tighten an existing rule first.
3. A maintained shared rule or plugin, including the [catalog](CATALOG.md).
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
{ path = "std::thread::sleep", reason = "fixed sleeps waste time when fast and flake when slow. Wait on an event or a bounded deadline" },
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

## Project setup

- [Language setup](references/language-setup.md) covers Go, Rust, Kubernetes
  and CSS, including where to put fixtures and how to check rendered manifests.
- [Baselines](references/baselines.md) and allowlists may only shrink.
  Fix violations in code. Never add suppressions just to pass CI.
- [File size](references/file-size.md) covers byte ceilings, per-path limits
  and why a rename can grow the baseline even if the count stays the same.
- [Sharing a rule](references/contribution.md) distinguishes local rules
  from general ones and covers sanitising examples. Open a PR only on request.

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
