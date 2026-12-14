# Review old worktrees

Start from the requested repository. For a question about space or old
checkouts, stop with the inventory and recommendation. A cleanup request
does not include other repositories, caches or branches by default.

## Inventory the registered paths

Run the [audit script](../scripts/worktree-audit.py) from any checkout of
the repository. It needs Python 3.9+, Git with null-delimited worktree
output and `du`.

```sh
python3 <skill-path>/scripts/worktree-audit.py
python3 <skill-path>/scripts/worktree-audit.py --base origin/release
```

The command uses local data. It skips the primary checkout and prints one
JSON object per linked registration. An empty result means no linked
registrations if the command succeeded. A nonzero exit invalidates the
inventory. An exit of zero can include worktrees on hold.

- Check `base` and `base_head`. Default precedence is the cached
  `origin/HEAD`, local `main`, then local `master`. Specify the actual
  target with `--base`. An unresolved explicit base stays unknown.
- Rank by `size_kib` to find large checkouts. Shared files can make this
  estimate differ from the space a removal frees. `commit_age_days`
  measures the age of HEAD. A new checkout can point to an old commit.
- `tracked`, `untracked` and `ignored` count Git status entries.
  A directory can count as one entry. A null value means unknown.
  `unique_commits` counts commits outside the base history. Shallow
  history can prevent that check. The audit disables external clean
  filters. If Git requires one for status, keep the checkout on hold.
- Keep every `hold` and report its reasons. A `review` row still needs
  evidence of a completed merge and an idle checkout.

## Confirm ownership and use

Check the actual pull request, target branch and head when available.
A new branch can already be an ancestor of the base. A squash merge can
leave the original commits outside it. Check for later changes. Neither
a closed pull request nor a missing remote branch establishes a merge.

Look for active sessions, jobs and locks within the authorized project.
Check with the owner when activity is uncertain. Leave unique commits,
unknown status, local files and detached work in place. Explain what
would resolve each uncertainty. Never treat an ignored file as disposable.

## Apply authorized cleanup

For each confirmed branch, recheck the path, branch, HEAD and local
state. Use the [worktree lifecycle](worktree.md#manage-the-lifecycle)
for that branch only. Its merged cleanup also deletes the local branch.
If the request requires keeping the branch, use the checkout-only
operation. Do not force removal or bypass a refusal.

Run the inventory again. Confirm what remains. For a space request,
compare free space on the affected filesystem before and after cleanup.

## Source

Inspired by Poteto’s [worktree cleanup playbook](https://github.com/cursor/plugins/blob/aa9d1dfec8a1e0a24e6cd71fb4f85d8ce66e75cb/pstack/skills/poteto-mode/playbooks/worktree-cleanup.md).
