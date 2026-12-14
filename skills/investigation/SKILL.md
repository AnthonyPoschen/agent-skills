---
name: investigation
description: >
  Investigate project behavior and decisions without changes. Use for
  “how does this work?”, “why was this chosen?”, “are we sure?” and
  “have a look, thoughts?”. Reframe a problem, recommend an option,
  interpret a saved trace or profile, or diagnose a live symptom.
  Use coding for a diff review or a fix and performance for optimization.
---

# Investigate a question

Start with the user's example and the project evidence. Resolve ambiguity
from context when possible. If two interpretations change the goal and
the evidence cannot distinguish them, ask which one matters.

Keep the investigation read-only. A request for an opinion or diagnosis
gives no authority to change files, alter a running system or open a pull
request.

## Choose the evidence

Follow the question that the user needs to resolve.

- **How does it work?** Follow one concrete input from its entry point
  through the decisive branch to the observable result. Check which
  configuration selects that path. Distinguish what the code permits
  from what a particular run did.
- **Why this choice?** Use the [decision history guide](references/history.md)
  to find the original rationale and later changes.
- **Are we sure?** State the claim precisely. Look for a counterexample
  in the actual caller, configuration or boundary case. For example,
  check for overrides before you call a default a guarantee. Correct
  a false premise before you answer the rest.
- **What do you recommend?** Compare plausible choices against the same
  project constraint. Recommend one and explain its main cost. Name the
  evidence that could change your advice.
- **How can we reframe this?** If several problems fit, identify the
  observation that distinguishes them. Start with project terms. Borrow
  a term only if it clarifies the decision. Verify its use in a primary
  source and cite that source. Map the term to the user's example.
  Explain where the analogy breaks. Restate the problem in plain language.
- **What happened?** For a saved trace or profile, [analyze the capture](references/forensics.md#analyze-a-saved-capture).
  For a current symptom, [diagnose the live problem](references/forensics.md#diagnose-a-live-problem).

## Deliver the answer

Lead with your judgment. Cite the relevant file and symbol, decision or
observation beside each key claim. Separate confirmed facts from inference.
If the evidence leaves a material gap, identify the smallest check that
could close it.

For an investigation alone, stop there. Continue only with requested work.

- Give `coding` the symptom, cause and evidence to implement and verify a fix.
- Give `performance` the workload and measurements to verify an optimization.
- Give `domain-modeling` the agreed terms and examples to update the project vocabulary.

## Source

Adapted from Poteto's [pstack skills](https://github.com/cursor/plugins/tree/aa9d1dfec8a1e0a24e6cd71fb4f85d8ce66e75cb/pstack/skills)
on investigation, why, reframe, runtime forensics and trace forensics.
