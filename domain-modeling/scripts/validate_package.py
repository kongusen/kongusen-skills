#!/usr/bin/env python3
"""Validate a domain-modeling skill package without external services."""

from __future__ import annotations

import re
import json
import shutil
import subprocess
import sys
from pathlib import Path

try:
    import yaml
except ModuleNotFoundError:  # Keep the package validator usable on lean installs.
    yaml = None

FRONTMATTER = re.compile(r"^---\n(.*?)\n---\n", re.DOTALL)
MARKDOWN_LINK = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
ALLOWED_FRONTMATTER = {"name", "description", "license", "allowed-tools", "metadata"}
STATUSES = {"verified", "supported", "inferred", "hypothesized", "disputed", "unknown"}


def fail(message: str) -> None:
    raise ValueError(message)


def parse_yaml(text: str, label: str):
    """Parse YAML with PyYAML when available and Ruby Psych as a local fallback."""
    if yaml is not None:
        try:
            return yaml.safe_load(text)
        except yaml.YAMLError as exc:
            fail(f"invalid YAML in {label}: {exc}")

    ruby = shutil.which("ruby")
    if ruby is None:
        fail("YAML validation requires PyYAML or a Ruby runtime")
    result = subprocess.run(
        [
            ruby,
            "-rjson",
            "-e",
            "require 'yaml'; value = YAML.safe_load(STDIN.read, aliases: true); puts JSON.generate(value)",
        ],
        input=text,
        text=True,
        capture_output=True,
    )
    if result.returncode != 0:
        fail(f"invalid YAML in {label}: {result.stderr.strip()}")
    try:
        return json.loads(result.stdout)
    except json.JSONDecodeError as exc:
        fail(f"YAML parser returned invalid JSON for {label}: {exc}")


def validate_frontmatter(root: Path) -> None:
    path = root / "SKILL.md"
    text = path.read_text(encoding="utf-8")
    match = FRONTMATTER.match(text)
    if not match:
        fail("SKILL.md does not have a valid YAML frontmatter block")
    data = parse_yaml(match.group(1), "SKILL.md frontmatter")
    if not isinstance(data, dict):
        fail("SKILL.md frontmatter must be a mapping")
    unexpected = set(data) - ALLOWED_FRONTMATTER
    if unexpected:
        fail(f"unexpected frontmatter keys: {sorted(unexpected)}")
    if not isinstance(data.get("name"), str) or not re.fullmatch(r"[a-z0-9-]+", data["name"]):
        fail("frontmatter name must be lowercase hyphen-case")
    if not isinstance(data.get("description"), str) or not data["description"].strip():
        fail("frontmatter description is required")


def validate_yaml(root: Path) -> None:
    for path in sorted(root.rglob("*.yaml")) + sorted(root.rglob("*.yml")):
        parse_yaml(path.read_text(encoding="utf-8"), str(path.relative_to(root)))


def validate_links(root: Path) -> None:
    for path in sorted(root.rglob("*.md")):
        text = path.read_text(encoding="utf-8")
        for target in MARKDOWN_LINK.findall(text):
            target = target.strip()
            if not target or target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            target_path = target.split("#", 1)[0].split("?", 1)[0]
            if not target_path:
                continue
            resolved = (path.parent / target_path).resolve()
            if root.resolve() not in resolved.parents and resolved != root.resolve():
                fail(f"link escapes package: {path.relative_to(root)} -> {target}")
            if not resolved.exists():
                fail(f"missing linked file: {path.relative_to(root)} -> {target}")


def validate_statuses(root: Path) -> None:
    for path in sorted(root.rglob("*.md")):
        text = path.read_text(encoding="utf-8")
        for status in re.findall(r"\b(?:verification[_ ]status|status)\s*[:|]\s*([a-z]+)", text):
            if status not in STATUSES:
                fail(f"unknown verification status '{status}' in {path.relative_to(root)}")


def main() -> int:
    root = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    validate_frontmatter(root)
    validate_yaml(root)
    validate_links(root)
    validate_statuses(root)
    print("domain-modeling package is valid")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
