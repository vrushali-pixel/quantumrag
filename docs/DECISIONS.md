# DECISIONS

A log, newest last. One entry per decision or change of course: **what, why, what else was considered, what would make us revisit it.** Locked decisions are summarised on `RELEASE_BOARD.md`; the reasoning lives here.

*Why this file matters for you: interviewers ask "why X and not Y?" — every answer is here, in your words.*

Format:
```
### YYYY-MM-DD · <ID or story> · <title>
**Decision:** …
**Why:** …
**Considered:** …
**Revisit if:** …
```

---

### 2026-12-08 · D1 · Free-forever core
**Decision:** the core path uses only open-source or free-forever, self-hostable software. Hosted/free-tier/credit services are optional, behind an interface, with an open fallback. Test: works with no API keys.
**Why:** free tiers change without notice (2026: Hugging Face Docker Spaces went paid; Oracle halved its free VM). The repo must still run when an interviewer clones it a year from now.
**Considered:** building around NVIDIA NIM credits or Groq/Gemini free tiers — faster to start, but credits run out.
**Revisit if:** never for the core path; optional backends can be added freely.

### 2026-12-08 · D3 · Core stack
**Decision:** FastAPI, Celery, Valkey, PostgreSQL + pgvector, Alembic.
**Why:** all open source; FastAPI already familiar; one transactional database for documents and vectors; Alembic for safe schema changes.
**Considered:** Redis (licence moved to AGPL/SSPL → Valkey, its BSD fork); Milvus/Qdrant (extra service, not needed under ~1M chunks); RQ/Arq instead of Celery (lighter, but fewer routing/retry features we need for separate queues).
**Revisit if:** R3 benchmarks show pgvector can't meet latency/recall at our scale.

### 2026-12-08 · D4 · Dev machine
**Decision:** Windows + WSL2 Ubuntu; repo in `~/code`; WSL capped ~8 GB; Ollama on Windows.
**Why:** CUDA-Q needs Linux; prod is Linux; `/mnt/c` is slow for Docker/git. Hardware checked: 16 GB RAM, 1 TB SSD, no NVIDIA GPU.
**Considered:** native Windows Python (CUDA-Q unsupported); dual boot (more disruption).
**Revisit if:** hardware changes.

### 2026-12-08 · D6 · Budget ₹0
**Decision:** no hardware, paid GPU hours, APIs or hosting.
**Why:** Vrushali's constraint. 16 GB RAM / SSD can't substitute for an NVIDIA GPU, so GPU-only work uses free notebooks; if those vanish, ship CPU baselines + compiled GPU code and add GPU numbers later.
**Considered:** rented RTX 4090 (~$0.34/hr, ~₹1.3–2.6k total); buying an RTX 3060 (~₹26–42k + a desktop).
**Revisit if:** budget changes.

### 2026-12-08 · D7 · Models
**Decision:** defaults Qwen3.5-4B (LLM), granite-embedding-small-english-r2 (embedder), bge-reranker-v2-m3 (reranker); challengers per slot; final choice by our own R1 eval.
**Why:** Apache/MIT licences (D1); fit a 16 GB CPU laptop; the embedder's long context fixes audit bug B3 (silent truncation at 256 tokens). Choosing by our eval, not leaderboards, because leaderboard gains don't reliably transfer to a specific corpus.
**Considered:** Llama 3.2 (custom licence), Gemma/EmbeddingGemma (custom terms), jina-embeddings-v5 (non-commercial), MiniLM (256-token limit).
**Revisit if:** the R1 eval says so (DECISIONS entry, not a change request), or a default is unavailable on install day.

### 2026-12-08 · D8 · Release plan
**Decision:** R0 Foundation → R1 RAG → R2 Agent → R3 GPU stack → R4 QEC + CUDA. Order fixed, pace dynamic (~10 weeks as a guide).
**Why:** dependency order and hiring value; GPU-only work last because of D6; NVIDIA India job posts emphasise agentic RAG, eval/regression testing and production services (Discovery · Market Read).
**Considered:** original 8-week plan (no agent, no guardrails, no eval gate, no QEC).
**Revisit if:** re-planning after any release.

### 2026-12-08 · Kickoff · Draft prototype is reference only
**Decision:** the pre-planning draft code does not enter this repo; each piece is rebuilt in its story with audit findings fixed.
**Why:** the audit found 3 bugs (cache stores failures; cache ignores new papers; silent chunk truncation) and missing reliability (stuck jobs, no migrations). Rebuilding is also how the components are learned.
**Considered:** importing it and fixing in place — faster, but you'd inherit code you didn't write.
**Revisit if:** —

### 2026-12-08 · Process · Claude Code as pair programmer
**Decision:** Vrushali uses Claude Code in her terminal alongside the chat. Claude Code may write boilerplate/setup (config, Makefile, CI, Docker, scaffolding) on request, explaining every line; Vrushali writes first the code each story's Learn block covers; she answers interview questions herself. The chat edits only `docs/` on `develop`; Claude Code works only on the story branch.
**Why:** faster progress on parts that aren't the learning goal, without losing the ability to explain and rebuild the core; one writer per file avoids merge conflicts.
**Considered:** Vrushali types everything (slowest); Claude Code writes everything (fastest, but code she couldn't defend in interviews).
**Revisit if:** learning slips (can't answer interview questions) → tighten; or boilerplate still slows her down → loosen.

### 2026-12-08 · S2 · Developer tooling dependencies
**Decision:** uv (MIT / Apache-2.0) for Python + packages + lock file; ruff (MIT) for lint + format; mypy (MIT) for strict type checking; pytest (MIT) for tests. All dev-only.
**Why:** all open source (D1); uv gives one tool for Python version, virtualenv and a cross-platform lock file that CI installs exactly (`uv sync --locked`); ruff replaces flake8 + isort + pydocstyle + black in one fast tool; mypy strict catches type bugs early.
**Considered:** pip + venv + pip-tools (more tools, slower); Poetry (heavier, slower resolver); pyright (fine alternative to mypy; mypy chosen as the more common default in Python backend roles).
**Revisit if:** a tool blocks Python 3.12 support or CI time becomes a problem.
