# Diagnose a symptom

## Analyze a saved capture

Treat the supplied artifact as a fixed record. Preserve the original.
Use a reader for its format. Filter large captures to the affected
process, request, thread and time range before you inspect individual events.

Check what the capture measures.

- For a CPU profile, follow the call path to the frames with high self
  time. Distinguish CPU samples from elapsed time.
- For a request or frame trace, follow dependencies through the delay.
  Count overlapping spans only once. Check gaps for missing events.
- For a thread dump, identify the busy or blocked thread. Follow the
  wait to its owner when the dump records one.
- For a heap snapshot, follow references from retained objects to a
  root. A single snapshot can show retention. Growth needs observations
  across comparable points in the object's lifetime.

If paired captures exist, compare the same operation, units and interval.
Check for other differences that could explain the result. Do not rerun
the workload or attach to a process to answer a capture-only question.

## Diagnose a live problem

Identify the affected environment, build, symptom and time window. Use
live access only within the user's authorization. Start with existing
logs, metrics and captures for that instance.

Look for a signal that distinguishes plausible causes. For a stalled
request, check whether it consumed CPU or waited for another operation.
If needed and authorized, collect the narrowest relevant observation.
Account for collection overhead and sensitive data before capture.
A diagnosis alone does not authorize code injection, configuration changes
or a restart.

If live access is unavailable, use the supplied evidence. Name the
specific observation that remains missing. Source alone cannot show what
the process did.

## Check the explanation

Connect the event, frame or retaining path to the affected operation.
Use symbols or source maps for the captured build. If the mapping is
missing, report the last identifiable frame and the gap.

Cite the artifact, interval and decisive measurement. Omit secrets and
private payloads. Explain how the observed mechanism accounts for the
symptom. If the evidence shows only correlation, report a hypothesis.
