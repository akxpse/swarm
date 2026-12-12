# Codex execution

Use the main Codex thread. Explicitly spawn the custom `swarm-implementer` role for each ready package in parallel after Gate 2. Collect each result as it arrives and spawn a fresh `swarm-verifier` for its Gate 3 while other packages are still in progress. Spawn another fresh verifier for the final end-to-end check. Use the client's subagent controls, not shell commands pretending to be roles. If role selection is unavailable, supply the same full brief and role instructions to a general subagent. Use a fresh context (for example `fork_turns="none"` where supported). If history would reveal the implementer's account, use a separate fresh review session with just the review inputs.

Respect `agents.enabled`, effective session limits and `agents.max_concurrent_threads_per_session` (legacy `agents.max_threads`). The configured cap covers open spawned threads, excluding the lead. Some tools report total slots including the lead. Count free slots once, release finished agents as supported, and queue remaining work instead of raising limits. The CLI's `/subagents` shows active threads. Subagents inherit the session sandbox. A role cannot enforce read-only access.

Use [checkout and review isolation](isolation.md) for each wave.
