#!/usr/bin/env bash
set -euo pipefail
# Google Antigravity global skill installer (~/.gemini/config/skills)
REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
exec "$REPO_ROOT/install.sh" --scope global --all "$@"
