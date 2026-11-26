#!/usr/bin/env bash
set -euo pipefail
# Cursor / VS Code project-local Agent Skills installer (.agents/skills)
REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
exec "$REPO_ROOT/install.sh" --scope project "$@"
