
# No Comments

Treat every comment as guilty unless it describes something we cannot change or is a doc comment on a public or exported API. Keep those doc comments short and accurate; delete narration inside them.

## Scope

Use the caller's files or diff. Otherwise use the current diff, including the working tree, against the repository's default branch. Detect it with `git symbolic-ref --short refs/remotes/origin/HEAD` (strip `origin/`), or `gh repo view --json defaultBranchRef -q .defaultBranchRef.name`. Never assume `main` or `master`.

## Steps

1. Review each comment in scope with fresh eyes. Delete narration, restated names, stale notes and contracts the code can express. Keep public and exported API doc comments that state a contract. Any other keep survives only with proof it is about something we cannot change (an external API quirk, a spec), and it links the source.
2. Audit scoped lint and type suppressions. Correctness or safety suppressions must be fixed, not kept.
3. Fix trivial findings directly by deleting a dead path, dropping a parameter, or using the real API. If a fix needs a new shape, sketch it first, then implement.
4. Implement the smallest root-cause fix in scope. Remove every named workaround. If the root cause is out of scope, land the smallest in-scope fix and report the rest open. Never bolt on symptom guards.
5. For a constraint such as `do not change wording`, establish what would break. Apply [Prevent Recurrence](../SKILL.md#prevent-recurrence) to that risk. Verify the approved replacement before removing the reminder. If the constraint remains open, preserve its rationale and report the gap.
6. Report the deletion count, kept comments with their proof, fixes, encodings, unenforced constraints, and other open work.

## Source

Adapted rewrite of Pstack's
[`no-comments` skill](https://github.com/cursor/plugins/blob/1e5c90a4b6f249917bd21fe361b3a2a7deb741b8/pstack/skills/no-comments/SKILL.md)
(cursor/plugins commit `1e5c90a`), by poteto. The upstream licence is
unconfirmed. Anthony approved adopting this adaptation on 2026-10-14.
