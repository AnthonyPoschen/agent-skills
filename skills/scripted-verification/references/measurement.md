# Measurements and trust

## Check the measurement before the score

For a benchmark claim, give `performance` the workload, command and
decision. Use its criteria to check the timed work and its output.
Adapt `measure()` in the [verdict example](../scripts/verdict-skeleton.sh)
to validate those conditions before printing a score. Keep the raw counts.

For example, if an export promises 200 rows, verify their contents and
order. A successful process that skipped the export cannot establish a
speedup. Report the invalid measurement as `ERROR`. If the check itself
tests export correctness, the observed missing rows are a `FAIL`.
An index can read fewer rows internally and still return the same export.

## Set Thresholds From Measured Noise

- Measure the noise floor first: run the check several times on an unchanged
  state and record the spread. Set the threshold above it, with an
  `UNSURE` band between noise and a clear failure.
- Do not lock references or goldens until the state is stable. A golden taken
  during churn turns every later run into noise.

Measure the same inputs on both sides of a comparison. Keep raw measurements,
the chosen thresholds and their rationale with the verdict. Reject missing,
malformed or failed measurements as check errors before comparing values.

## Earn Trust

- A new check starts on probation: review its verdicts against the evidence.
- It graduates to trusted after a run of correct verdicts.
- Any miss, false pass, or false fail becomes a new test case for the check.
