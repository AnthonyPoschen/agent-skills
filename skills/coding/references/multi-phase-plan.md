# Plan work across phases

Use this guide when several changes depend on each other, share a rollout,
or need separate verification. A small change with one proof needs only
that proof.

## Establish the outcome

Name the user action that must work at the end, the constraint most likely
to break and the check that would reveal it. Confirm the starting state
from the project. Use a small, isolated experiment to settle an uncertain
technical choice when permitted. If the user requests a plan without any
execution, record the check as a first step instead.

## Order the changes

Work backward from the final behavior. Identify which change supplies each
prerequisite, which changes can proceed independently and where they share
files or state. Put the riskiest unresolved assumption early. Keep mutually
dependent edits together when a partial change would break the contract.

For each phase, give the next person enough detail to run it.

- **Depends on** — The earlier result or external condition it needs.
- **Change** — One outcome, the affected repositories or paths and the
  boundary this phase owns.
- **Proof** — A concrete action, its expected result and where to find the
  evidence. Include a baseline and failure threshold for a performance goal.
- **Transition** — What can start next. For a risky rollout, give the stop
  condition and how to recover without losing user data.

For example, to add a field to a shared save format, first prove the
reader accepts both an old save and a new fixture. The writer can then
emit the field. Documentation can proceed once the format is settled.
Before completion, load an old save, save it again and reopen it through
the application. Check that the original data survived.

## Stop or continue

For a plan alone, return the dependency order, checks and unresolved
decisions. Use the requested destination. Leave implementation untouched.

For implementation, carry out the authorized phases. Give
[context-management](../../context-management/SKILL.md) the independent
units, shared resources and evidence locations when dividing work.
[Deliver each verified unit](../SKILL.md#deliver-a-verified-unit).
If new evidence invalidates a dependency, update the remaining plan and
repeat affected checks. Finish with the end-to-end scenario.

For a long run, keep a short record at phase boundaries. Include the
decision, result, evidence path and next dependency. Reuse that record
on resume after checking that the inputs still match.

## Source

Inspired by Poteto’s [multi-phase plan](https://github.com/cursor/plugins/blob/aa9d1dfec8a1e0a24e6cd71fb4f85d8ce66e75cb/pstack/skills/poteto-mode/playbooks/multi-phase-plan.md)
and [decision log](https://github.com/cursor/plugins/blob/aa9d1dfec8a1e0a24e6cd71fb4f85d8ce66e75cb/pstack/skills/show-me-your-work/SKILL.md).
