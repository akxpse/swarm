"""Check both swarm distributions for drift with Python 3.11 or later."""
from pathlib import Path
import re
import tomllib

root = Path(__file__).resolve().parent
codex, claude = root / "codex", root / "claude-code"


def common(platform):
    base = platform / "skills/swarm"
    files = {}
    for path in base.rglob("*"):
        if not path.is_file() or "__pycache__" in path.parts:
            continue
        name = path.relative_to(base).as_posix()
        if path.suffix == ".md":
            for target in re.findall(r"\]\(([^)]+)\)", path.read_text()):
                if not (path.parent / target).is_file():
                    raise SystemExit(f"{path}: broken link to {target}")
        if name not in {"references/runtime.md", "agents/openai.yaml"}:
            files[name] = path.read_bytes()
    return files


a, b = common(codex), common(claude)
for key in a.keys() | b.keys():
    if a.get(key) != b.get(key):
        raise SystemExit(f"Workflow differs in {key}")

for role in ("swarm-implementer", "swarm-verifier"):
    config = tomllib.loads((codex / f"agents/{role}.toml").read_text())
    header, body = (claude / f"agents/{role}.md").read_text().split("\n---\n", 1)
    if config["name"] != role or f"name: {role}" not in header.splitlines():
        raise SystemExit(f"Role name differs for {role}")
    if config["developer_instructions"].strip() != body.strip():
        raise SystemExit(f"Role instructions differ for {role}")
print(f"{len(a)} shared files and both role prompts match. All reference links resolve.")
