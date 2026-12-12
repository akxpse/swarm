# Swarm

Swarm is a coding-agent skill for projects with several independently testable pieces. The main session acts as lead, implementers build packages in parallel, and independent verifiers check each package before it lands. The lead integrates accepted changes and checks the combined result after every wave.

The five gates cover plan approval, foundation readiness, package acceptance, wave integration, and release verification. The lead records exact checks up front and asks for approval before spawning agents. Use Swarm when the work can be split across clear interfaces. For small or tightly coupled tasks, the skill recommends working directly.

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

Start a new Claude Code session in your project and enter `/swarm Build <feature>. Show me the plan before starting.`

## Validation

The three-package Codex trial exercised a real defect, tests that passed without checking behavior, an out-of-scope edit request, a mid-wave contract revision, and a one-column budget miss. All five gates ultimately passed. The trial used isolated Git clones. Live Claude Code checks covered planning through the approval boundary, a red-to-green implementer run, and independent verification against the real executable.

Run `python3 check_parity.py` with Python 3.11 or later to check that the shared instructions and role prompts match across the two versions and reference links resolve.

## License

Both the Codex and Claude Code versions are released under the [MIT License](LICENSE).
