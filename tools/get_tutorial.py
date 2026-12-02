"""Copy a newly released tutorial from the lecturer template into your repository.

Usage (run from the repository folder, with or without .venv active):

    python tools/get_tutorial.py              # list the tutorials available
    python tools/get_tutorial.py T01_search   # copy one tutorial folder

The script adds a Git remote called "course" that points to the lecturer
template, fetches it, and copies only the files you do not already have.
Your own work is never overwritten.
"""

import subprocess
import sys
from pathlib import Path

COURSE_URL = "https://github.com/siewkienmah/BCS2044_BCS2143_BME4123_AI_1126.git"
REMOTE = "course"
BRANCH = "main"


def git(*args: str, capture: bool = True) -> str:
    result = subprocess.run(["git", *args], capture_output=capture, text=True)
    if result.returncode != 0:
        message = (result.stderr or result.stdout or "").strip()
        sys.exit(f"git {' '.join(args)} failed:\n{message}")
    return result.stdout if capture else ""


def ensure_remote() -> None:
    remotes = git("remote").split()
    if REMOTE not in remotes:
        git("remote", "add", REMOTE, COURSE_URL)
        print(f"Added remote '{REMOTE}' -> {COURSE_URL}")
    print("Checking the lecturer template for new tutorials...")
    git("fetch", "--quiet", REMOTE, BRANCH)


def available() -> list[str]:
    out = git("ls-tree", "-d", "--name-only", f"{REMOTE}/{BRANCH}", "tutorials/")
    return sorted(Path(line).name for line in out.splitlines() if line.strip())


def copy_tutorial(name: str) -> None:
    files = git("ls-tree", "-r", "--name-only", f"{REMOTE}/{BRANCH}", f"tutorials/{name}/").split()
    if not files:
        sys.exit(f"No tutorial named '{name}'. Run without a name to see the list.")
    added, kept = 0, 0
    for path in files:
        target = Path(path)
        if target.exists():
            kept += 1
            continue
        target.parent.mkdir(parents=True, exist_ok=True)
        content = subprocess.run(
            ["git", "show", f"{REMOTE}/{BRANCH}:{path}"], capture_output=True, check=True
        ).stdout
        target.write_bytes(content)
        added += 1
        print(f"  added  {path}")
    print(f"\n{name}: {added} file(s) added, {kept} existing file(s) left unchanged.")
    if added:
        print("Next: git switch -c <branch>, answer the questions, commit and push.")


def main() -> None:
    if not Path(".git").exists():
        sys.exit("Run this from the top folder of your repository (where README.md is).")
    ensure_remote()
    names = available()
    if len(sys.argv) < 2:
        print("Tutorials available:")
        for n in names:
            mark = "(already in your repository)" if Path("tutorials", n).exists() else ""
            print(f"  {n} {mark}")
        print("\nCopy one with: python tools/get_tutorial.py <name>")
        return
    copy_tutorial(sys.argv[1].strip("/\\").removeprefix("tutorials/").removeprefix("tutorials\\"))


if __name__ == "__main__":
    main()
