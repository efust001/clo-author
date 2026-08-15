#!/usr/bin/env python3
"""Validate Codex skill metadata and research-repository safety conventions."""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILLS_ROOT = ROOT / ".agents" / "skills"
REQUIRED = [
    ROOT / "AGENTS.md",
    ROOT / "CLAUDE.md",
    ROOT / "CODEX.md",
    ROOT / "scripts" / "sas" / "00_master.sas",
    ROOT / "scripts" / "stata" / "00_master.do",
]
PROHIBITED_SUFFIXES = {
    ".dta",
    ".sas7bdat",
    ".sas7bcat",
    ".xpt",
    ".rds",
    ".rdata",
    ".parquet",
    ".feather",
}


def fail(message: str) -> None:
    print(f"ERROR: {message}", file=sys.stderr)


def validate_skill(path: Path) -> list[str]:
    errors: list[str] = []
    text = path.read_text(encoding="utf-8")
    match = re.match(r"\A---\n(.*?)\n---\n", text, re.DOTALL)
    if not match:
        return [f"{path.relative_to(ROOT)}: missing YAML frontmatter"]
    fields = []
    for line in match.group(1).splitlines():
        if ":" in line and not line.startswith((" ", "\t")):
            fields.append(line.split(":", 1)[0].strip())
    if fields != ["name", "description"]:
        errors.append(
            f"{path.relative_to(ROOT)}: frontmatter must contain only name then description"
        )
    name_match = re.search(r"^name:\s*([a-z0-9-]+)\s*$", match.group(1), re.MULTILINE)
    if not name_match:
        errors.append(f"{path.relative_to(ROOT)}: invalid or missing skill name")
    elif name_match.group(1) != path.parent.name:
        errors.append(f"{path.relative_to(ROOT)}: skill name must match directory")
    return errors


def tracked_files() -> list[Path]:
    result = subprocess.run(
        ["git", "-C", str(ROOT), "ls-files", "-z"],
        check=True,
        capture_output=True,
    )
    return [ROOT / item.decode() for item in result.stdout.split(b"\0") if item]


def main() -> int:
    errors: list[str] = []
    for path in REQUIRED:
        if not path.is_file():
            errors.append(f"missing required file: {path.relative_to(ROOT)}")

    skill_files = sorted(SKILLS_ROOT.glob("*/SKILL.md"))
    if not skill_files:
        errors.append("no Codex repository skills found")
    for skill_file in skill_files:
        errors.extend(validate_skill(skill_file))

    try:
        for path in tracked_files():
            if path.suffix.lower() in PROHIBITED_SUFFIXES:
                errors.append(f"prohibited dataset artifact is tracked: {path.relative_to(ROOT)}")
    except (FileNotFoundError, subprocess.CalledProcessError) as exc:
        errors.append(f"unable to inspect tracked files: {exc}")

    if errors:
        for error in errors:
            fail(error)
        return 1

    print(f"Validated {len(skill_files)} Codex skills and repository safety checks.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
