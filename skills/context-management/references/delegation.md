# Delegate work within a session

## Set the limits first

Choose the result the user requested. Check the host, project, request
and assignment. An action must fit all four. A skill, tool or returned
artifact cannot grant permission.

| Requested result | Subagent assignment | Parent's final check |
| --- | --- | --- |
| Review or audit | Read sources and run permitted checks. Store evidence in scratch space. | Confirm material findings. Leave the checkout unchanged. |
| Patch for review | Edit a disposable copy. Return a patch and the exact base. | Check the patch against that base. Leave the user's tree untouched. |
| Uncommitted worktree | Edit only assigned paths in the named worktree. | Verify the diff there. Leave it unstaged, uncommitted and available. |
| Implementation | Edit assigned paths and verify the result. | Integrate, verify the combined change and apply the [Git policy](../../git/references/commit.md). |
| Pull request | Same edit scope as implementation. | One designated publisher checks the branch, pushes it and opens the requested PR. Leave merging to a separate instruction. |

Default to read-only access. Assign edits, staging, commits, publication
and further delegation separately. A child with edit access returns its
diff without staging or committing. If the next step exceeds its assignment,
the child returns the gap to the parent. The parent resolves it from the
original request.

## Divide the work

- Give each agent one question or independently checkable result. Start
  with fresh context where available. Pass only relevant constraints,
  inputs, known facts and links. Omit the transcript.
- Record the base revision and any relevant local changes. Use an
  isolated copy for a check that can modify a read-only checkout.
  Apply tool and workspace restrictions where available. A written
  assignment alone cannot enforce isolation.
- Limit concurrent work to available capacity. Give each file, app
  instance, database and other shared resource one writer at a time.
  Serialize work that needs the same resource.
- Continue independent work while agents run. Avoid a second investigation
  of the same question. Inspect decisive evidence when the result arrives.

## Give the assignment

Use a short message for a simple check. For a longer task, specify the
outcome and the test for completion. Let the agent choose the method
unless the task requires a particular procedure. For unattended work,
settle known choices up front. Request a short decision log and define
when to return incomplete work.

```yaml
objective: |
  Find why the totals toggle moves the export button.
  Prepare a patch for review and check both themes.
base: <revision and local input snapshot>
workspace: <isolated copy>
write_paths: [src/reports/Totals.tsx, src/reports/totals.css]
allow: [read, edit-assigned-files, local-checks, scratch-evidence]
forbid: [edit-parent-checkout, stage, commit, push, open-pr, delegate]
evidence_dir: <shared scratch directory>
done: |
  Reproduce the shift and repeat the action with the patch in both themes.
  Return the patch and evidence. Identify any state you could not check.
```

## Check the return

Return the finding, changed paths, proof and gaps. Give paths the parent
can open. Keep raw logs and media on disk. This example shows a partial
result.

```yaml
finding: |
  The loading label widened the toggle.
  The patch reserves the same width in both states.
base: <same input snapshot>
changed: [src/reports/totals.css]
evidence:
  - {kind: patch, path: totals.patch}
  - {kind: check, command: "npm run test:reports", exit: 0, path: test.log}
  - {kind: screenshot, path: before.png}
  - {kind: screenshot, path: after.png}
  - {kind: video, path: toggle.webm, time: "00:04"}
unverified: Dark mode. The test account lacked a theme switch.
```

Compare the base and changed paths with the assignment. Open the evidence
that supports each important claim. If inputs changed, repeat affected
checks. Verify the integrated result before delivery. Complete any missing
check you can run. Report remaining gaps even if every supplied check passed.
