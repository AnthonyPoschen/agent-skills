# Run an optimization loop

## Establish a baseline

1. Fix the objective, direction, target, and limits on cost or time from
   the request. Define the change that justifies added complexity.
   If the user gives no target, use the point of diminishing returns.
2. Follow the [benchmark guide](benchmark.md) on a case that reproduces
   the problem. Try a contrasting case with a predictable effect.
   For a slow export, compare a short history with a full history
   that requires more work. If the cases do not separate as expected,
   check the assumption and measurement before you change the implementation.
3. Save the original revision and any local differences. Record the
   baseline samples, spread, and correctness results. Resolve failures
   that prevent a reliable comparison.
4. Hold the command, inputs, environment, metric, and correctness checks
   fixed. Include error and completed work counts in every run.
   If the method needs repair, repeat both sides under the new method.

## Test one hypothesis at a time

Keep a trial log with the run evidence. Read previous results before
each attempt. Compare each candidate with the last accepted version.

1. Name the measured cost and a change that can reduce it. Predict how
   the caller's metric and the relevant counter will move.
2. Isolate the change so you can remove only this attempt. Preserve
   earlier gains and unrelated edits. Keep competing workloads off the
   measurement host.
3. Repeat the comparison and the correctness checks. Check constraints
   such as memory use, latency under load, and output quality.
4. Keep a change only if the gain exceeds noise, justifies its cost,
   and preserves required behavior. Otherwise remove only the trial edits.
   Verify the retained state before the next attempt.
5. Record the hypothesis, change, measurements, delta, checks, decision,
   reason, and evidence path. Include rejected ideas and invalid runs.

## Decide when to stop

If progress stalls, check the current bottleneck again. Try a different
mechanism if the evidence supports a useful, affordable test. Stop at
the confirmed target, the agreed limit, or a plateau where the remaining
ideas cost more than their likely benefit. Keep the original goal.

Confirm the retained result against the original baseline with fresh
runs of the complete operation. Report the target, total change,
accepted and rejected counts, and reason for stopping. Summarize each
accepted change. Link the trial log. If the target remains out of reach,
name the best next test.
