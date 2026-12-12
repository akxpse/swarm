# Swarm

Swarm is a skill for shipping multi-part projects with Codex or Claude Code. Your main session owns the plan and integration. Subagents build independent packages in parallel, and fresh verifiers check each package as it becomes ready.

[Swarm 2.0.1 release](https://github.com/akxpse/swarm/releases/tag/v2.0.1) · [Install](#install) · [How it works](#how-it-works)

**New in 2.0.1.** The [project-splitting guide](codex/skills/swarm/references/decomposition.md) offers recommendations for finding testable boundaries, deciding what can run together, and ordering waves around real dependencies. Adapt its worked example to your codebase using the existing plan and gates.

## What's new in 2.0

- **Review starts earlier.** A frozen package can enter independent review while the other implementers keep working. One run can support several criteria in the same gate when its output shows each result.
- **Progress stays recoverable.** Scoped Git checkpoints preserve work on isolated branches and leave unrelated staged changes alone. Each accepted package lands as one reversible commit.
- **Final checks can overlap.** The lead runs the full suite while an independent verifier exercises the real feature. Both use isolated copies of the same final revision.

The Git workflow is adapted from [Git Manager Agent Skill](https://github.com/akxpse/git-manager-agent-skill) by akxpse. Swarm scopes routine review to the task. Give a repository-wide audit its own scope when you need one.

## Install

Use Codex or Claude Code with subagents enabled, plus Git and Python 3. Clone the release and run the commands for your tool from the cloned folder.

```sh
git clone --branch v2.0.1 --depth 1 https://github.com/akxpse/swarm.git
cd swarm
```

If you're upgrading, review any customizations in your installed skill and role files before copying the release over them. Start a new session after updating.

### Codex

```sh
mkdir -p ~/.agents/skills ~/.codex/agents
cp -R codex/skills/swarm ~/.agents/skills/
cp codex/agents/swarm-implementer.toml codex/agents/swarm-verifier.toml ~/.codex/agents/
```

Open a new Codex session from your project and enter a prompt such as this.

```text
$swarm Build CSV export with separate packages for data selection, CSV encoding, and download. Show me the plan and checks before starting.
```

### Claude Code

```sh
mkdir -p ~/.claude/skills ~/.claude/agents
cp -R claude-code/skills/swarm ~/.claude/skills/
cp claude-code/agents/swarm-implementer.md claude-code/agents/swarm-verifier.md ~/.claude/agents/
```

Start Claude Code from your project with fork mode disabled so it can wait for custom subagents.

```sh
CLAUDE_CODE_FORK_SUBAGENT=0 claude
```

```text
/swarm Build CSV export with separate packages for data selection, CSV encoding, and download. Show me the plan and checks before starting.
```

For the IDE or desktop interface, add `"CLAUDE_CODE_FORK_SUBAGENT": "0"` to the `env` object in Claude Code's `settings.json` and open a fresh conversation. To smoke-test planning from a terminal in a disposable project, use print mode.

```sh
claude -p '/swarm Plan a CSV export with separate packages for data selection, CSV encoding, and download. Stop at Gate 1 and wait for approval.'
```

### Install for one project

Copy the complete skill directory and both role files into your project using the paths below.

| Client | Skill directory | Role files |
| --- | --- | --- |
| Codex | `.agents/skills/swarm/` | `.codex/agents/` |
| Claude Code | `.claude/skills/swarm/` | `.claude/agents/` |

## How it works

Swarm pays off when work can be divided into independently testable packages with clear interfaces. For small or tightly coupled tasks, it uses a direct workflow with normal testing.

| Gate | What happens |
| --- | --- |
| 1. Plan | The lead records the baseline, file ownership, contracts, and checks. You approve the plan in the same session before agents start. |
| 2. Foundation | The lead commits shared interfaces and tests, and checks that the new contract probes fail for the expected reasons. |
| 3. Package | Implementers test their own changes. A fresh verifier independently runs the checks on each frozen package. A failed package goes back for a fix. |
| 4. Integration | Once all packages in the wave pass and land, the lead runs the full checks and exercises their real interfaces together. |
| 5. Release | The lead checks the final revision and an independent verifier exercises the real feature end to end. The final report includes the branch, commit, and remote status. |

You can explicitly waive plan review when you want the lead to check Gate 1 itself. Pushes, pull requests, merges to shared branches, and deployments require authorization.

## Validation

Both clients passed five-gate trials in disposable Git clones. The trials covered a real defect, tests that passed without checking behavior, an out-of-scope edit request, a mid-wave contract revision, and a one-column budget miss. The 2.0 checks also exercised scheduling in both CLIs and confirmed that a reviewed Git patch landed byte for byte while an unrelated staged change stayed intact.

Run `python3 check_parity.py` with Python 3.11 or later to check shared instructions, role prompts, and reference links.

## License

[MIT](LICENSE)
