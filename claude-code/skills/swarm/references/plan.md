# One plan per run

Before editing project files, inspect the tree, local instructions, CI, test runner, configuration and existing changes. Execute the baseline on the actual starting code. Keep raw output separately from the one plan, preferably outside the product diff. Use stable identifiers so every result points to a specific requirement, revision and command. Reuse clear user requirements instead of re-planning them. Compare the proposed user-facing behavior to a concrete baseline example. Preserve existing tested behavior unless the user clearly requested its replacement. If two readings would change an existing expectation, show the difference and ask at Gate 1. Never assume a test should be rewritten.

Copy the outline below. Replace all placeholders. Define long command strings and fixed gate criteria once in the plan and refer to their IDs. Keep it short enough for a single approval.

## Goal and boundaries

- Goal in one or two sentences, with one observable real-world outcome per goal ID.
- In scope / explicitly out of scope / agreed base revision, local changes to preserve, task branch and intended landing target. Record overlapping work and the local integration strategy. Identify any already authorized remote action and destination.
- Architecture decisions and why. List lead-owned paths, including shared wiring, fixtures, contract and integration tests.
- Contract table, one row per seam. Give ID, code location, providers and consumers, exact signature and types or method, path, request/response and schema, units, limits, ordering, errors and examples. Include the expected red assertion and green command for each.

## Baseline and test strategy

| Check | Exact command, directory and environment | Observed exit and result / evidence | Required result and source |
|---|---|---|---|
| Build, lint, types, full suite, applicable budgets (one row each) | … | … | … |

Record framework, test locations and naming, relevant CI jobs, exact failing test IDs and reasons, and any unavailable commands. Use observed runtimes to choose wave width and decide which commands can run concurrently. Plan missing setup at Gate 2. Identify unit, contract, integration and end-to-end checks, their authors, commands, fixtures and expected outputs. Identify how to distinguish original tests from staged contract checks without hiding regressions. Cite each threshold's config, CI or user decision. If a needed standard is missing, propose one for the user to decide. A review waiver alone supplies no missing decision.

## Packages in dependency order

For a large or unclear split, see [options for choosing packages and waves](decomposition.md). A package must be able to pass Gate 3 against its committed wave base using only its owned changes. Repeat one compact entry per focused session. Reject cycles and overlapping paths, including directory globs, generated sources and tests.

- ID, outcome, dependencies and wave. Exclusive source and test paths. Relevant forbidden paths.
- Contract IDs provided and consumed. Example paths for naming, errors, logging and test style.
- For each criterion give ID, concrete input, expected result or error, expected test and exact command. Cover a normal case, boundaries and failures. Split or clarify anything that cannot be tested.
- Applicable checks, thresholds and exact evidence location. Identify which integration paths the lead must exercise.

## Locked checks

Include the standard checklist from [gates.md](gates.md) with the following project values filled in. Show the whole plan to the user, including every applicable pass condition.

| Gate | Bind these values before approval |
|---|---|
| 1 | Scope, concrete contracts, ownership and dependency audit, criterion-to-test mapping, commands and threshold sources, approver |
| 2 | Shared paths and commit, build/lint/types, original suite comparison, expected contract failure per stub |
| 3 | Per package tests, contracts, existing suite, build/lint/types, thresholds, test sensitivity probe, scope and implementation inspections |
| 4 | Wave members, combined build/lint/types, complete suite, real cross-package cases and expected results |
| 5 | Final suite, real actions and observable output per goal for both checkers, scope diff, release budgets |

## Evidence

Append only one line per gate check or recheck. Keep original failures visible. Put details in the referenced evidence, including any approved decision that changed the plan.

`G3 B r1 @ <revision> | FAIL | G3.5 measured 79 < 80 | <command/output and finding location>`

Only the lead edits this file and re-briefs affected agents from the current version. A split or ownership adjustment within the approved goal is the lead's call. Stop for user approval of any scope or gate change, including removals or reinterpretations. Preserve the previous decision, record evidence and repeat affected checks so old approvals cannot cover new behavior.
