# Running and monitoring checks

## Pre-Check Before Launching An Agent

Before starting work, check for these reasons to skip or defer a run.

- The branch has merge conflicts.
- A shared resource (GPU, machine, lock) is busy.
- A trusted verdict covers the same revision, inputs, environment and check
  version. Verify that the evidence still exists and that local edits have
  not invalidated the result.

## Watch Events Instead Of Polling Agents

Wait with CI, webhooks, file watchers, or a cheap script loop. Never keep an
agent idling in a wait loop. Wake one only when there is a result to act on.

## Interrupted runs

An OOM, SIGKILL or cgroup memory limit leaves the outcome unverified.
Discard partial measurements. A surviving verdict script reports `ERROR`
(exit 3) for a failed measurement. If the runner itself was killed, preserve
the actual signal or wrapper status and report the check as `NOT-RUN` with
the evidence. Allow at most one bounded retry with reduced parallelism,
then report the blocker.

## Independent checks

For a delegated check, specify the goal, inputs, command if prescribed,
success criteria and evidence location. Return the verdict, the relevant
excerpt and links to the raw evidence. Keep bulk logs out of the parent
conversation.
