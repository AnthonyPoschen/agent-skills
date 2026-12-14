# Focused audit

For each proposed replacement, consolidation or deletion, apply the
[decision order](../SKILL.md#existing-tests) and collect the evidence below.
In a review or audit alone, stop after reporting the findings.

## Evidence before editing

Read the whole test and its production owner before judging it: entry point,
callers, callees, siblings, overlapping tests, how CI runs them, and the
history that explains why the test or seam exists. When the test claims
dependency-backed behavior, read that dependency's source or types.

Run the affected tests together on the baseline when possible. Record
existing failures or the reason the baseline could not run.

Record each field. A missing field means the candidate is not ready to delete.

- Exact test name and location.
- The failure it can actually detect.
- Non-test callers of the production or support seam it covers.
- The stronger owner-boundary proof that remains, or why no proof is needed.
- The history and the reason the test or seam exists.
- The production or test-support deletion this unlocks.
- The risk, and the focused command that checks it.

## Edit

Change one boundary at a time. After verifying retained coverage, remove
only the exports, globals, wrappers and dead paths the change made unused.
Confirm no production caller relies on them.

Commit, push, or open a PR only when the user asked. Use
the `git` skill's commit reference when they did.

## Validation

Use the project's own check for the owner and its siblings. When a source-text
assertion goes away, run the executable check that owns the real contract.
Inspect the diff and report production and tooling changes separately from
tests and test support.

Do not edit files a test run is already writing.

## Handoff

For an audit or pruning task, report the applicable items below. During
ordinary coding, return the decision, remaining proof and gaps to the caller.

- The low-value categories removed, and why they were low value.
- Production seams simplified.
- Candidates kept, and why they still earn their cost.
- The checks actually run, and any check that could not run.
- Production lines changed versus test and test-support lines.
- Commit or PR state, when the user asked to land the work.
- Named follow-ups.
