#!/usr/bin/env bash
set -euo pipefail
helper="$(cd "$(dirname "$0")/.." && pwd)/skills/git/scripts/worktree-lifecycle.sh"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
unset GIT_DIR GIT_WORK_TREE GIT_COMMON_DIR GIT_INDEX_FILE WORKTREE_CLEANUP_BRANCH
export HOME="$tmp" GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_NOSYSTEM=1
primary="$HOME/git/example/app"
trees="$HOME/worktree/example/app"
git init -q -b main "$primary"
cd "$primary"
git config user.name test
git config user.email test@example.org
printf '.env\n' > .gitignore
git add .gitignore
git commit -qm initial

git worktree add -qb feature/done "$trees/feature/done"
git -C "$trees/feature/done" commit -qm feature --allow-empty
git merge -q --ff-only feature/done
git worktree add -qb next "$trees/next"
git worktree add -qb local "$trees/local"
printf 'keep\n' > "$trees/local/.env"

cleanup() { "$helper" cleanup-merged --base main "$@"; }
if cleanup --apply; then
  echo "Unscoped cleanup must refuse to apply" >&2
  exit 1
fi
git worktree lock "$trees/next"
preview=$(cleanup)
if [[ $preview == *"Cleanup candidate next "* || $preview != *"Cleanup candidate feature/done "* ]]; then
  echo "Preview failed to distinguish locked and unlocked branches" >&2
  exit 1
fi
git worktree unlock "$trees/next"
cleanup --branch feature/done
test -d "$trees/feature/done"
cleanup --apply --branch feature/done
test ! -d "$trees/feature/done"
if git show-ref --verify --quiet refs/heads/feature/done; then exit 1; fi
git -C "$trees/next" status --short
git show-ref --verify --quiet refs/heads/next

cleanup --apply --branch local
if "$helper" remove local; then
  echo "Explicit removal discarded ignored files" >&2
  exit 1
fi
grep -qx keep "$trees/local/.env"
git show-ref --verify --quiet refs/heads/local

git -C "$trees/next" commit -qm unmerged --allow-empty
cleanup --apply --branch next
test -d "$trees/next"
git remote add origin "$primary"
git fetch -q origin
git remote set-head origin main
git update-ref refs/remotes/origin/stale main
"$helper" cleanup-merged
if ! git show-ref --verify --quiet refs/remotes/origin/stale; then
  echo "Preview pruned a remote-tracking ref" >&2
  exit 1
fi
"$helper" install-post-merge-hook
git worktree add -qb other "$trees/other"
git -C "$trees/other" commit -qm other --allow-empty
git merge -q --ff-only other
test -d "$trees/other"
WORKTREE_CLEANUP_BRANCH=next git merge -q --no-edit next
test ! -d "$trees/next"
test -d "$trees/other"
grep -qx keep "$trees/local/.env"
echo "worktree-cleanup-test: ok"
