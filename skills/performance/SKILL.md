---
name: performance
description: >
  Use for software performance estimates, benchmark design or review,
  speedup claims, performance regressions, and optimization of latency,
  throughput, memory or compute cost. Includes sustained optimization
  (hillclimb). Use scripted-verification for a numeric check with an
  established workload and criteria. Use investigation to diagnose live
  behavior or interpret traces.
---

# Performance

## Choose the measurement

Name the decision that the result can change. Identify the operation,
representative input, and outcome the caller needs. Choose a metric with
units and a direction. Keep constraints such as accuracy, memory, or tail
latency explicit.

- **Quick estimate.** State the assumptions behind a rough calculation.
  For a single run, check errors, completed work, and output correctness.
  Label the result as an estimate or a single observation. A choice
  between alternatives needs a comparison.
- **Comparison or review.** [Compare benchmarks](references/benchmark.md)
  to test the claim. Report gaps in the evidence. A review ends with findings.
- **One performance fix.** Reproduce the cost with the
  [benchmark guide](references/benchmark.md). Test a specific cause.
  Verify the fix on the same workload and the complete operation.
  Stop when the fix meets the goal.
- **Sustained optimization.** To try successive changes against one metric,
  [run an optimization loop](references/hillclimb.md). Keep the
  original baseline for the final comparison.

Use local fixtures or an authorized test environment. A performance task
does not authorize load on shared services or new expenses.

## Use the right evidence

- For live diagnosis, give `investigation` the slow case, timings, and
  available traces. Use its findings to choose a testable cause.
- For repeated or fragile numeric checks, give `scripted-verification`
  the workload, measurements, and acceptance criteria. Use its noise
  estimate, verdict, and evidence path.
- For an authorized fix, give `coding` the cause and behavior to preserve.
  Check the resulting change for correctness and the predicted gain.
  At each independently verified change, use `git` with the scoped diff,
  evidence, and requested delivery state.

## Explain the result

Lead with the effect on the caller. For a comparison, give the baseline,
result, units, delta, run count, and spread. Explain the limiting cost
and the evidence for it. Identify tradeoffs and unresolved questions.
Point to the command, inputs, and raw evidence for a repeat run.

## Sources

Based on ideas from Poteto's pstack skills
[benchmark-checklist](https://github.com/cursor/plugins/blob/aa9d1dfec8a1e0a24e6cd71fb4f85d8ce66e75cb/pstack/skills/benchmark-checklist/SKILL.md),
[principle-explain-the-number](https://github.com/cursor/plugins/blob/aa9d1dfec8a1e0a24e6cd71fb4f85d8ce66e75cb/pstack/skills/principle-explain-the-number/SKILL.md),
[perf-issue](https://github.com/cursor/plugins/blob/aa9d1dfec8a1e0a24e6cd71fb4f85d8ce66e75cb/pstack/skills/poteto-mode/playbooks/perf-issue.md),
and [hillclimb](https://github.com/cursor/plugins/blob/aa9d1dfec8a1e0a24e6cd71fb4f85d8ce66e75cb/pstack/skills/poteto-mode/playbooks/hillclimb.md).
