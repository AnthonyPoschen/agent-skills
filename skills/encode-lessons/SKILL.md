---
name: encode-lessons
description: >
  Decide how to prevent a verified defect, correction, review finding,
  repeated violation, workaround or missed instruction from recurring.
  Also use before recording a recurring warning or when refreshing stale
  safeguards and guidance. Load lint-rules for static checks, test-audit
  for test decisions and writing for guidance.
---

# Encode Lessons in Structure

Work on one verified problem at a time. In a review, recommend changes only.
During implementation, fix the cause within scope. Report any remaining risk
and the specific change needed beyond that scope.

## Decide What Needs Prevention

Identify the failure, who owns the decision and what the fix already proves.
For a minor isolated slip, fix it and stop. A repeatable pattern or a single
costly mistake can justify prevention.

Make two decisions independently. **What stops the mistake?** Then **how will
the next person or agent find the right path before hitting the guard?** An
existing check may answer only the first question.

## Choose Enforcement

For each distinct risk, take the first tier that reliably covers it. Within
that tier, use the smallest effective change. Credit existing protection.

- **A. Make the mistake impossible.** Use types, ownership or an API that
  cannot construct the invalid state. A helper callers can bypass is guidance.
- **B. Reject it statically.** Use a compiler, lint rule, schema or validator.
  Give [lint-rules](../lint-rules/SKILL.md) the forbidden pattern and a
  similar valid case. Introduce tooling where needed.
- **C. Reject it at runtime.** Validate external input at the boundary or
  check a dynamic invariant before the operation can cause harm.
- **D. Detect incorrect behaviour.** Exercise the observable contract with a
  regression test, integration test or deterministic verification. Apply
  [test-audit](../test-audit/SKILL.md) to proposed tests. Reuse any decision
  already made during the fix.
- **E. Require judgement.** Give the reviewer a concrete decision, the
  evidence to inspect and the exceptions that matter.

Keep independent obligations. A typed model still needs validation where raw
input enters. A regression test can prove a caller times out when a server
stalls. A lint rule can reject `http.DefaultClient` in every new caller.
Neither proves the other's claim. Preserve required regression coverage.

For an automated guard, prove it prevents or detects the failure and still
allows a similar valid case. For a judgement call, walk through both cases
with the review criteria.

Give feedback as early as practical. Name the problem, explain the risk and
show the fix. Link a working example when useful. Keep this evidence in the
diagnostic, fixtures or catalog so a maintainer can reassess the guard later.

## Make The Right Path Easy

Start at A even if enforcement already works. Use the first option that
solves the friction. Combine options only for distinct needs. If the right
path is already obvious and easy, add nothing.

- **A. Safe defaults.** Generate a valid configuration, choose a safe default
  or apply an unambiguous automatic fix.
- **B. A ready-to-use path.** Provide a canonical helper, template, Make target
  or working reference implementation.
- **C. A repo-local skill.** Teach the workflow before the decision. Name the
  task in its description and give a short, positive example using the
  project's actual commands or APIs.
- **D. A short `AGENTS.md` instruction.** State a constraint that applies
  broadly or point to the relevant workflow.
- **E. Rationale.** Preserve a measured result, exception or rejected
  alternative when someone would otherwise repeat the investigation.

Update the nearest useful resource or create a focused one where needed.
Use [writing](../writing/SKILL.md) for prose. Trim duplicate warnings while
keeping guidance that helps someone succeed on the first attempt.

For the timeout case, provide a client with a safe timeout. If agents still
miss it when adding integrations, show one real call in the repo's
integration skill. Keep the check for callers that bypass the client.

## Investigate Repeated Violations

Trace a recent violation from the task to the first feedback. Fix the source
of friction even when the check caught the mistake.

- Agents miss the same step. Check which instructions they saw. Fix the
  local skill's description or move the example ahead of the decision.
- Callers keep writing the same workaround. Improve the default or helper.
- Suppressions accumulate. Inspect real hits, correct genuine violations and
  narrow false positives with a passing example.
- Only CI catches the problem. Make the same check available earlier locally.

Replay the task from a fresh starting point. Verify the preferred path works
and the guard still catches misuse. Where history is available, compare
repeat violations and suppressions after the change. Report any remaining gap.

## Refresh Existing Lessons

Audit only the requested safeguards and guidance. Use the original failure,
reason, preferred alternative, examples and recent hits or suppressions.

Ask what could go wrong today if the guard disappeared. Check whether the
risk still exists, a stronger mechanism covers it, and the recommended fix
still works. Zero hits alone cannot distinguish prevention from obsolescence.

Keep useful protection. Correct stale instructions and noisy checks. Remove
a redundant guard only after verifying replacement coverage or showing the
risk is gone. Reassess guidance separately. Report each decision and its
evidence briefly.

## Source

Adapted from Pstack's
[Encode Lessons in Structure principle](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-encode-lessons-in-structure/SKILL.md).

The checks for lasting value and the distinction between capture and refresh
are adapted from EveryInc/compound-engineering-plugin
`skills/ce-compound@8e5d1c87613f484a5bdfeacedf86a7aaaccfa264`, MIT.

## Related

- [Comment audits](../coding/references/no-comments.md) can reveal constraints
  worth protecting.
- `scripted-verification` when the repeated work is judging results.
