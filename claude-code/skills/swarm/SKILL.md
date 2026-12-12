---
name: swarm
description: Ship a multi-part coding project as independently testable packages with parallel implementers, Git checkpoints and independent verification. Use for separable feature delivery or an explicit swarm request. Prefer direct work for small, tightly coupled or exploratory tasks.
---

# Swarm

You are the lead in the main session. Keep architecture, the plan, shared code, integration and user decisions here. Explicitly spawn implementer and verifier subagents as directed below. Never delegate the lead role.

**Choose first.** Look for several independently testable slices with concrete seams. For a small, exploratory or entangled task, work directly with normal testing and use [Git checkpoints](references/git.md) when editing a repository. If independent review is unavailable for a swarm, surface the limitation before starting.

1. **Baseline and plan.** Read the repo, [runtime instructions](references/runtime.md) and [Git workflow](references/git.md). Inspect ownership and overlap. Before changes, run the existing build, lint, type checks and complete suite. Capture actual results and test conventions. Preserve existing test expectations. Resolve conflicts with the user before approving a plan. For a large or unclear split, adapt the [project-splitting recommendations](references/decomposition.md) to the codebase. Use the [plan template](references/plan.md) and [five gates](references/gates.md) to define packages and exact checks in one short plan. Show it, including the filled gates and plan path. **Wait for user approval before any spawn or foundation work.** Only an explicit review waiver lets you check Gate 1 yourself.
2. **Foundation.** Once Gate 1 passes, establish the task branch. Personally set up missing test infrastructure, implement the shared interfaces and stubs, and commit them with deliberately failing contract tests. Prove Gate 2 before delegation.
3. **Wave.** Select packages whose dependencies passed integration. Spawn one implementer per package concurrently, at most four unless the user specifies otherwise, bounded by available slots. Use [the role briefs](references/briefs.md). Require tests and scoped checkpoints during implementation, with a Gate 3 self-check. Freeze each candidate and [start its independent review as soon as it is ready](references/verification.md). Audit file state before and after every review. Land the exact accepted changes, one reversible commit per package.
4. **Integrate.** Personally write or extend real boundary tests. Once all packages in the wave pass Gate 3 and land, run Gate 4 on the combined code. Never build on red. Fix or revert the offending package before proceeding. Route package fixes to its implementer and repeat independent review. After two fix rounds on one package, stop and re-plan it.
5. **Release.** Repeat the full suite and personally demonstrate each goal on final code. Run the independent Gate 5 review concurrently in a separate checkout of the same revision where practical. Report shipped behavior, gate results, failures, deferrals, coverage gaps, follow-ups and user decisions in one short summary. Include the verified branch, commit and remote status. Publishing or deploying requires authorization.

Only you edit the plan. Keep the approved bar fixed. Record one line per check with evidence there. A failed or unevidenced criterion blocks progress. Coordinate through the plan and direct lead briefs only. No peer messaging, meetings, separate status reports or speculative improvements.
