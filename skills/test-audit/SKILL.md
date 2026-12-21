---
name: test-audit
description: >
  Decide whether to add, keep, repair, replace, consolidate or delete a test.
  Use for standalone test audits and pruning, or alongside coding before
  proposing, changing, reviewing or removing tests, even for small fixes.
  Inspect tautologies, duplicates, weak coverage and test-only production
  seams. Use coding's testing principles and load
  test-behavior-not-implementation to write, revise or review assertions.
  Use the focused audit for individual candidates, and the campaign
  for a subsystem, package or user-set budget.
---

# Test Audit

Start with the [contract](../coding/references/principles.md#tests), the
[verification boundary](../coding/references/verification.md) and what
the existing tests actually prove. Reuse evidence from the caller.
For internal invariants, see [assertions](../coding/references/assertions.md).

## Scope

- In a review or audit alone, report decisions and evidence. Edit only
  when the task includes implementation, repairs or pruning.
- During feature work, debugging or refactoring, address directly affected
  tests. Include an adjacent test only when the same change resolves its
  underlying problem. Leave unrelated tests alone.
- The [focused audit](references/focused-audit.md) covers individual
  candidates. The [campaign](references/campaign.md) adds a baseline,
  coverage ledger and preservation review for larger sweeps.

Investigate a baseline failure as a possible product defect before judging
the test. Preserve the failing case. Fix the cause in scope or report it.
Never weaken a check or delete a test to make a failing run pass.

## Authoring gate

Before adding a test, or landing a change that rewrites what a test claims,
answer four questions. A missing answer means do not add it yet.

1. What observable behavior, invariant, or independent contract does it protect?
2. What credible regression makes it fail?
3. Why does an existing test not already catch that failure? One contract has
   one primary test at the strongest boundary. Another layer needs a distinct
   risk the owner cannot reach, such as transport or lifecycle. Extend a table
   or shared fixture instead of adding a near-duplicate.
4. Does it need a production seam that no production caller needs, such as an
   export, flag, wrapper, or injection hook? If it does, test the real boundary
   instead.

Reject tautologies. For an existing test, separate the intended contract
from what the current assertions prove. Apply the
[decision order](#existing-tests) before removing anything.

For an admitted test, [write the assertions](../test-behavior-not-implementation/SKILL.md)
at the chosen boundary. A regression must fail for the intended reason on
the unfixed behavior and pass after the fix. If that cannot be shown,
report the gap. Avoid replaying the same scenario at every layer.

When rejecting a proposed test, name the failed question or junk pattern and
the existing proof, if any.

## Junk patterns

Reject a proposed test when its only evidence has one of these flaws.
For a mix of strong and weak assertions, preserve the independent proof
and address the weak assertions individually.

- A tautology that copies the implementation or recomputes the expected
  result through the same branches.
- An assertion-free coverage probe.
- A self-comparison, or a copier that checks a value against itself.
- A copied fixture, inventory, manifest or export list used as its own
  expected result.
- A source-text check, unless the coding skill's Tests section treats that text
  as the contract.
- A private predicate or call-shape test duplicated at the real boundary.
- A replay of an existing scenario that catches no additional failure.
- A provider-local replay of a shared helper.
- A test whose only job is to preserve a test-only export, global, or wrapper.
- Production code whose only callers are tests.
- An expected value produced by the helper or renderer under test.
- A mock that implements the asserted behavior, or one identical mock standing
  in for different APIs.
- A fixture that supplies the receipt, admission, or callback order the owner
  should produce. A persistence assertion against a store the path never writes.
- A capability test that restates a declared flag instead of exercising the
  delivery or acknowledgement that flag promises.
- A negative control that passes for an unrelated reason, such as a denial from
  a different guard, or a rejection the production path never reaches.
- A name or fixture that promises more than the input exercises.

## Existing Tests

[Check each assertion](../test-behavior-not-implementation/SKILL.md#check-each-assertion)
and identify each distinct claim. A weak or redundant assertion alone
never justifies deleting a useful test. Take the first applicable option.

- **A. Keep** a meaningful, independent check that catches a distinct
  regression. This includes observable ordering, static contracts and slow
  tests that provide unique evidence.
- **B. Repair** a weak assertion or misleading fixture at the right boundary
  when the claim still needs proof.
- **C. Replace** a test at the wrong boundary when the claim still needs
  proof. Exercise the contract through its caller.
- **D. Consolidate** overlapping tests by carrying any distinct cases into
  the primary test or table.
- **E. Delete** a test only when no worthwhile contract needs protection
  or verified coverage already catches every relevant failure.

Before retiring a test that protects a valid contract, verify the replacement
or remaining test catches the relevant failure and passes on correct behavior.
If evidence is incomplete, keep the candidate and report the gap. Neither
coverage percentage nor a deletion target decides.

## Before changing existing coverage

For replacements, consolidation or deletion, record the
[focused audit evidence](references/focused-audit.md#evidence-before-editing)
first, even during feature work. Verify the affected boundary and its
callers. Stop short of removal when the evidence is incomplete.

Only the user sets a pruning budget. Preserve the last proof even if this
leaves the target unmet. Report the decision, retained proof, commands run
and remaining gaps.

## Source

Adapted from OpenClaw's
[test-audit skill](https://github.com/openclaw/openclaw/blob/main/.agents/skills/test-audit/SKILL.md)
(Copyright (c) 2026 OpenClaw Foundation), used under the MIT License.
Keep this repository's admission rules. Use the project's own test command,
layout, and git workflow.
