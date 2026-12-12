# Swarm

Swarm is a coding-agent skill for projects with several independently testable pieces. The main session acts as lead, implementers build packages in parallel, and independent verifiers check each package before it lands. The lead integrates accepted changes and checks the combined result after every wave.

The five gates cover plan approval, foundation readiness, package acceptance, wave integration, and release verification. The lead records exact checks up front and asks for approval before spawning agents. Use Swarm when the work can be split across clear interfaces. For small or tightly coupled tasks, the skill recommends working directly.

Swarm incorporates [Git Manager Agent Skill](https://github.com/akxpse/git-manager-agent-skill) by akxpse. It checks branch ownership and overlap, preserves progress with scoped Git checkpoints, and lands one reversible commit per accepted package. Ordinary runs review the affected code and index. Repository-wide adoption audits have their own scope.

Independent review starts as soon as a package is ready, while other packages are still in development. Use focused tests during editing, run independent checks on separate outputs, and cite a single result when it proves several criteria in the same gate. The candidate, integrated wave and final release each get their required checks.

## Install

You need Codex or Claude Code with subagents enabled. The checkout checks use Git and Python 3. Run the commands for your tool from the cloned repository. If you already have a `swarm` skill or either role installed, review your local copy before replacing it.

```sh
git clone https://github.com/akxpse/swarm.git
cd swarm
```

### Codex

```sh
mkdir -p ~/.agents/skills ~/.codex/agents
cp -R codex/skills/swarm ~/.agents/skills/
cp codex/agents/swarm-implementer.toml codex/agents/swarm-verifier.toml ~/.codex/agents/
```

Start a new Codex session in your project and enter `$swarm Build <feature>. Show me the plan before starting.`

### Claude Code

```sh
mkdir -p ~/.claude/skills ~/.claude/agents
cp -R claude-code/skills/swarm ~/.claude/skills/
cp claude-code/agents/swarm-implementer.md claude-code/agents/swarm-verifier.md ~/.claude/agents/
```

Start Claude Code from the project you want to work on.

```sh
CLAUDE_CODE_FORK_SUBAGENT=0 claude
```

Enter this prompt with your own feature description.

```text
/swarm Build <feature>. Show me the plan and checks before starting.
```

Review the scope, ownership and acceptance checks in the plan. Approve it in the same session when you're ready for Claude to commit the foundation and dispatch implementers. Use an explicit review waiver only when you want the lead to check Gate 1 itself.

To try the planning step from a terminal, run the following in a disposable project. Print mode can wait for custom subagents without the environment variable.

```sh
claude -p '/swarm Plan a CSV export with separate packages for data selection, CSV encoding, and download. Stop at Gate 1 and wait for approval.'
```

For the Claude Code IDE or desktop interface, set `CLAUDE_CODE_FORK_SUBAGENT` to `0` under `env` in your Claude Code `settings.json`, then open a fresh conversation. For project-level installation, copy the same files under `.claude/skills/` and `.claude/agents/` in that project.

## Validation

Both Codex and Claude Code passed all five gates on disposable three-package projects with isolated Git clones. Each trial caught an implementation defect, tests that passed without checking behavior, and a one-column budget miss. The implementers declined an out-of-scope edit and paused for a mid-wave contract revision. Fresh verifiers checked the corrected packages and ran the real executable against boundary inputs.

The Claude Code trial used `claude -p` with the installed skill and custom roles. A separate planning run stopped at Gate 1 without approval. The final release recheck passed after the lead supplied the missing integration evidence and the verifier ran additional boundary probes.

Run `python3 check_parity.py` with Python 3.11 or later to check that the shared instructions and role prompts match across the two versions and reference links resolve.

## License

Both the Codex and Claude Code versions are released under the [MIT License](LICENSE).
