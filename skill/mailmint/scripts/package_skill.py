#!/usr/bin/env python3
"""Validate the Mailmint Agent Skill and build a clean Agensi marketplace ZIP."""

from __future__ import annotations

import re
import sys
import zipfile
from pathlib import Path

import yaml

SKILL_DIR = Path(__file__).resolve().parent.parent
WORKSPACE_ROOT = SKILL_DIR.parent.parent
DEFAULT_OUT = WORKSPACE_ROOT / "dist" / "mailmint-skill.zip"

MAX_ZIP_BYTES = 50 * 1024 * 1024  # Agensi 50 MB limit

FORBIDDEN_NAMES = {
    ".env",
    "profile.yaml",
    "projects.yaml",
    "template.txt",
    "people.csv",
    "sent_log.csv",
    "learned_patterns.json",
    "applications.xlsx",
}

FORBIDDEN_SUFFIXES = {".pdf", ".pyc", ".backup", ".log"}
FORBIDDEN_DIRS = {".venv", "venv", "__pycache__", ".git", "resumes", "tools", "_scratch"}


def parse_frontmatter(skill_md: Path) -> dict:
    """Extract and validate YAML frontmatter from SKILL.md."""
    text = skill_md.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        raise ValueError("SKILL.md must start with YAML frontmatter '---'")
    parts = text.split("\n---\n", 1)
    if len(parts) != 2:
        raise ValueError("SKILL.md frontmatter is missing closing '---'")
    data = yaml.safe_load(parts[0][4:])
    if not isinstance(data, dict):
        raise ValueError("SKILL.md frontmatter must be a YAML mapping")

    name = data.get("name", "")
    if not isinstance(name, str) or not re.fullmatch(r"[a-z0-9](?:[a-z0-9-]{0,62}[a-z0-9])?", name):
        raise ValueError(f"Invalid skill name: {name!r} (must be 1-64 lowercase alphanumeric/hyphen chars)")

    desc = data.get("description", "")
    if not isinstance(desc, str) or not desc.strip() or len(desc) > 1024:
        raise ValueError(f"Invalid description length: {len(desc) if isinstance(desc, str) else 'N/A'} (must be 1-1024 chars)")

    compat = data.get("compatibility")
    if compat is not None and (not isinstance(compat, str) or len(compat) > 500):
        raise ValueError("compatibility must be a string <= 500 chars")

    return data


def collect_files(skill_dir: Path) -> list[Path]:
    """Collect allowed skill files and fail if forbidden/private files exist inside skill_dir."""
    files: list[Path] = []
    for path in sorted(skill_dir.rglob("*")):
        rel_parts = path.relative_to(skill_dir).parts
        if any(part in FORBIDDEN_DIRS for part in rel_parts):
            continue
        if path.is_dir():
            continue
        if path.name in FORBIDDEN_NAMES or path.suffix.lower() in FORBIDDEN_SUFFIXES:
            raise ValueError(f"Forbidden private/build file found inside skill directory: {path}")
        files.append(path)
    return files


def build_zip(out_path: Path = DEFAULT_OUT) -> Path:
    """Validate SKILL.md, verify files, and write the Agensi marketplace zip."""
    skill_md = SKILL_DIR / "SKILL.md"
    if not skill_md.exists():
        raise FileNotFoundError(f"Missing {skill_md}")

    meta = parse_frontmatter(skill_md)
    files = collect_files(SKILL_DIR)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(out_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for file_path in files:
            arcname = Path(SKILL_DIR.name) / file_path.relative_to(SKILL_DIR)
            zf.write(file_path, arcname.as_posix())

    size = out_path.stat().st_size
    if size > MAX_ZIP_BYTES:
        raise ValueError(f"Package size {size} exceeds 50 MB Agensi limit")

    print(f"OK: Validated skill '{meta['name']}' ({len(files)} files, {size} bytes)")
    print(f"Package: {out_path}")
    return out_path


if __name__ == "__main__":
    try:
        build_zip()
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        sys.exit(1)
