#!/usr/bin/env python3
"""Cross-platform installer for Ultimate AI Software Development Toolkit."""

from __future__ import annotations

import argparse
import json
import os
import platform
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any

TOOLKIT_ROOT = Path(__file__).resolve().parent.parent
MANIFEST_DIR = TOOLKIT_ROOT / "manifest"


def load_json(path: Path) -> dict[str, Any]:
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def detect_os() -> str:
    return platform.system()


def detect_tools() -> dict[str, str | None]:
    tools = ["git", "python", "python3", "node", "npx", "uv", "claude", "cursor", "code"]
    return {t: shutil.which(t) for t in tools}


def detect_agent_homes() -> dict[str, Path]:
    home = Path.home()
    candidates = {
        "antigravity_global": home / ".gemini" / "config" / "skills",
        "agents_global": home / ".agents" / "skills",
        "claude_global": home / ".claude" / "skills",
    }
    return {k: v for k, v in candidates.items() if v.parent.exists()}


def detect_project_signals(target_dir: Path) -> set[str]:
    signals: set[str] = set()
    if not target_dir.exists():
        return signals

    for item in target_dir.rglob("*"):
        if any(part in {".git", "node_modules", ".venv", "venv", "__pycache__", "dist", "build"} for part in item.parts):
            continue
        name = item.name.lower()
        signals.add(name)
        if item.suffix == ".tf":
            signals.add("*.tf")

    # Inspect package.json and pyproject.toml keywords if present
    pkg = target_dir / "package.json"
    if pkg.exists():
        try:
            text = pkg.read_text(encoding="utf-8", errors="ignore").lower()
            for kw in ("react", "next", "tailwindcss", "vite", "typescript", "prisma"):
                if kw in text:
                    signals.add(kw)
        except OSError:
            pass

    for py_file in (target_dir / "pyproject.toml", target_dir / "requirements.txt"):
        if py_file.exists():
            try:
                text = py_file.read_text(encoding="utf-8", errors="ignore").lower()
                for kw in ("fastapi", "django", "sqlalchemy", "psycopg", "asyncpg", "langchain", "langgraph", "openai", "anthropic", "pytest"):
                    if kw in text:
                        signals.add(kw)
            except OSError:
                pass

    return signals


def skill_matches_project(skill: dict[str, Any], signals: set[str], install_all: bool, categories: set[str] | None) -> bool:
    if categories and skill.get("category") not in categories:
        return False
    if install_all or not signals:
        return True
    detect_any = skill.get("detect_any", ["*"])
    if "*" in detect_any:
        return True
    return any(sig.lower() in signals for sig in detect_any)


def copy_skill_dir(src: Path, dest: Path, dry_run: bool = False) -> str:
    if not src.exists():
        return "missing_source"
    if dest.exists():
        src_skill = src / "SKILL.md"
        dest_skill = dest / "SKILL.md"
        if src_skill.exists() and dest_skill.exists():
            if src_skill.read_bytes() == dest_skill.read_bytes():
                return "unchanged"
    if dry_run:
        return "would_install"
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copytree(src, dest, dirs_exist_ok=True)
    return "installed"


def run_cmd(cmd: str, cwd: Path, dry_run: bool = False) -> tuple[bool, str]:
    if dry_run:
        return True, f"[dry-run] {cmd}"
    proc = subprocess.run(cmd, cwd=str(cwd), shell=True, capture_output=True, text=True)
    if proc.returncode == 0:
        return True, proc.stdout.strip()
    return False, (proc.stderr or proc.stdout).strip()


def resolve_target_dirs(target: Path, scope: str) -> list[Path]:
    if scope == "plugin":
        return [Path.home() / ".gemini" / "config" / "plugins" / "ultimate-dev-toolkit" / "skills"]
    if scope == "global":
        homes = detect_agent_homes()
        if homes:
            return list(homes.values())
        return [Path.home() / ".agents" / "skills"]
    # project-local: install into .agents/skills (Agent Skills standard: Antigravity, Cursor, VS Code)
    # and .claude/skills if .claude exists or claude CLI is installed
    dirs = [target / ".agents" / "skills"]
    if (target / ".claude").exists() or shutil.which("claude"):
        dirs.append(target / ".claude" / "skills")
    return dirs


