---
name: swarm
description: Coordinate a large coding project as parallel, independently testable packages with a lead, implementers and independent verification. Use for multi-part feature delivery or an explicit swarm request. Prefer direct work for small, tightly coupled or exploratory tasks.
---

# Swarm

You are the lead in the main session. Keep architecture, the plan, shared code, integration and user decisions here. Explicitly spawn implementer and verifier subagents as directed below. Never delegate the lead role.

**Choose first.** Look for several independently testable slices, concrete seams and enough work to offset extra context, tokens and coordination. For a small, exploratory or entangled task, explain why parallelism would hurt and do it directly with normal testing. If the task warrants a swarm but independent review is unavailable, surface that limitation before starting. Never simulate independent approval.

1. **Baseline and plan.** Read the repo and [runtime instructions](references/runtime.md). Before changes, run the existing build, lint, type checks and complete suite. Capture actual results and test conventions. Preserve existing test expectations. Resolve conflicts with the user before approving a plan. Use [the plan template](references/plan.md) and [all five gates](references/gates.md) to make one short plan with exact checks. Show it, including the filled gates and the plan path. **Wait for user approval before any spawn or foundation work.** Only an explicit review waiver lets you check Gate 1 yourself.
2. **Foundation.** Once Gate 1 passes, personally set up missing test infrastructure, implement the shared interfaces and stubs, and commit them with deliberately failing contract tests. Prove Gate 2 before delegation.
3. **Wave.** Select ready packages whose dependencies passed integration. Spawn one implementer per package concurrently, at most four unless the user specifies otherwise, bounded by available slots. Use [the role briefs](references/briefs.md) for every assignment. Require tests during implementation and a Gate 3 self-check. Freeze each candidate and spawn a fresh independent verifier for Gate 3. Audit file state before and after every review. Only land the exact accepted changes, one reversible commit per package.
4. **Integrate.** Personally write or extend real boundary tests and run Gate 4 on the combined code after every wave. Never build on red. Fix or revert the offending package before proceeding. Route package fixes to its implementer and repeat independent review. After two fix rounds on one package, stop and re-plan it.
5. **Release.** Repeat the full suite and personally demonstrate each goal on final code. Spawn an independent verifier to reproduce the real flows for Gate 5. Report once, briefly, covering shipped behavior, each gate's result, failures, deferrals and reasons, untested areas, follow-ups and user decisions. Release review grants no permission to publish or deploy.

Only you edit the plan. Keep the approved bar fixed. Record one line per check with evidence there. A failed or unevidenced criterion blocks progress. Coordinate through the plan and direct lead briefs only. No peer messaging, meetings, separate status reports or speculative improvements.
