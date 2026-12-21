# Debugging Workflow

Use this guide to fix failing tests, runtime errors, regressions and CI
failures. For diagnosis alone, use `investigation` and stop at the finding.
For a performance regression, use `performance` to establish the baseline
and check the result.

## Debugging Process

- Reproduce the failure through the real affected path, or identify the closest
  reliable signal when that is not possible.
- Read the failing output, stack trace, logs, or assertion before editing.
- Trace from symptom to boundary: input, state, dependency, transformation,
  output, and side effects.
- When several causes fit, choose the observation that separates them.
  For a regression, compare a known good state with a failing one. Use
  bisection when you have a repeatable signal. For a trace or a live
  symptom, give `investigation` the affected path and available capture.
- Predict what will change if the suspected cause is real. Check that
  prediction on the affected path before relying on it. If repeated fixes
  fail, name their shared assumption and test it directly. Remove your
  disproved trial changes and temporary diagnostics.
- For persistence, framework wiring, or service behavior, prefer a real local
  dependency and the normal application path over a stub that cannot prove the
  failure or fix. Load `./verification.md` when choosing the evidence.
- If the bug can recur through a public seam, apply
  [Test Decisions](../SKILL.md#test-decisions) to reuse, extend or add one
  regression there. Observe it fail for the intended reason before the fix.
- Make the smallest fix that addresses the root cause.
- Rerun the same scenario after the fix and observe the expected outcome.

## Fix Rules

- Do not silence errors or weaken assertions to make a failure disappear.
  Deleting a test for that reason fails the `test-audit` skill.
- Do not paper over races, nil/null cases, parse failures, or missing data with
  broad catch-all behavior unless that is the correct product behavior.
- If the bug is the public contract, change it only with the user's approval.
  Otherwise apply Contracts in `./principles.md`.
- When the failure happens after a successful write, apply A write that stuck
  stays stuck in `./principles.md`.
- Keep diagnostics useful: errors should include enough context to troubleshoot
  without leaking secrets.

## Completion Check

- The observed failure is explained.
- The fix targets the root cause, not just the symptom.
- The original scenario was rerun and the fixed outcome was observed directly.
- A bug that can recur through a public seam has a verified regression there.
  Report any missing proof and what prevented it.
- Apply [Prevent Recurrence](../SKILL.md#prevent-recurrence) to the verified fix.
- Supporting verification was run or any blocker is reported.

## Sources

Adapted from Poteto’s [bug fix playbook](https://github.com/cursor/plugins/blob/aa9d1dfec8a1e0a24e6cd71fb4f85d8ce66e75cb/pstack/skills/poteto-mode/playbooks/bug-fix.md)
and [attack the premise](https://github.com/cursor/plugins/blob/aa9d1dfec8a1e0a24e6cd71fb4f85d8ce66e75cb/pstack/skills/principle-attack-the-premise/SKILL.md).