def install_plugin_bundle(dry_run: bool = False) -> str:
    """Install full Antigravity plugin (plugin.json, rules/AGENTS.md, skills/) globally."""
    plugin_dest = Path.home() / ".gemini" / "config" / "plugins" / "ultimate-dev-toolkit"
    if dry_run:
        return f"would_install_plugin -> {plugin_dest}"
    plugin_dest.mkdir(parents=True, exist_ok=True)
    shutil.copy2(TOOLKIT_ROOT / "plugin.json", plugin_dest / "plugin.json")
    rules_src = TOOLKIT_ROOT / "rules" / "AGENTS.md"
    if rules_src.exists():
        (plugin_dest / "rules").mkdir(parents=True, exist_ok=True)
        shutil.copy2(rules_src, plugin_dest / "rules" / "AGENTS.md")
    return f"installed_plugin -> {plugin_dest}"


def install_project_rule(target: Path, dry_run: bool = False) -> str:
    """Install always-on rule into .agents/rules/ without touching existing AGENTS.md."""
    rules_src = TOOLKIT_ROOT / "rules" / "AGENTS.md"
    rule_dest = target / ".agents" / "rules" / "ultimate-dev-toolkit.md"
    if not rules_src.exists():
        return "missing_rule_source"
    if rule_dest.exists() and rule_dest.read_bytes() == rules_src.read_bytes():
        return "unchanged"
    if dry_run:
        return f"would_install_rule -> {rule_dest}"
    rule_dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(rules_src, rule_dest)
    return f"installed_rule -> {rule_dest}"


