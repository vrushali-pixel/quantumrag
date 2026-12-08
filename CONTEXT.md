# CONTEXT.md — what exists now

*Updated 2026-12-08 at Kickoff. Update at the end of every release.*

## In this repo
- Planning files only: `README.md`, `CLAUDE.md`, `AGENTS.md`, this file, and `docs/` (7 files).
- **No application code yet.** R0-S2 creates the skeleton.

## Outside this repo (inputs, not code to copy)
- A **draft prototype** (~900 lines: chunker, heap top-k, token bucket, LLM fallback chain) was written before planning. It was audited (Discovery · Code Audit, in the chat project): the algorithms are sound, the service is not. **It is a reference, not a starting point** — each piece is rebuilt in its story, by Vrushali, with the audit's findings fixed.
- Planning inputs live in the chat project "Job Preparation → QuantumRAG/": Master Brief, NVIDIA Market Read, Code Audit, Decisions draft, Playbook.
- An offline retrieval test of the draft scored 68% hit rate@5 with TF-IDF on the Qiskit textbook + CUDA-Q docs. **Not a baseline for the real system** (different embedder, truncation bug B3).

## Known contradictions (the newer source wins)
| Older source says | Now | Winner |
|---|---|---|
| Original 8-week plan: v1 in week 2, MiniLM embeddings, Redis, pypdf only | D7 granite-small embeddings, D3 Valkey, D8 ~10-week dynamic plan, parser compared in R1 | Locked decisions |
| Draft code: `create_all`, chars-based chunking, cache bugs B1/B2 | Alembic (D3), token-based chunking, corpus-versioned cache | Stories R0/R1 |
| Earlier "rent a GPU" option | D6 ₹0: free GPU notebooks only | D6 |

## Hardware reality (D4)
Windows + WSL2, 16 GB RAM, 1 TB SSD, **no NVIDIA GPU**. R0–R2 run fully on the laptop. GPU work (R3, part of R4) runs on free notebooks via `gpu/` (D5, proposed).
