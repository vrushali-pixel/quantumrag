# QuantumRAG

A research assistant for quantum computing, built to production standard and fully free to run.

1. **Ask** questions over quantum papers and CUDA-Q docs → answers with page citations.
2. **Act**: an agent that searches, writes and runs CUDA-Q code in a sandbox, or runs a benchmark.
3. **Accelerate**: measured GPU speed-ups (embeddings, vector search, LLM serving, a custom CUDA kernel, quantum simulation).
4. **Correct errors**: a surface-code experiment with CUDA-Q QEC.

> **Status:** Kickoff done, building **R0 · Foundation**. See [`docs/RELEASE_BOARD.md`](docs/RELEASE_BOARD.md).

## Principles
- **Free forever (D1):** clone it, run `docker compose up` with no API keys, and it works.
- **₹0 (D6):** no paid hardware, GPU hours or services.
- **Measured, not claimed:** every "better" or "faster" has an eval or benchmark number behind it.
- **Built to be explained:** every component has a story that says what it teaches and what an interviewer will ask.

## Stack
FastAPI · Celery · Valkey · PostgreSQL + pgvector · Alembic · Ollama (Qwen3.5-4B) · granite-embedding-small-r2 · bge-reranker-v2-m3 · CUDA-Q · NVIDIA open-source GPU libraries (R3+)

## How this repo teaches
| Where | What you learn there |
|---|---|
| [`docs/STORIES.md`](docs/STORIES.md) | Each story has a **Learn** block: concepts, what to read first, and one interview question to answer in your own words |
| [`docs/GLOSSARY.md`](docs/GLOSSARY.md) | Every term in one plain line: RAG, quantum, infra, GPU |
| [`docs/DECISIONS.md`](docs/DECISIONS.md) | Why each choice was made and what else was considered — the "why" interviewers ask about |
| [`docs/RELEASE_BOARD.md`](docs/RELEASE_BOARD.md) | Where the project is, and the rules each release must keep |
| Code (from R0-S2) | Every module starts with a docstring: what it does, the concept behind it, the story that built it |

## Releases
| Release | What | Status |
|---|---|---|
| R0 Foundation | Repo, Docker stack, database, migrations, CI, job recovery, auth | ▶ in progress |
| R1 RAG | Ingest, hybrid search + reranker, citations, guardrails, eval gate | outlined |
| R2 Agent | Agent + MCP tools, CUDA-Q "Run it" in a sandbox | outlined |
| R3 GPU stack | TensorRT, cuVS, TensorRT-LLM, CPU vs GPU quantum simulation | titled |
| R4 QEC + CUDA | Surface-code experiment, custom CUDA top-k kernel + Nsight | titled |

## Working on this repo
Start with [`AGENTS.md`](AGENTS.md): setup, read order, branches, and the gates every change passes.