def uninstall_toolkit(target: Path, scope: str, dry_run: bool = False) -> int:
    if scope == "plugin":
        plugin_dest = Path.home() / ".gemini" / "config" / "plugins" / "ultimate-dev-toolkit"
        if plugin_dest.exists():
            if dry_run:
                print(f"[dry-run] Would remove {plugin_dest}")
            else:
                shutil.rmtree(plugin_dest)
                print(f"Removed plugin {plugin_dest}")
        return 0

    skills_manifest = load_json(MANIFEST_DIR / "skills.json")
    skill_names = {s["name"] for s in skills_manifest.get("custom_skills", [])}
    # Include integration wrapper folder names
    for folder in ("superpowers", "paperclip", "graphify", "react-best-practices", "web-interface-guidelines", "database-best-practices", "ai-development", "code-simplifier", "ponytail", "terrashark"):
        skill_names.add(folder)

    removed = 0
    for base in resolve_target_dirs(target, scope):
        if not base.exists():
            continue
        for name in sorted(skill_names):
            candidate = base / name
            if candidate.exists():
                if dry_run:
                    print(f"[dry-run] Would remove {candidate}")
                else:
                    shutil.rmtree(candidate)
                    print(f"Removed {candidate}")
                removed += 1

    if scope == "project":
        rule_dest = target / ".agents" / "rules" / "ultimate-dev-toolkit.md"
        if rule_dest.exists():
            if dry_run:
                print(f"[dry-run] Would remove {rule_dest}")
            else:
                rule_dest.unlink()
                print(f"Removed {rule_dest}")

    print(f"Uninstall complete. Removed {removed} skill directories.")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Install Ultimate AI Software Development Toolkit.")
    parser.add_argument("--target", type=Path, default=Path.cwd(), help="Target project directory (default: CWD)")
    parser.add_argument("--scope", choices=["project", "global", "plugin"], default="project", help="Install into project (.agents/skills), global user config, or Antigravity plugin (~/.gemini/config/plugins)")
    parser.add_argument("--all", action="store_true", help="Install all custom skills regardless of project stack detection")
    parser.add_argument("--categories", nargs="+", help="Install only specific categories (e.g. frontend backend infrastructure)")
    parser.add_argument("--with-upstream", action="store_true", help="Also run upstream npx/claude/uv installers")
    parser.add_argument("--dry-run", action="store_true", help="Preview actions without modifying files or running commands")
    parser.add_argument("--uninstall", action="store_true", help="Remove toolkit skills from target scope")
    args = parser.parse_args()

    target = args.target.resolve()
    if args.uninstall:
        return uninstall_toolkit(target, args.scope, args.dry_run)

    os_name = detect_os()
    tools = detect_tools()
    signals = detect_project_signals(target) if args.scope == "project" else set()
    categories = set(args.categories) if args.categories else None

    skills_manifest = load_json(MANIFEST_DIR / "skills.json")
    plugins_manifest = load_json(MANIFEST_DIR / "plugins.json")
    deps_manifest = load_json(MANIFEST_DIR / "dependencies.json")

    print("=== Ultimate Dev Toolkit Setup ===")
    print(f"OS: {os_name} | Scope: {args.scope} | Target: {target}")
    detected_cli = [k for k, v in tools.items() if v]
    print(f"Detected CLIs: {', '.join(detected_cli) if detected_cli else 'none'}")
    if signals:
        interesting = sorted(s for s in signals if s in {"react", "next", "fastapi", "django", "sqlalchemy", "langchain", "langgraph", "postgresql", "dockerfile", "*.tf", "package.json", "pyproject.toml"})
        if interesting:
            print(f"Detected project stack signals: {', '.join(interesting)}")

    target_dirs = resolve_target_dirs(target, args.scope)
    summary: dict[str, list[str]] = {"installed": [], "unchanged": [], "skipped": [], "upstream_ok": [], "upstream_failed": []}

    if args.scope == "plugin":
        print(install_plugin_bundle(args.dry_run))
    elif args.scope == "project":
        rule_status = install_project_rule(target, args.dry_run)
        if rule_status not in ("unchanged", "missing_rule_source"):
            print(rule_status)

    for skill in skills_manifest.get("custom_skills", []):
        if not skill_matches_project(skill, signals, args.all or args.scope in ("global", "plugin"), categories):
            summary["skipped"].append(skill["name"])
            continue
        src = TOOLKIT_ROOT / skill["path"]
        for tdir in target_dirs:
            status = copy_skill_dir(src, tdir / skill["name"], args.dry_run)
            if status in ("installed", "would_install"):
                summary["installed"].append(f"{skill['name']} -> {tdir}")
            elif status == "unchanged":
                summary["unchanged"].append(f"{skill['name']} ({tdir})")

    if args.with_upstream:
        if tools.get("npx"):
            for item in skills_manifest.get("third_party_skills", []):
                if categories and item.get("category") not in categories:
                    continue
                cmd = item.get("install_command")
                if cmd and cmd.startswith("npx "):
                    ok, msg = run_cmd(cmd, target, args.dry_run)
                    (summary["upstream_ok"] if ok else summary["upstream_failed"]).append(f"{item['id']}: {msg[:120]}")
        else:
            print("Note: 'npx' not found; skipping npm/skills CLI upstream installs.")

        if tools.get("claude"):
            for plugin in plugins_manifest.get("claude_code_plugins", []):
                if categories and plugin.get("category") not in categories:
                    continue
                for cmd in plugin.get("commands", []):
                    ok, msg = run_cmd(cmd, target, args.dry_run)
                    (summary["upstream_ok"] if ok else summary["upstream_failed"]).append(f"{plugin['id']}: {cmd}")
        else:
            print("Note: 'claude' CLI not found; skipping Claude Code plugin marketplace installs.")

        if tools.get("uv"):
            for cli_tool in deps_manifest.get("cli_tools", []):
                ok, msg = run_cmd(cli_tool["install_command"], target, args.dry_run)
                (summary["upstream_ok"] if ok else summary["upstream_failed"]).append(f"{cli_tool['id']}: {cli_tool['install_command']}")

    # Non-destructive project notice: never overwrite CLAUDE.md, GEMINI.md, or AGENTS.md
    print("\n=== Installation Summary ===")
    print(f"Installed/Updated : {len(summary['installed'])}")
    print(f"Already up-to-date: {len(summary['unchanged'])}")
    print(f"Skipped (stack)   : {len(summary['skipped'])} ({', '.join(summary['skipped']) if summary['skipped'] else 'none'})")
    if args.with_upstream:
        print(f"Upstream OK       : {len(summary['upstream_ok'])}")
        print(f"Upstream Failed   : {len(summary['upstream_failed'])}")
        for err in summary["upstream_failed"]:
            print(f"  - {err}")

    if not args.dry_run:
        validate_script = TOOLKIT_ROOT / "scripts" / "validate.py"
        if validate_script.exists():
            subprocess.run([sys.executable, str(validate_script), "--target", str(target), "--scope", args.scope], check=False)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
