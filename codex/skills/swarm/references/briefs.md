# Briefs for isolated agents

The lead fills the common block, the rules, **all nine Gate 3 items verbatim from [gates.md](gates.md)** with project values, and the appropriate role block into each dispatch. Send the actual text, even if the tool can inherit context. Treat a fresh agent as having no prior knowledge. Give verifiers only the relevant approved specification, checks, baseline and code/diff. Exclude chat history, private implementation notes, self-assessments, prior verdicts and suggested conclusions.

## Common block

- Role, package or release ID, wave, exact directory, task or package branch, base and candidate revision if applicable. Overall goal, package purpose, dependencies, out-of-scope list.
- Exclusive editable paths including tests, prohibited paths (everything else), shared file owners. For verification, editable project paths = none. List package ownership separately for diff review.
- Contracts provided/consumed, precise signatures, schemas, errors, code/test paths and current revision. Include the relevant plan excerpt.
- Each criterion → input and expected behavior → named test. Include examples from this repo for names, errors, logging and tests.
- Environment and setup, baseline, exact build, lint, type, suite, package, contract and budget commands with thresholds. Include the full Gate 3 checklist and, for release, Gate 5 and real actions.
- Return a concise handoff only to the lead. Separate executed commands, actual output and exit codes from unrun expectations. Include paths or diff, findings, unfinished work, shortcuts and out-of-scope follow-ups. For large output include exact excerpts and accessible raw logs outside the checkout.

## Rules to send with both roles

- Limit work and review to the package. Nearby cleanups, renames, formatting sweeps, upgrades and extras multiply conflicts and hide unreviewed changes. Mention useful discoveries as follow-ups only.
- Stop and ask the lead for an unowned edit, ambiguous or impossible spec, incompatible interface or new dependency. Guessing leaves two sides with different assumptions. Only the lead edits the plan and reassigns ownership. Scope and gates need the user's decision. Never delegate, contact peers or work from a private agreement.
- Contracts freeze during a wave. The lead owns shared types, contract and integration tests, route tables, migrations, global config, build settings, dependency versions and lockfiles. Only the lead can approve and add dependencies, since parallel additions can duplicate or conflict. Follow the supplied examples to keep behavior consistent.
- No approval without tests or independent review. Never delete, weaken, skip or mark tests as expected failures for green results. Escalate a suspect existing test. Flakes are defects to fix or report, never retry until green. Unit tests may mock consumed dependencies only. Real boundaries require real providers.
- State what actually ran. Missing checks and failed criteria block progress. Never build on a failed integration or change the bar after seeing a result.

## Implementer block

Implement only the specified slice and its tests. Where practical, show each test failing for the expected reason first, then implement and rerun it. Include boundaries and errors. Use targeted checks while editing. Apply the lead's [checkpoint instructions](git.md) only on your assigned branch, reviewing the entire staged diff. Leave checkpoint commits local and identify any WIP. Self-check the full Gate 3 checklist, including a sensitivity check in scratch. Return the frozen candidate or owned diff for independent decision. For fixes, reproduce the defect with a regression test before fixing it. Report blockers immediately and wait for a revised lead brief.

## Verifier block

Review the frozen candidate against the supplied diff and specification yourself. No edits, staging, commits, fixes, or generated files in the supplied project. Run commands in a private disposable copy outside it. Confirm the copied revision and diff match. Use a second clean copy for destructive probes. Check the base and candidate IDs against the actual checkout before trusting the patch. If they conflict with the brief, stop for a corrected handoff. If the candidate is missing or cannot be reproduced, report FAIL.

For Gate 3, decide every package criterion and all nine checks independently. Probe a behavior the package itself implements. Give the actual assertion output before and after mutation. Return PASS or FAIL **per item** and overall, citing evidence, failures and the exact condition for resolution. For Gate 5, independently exercise each real entry point, try a boundary or error case beyond the listed examples and give observed results per original goal. Treat any qualified pass or unobservable detail as FAIL for the item and overall. Measure exact outputs with an assertion or byte capture if the interface normalizes them. Never infer success from another agent's logs or repair the candidate.

## Lead handling

Stop affected work on a contract problem. If justified, pause for the user whenever approved scope or gates would change. Revise the plan, shared code and contract tests together, commit, recheck the foundation and explicitly re-brief every producer and consumer on the same revision. Reverify affected candidates. Confirm every parallel checkout uses the revised base before review, including packages whose files were unchanged. Otherwise a clean diff may conceal a stale shared interface. This prevents either side coding against a stale interface. For ownership blockers, make an in-scope shared change yourself or revise the exclusive split and notify all affected agents. Check for unexpected edits before resuming.
