#!/usr/bin/env python3
"""Update Ultimate Dev Toolkit from git and re-sync installed skills."""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

TOOLKIT_ROOT = Path(__file__).resolve().parent.parent


def main() -> int:
    parser = argparse.ArgumentParser(description="Update Ultimate Dev Toolkit and re-sync skills.")
    parser.add_argument("--target", type=Path, default=Path.cwd(), help="Target project directory")
    parser.add_argument("--scope", choices=["project", "global"], default="project")
    parser.add_argument("--with-upstream", action="store_true", help="Also update upstream npx/claude skills")
    args = parser.parse_args()

    if (TOOLKIT_ROOT / ".git").exists():
        print("Pulling latest toolkit changes...")
        proc = subprocess.run(["git", "pull", "--ff-only"], cwd=str(TOOLKIT_ROOT), capture_output=True, text=True)
        if proc.returncode != 0:
            print(f"Warning: git pull failed: {proc.stderr.strip()}")
        else:
            print(proc.stdout.strip() or "Already up to date.")
    else:
        print("Toolkit is not a git clone; skipping git pull and re-syncing local files.")

    cmd = [sys.executable, str(TOOLKIT_ROOT / "scripts" / "setup.py"), "--target", str(args.target), "--scope", args.scope]
    if args.with_upstream:
        cmd.append("--with-upstream")
    return subprocess.run(cmd, check=False).returncode


if __name__ == "__main__":
    raise SystemExit(main())
