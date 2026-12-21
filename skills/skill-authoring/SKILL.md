---
name: skill-authoring
description: >
  Create, improve or consolidate agent skills and their routing. Use when
  capturing a recurring workflow, editing SKILL.md or auditing agent
  instructions for duplication. For evaluation alone use skill-evaluation.
---

# Skill authoring

Start with a request someone actually makes. Identify the decision the
agent misses, the evidence available at that point and the result a
caller can check. Preserve the requested delivery state. A review ends
with findings.

## Choose where the change belongs

- Find the instruction that already owns this decision. If the agent never
  reached it, fix the description or the link that leads there. A missed
  instruction rarely needs a second copy.
- Keep a common decision in the owning skill. Put a specialized procedure
  in a directly linked guide. Create a skill when the task needs independent
  discovery or several workflows need the same expertise.
- Reuse an existing command for repeatable checks. Bundle a script when
  the operation is fragile or costly to repeat. State its inputs, outputs,
  failure behavior and evidence location.
- For a broad cleanup of skills, rules or agent instructions, use
  [audit guidance](references/audit.md). Skip the audit for a focused edit.

Check the source behind links and the project's installation rules before
editing. Respect installed dependencies and manual-only policies. Work on
the maintained source. If that source is outside scope, describe the gap.

## Write the smallest useful workflow

1. Follow the target project's layout. In `SKILL.md` frontmatter, match
   `name` to the skill directory. Use `description` to state what the
   skill does and which ordinary requests select it. Add an exclusion
   when a nearby task could activate the wrong skill.
2. Keep the common path usable from the main file. Link each guide where
   its decision occurs. Put optional details there.
3. At a handoff, state when to use the other skill, what evidence to pass,
   and what decision comes back. Keep the procedure with its owner.
   For example, give `test-audit` the contract, failure and existing
   coverage. It decides whether to add, extend or skip a test.
4. End at the requested outcome. A workflow cannot authorize a push,
   deletion or other action outside the task.

## Check a fresh use

Follow the project's link and validation steps. Exercise scripts on real
inputs, including a failed check. Try an ordinary request and a specialist
one without naming the skill. Confirm that only the latter needs the guide.
For a handoff, try a near miss that must skip it.

Use [skill-evaluation](../skill-evaluation/SKILL.md) for new skills,
meaningful changes or uncertain activation. Pass the original request,
a comparison case and the observable outcome. Report what worked,
what changed and what remains untested.

## Source

Inspired by Poteto’s [skill authoring playbook](https://github.com/cursor/plugins/blob/aa9d1dfec8a1e0a24e6cd71fb4f85d8ce66e75cb/pstack/skills/poteto-mode/playbooks/authoring-a-skill.md).
