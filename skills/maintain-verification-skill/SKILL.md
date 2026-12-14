---
name: maintain-verification-skill
description: >
  Keep a project's verification skill and feature map honest. Use when the
  user asks to maintain, extend, audit or repair an existing verification
  skill, or when the feature map may have drifted. Use
  create-verification-skill for the first skill for an app.
---

# Maintain a verification skill

Cover every feature in scope from source and exercise each one live. A
full maintenance pass covers the entire [feature map](../create-verification-skill/references/feature-map.md).
For a targeted extension, include the affected entries, index and shared
harness. State which features remain unverified.

## Outcomes

End on one, and say which:

- **clean.** Every feature in scope got source and live coverage, with no drift.
- **findings.** An audit identified drift. Report the evidence and suggested corrections.
- **changed.** One set of proven corrections to the verification skill.
- **blocked.** Coverage could not finish, or a proven fix could not be applied safely. Name the blocker.

## Edit scope

For a review or audit alone, leave project files unchanged. Treat every
correction below as a recommendation. For updates, edit only the skill's `SKILL.md`,
`features/` and harness scripts. Correct an inaccurate map. Report product
regressions and leave the product code unchanged.

## Pass

0. **Locate.** Find the app's launch and drive instructions and feature map.
   Resolve multiple candidates from the request or ask which app. If the
   skill is missing, report the gap. Create it only within the task's scope.

1. **Index.** Compare the index with the feature files in scope. Identify
   missing, extra, duplicate or dead entries.

2. **Source review.** Group related features by shared entry points.
   For independent groups, use read-only subagents in bounded batches
   where permitted. Otherwise inspect them locally. Each group returns
   the behavior, source locations, evidence of drift or none, and one live
   recipe per feature. Children cannot drive the app or edit files.
   Finish when every feature in scope has a summary.

3. **Reconcile.** Merge overlapping recipes into as few app states as
   practical. Spot-check cited drift. Require a source path for each
   missing user-facing surface.

4. **Live pass.** Drive even when the source looks clean. Follow that skill's Launch section: one long-lived instance driven in series, or a fresh isolated session per drive for a short-lived CLI.

   For terminal drives, use the [terminal lifecycle contract](../create-verification-skill/references/terminal-lifecycle.md).
   Reclassify mistaken finite-CLI assumptions as verifier defects. Invalidate
   normal-exit evidence that required user cancellation or leaked owned windows.

   Hold these for the whole pass:

   - Doctor before the first drive, on each fresh session, and after any failed drive. When doctor cannot see a wedged UI on a healthy process, reset or relaunch.
   - Evidence captured so far is still at its named path after every cleanup. Check the path.
   - Clean residue a drive started when that drive is done. On a shared instance, clean the residue and leave the instance.

   A doctor failure caused by the skill is drift. For an authorised repair,
   fix it and retry once. Restart only what that fix invalidated. A feature
   is `verified-unreachable` only with the prerequisite and route you tried.
   A prerequisite the map omits is drift. Re-drive every harness fix.

   Tear down after the last drive, including those re-proofs. Evidence stays.

5. **Triage.** For updates, align the index, feature files and user-facing
   descriptions with the verified behavior. Make repaired harness scripts
   executable and document their commands. Report product defects separately.

6. **Ship or stop.** For **changed**, re-read every changed file first. The change is the verification skill only. Open a pull request only when the user asked. For **clean**, **findings** or **blocked**, leave the branch alone. Report the coverage.

Keep run notes in a scratch file. Leave them uncommitted.
