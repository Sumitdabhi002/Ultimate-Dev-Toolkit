# Security Guidelines

1. **Zero Hardcoded Secrets**: Never commit API keys, tokens, passwords, or `.env` files. Load secrets from environment variables or secret managers.
2. **Input Validation**: Validate and sanitize all external inputs (HTTP bodies, query params, CLI args, webhook payloads) at trust boundaries.
3. **AuthN & AuthZ**: Verify both authentication and resource-level authorization on every protected endpoint.
4. **Injection Prevention**: Use parameterized queries (ORM / prepared statements); avoid shell interpolation (`shell=True`) with untrusted input.
5. **Supply Chain Hygiene**: Inspect third-party installation scripts before running; pin or record dependency versions where practical.
6. **Safe Defaults**: Run containers as non-root, enable CORS allowlists explicitly, and never expose stack traces in production responses.
