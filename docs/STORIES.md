# STORIES

## Conventions
- Template: **Pre-checks · Goal · Rules · Context · Build · Acceptance criteria · Test checklist · Notes**, plus a **Learn** block in this repo.
- **Rules come before Build.** Every rule has at least one acceptance criterion; every criterion has a test step.
- A story locks (🔒) only when Vrushali says so, after Claude runs the **G1 check** and every finding is closed. Never batched.
- **Learn block:** *Concepts* (look each up in `GLOSSARY.md`), *Read first* (≤ 3 things, official docs preferred), *Interview question* (answer it in your own words in the PR description — part of the completion gate).
- Build lists *what* to create, not the code. Vrushali writes the code.
- Locked decisions (`RELEASE_BOARD.md`) bind every story and aren't repeated here.

---

## R0 · Foundation

### S1 · Dev machine ready *(R0)* — ✅ 2026-12-08 (interview answer pending)
**Pre-checks:** CPU virtualization enabled in BIOS/UEFI (Task Manager → Performance → CPU → "Virtualization: Enabled"). WSL2 can't start without it.
**Goal:** the laptop runs Linux tools, Docker and the editor exactly as AGENTS.md §3 describes, so every later story works the same way here and on a server.
**Rules:**
- All project commands run inside WSL2 Ubuntu; the repo lives under `~/code`, never under `/mnt/c`.
- WSL2 uses at most ~8 GB RAM, leaving room for Windows and Ollama.
- The `docker` command works inside Ubuntu (Docker Desktop's WSL2 engine with Ubuntu integration on).
- Ollama on Windows is reachable **from a container** (that's how the app will call it).
- Ollama is **not** reachable from other devices on the network.
- Git commits carry Vrushali's name and her **GitHub noreply email** (`<id>+vrushali-pixel@users.noreply.github.com`); her personal email never appears in the public history.
**Context:** D4. Laptop: 16 GB, no NVIDIA GPU, Ollama already installed.
**Build:** steps in AGENTS.md §3. No code.
**Acceptance criteria:**
1. `wsl -l -v` (PowerShell) shows Ubuntu, VERSION 2.
2. In Ubuntu, `free -g` shows total ≈ 8 GB.
3. `docker run --rm hello-world` succeeds inside Ubuntu.
4. `docker run --rm curlimages/curl -s http://host.docker.internal:11434/api/tags` returns JSON.
5. Windows Firewall has no inbound rule allowing Ollama on **Public** networks (Windows Security → Firewall → Allow an app; Ollama unticked for Public).
6. In the repo: `pwd` shows `/home/<you>/code/quantumrag` and `git branch --show-current` prints `develop`.
7. `git config user.name` shows `Vrushali`; `git config user.email` ends in `@users.noreply.github.com`; GitHub → Settings → Emails has "Keep my email addresses private" and "Block command line pushes that expose my email" on.
**Test checklist:**
- [x] 1 · [x] 2 · [x] 3 · [x] 4 · [x] 5 · [x] 6 · [x] 7 — verified 2026-12-08 (chat). 1: implied by Docker's Ubuntu integration (WSL2-only). 2: `free -g` total 7. 3: hello-world OK. 4: Ollama `/api/tags` returned JSON from a container. 5: Ollama firewall rule disabled, firewall on for all profiles. 6: `/home/vrushali/code/quantumrag`, `develop`. 7: `Vrushali`, `152617725+vrushali-pixel@users.noreply.github.com`; GitHub private email + push block on. Also: WSL swap set to 8 GB.
- [ ] Interview question answered in Vrushali's own words — **deferred by Vrushali 2026-12-08; due before R0 release (G5)**
**Learn:**
- *Concepts:* WSL2, virtual machine vs container, Docker image vs container, host networking (`host.docker.internal`)
- *Read first:* Microsoft "Install WSL"; Docker Desktop "WSL 2 backend"; Docker "Get started — what is a container"
- *Interview question:* "What is the difference between a virtual machine and a container, and why does Docker on Windows need WSL2?"
**Notes:**
- If check 4 fails, Ollama may be listening only on `127.0.0.1`. Set `OLLAMA_HOST=0.0.0.0` on Windows and restart it — **but** that also opens it to your Wi-Fi network, so check 5 then matters: Windows Firewall must block it on Public networks.
- The 8 GB WSL cap sets the R2 simulator experiment's edge: statevector at 29 qubits needs ~8 GB and will hit the cap — that boundary is part of what the experiment shows.

**G1 check (2026-12-08):**
| # | Finding | Type | Status |
|---|---|---|---|
| F1 | Rule said Ollama reachable "from WSL and a container", but only the container was tested — and the app only needs the container | fix in story | ✅ rule narrowed |
| F2 | AC used `git log` to show the branch; wrong command | fix in story | ✅ `git branch --show-current` |
| F3 | The `OLLAMA_HOST=0.0.0.0` workaround exposes Ollama to the local network (e.g. café Wi-Fi) | fix in story | ✅ new rule + AC 5 |
| F4 | Public repo: commits expose the author email forever. Use GitHub's private noreply email? | question for Vrushali | ✅ answered: noreply (rule + AC 7) |
| F5 | WSL2 needs BIOS virtualization; failing here blocks everything | fix in story | ✅ pre-check added |
| — | Checks 5 (who/when), 7 (data), 8 (UI): nothing beyond F4 | — | — |

**Locked 2026-12-08 by Vrushali** — all findings closed.

---

### S2 · Repo skeleton + quality tooling + CI *(R0)* — 🔒 2026-12-08
**Pre-checks:** S1 ✅ (interview answer pending — due before R0 release).
**Goal:** an empty but correctly shaped Python project where `make check` (lint + types + tests) runs locally and in GitHub Actions on every PR.
**Rules:**
- One command, `make check`, runs ruff (lint + format check), mypy, and pytest; it exits non-zero on any failure.
- CI runs the same `make check` on every push and PR to `develop` and `main`, and fails if `uv.lock` is out of date.
- **Python 3.12**, and every dependency, are pinned in one place (`pyproject.toml` + `uv.lock`).
- Every module and package starts with a docstring (what it does, the concept behind it, the story that built it) — **enforced by ruff**, not by memory.
- mypy runs in **strict** mode on `app/`; tests are type-checked less strictly.
- Line endings are LF in the repo whatever editor wrote the file.
- `.env`, secrets, uploads, model files and caches are git-ignored; `.env.example` documents every setting with no real values.
- Tests marked `integration` are skipped by `make check` until S3 gives CI a database; `make test-integration` runs them.
- Every new dependency gets a one-line `DECISIONS.md` entry with its licence (AGENTS.md §9).
**Context:** D3, D1. The draft prototype is a reference only (CONTEXT.md).
**Build:** create this tree yourself (this *is* the exercise):
```
quantumrag/
├── pyproject.toml        # metadata, Python 3.12, deps, ruff/mypy/pytest config
├── uv.lock
├── Makefile              # check, lint, fmt, typecheck, test, test-integration (later stories add up/down/migrate)
├── .env.example
├── .gitignore
├── .gitattributes        # * text=auto eol=lf
├── .github/workflows/ci.yml
├── app/                  # the service
│   ├── __init__.py
│   ├── core/             # config, logging, request IDs (S3)
│   ├── api/              # HTTP routes only — no business logic (S3)
│   ├── db/               # models + session (S4)
│   ├── jobs/             # Celery app + tasks (S5)
│   ├── models/           # model interfaces: LLM, embedder, reranker (S6)
│   ├── ingest/           # R1
│   └── retrieval/        # R1
└── tests/
    ├── unit/
    └── integration/
```
Each `app/` package gets an `__init__.py` whose docstring says what will live there and why it's separate. Add one trivial unit test and one `@pytest.mark.integration` placeholder test. Folders that aren't Python packages (`migrations/`, `eval/`, `gpu/`, `bench/`) are created by the stories that need them — git doesn't keep empty folders.
**Acceptance criteria:**
1. On a clean clone: `uv sync --locked && make check` passes.
2. An unused import makes `make check` fail (ruff); a wrong type hint makes it fail (mypy); a package without a docstring makes it fail (ruff `D` rules). Each shown, then reverted.
3. A PR to `develop` shows the CI job; it goes red on a failing test and green when fixed.
4. Changing a dependency in `pyproject.toml` without re-locking makes CI fail.
5. `git status` after creating `.env` shows it as ignored.
6. `make check` deselects the integration placeholder (pytest shows it as *deselected* via `-m 'not integration'`); `make test-integration` runs it. *(Wording fixed 2026-12-08: "deselected" is pytest's actual term; no conftest hook needed.)*
7. `git ls-files --eol` shows `i/lf` for every text file.
8. `DECISIONS.md` has one line each for uv, ruff, mypy, pytest with licences — *added from the chat project on `develop` (docs lane), 2026-12-08.*
**Test checklist:** [ ] 1 · [ ] 2 (three failures shown, then reverted) · [ ] 3 (red then green) · [ ] 4 · [ ] 5 · [ ] 6 · [ ] 7 · [ ] 8
**Learn:**
- *Concepts:* package vs module, dependency pinning and lock files, linting vs type checking vs testing, strict typing, test markers, CI, line endings (CRLF vs LF)
- *Read first:* uv docs "Working on projects"; Ruff "Configuring Ruff" (+ the `D` pydocstyle rules); GitHub Actions "Building and testing Python"
- *Interview question:* "Why separate the API layer from business logic, and what does CI protect you from that local testing doesn't?"
**Notes:**
- CI plan as discussed: same `make check` locally and in CI; prove it with red→green and a stale-lock failure; CI grows per RELEASE_BOARD (integration job S3, migrations S4, eval gate R1, image build + deploy at R1 go-live).
- After this story merges, add "Require status checks to pass" (the CI job) to `main`'s protection — it can only be selected once the check has run once.
- Ask Claude to explain any config line you don't understand before committing it.

**G1 check (2026-12-08):**
| # | Finding | Type | Status |
|---|---|---|---|
| F1 | Python version wasn't stated. CUDA-Q (R2) supports 3.11–3.13; 3.12 has the widest wheel coverage for torch / sentence-transformers / cudaq | fix in story | ✅ Python 3.12 (object if you prefer 3.13) |
| F2 | "Every module has a docstring" had no automatic test — it would rot | fix in story | ✅ ruff `D` rules + AC 2 |
| F3 | "Pinned in one place" had no test; a stale lock would slip through | fix in story | ✅ `uv sync --locked` in CI + AC 4 |
| F4 | Makefile listed `up/down/migrate` that can't work yet → broken commands on day one | fix in story | ✅ only check/lint/fmt/typecheck/test targets now |
| F5 | Windows editors can write CRLF line endings → noisy diffs, broken shell scripts in containers | fix in story | ✅ `.gitattributes` + AC 7 |
| F6 | Integration tests would fail in CI before S3 provides a database | fix in story | ✅ `integration` marker, skipped by default + AC 6 |
| F7 | Empty `migrations/ eval/ gpu/ bench/` folders aren't kept by git; they belong to later stories | fix in story | ✅ removed from S2 tree |
| F8 | New dependencies (uv, ruff, mypy, pytest) need DECISIONS lines with licences (AGENTS §9, D1) | fix in story | ✅ rule + AC 8 |
| F9 | mypy strictness wasn't set; strict from day one is cheaper than retrofitting | fix in story | ✅ strict on `app/` (object if you want it lighter) |
| F10 | GitHub **secret scanning + push protection** (free on public repos) would block a pushed API key automatically | question for Vrushali | ✅ moved out of S2 (repo setting, not story scope) → open decision on RELEASE_BOARD |
| — | Check 5 (who/when): only Vrushali pushes; CI is free for public repos (D6). Check 8 (UI): none. | — | — |

**Locked 2026-12-08 by Vrushali.**

### S3 · Compose stack: api, worker, postgres+pgvector, valkey *(R0)* — ✎
**Pre-checks:** S2 ✅. D9 (DESIGN.md API conventions) proposed — lock with this story.
**Goal:** `make up` starts four containers; `GET /health` reports each dependency's status honestly.
**Rules:**
- `make up` starts api, worker, postgres (with pgvector) and valkey; `make down` stops them; data survives a restart (named volumes).
- `/health` checks the database and valkey for real (a query and a ping), not just "process is alive"; it returns 200 only if both are reachable, and 503 with which one failed otherwise.
- The stack starts with **no API keys** set (D1).
- Every request gets a request ID, returned in a header and included in every log line for that request.
- Errors follow DESIGN.md's error format.
- The API waits for the database to be healthy before accepting traffic.
**Context:** D3, D1. Ollama runs on Windows, not in compose (D4).
**Build:** `Dockerfile` (multi-stage, non-root user), `docker-compose.yml`, `app/main.py` (app factory + lifespan), `app/core/config.py` (pydantic-settings), `app/core/logging.py` (JSON logs + request ID middleware), `app/api/health.py`.
**Acceptance criteria:**
1. `make up` → 4 containers healthy within 60 s.
2. `curl -i localhost:8000/health` → 200, body lists `db: ok`, `valkey: ok`, plus an `X-Request-ID` header.
3. `docker compose stop postgres` → `/health` returns 503 naming `db`; starting it again → 200.
4. With `.env` containing no keys at all, the stack starts and `/health` is 200.
5. One request's log lines all share its request ID.
6. `make down && make up` → data in postgres is still there (create a test table first).
**Test checklist:** [ ] 1–6, with outputs in the PR. Integration test for `/health` with a stopped dependency.
**Learn:**
- *Concepts:* Docker Compose, healthchecks, named volumes, liveness vs readiness, structured logging, correlation/request IDs, app factory + lifespan
- *Read first:* Docker "Compose file reference: healthcheck, depends_on"; FastAPI "Lifespan events"; pgvector README "Getting started"
- *Interview question:* "What's the difference between a liveness and a readiness check, and why did you make `/health` actually query the database?"

---

### S4 · Schema v1 + Alembic *(R0)* — ✎
**Pre-checks:** S3 ✅.
**Goal:** the database schema exists only through versioned migrations, with tables ready for R1 ingest.
**Rules:**
- The schema is created and changed only by Alembic migrations; the app never calls `create_all`.
- `documents`: id, filename, **content_hash (unique)**, status, error, num_chunks, created_at, updated_at, `status_changed_at`.
- `status` is one of `pending · running · done · failed` and nothing else (database-level constraint).
- `chunks`: id, document_id (cascade delete), page, chunk_index, content, token_count, embedding (vector, dimension from config). `(document_id, chunk_index)` is unique.
- Deleting a document deletes its chunks; no orphan chunks can exist.
- The vector dimension comes from config (`EMBED_DIM`) and is checked against the model in S6.
- A `corpus_version` counter exists (for R1 cache invalidation).
**Context:** D3, audit findings E1, R3 (dedup), Q5 (dimension). R1 outline: ingest, cache.
**Build:** `alembic init`, `migrations/env.py` wired to settings, `app/db/models.py`, `app/db/session.py`, first migration (`CREATE EXTENSION vector` + tables + constraints + HNSW index on `embedding` with cosine ops), `make migrate`.
**Acceptance criteria:**
1. On an empty database, `make migrate` creates all tables; `alembic current` shows head.
2. Inserting a second document with the same `content_hash` fails.
3. Setting `status = 'weird'` fails.
4. Deleting a document removes its chunks.
5. `alembic downgrade -1` then `upgrade head` works on an empty database (dev only).
6. The HNSW index exists (`\d chunks` shows it).
**Test checklist:** [ ] 1–6 as integration tests against the compose database.
**Learn:**
- *Concepts:* migrations, constraints (unique, check, foreign key + cascade), idempotency, vector column, HNSW index, cosine distance
- *Read first:* Alembic "Tutorial"; PostgreSQL "Constraints"; pgvector README "HNSW"
- *Interview question:* "Why enforce `status` and uniqueness in the database rather than only in Python? What breaks if you don't?"
**Notes:** schema change → AGENTS.md §7 before merge.

---

### S5 · Job lifecycle + recovery *(R0)* — ✎
**Pre-checks:** S4 ✅.
**Goal:** a document's background job can never get stuck: every job ends `done` or `failed`, even if a worker crashes or the queue was down.
**Rules:**
- A document moves only `pending → running → done | failed`, and `failed → pending` on retry; no other transitions.
- Creating a document and scheduling its job can't half-happen: if the queue is down, the document is still picked up later (outbox or sweeper).
- A job stuck in `running` longer than its time limit is returned to `pending` (up to N attempts) and then `failed` with a reason.
- Retries happen only for temporary errors; bad input fails at once with a readable error.
- Running the same job twice gives the same result as once (idempotent).
- Separate Celery queues exist for `ingest` and (later) `quantum`.
**Context:** audit R1, R2. R2 outline needs a `quantum` queue. The ingest task body is a placeholder until R1 (e.g. sleeps, then marks `done`).
**Build:** `app/jobs/celery_app.py` (queues, acks_late, time limits), `app/jobs/tasks.py` (placeholder ingest), `app/jobs/state.py` (allowed transitions as a single function), a periodic sweeper (Celery beat), `POST /documents/fake` dev-only endpoint to create a test job.
**Acceptance criteria:**
1. Creating a fake document → it reaches `done`.
2. Kill the worker mid-job (`docker compose kill worker`), restart → the job finishes or is re-queued; nothing stays `running` past the limit.
3. Stop valkey, create a document, start valkey → the document is processed.
4. A task raising a "bad input" error → `failed` immediately with the message; a "temporary" error → retried, then `failed` after N attempts.
5. An invalid transition (e.g. `done → running`) raises an error in code and is covered by a unit test.
6. Running the same task twice → one result, no duplicates.
**Test checklist:** [ ] 1–6; unit tests for the transition function; integration tests for 2–4.
**Learn:**
- *Concepts:* state machine, at-least-once delivery, idempotency, ack late, visibility timeout, outbox pattern, sweeper/reaper, exponential backoff
- *Read first:* Celery "Tasks: retrying" and "acks_late"; microservices.io "Transactional outbox"
- *Interview question:* "Your worker dies halfway through a job. Walk me through exactly what happens in your system and why nothing is lost or done twice."

---

### S6 · Model runtime wiring (D7 defaults, no API keys) *(R0)* — ✎
**Pre-checks:** S3 ✅ (S4 for the dimension check).
**Goal:** the LLM, embedder and reranker are reachable through one interface each, using the D7 defaults on the laptop, and `/health` reports them.
**Rules:**
- Each model slot (LLM, embedder, reranker) is an interface; the default implementation runs locally with no API key.
- Optional hosted LLM backends (NIM, Groq) are used only if their key is set, and never required (D1).
- The embedder's output dimension must equal `EMBED_DIM`; if not, the app refuses to start with a clear message.
- The embedder reports its max input tokens; nothing longer is ever sent to it (audit B3).
- Model names and versions are exposed at `/health` (they'll be stamped on every eval result in R1).
- An LLM call has a timeout; a timeout or 4xx is not retried, 429/5xx are retried with backoff (audit R4).
**Context:** D7, D1, D4 (Ollama on Windows via `host.docker.internal`). Verify the exact Ollama tag and model-card licence on install day; if the default isn't available, the first challenger becomes default (DECISIONS entry).
**Build:** `app/models/base.py` (interfaces), `app/models/ollama_llm.py`, `app/models/st_embedder.py`, `app/models/reranker.py`, optional `app/models/openai_compat.py` (NIM/Groq), `/health` extension, `make models` (pull + smoke test).
**Acceptance criteria:**
1. With no keys set, `/health` shows llm, embedder, reranker `ok` with names + versions.
2. Setting `EMBED_DIM` wrong → app refuses to start with a message naming both numbers.
3. Embedding a text longer than the model limit → handled (truncated with a warning or rejected), never silently cut.
4. Stopping Ollama → `/health` reports `llm: down`, other checks unaffected.
5. A mocked 401 from a hosted backend → no retry; a mocked 503 → retried with backoff.
**Test checklist:** [ ] 1–5; unit tests with fake providers; one integration smoke test per model.
**Learn:**
- *Concepts:* interface/abstract base class, dependency injection, embeddings and dimensions, tokens and context limits, quantization (Q4), timeout vs retry policy
- *Read first:* Ollama "API"; sentence-transformers "Quickstart"; the model cards of the 3 D7 defaults
- *Interview question:* "How would you swap the LLM for a hosted one tomorrow without touching business logic — and how do you know the new one is better?"

---

### S7 · API keys + rate limiting *(R0)* — ✎
**Pre-checks:** S3 ✅.
**Goal:** every non-health endpoint requires an API key, and each key is rate-limited fairly across restarts and replicas.
**Rules:**
- Every endpoint except `/health` and `/docs` requires a valid `X-API-Key`; missing or wrong → 401 in DESIGN.md format.
- Keys are stored hashed, never logged in full.
- Each key has a token bucket in Valkey, updated atomically; over the limit → 429 with `Retry-After`.
- The bucket uses Valkey's clock, not the API server's (audit R6).
- If Valkey is down, protected endpoints fail closed (503), and `/health` says why.
**Context:** audit R6. The draft's token-bucket algorithm is sound — rebuild it yourself, then fix the clock.
**Build:** `app/core/auth.py`, `app/core/rate_limit.py` (Lua script), dev key creation via `make key`.
**Acceptance criteria:**
1. No key → 401; wrong key → 401; right key → 200.
2. Burst over capacity → 429 with `Retry-After`; after waiting → allowed again.
3. Two API replicas share the same limit for one key.
4. Logs never contain a full key (grep test).
5. Valkey stopped → protected endpoint returns 503.
**Test checklist:** [ ] 1–5; unit test of the bucket maths with a fake clock; integration test for 2 and 5.
**Learn:**
- *Concepts:* authentication vs authorization, hashing secrets, token bucket vs sliding window, atomicity (Lua in Valkey), fail open vs fail closed
- *Read first:* Valkey "Scripting with Lua"; OWASP "API Security Top 10 — API4 Unrestricted Resource Consumption"
- *Interview question:* "Why must the rate-limit update be atomic, and why use the database's clock instead of the server's?"

---

## R1 · RAG — titles (detailed after R0, against the rules outline in RELEASE_BOARD)
Corpus collection · PDF ingest + parser comparison · Token-based chunking · Hybrid search · Reranking · Answer with citations · Guardrails · Corpus-versioned cache · Deadline + failover · Eval set + CI gate · Model eval (D7) · Demo page + walkthrough · `v1` release

## R2 · Agent — titles
Agent loop + tool registry · MCP server · CUDA-Q basics on CPU · "Run it" sandbox · Statevector vs tensor-network experiment · Agent eval · `v2` release

## R3 · GPU stack — titles
`gpu/` environment (D5) · TensorRT embeddings · cuVS · TensorRT-LLM tokens/s · CPU vs GPU CUDA-Q · `v3` release

## R4 · QEC + CUDA — titles
Surface-code memory experiment · CUDA similarity + top-k kernel · Nsight profiling · Blog + demo video · `v4` release
