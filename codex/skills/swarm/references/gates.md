# Acceptance gates

Use these fixed checks in the plan. Bind all project-specific commands, expected results and thresholds at Gate 1. Use the project's actual rules, including coverage, lint and performance budgets, or the user's explicit standard. Never round a near miss into a pass, tighten a budget by preference or lower it to fit a result.

**Binary decisions.** PASS requires evidence for every criterion. One failure, skipped check, missing test, unavailable result or unexplained flake means FAIL. Record the exact command, working directory, revision, exit status and actual output, including failures. For inspections cite paths, lines, diffs or observed actions. Keep raw logs outside the product and link them from one plan line per check. Redact secrets. Name every failed item with observed versus required behavior and what would satisfy it. Only the lead records results. No overrides. If a locked criterion is wrong or impossible, stop and bring the evidence to the user.

**Baseline versus red tests.** Keep new contract checks separately runnable against stubs. At Gate 2 prove each expected failure independently and run the original suite unchanged. At Gate 3 run all existing tests plus the package's checks, including its contracts. Never silence failures with filters, skips or expected failures. Plan the full suite so by each Gate 4 it includes every landed contract and leaves no active failing tests. If later waves need a stub, stage its future red probe separately from the green suite by design at Gate 1. Activate it as a permanent test when its implementation lands. If CI always runs all contracts, schedule their providers together or revisit the split before approval. Baseline failures explain history. They do not excuse a required green run. Resolve blockers within scope or ask the user before proceeding.

## Gate 1 · Plan approval · user or lead on explicit waiver

1. Scope and exclusions are explicit.
2. Each contract is precise enough for both sides to implement without guessing.
3. Each package owns exclusive files including tests, with no shared or overlapping ownership.
4. Each acceptance criterion is testable and mapped to an expected test.
5. Gates 2–5 contain exact commands, inspections, project criteria, thresholds and sources. Resolve missing decisions and obtain approval before spawning.

## Gate 2 · Foundation ready · lead

1. Commit shared types, interfaces, stubs, test setup and contract tests before parallel edits.
2. Run a test for every contract. Observe the intended missing behavior, never a broken harness, import, compile or setup error.
3. Build, lint and type checks all pass.
4. The suite runs and matches the recorded baseline apart from the exact new red probes above. With no previous runner, demonstrate the new runner detects a deliberate failure as well as passing a control.

## Gate 3 · Package acceptance · independent verifier

1. Trace each package criterion to at least one executed passing test. Missing coverage fails even if the feature looks correct.
2. Run and pass every contract check for this package.
3. Run the existing suite and compare with the baseline. Require passing tests with no regressions.
4. Run the build, lint and type checker. All must pass.
5. Measure every applicable project threshold and meet its exact comparator and value.
6. Inspect assertions for normal, error and edge behavior. In a disposable copy of the exact candidate, first prove a selected package test passes. Break a meaningful production behavior, rerun that same test and observe a relevant assertion fail. Report the mutation, command and failure. A compile error, unrelated failure, or a still-green test proves nothing. Check suspect criteria separately so a strong test cannot mask a vacuous one.
7. Compare behavior, types and errors with the frozen contracts exactly. Derive an additional input from each suspicious branch or exception and try it directly. A passing list of examples can miss an invalid special case.
8. Inspect the entire diff against the approved base, including new, deleted and renamed paths. Require exclusive ownership and only the requested behavior.
9. Inspect for stubs, mocks, hard-coded answers, TODOs or other shortcuts replacing required behavior. Disclose all limitations. Disclosure never makes missing behavior pass.

## Gate 4 · Wave integration · lead

1. Every package in this wave passed Gate 3 at the revision being integrated.
2. Full build, lint and type checks pass together.
3. The full suite passes with no baseline regressions.
4. New or extended tests cross this wave's boundaries with real providers and consumers and pass. Exercise interactions with earlier waves too. Mocks here would conceal incompatible assumptions.

## Gate 5 · Release · lead and independent end-to-end verifier

1. Every wave passed Gate 4. Recheck affected gates after any later change.
2. Run the complete suite again on the final revision and require a pass.
3. Lead and fresh verifier each exercise the real feature end to end for every original goal. Record inputs, actions and observed outcomes independently. Probe boundary and error inputs beyond the supplied examples, especially where the entry point converts data. A working component can receive a different value through the real interface.
4. Compare the entire result with approved scope. Nothing extra shipped. Each in-scope item is complete or explicitly deferred with a reason. A deferral cannot waive a required outcome.
5. Every project-specific release condition passes.

## On failure

Return specific findings to the responsible implementer. Require a reproducing regression test that fails before the fix and passes after it. For weak tests, demonstrate the same mutation survived before and fails now. For a failed budget, retain the failing measurement and rerun the same automated check. Repeat the complete independent check on each new candidate. Count at most two fix rounds per package across the run, including integration and release defects. After the second failed fix, halt that package and re-plan the split or specification. A re-plan never resets a gate or silently changes scope. Restore a green integrated base before any new wave.
