---
name: context-management
description: >
  Use before large reads, independent investigations, substantial reviews,
  isolated edits or parallel checks. Decide what to extract, script or
  delegate. Define subagent scope, authority, evidence and parent review.
  For a transfer to another session, use handoff.
---

# Context Management

Before a large read or new phase, identify the question that changes the
next decision. Choose the smallest check that can answer it.

## Choose who does the work

1. Use a command for a deterministic answer. Keep small reads and tightly
   coupled decisions local. For repeated checks, use `scripted-verification`.
2. When permitted, delegate separable investigations, substantial reviews
   and isolated edits to fresh subagents. Use the
   [delegation guide](references/delegation.md) to assign authority,
   bound parallel work and check the evidence.
3. If delegation is unavailable or prohibited, work in short local phases.
   Keep the same limits on edits and delivery.

Default to read-only assignments. The parent checks the evidence and owns
integration and delivery unless it explicitly assigns a permitted action.

## Read with a question

Search or filter large files, logs, diffs and results. Open only the
section, fields or screenshots the decision needs. Read further when
the evidence cannot resolve the question. Avoid repeated reads of
unchanged material.

For build, test and `git show` output, follow the coding quiet-output
rule. Print the verdict and log path. Open only the relevant error.

## Load instructions progressively

Keep rules used on nearly every invocation in the active skill. Keep variants,
language details, and rare procedures in directly linked references. Load one
reference at the decision it supports.

## Keep a compact working record

Before a broad new phase or when context gets crowded, preserve what the
next step needs.

- The goal and constraints.
- Decisions and their reasons.
- Evidence and its location.
- Open questions, risks and the next action.

Keep raw output on disk. Quote a transcript only when its exact wording
matters.

## Transfer to another session

Use [handoff](../handoff/SKILL.md) when another session takes over the
task. A subagent that returns to this parent needs only its assignment.

## Sources

- [Pstack guard the context window](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-guard-the-context-window/SKILL.md)
- [Pstack poteto-help prompting](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-help/references/prompting.md)
- [OpenAI skill authoring guidance](https://github.com/openai/skills/blob/main/skills/.system/skill-creator/SKILL.md)
