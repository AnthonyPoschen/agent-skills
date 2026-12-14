---
name: test-behavior-not-implementation
description: >
  Write, revise or review test assertions against observable behavior.
  Identify weak, redundant and implementation-coupled assertions in tests
  and audits. Use coding for the contract and test-audit for decisions
  about adding, keeping or removing tests.
---

# Test Behavior, Not Implementation

Start with the [contract](../coding/references/principles.md#tests). Exercise
the public interface with a concrete input. Derive the expected result from
the requirement. Use the fewest assertions that catch the credible failures.

## Check Each Assertion

1. **Break the behavior.** Imagine a plausible wrong result, wrong error,
   missed effect or duplicate effect. Would the assertion catch it?
   If the defect slips through, check the input, path and expected result.
2. **Refactor the internals.** Would the assertion still pass if a helper
   disappeared or the internal call order changed while the contract held?
   If it would fail, check the outcome the caller can observe instead.
3. **Remove the assertion.** Which failure would now escape the remaining
   checks? Omit redundant assertions. Reassess one at a time so equivalent
   checks cannot both disappear.

Reason through these questions first. If the answer is uncertain, try the
change in an isolated copy and run the focused test. In a review, report
the gap and proposed fix. [Test-audit](../test-audit/SKILL.md) owns decisions
about the whole test.

## Match The Assertion To The Contract

Treat matcher names as clues. Check what each assertion proves in context.

- **Values.** If the caller needs a specific name, assert that name.
  `toBeDefined()` and `toBeTruthy()` add nothing to an exact match on
  `"Anthony"`. If an ID need only be positive, `toBeGreaterThan(0)` suffices.
- **Absence.** If a search that always returns `[]` would pass, pair
  `toEqual([])` for a miss with a known hit. Reuse an existing positive
  control when it already rules out that failure.
- **Effects.** Check what an external recipient received. A call count
  matters when duplicate delivery breaks the contract. For
  `not.toHaveBeenCalled()`, establish that the same path can deliver when
  allowed. Ignore private helper calls.
- **Independent evidence.** Reject self-comparisons, copied logic, checks
  that only inspect the fixture, and mocks that implement the behavior
  being tested. For a default, exercise the code that applies it.
- **Static contracts.** A parent key that must exist across tables or a
  public type checked by `*.test-d.ts` can be the contract itself.

## Source

Adapted rewrite of Pstack's
[`principle-test-behavior-not-implementation` skill](https://github.com/cursor/plugins/blob/1e5c90a4b6f249917bd21fe361b3a2a7deb741b8/pstack/skills/principle-test-behavior-not-implementation/SKILL.md)
(cursor/plugins commit `1e5c90a`), by poteto. The upstream licence is
unconfirmed. Anthony approved adopting this adaptation on 2026-10-14.
