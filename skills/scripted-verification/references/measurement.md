# Measurements and trust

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
