---
name: coding
description: >
  ALWAYS activate for programming-language work and code-adjacent project work:
  implementation, refactoring, debugging, code review, tests, CI fixes,
  package/build files, scripts, migrations, generated-code inputs,
  infrastructure-as-code, PR/diff discussion, and software architecture or
  design planning, including multi-phase plans and staged migrations.
  Also covers no-comments (auditing a diff or files for
  comments to delete) and type-system-discipline (designing types, reviewing
  function signatures, illegal states, branded IDs, parsing at boundaries).
  Load principles.md and only the references the request needs.
  Load test-audit before proposing, changing, reviewing or removing a test.
  Load test-behavior-not-implementation to write, revise or review test
  assertions.
  After a verified fix, correction, actionable review finding or repeated
  violation, load encode-lessons to decide how to prevent recurrence.
  For implementation, load git at each independently verified unit of
  work, even when the user never mentions Git.
---

# Coding

Use this skill as the entrypoint for software work. Keep this file in context,
then load the smallest relevant reference set for the task.

## Routing

- For work across dependent changes, repositories or releases, use the
  [multi-phase plan](./references/multi-phase-plan.md). Separate a request
  for the plan from permission to carry it out.
- For any implementation, refactor, review, debug, or design task, read
  [principles](./references/principles.md). It owns the shared decisions.
  The other references add task steps.
- For writing new code or extending behavior, read
  [implementation](./references/implementation.md).
- For refactoring, cleanup, simplification, extraction, restructuring, or
  rewrite work, read [refactoring](./references/refactoring.md).
- For code review, PR review, diff critique, or risk assessment, read
  [review](./references/review.md).
- For an explanation, historical rationale or diagnosis alone, give
  `investigation` the question and available evidence. Return the finding.
  For a requested fix, read [debugging](./references/debugging.md).
- For benchmarks, performance regressions or optimization, give `performance`
  the caller's workload and constraints. Use its measurements to decide
  which changes to keep.
- For architecture, API design, module boundaries, dependency direction, or
  design-only discussion, read [design](./references/design.md).
- For a consequential new data model, shared scaffold, or concurrent state,
  also read [foundations](./references/foundations.md).
- For a new application or subsystem, source file placement, package or module
  placement, file moves, file splits, or layout discussion, read
  [file organization](./references/file-organization.md).
- For Go code, application layout, package placement, or Go file organization,
  also read [Go](./references/go.md).
- For choosing the kind of check, especially for persistence, framework,
  service, CLI, or UI behavior, read [verification](./references/verification.md).
- Before calling a change done, prove the observable outcome in
  [principles](./references/principles.md). When a person can see or operate
  the result, also load the `eyes-on` skill and finish its loop.
- When the task is to create a project verification skill from the codebase,
  load `create-verification-skill`. When the task is to audit or update an
  existing one, load `maintain-verification-skill`.
- Read [standards](./references/standards.md) when changing code and as
  needed during review or design.
- For auditing a diff or files for comments, or deciding whether a comment
  should stay, read [no comments](./references/no-comments.md).
- For designing types, reviewing a function signature, or writing code in a
  statically-typed language, read
  [type system discipline](./references/type-system-discipline.md).
- For assertion strategy (invariant checks, debug-vs-production assert
  decisions, and fail-fast contracts), read [assertions](./references/assertions.md)
  when writing or reviewing code that validates internal assumptions.

If a loaded reference describes ordered phases, run every remaining phase until
its completion check. Load the next reference when that phase starts. Do not
stop after the first phase, including subtraction.

## Deliver a verified unit

For a review alone, report findings. For an implementation, finish the
phases needed to prove one coherent change. A phase or a subagent's
result can still be partial. Return delegated work within its assignment.

Give [git](../git/SKILL.md) the verified diff, evidence and requested
delivery state. Apply its [commit policy](../git/references/commit.md)
before starting the next independent unit.

## Preserve The User's Mental Model

When the user names an outcome but leaves the approach open, give
`experience-first` the caller's workflow and constraints. Use the resulting
success check to compare designs within scope.

When code supports a user-facing workflow, model the implementation around the
user's intent rather than mirroring every field, option, or state in the backing
data model. Prefer one cohesive operation that expresses the user's decision
over several controls or helpers that expose internal structure. Keep advanced
state available behind the interaction that needs it, and make visible state
reversible and consistent with the user's expectations.

Before adding a control, state variable, or abstraction, identify the user
decision it owns. If an existing operation can express that decision directly,
extend it instead of creating a parallel path. Verify the resulting workflow at
its public boundary, including realistic content and the states that change the
user's next action.

## Test Decisions

1. Name the [contract](./references/principles.md#tests), the failure and
   the [boundary that can expose it](./references/verification.md).
2. Give [test-audit](../test-audit/SKILL.md) that evidence and any existing
   coverage. It decides whether a test earns its place and what to do with it.
3. [Check each assertion](../test-behavior-not-implementation/SKILL.md#check-each-assertion)
   against the expected result at that boundary.
4. [Prove the outcome](./references/principles.md#prove-the-outcome) even
   when existing coverage suffices or no permanent test is warranted.

## Comments Become Structure

Write no comments by default. Express the contract in the code where possible.
Follow [standards](./references/standards.md#comments-and-docs) and
[no-comments](./references/no-comments.md) for exceptions and audits.

## Prevent Recurrence

Give [encode-lessons](../encode-lessons/SKILL.md) the failure, its cause,
what the fix and existing checks cover, and how the next caller would find
the preferred path. Keep reviews advisory. For fixes, implement and verify
the selected safeguards and guidance within scope.

## Example Lookup

Use examples only when a rule decision is unclear.

- `./examples/README.md` indexes focused examples.
- Open one matching example file at a time.
