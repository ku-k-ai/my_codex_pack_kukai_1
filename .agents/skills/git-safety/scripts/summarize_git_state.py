#!/usr/bin/env python3
"""Summarize local git safety state for agent workflows."""

from __future__ import annotations

import argparse
import json
import subprocess
from pathlib import Path


def run_git(root: Path, *args: str) -> tuple[int, str]:
    proc = subprocess.run(
        ["git", *args],
        cwd=root,
        capture_output=True,
        text=True,
    )
    output = (proc.stdout or proc.stderr).strip()
    return proc.returncode, output


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("--json", action="store_true", dest="as_json")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    repo_code, _ = run_git(root, "rev-parse", "--is-inside-work-tree")
    is_repo = repo_code == 0

    result: dict[str, object] = {
        "root": str(root),
        "is_repo": is_repo,
        "branch": None,
        "status_short": [],
        "status_summary": None,
        "has_uncommitted_changes": False,
        "head": None,
        "upstream": None,
        "worktree_count": 0,
        "rollback_hints": [],
    }

    if is_repo:
        _, branch = run_git(root, "branch", "--show-current")
        _, status_short = run_git(root, "status", "--short")
        _, status_summary = run_git(root, "status", "--short", "--branch")
        _, head = run_git(root, "rev-parse", "--short", "HEAD")
        upstream_code, upstream = run_git(root, "rev-parse", "--abbrev-ref", "--symbolic-full-name", "@{upstream}")
        _, worktrees = run_git(root, "worktree", "list")

        status_lines = [line for line in status_short.splitlines() if line.strip()]
        result["branch"] = branch or None
        result["status_short"] = status_lines
        result["status_summary"] = status_summary or None
        result["has_uncommitted_changes"] = bool(status_lines)
        result["head"] = head or None
        result["upstream"] = upstream if upstream_code == 0 else None
        result["worktree_count"] = len([line for line in worktrees.splitlines() if line.strip()])

        hints: list[str] = []
        if status_lines:
            hints.append("working tree is dirty; review diff before more edits")
        else:
            hints.append("working tree is clean; safe to branch or start a checkpoint")
        if branch in ("main", "master", ""):
            hints.append("use a feature branch for non-trivial work")
        if result["upstream"]:
            hints.append("use revert for already shared commits; avoid rewriting shared history")
        else:
            hints.append("local-only history can use restore/reset if needed")
        result["rollback_hints"] = hints
    else:
        result["rollback_hints"] = [
            "not a git repo; consider git init before non-trivial changes",
            "without git you cannot checkpoint or revert safely",
        ]

    if args.as_json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0

    print(f"root: {result['root']}")
    print(f"is_repo: {result['is_repo']}")
    if result["is_repo"]:
        print(f"branch: {result['branch']}")
        print(f"head: {result['head']}")
        print(f"upstream: {result['upstream']}")
        print(f"worktree_count: {result['worktree_count']}")
        print("status_short:")
        for line in result["status_short"]:
            print(f"  {line}")
    print("rollback_hints:")
    for hint in result["rollback_hints"]:
        print(f"  - {hint}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
