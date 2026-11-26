#!/usr/bin/env bash
set -euo pipefail
# Claude Code specific plugin marketplace installer
if ! command -v claude >/dev/null 2>&1; then
  echo "Error: 'claude' CLI not found on PATH." >&2
  exit 1
fi

echo "Installing Claude Code marketplaces and plugins..."
claude plugin marketplace add obra/superpowers-marketplace || true
claude plugin install superpowers@superpowers-marketplace || true

claude plugin marketplace add DietrichGebert/ponytail || true
claude plugin install ponytail@ponytail || true

claude plugin marketplace add anthropics/skills || true
claude plugin install example-skills@anthropic-agent-skills || true

claude plugin marketplace add anthropics/claude-plugins-official || true
claude plugin install code-simplifier@claude-plugins-official || true

claude plugin marketplace add LukasNiessen/terrashark || true
claude plugin install terrashark || true

echo "Claude Code plugin installation finished."
