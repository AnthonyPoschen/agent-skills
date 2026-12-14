# Compare benchmarks

## Define a fair comparison

Write the claim to test and the smallest change that matters. Specify
the statistic, units, workload, and start and end events. Read the
benchmark command to see what the timer includes and what the counters
exclude.

- Match production data sizes, request mix, concurrency, and cache state.
  Separate cold starts from steady traffic. Keep setup costs that callers pay.
- Compare the same input and required result on comparable hardware.
  Record versions, build flags, and resource limits. Check background load.
- For an adoption decision, tune each alternative for its intended use.
  Check release builds, indexes, batching, and pool sizes. If a setting
  limits one side, correct it before you recommend an option.
  If you can only compare defaults, limit the finding to those configurations.

## Verify the work on each run

Count attempts, completions, failures, timeouts, and retries. Count only
correct completions toward useful throughput. Validate the output against
expected values or an independent result. Check that the timed operation
consumed the result and waited for required work. A queued write can
return before the data reaches storage.

Hold the caller's requirements fixed. An index can read fewer rows for
the same query. Check the returned rows and order. Use the lower scan
count to explain the gain. A missing page of results invalidates the run.

## Locate the limit

Use a separate profile or trace to identify the dominant cost. Check
resource counters on both the system and the load generator. A saturated
client can hide server improvements. If the cause remains unclear,
separate the observed difference from any claim about its cause.

For a fix, start with the cheapest change that addresses the measured
cost. Look for unused work, repeated work, or excess data. Before you
defer work or add concurrency, check where the cost moves. Predict the
change in a counter or trace and in the caller's metric. Check both
predictions after the fix.

## Measure the effect

Run without diagnostic instrumentation. Repeat the unchanged baseline
to estimate variation. Alternate the two versions under matched
conditions to reduce drift. Keep the raw samples, run order, and
conditions. Use the chosen statistic and show the spread for each side.

Check the arithmetic against physical limits. Compare bytes per second
with available bandwidth. If a serial step takes 8 ms of a 100 ms
request, its removal alone saves at most 8 ms. If the result exceeds
that bound, check units, caching, missing work, and changes elsewhere.

Measure the complete operation alongside a component benchmark. Report
the component's share of the total. If only a component measurement
exists, limit the finding to that component.

Report a gain or regression only when valid runs distinguish it from
noise. For a valid comparison within noise, report no measurable
difference. For missing checks, unexplained contradictions, or an unfair
comparison, report the claim as inconclusive. Identify the missing evidence.
