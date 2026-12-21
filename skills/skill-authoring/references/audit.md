# Audit agent instructions

Work within the requested files. For a review, recommend edits and give
the evidence for each. Apply edits only when requested.

1. Trace a recent task from its prompt to the first decision the text
   could change. Separate rules the agent always sees from guides it opens
   for one task. Identify the source of each constraint.
2. For repeated facts, point to their authoritative source. Keep an example
   if it helps the agent find the right action before a check fails.
   For duplicate procedures, keep one owner and test the routes to it.
3. Give [encode-lessons](../../encode-lessons/SKILL.md) the specific
   failure, existing checks and a valid case. Review enforcement and
   discoverability separately. Verify any replacement on both cases
   before dropping guidance.
4. For disputed instructions, give [skill-evaluation](../../skill-evaluation/SKILL.md)
   the current version and a copy without the disputed passage. Compare
   the task that needs it and a nearby task that must stay unaffected.
   If several rules interact, try a smaller set before attributing the
   result to one rule.

Recommend retention, relocation, replacement or removal for each material
finding. Preserve authority limits, safety requirements and user preferences.
A shorter file, a passing test or a run that never opened a guide cannot
establish that an instruction is redundant.

Inspired by Poteto’s [no-prose skill](https://github.com/cursor/plugins/blob/aa9d1dfec8a1e0a24e6cd71fb4f85d8ce66e75cb/pstack/skills/no-prose/SKILL.md).
