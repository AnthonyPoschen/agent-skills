---
name: scripted-verification
description: >
  Automate repeated or fragile pass/fail checks on logs, diffs, screenshots,
  timings or benchmarks. Use for manual verification steps, retest briefs,
  recurring comparisons, polling or expensive runs. Use measurement guidance
  for noisy or new checks and monitoring guidance for waits, cached results,
  resource limits or delegated checks. Use performance to assess a speedup
  claim and eyes-on for visual judgement.
---

# Scripted Verification

## Choose what to automate

Prefer a reliable existing command. When a check repeats, or one fragile
step could give a false pass, automate the deterministic part. Name the
observable outcome, inputs and condition that would disprove it. For a
visual check, automate capture and measurable properties. Leave judgement
of the rendered result to the reviewer.

## Return a reviewable verdict

Print one line with the verdict and evidence path. Keep the full logs,
images, recordings, measurements or diffs on disk. Use a unique output
directory per run so later checks cannot overwrite the evidence.

| Exit | Verdict | Meaning |
| --- | --- | --- |
| 0 | PASS | The observed result meets the contract. |
| 1 | FAIL | Valid evidence shows a violation. |
| 2 | UNSURE | The measurement is valid but needs judgement. Inspect the evidence. |
| 3 | ERROR | The check failed to run or produced unusable evidence. |

The [verdict example](scripts/verdict-skeleton.sh) accepts exactly one
numeric `score` from a successful command. Adapt the measurement and
criteria to the task. Verify a known pass, a real failure and broken input.
Exercise the uncertain case when the check has one.

## Reuse the result safely

- [Measurements and trust](references/measurement.md) covers noise,
  thresholds and baselines. Compare new verdicts with their evidence.
  Turn false passes and false failures into regression cases.
- [Running and monitoring checks](references/monitoring.md) covers preflight,
  caching, waiting for events, interrupted runs and briefs for other agents.
  Check prerequisites before expensive work. Reuse a verdict only while
  the inputs, check and evidence still match.

For an uncertain result, review the saved evidence first. Ask a person
only if the decision still requires their judgement. A log wrapper such as
`scripts/quiet-run` can preserve the wrapped command's exit code. Interpret
it under that command's contract.
