"""QuantumRAG service: retrieval-augmented Q&A over quantum computing documentation.

Each subpackage owns one concern so that a change in one layer (HTTP, storage,
background jobs, model providers, ingestion, retrieval) does not ripple into the
others. Dependencies point inwards: ``api`` calls the domain packages; the domain
packages never import ``api``.

Built in: R0-S2 (skeleton).
"""
