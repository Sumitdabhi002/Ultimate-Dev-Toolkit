#!/usr/bin/env python3
"""Validate toolkit manifests, custom SKILL.md files, and installed skills."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

TOOLKIT_ROOT = Path(__file__).resolve().parent.parent
FRONTMATTER_RE = re.compile(r"^---\s*\n(.*?)\n---\s*\n", re.DOTALL)


def validate_skill_md(skill_md: Path) -> list[str]:
    errors: list[str] = []
    if not skill_md.exists():
        return [f"Missing SKILL.md at {skill_md}"]
    content = skill_md.read_text(encoding="utf-8")
    match = FRONTMATTER_RE.match(content)
    if not match:
        errors.append(f"Missing YAML frontmatter in {skill_md}")
        return errors
    fm = match.group(1)
    if "name:" not in fm:
        errors.append(f"Frontmatter missing 'name' in {skill_md}")
    if "description:" not in fm:
        errors.append(f"Frontmatter missing 'description' in {skill_md}")
    if len(content.strip()) < 100:
        errors.append(f"SKILL.md appears too short / placeholder: {skill_md}")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate Ultimate Dev Toolkit.")
    parser.add_argument("--target", type=Path, help="Optional target project directory to verify installed skills")
    parser.add_argument("--scope", choices=["project", "global", "plugin"], default="project")
    args = parser.parse_args()

    errors: list[str] = []
    seen_names: dict[str, Path] = {}

    # 1. Validate manifests parse cleanly
    for mfile in ("skills.json", "plugins.json", "dependencies.json"):
        path = TOOLKIT_ROOT / "manifest" / mfile
        try:
            json.loads(path.read_text(encoding="utf-8"))
        except Exception as exc:
            errors.append(f"Invalid JSON in {path}: {exc}")

    # 2. Validate all SKILL.md files in toolkit and check duplicates
    for skill_md in (TOOLKIT_ROOT / "skills").rglob("SKILL.md"):
        errors.extend(validate_skill_md(skill_md))
        skill_dir_name = skill_md.parent.name
        if skill_dir_name in seen_names:
            errors.append(f"Duplicate skill directory name '{skill_dir_name}': {seen_names[skill_dir_name]} vs {skill_md}")
        seen_names[skill_dir_name] = skill_md

    # 3. Optional target installation check
    if args.target and args.scope == "project":
        agents_dir = args.target.resolve() / ".agents" / "skills"
        if not agents_dir.exists():
            errors.append(f"Expected installed skills directory not found: {agents_dir}")
        else:
            installed = [p.name for p in agents_dir.iterdir() if p.is_dir() and (p / "SKILL.md").exists()]
            print(f"Validated {len(installed)} installed skills in {agents_dir}: {', '.join(sorted(installed))}")

    if errors:
        print("Validation FAILED:")
        for err in errors:
            print(f"  - {err}")
        return 1

    print(f"Validation PASSED: {len(seen_names)} toolkit skills and 3 manifests verified.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
