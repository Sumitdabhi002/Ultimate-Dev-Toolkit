# Troubleshooting

## Windows PowerShell Execution Policy
If `.\install.ps1` is blocked by execution policy, run:
```powershell
powershell -ExecutionPolicy Bypass -File .\install.ps1
```
Or invoke Python directly:
```powershell
python scripts\setup.py
```

## `claude` or `npx` Not Found
The core custom skills install with **Python only** (zero Node/Claude requirement). Upstream `--with-upstream` commands automatically skip tools that are not on `PATH` and print a notice.

## Validation Errors
Run `python scripts/validate.py` from the toolkit root to verify all manifests and `SKILL.md` frontmatter.
