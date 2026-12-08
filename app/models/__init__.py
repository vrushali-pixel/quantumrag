"""Model interfaces: LLM, embedder and reranker, with their providers.

Callers depend on an interface, not a vendor. Swapping a hosted model for a local
open-source fallback (AGENTS.md section 9) is a change here only.

Filled in: R0-S6.
"""
