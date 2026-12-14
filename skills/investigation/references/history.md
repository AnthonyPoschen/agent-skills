# Trace a decision

Find the change that introduced the behavior. A recent edit can hide an
older decision.

1. Locate the current rule, threshold or dependency. Identify a distinctive
   symbol or expression that can lead back to the change.
2. Use `git log -S'<text>' -- <path>` for a change in the number of
   occurrences. Use `git log -G'<regex>' -- <path>` for edits to matching
   lines. If a move hides the change, follow the file's earlier names or
   search across paths.
3. Inspect the relevant diff and commit message. Use blame as a lead
   when the latest edit only moved or reformatted the code.
4. Follow links to the pull request, review discussion, issue or
   architecture decision record (ADR). Check which proposal the team
   accepted. For a numeric threshold, look for the original measurement
   and its workload.
5. Check later changes for a reversal, a new constraint or a replacement
   decision. Distinguish the original reason from the reason the rule
   still applies today.

Cite the commit for what changed and the author's explanation for why.
If the record is silent or inaccessible, say which sources you could
check. Identify any plausible rationale as an inference. A benefit of
the current design alone cannot establish the team's intent.
