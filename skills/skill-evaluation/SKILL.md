---
name: skill-evaluation
description: >
  Test whether a skill, prompt or agent instruction changes behavior. Use
  for outcome comparisons and activation checks after a meaningful edit
  or a missed trigger. For creation or revision, start with skill-authoring.
  Skip mechanical wording fixes.
---

# Skill evaluation

Choose one question that can change a decision. A description can select
the right task while the procedure gives a poor result. Test these separately.

## Check discovery

Use realistic requests without naming the skill. Include a common case,
a case that needs the specialist guide, and a similar request that must
skip it. For example, compare “Find out why saves fail” with “Fix failed
saves”. Keep the same project context.

Record the expected route first. Observe what loaded and when, including
unnecessary guides. Distinguish an advertised skill from an opened one.
If the host hides activation, report that gap. Selecting from a list tests
the descriptions. Explicitly supplying a skill tests its instructions.

## Compare outcomes

1. Pick real tasks and inputs. Decide what result warrants the change,
   what regressions rule it out and which runs are invalid before you start.
   For a costly comparison, pilot the baseline first. If both versions
   can pass without the skill, choose a more discriminating task.
2. Compare the proposed change with the current version or no skill.
   Hold the task, model, tools, permissions, budget and starting state
   constant within each pair. For a bundled change, remove one disputed
   instruction at a time when that could change the decision.
3. Give each run an isolated copy and a natural request. Keep grading
   criteria, other outputs and variant names out of its context. Use
   [context-management](../context-management/SKILL.md) for independent
   assignments. Repeat matched runs when variation could reverse the result.
4. Inspect the resulting behavior and artifacts. Use direct checks first.
   A check that rewards repeating the instructions tells you little.
   Compare scope, correctness, unnecessary work and cost.
5. Check available evidence from the authorized runs for missed instructions
   and access to other variants. Keep missed activations in the overall
   result. Report contaminated or excluded runs and the reason.

## Judge subjective differences

Write a short rubric before running the comparison. For a release note,
check factual accuracy, the action readers need to take and what they can
safely ignore. Hide the author, model, run names and branch names. Give
the reviewer the same task and evidence for each output.

For a close choice, reverse the order in a fresh review. Treat a winner
that flips with order as a tie. Check whether extra length improved the
answer. Show anonymized examples when the decision needs human judgment.

## Decide

Report the question, baseline, checks, outcomes, variation and limits.
Keep, revise or remove the change, or identify the missing evidence.
Call a result inside the observed spread inconclusive. A single successful
trial can demonstrate a capability. It cannot establish a reliable gain.

Keep raw runs in scratch space. Save a prompt and rubric in the project
only when they protect a recurring failure.

## Source

Adapted from Poteto’s [evaluation playbook](https://github.com/cursor/plugins/blob/aa9d1dfec8a1e0a24e6cd71fb4f85d8ce66e75cb/pstack/skills/poteto-mode/playbooks/eval.md).
