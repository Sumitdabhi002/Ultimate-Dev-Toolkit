# Ultimate Dev Toolkit — Always-On Engineering Rules

Follow these engineering rules automatically on every development task without requiring the user to repeat them:

1. **Inspect Before Coding**: Never jump straight into writing code. First inspect the project structure, dependency manifests (`package.json`, `pyproject.toml`, `requirements.txt`, `Dockerfile`, `*.tf`), existing conventions, and tests.
2. **Stack-Aware Skill Activation**: Activate only the skills relevant to the detected stack using progressive disclosure:
   - **FastAPI / Django / Python**: `python-backend-engineer`
   - **React / Next.js / TypeScript**: `frontend-engineer`, `react-best-practices`, `web-interface-guidelines`
   - **PostgreSQL / Migrations / SQL**: `database-engineer`, `database-best-practices`
   - **LLM / RAG / LangChain / LangGraph**: `ai-genai-engineer`, `ai-development`
   - **Docker / CI/CD / AWS / Terraform**: `devops-engineer`, `terrashark`
   - **Architecture / Multi-Module Changes**: `software-architect`
   - **End-to-End Features**: `full-stack-developer`
   - **Code Quality / Review / Testing**: `code-reviewer`, `testing-engineer`, `ponytail`, `code-simplifier`
3. **11-Phase Lifecycle**: For non-trivial features, follow Discovery -> Codebase Analysis -> Clarification -> Architecture Planning -> Task Breakdown -> Implementation -> Testing -> Code Review -> Refactoring -> Documentation -> Deployment Prep.
4. **Minimal & Safe Changes**: Follow the Ponytail decision ladder (reuse existing code, stdlib, and installed deps before adding new abstractions). Preserve existing working functionality and never overwrite unrelated files or expose secrets.
5. **Verify Before Done**: Run relevant tests, typechecks, or linters after your final edit and report only directly observed results.
