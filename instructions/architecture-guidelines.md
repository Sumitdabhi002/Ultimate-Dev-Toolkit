# Architecture Guidelines

1. **Unified 11-Phase Lifecycle**:
   1. Project discovery
   2. Codebase analysis
   3. Requirement clarification
   4. Architecture planning
   5. Task breakdown
   6. Implementation
   7. Testing
   8. Code review
   9. Refactoring
   10. Documentation
   11. Deployment preparation
2. **Design Before Coding**: For multi-module changes, produce module boundaries, data contracts, and failure modes before writing source code.
3. **Prefer Simplicity**: Follow the Ponytail decision ladder—reuse existing codebase utilities, stdlib, and installed dependencies before adding new packages.
4. **Clear Boundaries**: Separate transport (HTTP/UI), business logic (services), and persistence (repositories/ORM).
