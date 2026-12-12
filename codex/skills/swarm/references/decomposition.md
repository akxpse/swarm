# Ways to split a large project

These are planning recommendations. Pick the ideas that fit the codebase and the outcome. If the repository already has clean boundaries and tests, start there. A useful target is work one implementer can finish, test and hand off in one focused session. The [acceptance gates](gates.md) still govern each candidate.

## Look for boundaries in the current code

- **Start with what must work.** When the relevant code is unclear, trace an existing request, command or job from its entry point through state changes, side effects and tests. Follow the affected paths and callers, including relevant CI checks. This usually reveals shared edits sooner than mapping the whole repository.
- **Reuse good boundaries.** A slice that owns the code and tests for one outcome is a useful starting point. A provider, adapter or pure transform may fit better when a real consumer contract gives it a clear acceptance test. A layer split such as frontend versus backend is a candidate when both halves can meet their criteria independently at their review base.
- **Look for hidden coupling.** Draft exact source, test and generated paths. Identify what each package needs first. Distinguish a dependency on actual behavior from a shared interface the lead can commit in the foundation. Overlapping paths, transitive dependencies, test databases and build outputs can all limit parallelism. Keep shared routing, schemas, migrations, build settings and lockfiles with the lead. Isolate resources when practical.

## Consider which work can run together

Before placing two packages in the same wave, ask whether each can pass Gate 3 from the committed wave base with only its own diff. Change the split if a candidate needs a sibling's unmerged code or would pass only with a weaker test or a test double standing in for required real behavior. Existing full-suite checks count even if the packages touch different directories.

| What you find | An approach to consider |
| --- | --- |
| Both packages need the same stable interface, and their required tests can run with only the foundation and their own changes. | Parallel work may pay off once the lead freezes the interface and contract tests. |
| One package needs the other's working implementation for a required test or runtime behavior. | Try a provider-first wave if it can pass independently. Start the consumer after that wave passes Gate 4. A single package may be simpler for a small change. |
| Two packages repeatedly need to change the same paths, or each needs the other's implementation first. | A single package is often the cheapest option. Where a useful seam already exists, consider having the lead establish it in the foundation and checking the split again. |
| The behavior or interface is still being discovered. | Lead-owned investigation usually helps. If a prototype needs edits before planning can finish, treat it as exploratory work and make changes only if authorized. |

When several waves are possible, start with what unblocks the next useful outcome. Roughly estimate the longest chain of implementation, review and integration work. That chain often benefits from starting early. Fill spare slots when the existing test capacity and verifier can keep up. Fewer packages may finish sooner if they share expensive setup, face a saturated review queue or need frequent coordination. See [verification scheduling](verification.md) for ways to overlap checks once a candidate freezes.

## Keep the plan small

Record each package once in the [existing plan](plan.md). Include its outcome, exclusive paths, dependencies, contract, acceptance tests, and wave. Link to an existing schema, CI command or test by path when it already states the rule precisely. Expand only the relevant package into its brief when dispatching or reviewing it.

Plan the work covered by the current approval. For a program with several releases, name the next independently useful outcome and put prospective work outside the current scope. Fill in the ownership, criteria and tests for every package you submit for Gate 1. Avoid a separate roadmap, status tracker or design document for the same decisions. If a split stops working, revise the affected rows and re-brief only the affected agents. Any change to approved scope or gates still needs user approval.

## Example · One way to add an order CSV download

The app has a working order list and authorization helper. The new download must include only the caller's account and produce correct CSV across page boundaries. Preserve the existing list and keep new output formats out of scope.

The lead owns the export row shape, cursor and error contract, routing, and cross-package tests. Freeze those shared pieces before parallel work. In the real plan, point to the actual contract, fixtures, and commands.

| Wave | Package and exclusive files | Observable check |
| --- | --- | --- |
| 1 | Read export rows in `orders/export_source.ts` and `orders/export_source.test.ts`. | A two-account fixture returns only the authorized account's orders. Following the cursor returns each order once. |
| 1 | Encode export rows in `exports/order_csv.ts` and `exports/order_csv.test.ts`. | Inputs with commas, quotes and line breaks produce the expected bytes. Successive pages produce one header. |
| 2 | Serve the download in `http/order_export.ts` and `http/order_export.test.ts`. | The real authenticated download returns the correct file across pages. Another account's rows are absent. |

Wave 1 can review the reader against the test database and the encoder against contract-shaped rows. At Gate 4 the lead passes real reader output through the encoder across a page boundary. The download package then works against both real, landed implementations. If the existing full suite already requires the final download on each candidate, change the split or delivery sequence before approval. Putting the route and providers in the same wave would still leave individual candidates unable to pass.
