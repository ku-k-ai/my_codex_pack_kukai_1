#!/usr/bin/env python3
"""Suggest verification commands from common repo files.

This helper is intentionally conservative. It does not execute commands.
It only prints candidate commands that the agent can review and run.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path


def read_text(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return path.read_text(encoding="utf-8", errors="ignore")


def add_command(seen: set[str], commands: list[dict[str, str]], command: str, reason: str, source: str) -> None:
    if command in seen:
        return
    seen.add(command)
    commands.append({"command": command, "reason": reason, "source": source})


def detect_python(root: Path, seen: set[str], commands: list[dict[str, str]]) -> None:
    pyproject = root / "pyproject.toml"
    if not pyproject.exists():
        return

    text = read_text(pyproject)
    source = "pyproject.toml"

    if "pytest" in text or "[tool.pytest" in text:
        add_command(seen, commands, "uv run pytest", "Python tests are configured.", source)
    if "ruff" in text or "[tool.ruff" in text:
        add_command(seen, commands, "uv run ruff check .", "Ruff linting is configured.", source)
    if "mypy" in text or "[tool.mypy" in text:
        add_command(seen, commands, "uv run mypy .", "Mypy type checking is configured.", source)
    if "pyright" in text or "basedpyright" in text:
        add_command(seen, commands, "uv run pyright", "Pyright is configured.", source)
    if "[build-system]" in text:
        add_command(seen, commands, "uv run python -m compileall .", "Basic Python compile check is available.", source)


def detect_node(root: Path, seen: set[str], commands: list[dict[str, str]]) -> None:
    package_json = root / "package.json"
    if not package_json.exists():
        return

    source = "package.json"
    try:
        data = json.loads(read_text(package_json))
    except json.JSONDecodeError:
        return

    scripts = data.get("scripts", {})
    for name in ("lint", "typecheck", "test", "build"):
        if name in scripts:
            add_command(seen, commands, f"npm run {name}", f"package.json defines a `{name}` script.", source)


def detect_rust(root: Path, seen: set[str], commands: list[dict[str, str]]) -> None:
    if not (root / "Cargo.toml").exists():
        return
    source = "Cargo.toml"
    add_command(seen, commands, "cargo test", "Rust tests are available.", source)
    add_command(
        seen,
        commands,
        "cargo clippy --all-targets --all-features -- -D warnings",
        "Clippy can catch common Rust issues.",
        source,
    )


def detect_go(root: Path, seen: set[str], commands: list[dict[str, str]]) -> None:
    if not (root / "go.mod").exists():
        return
    add_command(seen, commands, "go test ./...", "Go module detected.", "go.mod")


def detect_make(root: Path, seen: set[str], commands: list[dict[str, str]]) -> None:
    for name in ("Makefile", "makefile"):
        path = root / name
        if not path.exists():
            continue
        text = read_text(path)
        for target in ("lint", "typecheck", "test", "build", "check"):
            if f"{target}:" in text:
                add_command(seen, commands, f"make {target}", f"Makefile defines `{target}`.", name)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("--json", action="store_true", dest="as_json")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    commands: list[dict[str, str]] = []
    seen: set[str] = set()

    detect_python(root, seen, commands)
    detect_node(root, seen, commands)
    detect_rust(root, seen, commands)
    detect_go(root, seen, commands)
    detect_make(root, seen, commands)

    if args.as_json:
        print(json.dumps(commands, ensure_ascii=False, indent=2))
        return 0

    if not commands:
        print("No verification commands detected.")
        print("Manual verification is required.")
        return 0

    for item in commands:
        print(f"- {item['command']}  # {item['reason']} ({item['source']})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
