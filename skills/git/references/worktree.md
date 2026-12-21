
# Git Worktree

## Goal

Keep implementation changes isolated from the primary checkout while making
every checkout easy to find. A source repository at:

```text
~/git/<provider>/<user>/<repo>
```

has branch worktrees at:

```text
~/worktree/<provider>/<user>/<repo>/<branch-name>
```

Keep slashes in a branch name as path separators. For example,
`feature/add-search` belongs at
`~/worktree/github/acme/widgets/feature/add-search`.

## Workflow

1. Confirm the current directory belongs to a Git working tree with
   `git rev-parse --show-toplevel`. Resolve its canonical path.
2. Find the primary checkout with `git worktree list --porcelain`. Its path
   must be below `~/git/`; otherwise stop and ask for a source checkout or an
   explicitly approved path. Do not guess a different storage layout.
3. Choose the branch named by the user. If none is named, derive a concise,
   descriptive branch name from the requested work and state it before
   creating the worktree. Validate it with `git check-ref-format --branch`.
4. Derive the relative source path below `~/git/`, then construct the exact
   target path below `~/worktree/` by appending the branch name. Do not shorten,
   flatten, hash, or otherwise change either part of the path.
5. If already inside a linked worktree, check that its path equals the derived
   target and that it is on the intended branch. Continue there only when both
   match. If it is an older worktree at another path, leave it untouched and
   ask before changing location.
6. Inspect `git worktree list --porcelain` before creating anything. If the
   target already exists and is registered, resume it. If the branch is already
   checked out elsewhere, do not force it into another worktree; resume that
   checkout when it matches the required target or ask for a different branch.
7. Create the target's parent directories, then create the worktree from the
   source checkout: use `git worktree add -b <branch> <target>` for a new
   branch, or `git worktree add <target> <branch>` for an existing unoccupied
   branch. Base a new branch on the source checkout's current `HEAD` unless the
   user specifies another base.
8. Change into the target and verify `git rev-parse --show-toplevel`,
   `git branch --show-current`, and `git status --short`. Perform all requested
   edits, tests, and commits from this worktree. Never edit the primary checkout
   as part of this workflow.

## Manage the lifecycle

Treat a worktree as the checkout for one branch for its full lifetime.

1. Create or resume the worktree before editing it.
2. When you learn that its branch changed remotely, was rebased, or received
   review changes, synchronize it before doing more work. From the primary
   checkout, run this Bash helper:

   ```text
   <skill-path>/scripts/worktree-lifecycle.sh sync <branch-name>
   ```

   The command fetches the branch's remote, then fast-forwards only a clean
   worktree. If the worktree has local changes or diverged history, leave it
   intact and report the condition instead of stashing, resetting, rebasing, or
   forcing an update.
3. Confirm the merged branch name from the merge or pull request. From the
   primary checkout, clean up only that branch.

   ```text
   <skill-path>/scripts/worktree-lifecycle.sh cleanup-merged --branch <branch-name> --apply
   ```

   The helper fetches the default remote branch and checks that it contains
   the named branch. It removes the clean mirrored worktree and then deletes
   its local branch. A newly created branch can also be an ancestor of the
   base, so ancestry alone cannot identify which branch merged.
4. When the user abandons an unmerged branch, remove its clean checkout from
   the primary checkout with
   `worktree-lifecycle.sh remove <branch-name>`. Keep the branch unless the
   user explicitly asks to delete it.
5. After a worktree directory was manually removed or a filesystem restore,
   inspect with `git worktree list` and run `git worktree prune` only when the
   stale entries are understood.

For an inventory across locations, [audit all worktrees](worktree-cleanup.md).
Use `worktree-lifecycle.sh cleanup-merged` without `--apply` to preview
only mirrored branches against the locally known base. Confirm the branch
and current merge evidence before applying cleanup. Both cleanup and
explicit removal preserve worktrees with tracked changes, untracked or
ignored files, or unreadable status. Explain each skipped checkout.

## Automate local merge cleanup

When the user asks for automatic cleanup, run
`worktree-lifecycle.sh install-post-merge-hook` from the primary checkout.
The installer also upgrades earlier versions of this hook and refuses to
overwrite a different hook. It needs Bash and Git.

Set `WORKTREE_CLEANUP_BRANCH` for the individual merge or pull, for example
`WORKTREE_CLEANUP_BRANCH=feature/search git pull --ff-only`. The hook checks
that this operation brought the named branch into the current history, then
runs the same guarded cleanup. Without a name it leaves every worktree intact.

Hosted Git providers cannot run a command on this machine when a pull request is
merged remotely. When an agent learns about that merge, it must run the cleanup
step above; the fetch in that command makes remote merges visible locally.

## Bring an open PR up to date with its base

When an open pull request is behind its base and the job is only to catch it
up, update the branch on GitHub first. Most of these need no judgement: GitHub
can do it server-side.

```text
gh pr update-branch <pr> --rebase -R <owner/repo>
```

Drop `--rebase` when that repo updates branches with merge commits. If the
command succeeds, wait for CI and stop. Do not rebase locally, and do not
launch or follow up a cloud agent just to rebase a conflict-free branch. Only
when the command reports a conflict, rebase locally, or hand the conflict to a
coding agent and name the conflicting files.

## Merge only when reviews and checks are green

Before you merge a pull request, complete both checks.

1. Fix every automated review finding, or answer it in the review thread.
   This includes Codex review comments.
2. Confirm that every check on the head commit is green. Read each check.
   Do not treat an aggregate summary job as proof. Include standalone gates
   such as `gate-knockout`.

Land lint and CI rules on the default branch on a best-effort basis.

If a pull request stays red only because a rule is clearly wrong (a known
bad rule, not a real failure), fix the rule in its own reviewed change,
then re-run and revalidate the pull request. Real failures are fixed in
the code.

Merge only after those review findings are closed and `gh pr checks`
(or `gh pr view`) shows every check on the head commit green.
Never use auto-merge (`gh pr merge --auto` or the GitHub auto-merge
button). There is no GitHub Pro, so private repos cannot require checks
and auto-merge would not wait.

## Safety

- Preserve existing worktrees, branches, and uncommitted changes. Do not use
  `--force`, remove a worktree, prune metadata, reset, or clean as setup.
- Do not create a worktree for the primary branch when it is already checked
  out in the primary checkout. Choose a task branch instead.
- Report the branch and absolute worktree path before beginning the requested
  implementation. Cleanup after a known merge is part of this lifecycle; all
  other cleanup requires an explicit user request.
