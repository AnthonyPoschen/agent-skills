---
name: git
description: >
  Git commits, worktrees, and releases. Use when the user asks to commit,
  split work into commits, write a commit message, stage files or open a PR.
  Also use at each independently verified change, even without an explicit
  commit request (git-commit-workflow). Use when the
  user asks to work in a worktree, isolate a change on a branch, clone or fork
  a repo, audit old worktrees or clean up merged worktrees, or says "make
  sure its in a worktree" or "in a new worktree / branch" (git-worktree).
  Use when an open pull request needs to catch up with its base, when
  merging a pull request, or when CI stays red because a lint or CI rule
  looks wrong. Use when preparing, publishing, or correcting a release,
  changelog, release notes, version, or tag (release).
---

# Git

Commits, worktrees, and releases happen together, so they share one skill.
Load only the reference for the current step.

Do not paste a full `git show` or `git diff` of a large file into the chat.
Use a line range, `rg`, or a path-scoped diff, and follow the coding
quiet-output rule.

## Routing

- For a verified change, staging, commits, commit messages or a PR, check
  [delivery authority and commit boundaries](./references/commit.md)
  before changing the index.
- For "which worktrees can go?", disk usage or cleanup across branches,
  start with the [read-only audit](./references/worktree-cleanup.md).
  For one known merged branch, use the lifecycle guide below.
- Cloning or forking a repo, creating, syncing, or retiring a worktree, or
  isolating a change on a branch, or bringing an open pull request up to
  date with its base, or merging a pull request: read
  [worktree](./references/worktree.md).
  Its lifecycle script is `<skill-path>/scripts/worktree-lifecycle.sh`.
  Clone into `~/git/<provider>/<user>/<repo>`; do not
  `gh repo fork --clone` into the current directory.
  Before merging a pull request, fix or explicitly answer every automated
  review finding, including Codex review comments. Confirm that every check
  on the head commit is green, including standalone gates such as
  `gate-knockout`. Do not treat an aggregate summary job as proof.
- Changelogs, release notes, version selection, tags, or publishing: read
  [release](./references/release.md). It loads
  [CalVer](./references/calver.md) when needed.

A release usually ends with a commit and a tag. Follow the release reference
for what to record, then the commit reference for how to commit it.
