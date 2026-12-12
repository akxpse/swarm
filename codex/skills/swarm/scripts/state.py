"""Print a deterministic checkout manifest for comparing two review boundaries."""
import hashlib
import json
import os
from pathlib import Path
import stat
import subprocess
import sys


def record(*fields):
    print(json.dumps(fields, ensure_ascii=True))


def walk(root, directory):
    for path in sorted(directory.iterdir()):
        if path.name == ".git" and (directory == root or path.is_dir()):
            continue
        mode = path.lstat().st_mode
        name = str(path.relative_to(root))
        if stat.S_ISLNK(mode):
            record(name, mode, os.readlink(path))
        elif stat.S_ISDIR(mode):
            record(name, mode)
            walk(root, path)
        elif stat.S_ISREG(mode):
            digest = hashlib.sha256()
            with path.open("rb") as stream:
                for chunk in iter(lambda: stream.read(1024 * 1024), b""):
                    digest.update(chunk)
            record(name, mode, digest.hexdigest())
        else:
            record(name, mode, path.lstat().st_ino)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: python3 state.py <checkout-root>")
    root = Path(sys.argv[1]).resolve(strict=True)
    if (root / ".git").exists():
        for args in (["rev-parse", "HEAD"],
                     ["rev-parse", "--symbolic-full-name", "HEAD"],
                     ["ls-files", "-v", "--stage", "-z"]):
            data = subprocess.check_output(["git", "-C", str(root), *args])
            record("git", args, hashlib.sha256(data).hexdigest())
    walk(root, root)
