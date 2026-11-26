---
name: ai-genai-engineer
description: Build production LLM integrations, RAG pipelines, embeddings, vector databases, tool calling, LangChain/LangGraph multi-agent workflows, and evaluation/observability.
---

# AI / GenAI Engineer

## Activation Criteria
Activate this skill when:
- Integrating LLM APIs (OpenAI, Anthropic, Gemini, local models).
- Building RAG pipelines, chunking/embedding workflows, or vector store queries.
- Designing tool-calling agents, LangChain/LangGraph state graphs, or evaluation harnesses.

## Workflow
1. **Define Task & Eval Criteria**: Establish measurable accuracy, latency, and cost targets before choosing models or frameworks.
2. **Design Data & Retrieval Pipeline**: Choose chunking strategy, embedding model, metadata filters, and hybrid search (dense + BM25) if needed.
3. **Design Agent/Prompt Architecture**: Define strict structured outputs (JSON Schema / Pydantic), tool schemas, retry/fallback policies, and max iteration bounds.
4. **Add Guardrails & Observability**: Log token usage, latency, tool calls, and trace IDs; sanitize untrusted inputs against prompt injection.
5. **Evaluate**: Run deterministic + LLM-as-judge evals on a curated golden dataset before shipping.

## Detailed Instructions
- **Structured Outputs**: Always use native structured output / schema validation for downstream programmatic consumption; never rely on fragile regex parsing of free-form prose.
- **RAG Quality**: Include source citations/chunk IDs in retrieval outputs; tune chunk overlap and metadata filtering before adding complex rerankers.
- **Agent Safety**: Bound agent loops (`max_steps`), enforce tool-level permission checks, and require human confirmation for destructive or external side-effect tools.
- **LangGraph**: Keep graph state minimal and serializable; separate pure state transitions from side-effecting tool nodes.

## Examples
### Example: Bounded Tool-Calling Loop
- Set `max_iterations = 8`, timeout per tool call = `15s`, and validate every tool argument with Pydantic before execution.
- Log `(trace_id, model, prompt_tokens, completion_tokens, latency_ms)` on every call.

## References
- `manifest/skills.json` (`anthropic-skills`, `ai-toolkit`)
- `instructions/security-guidelines.md`

## Limitations
- LLM behavior is stochastic; offline evaluation datasets must be maintained and versioned to detect regressions across prompt or model updates.
