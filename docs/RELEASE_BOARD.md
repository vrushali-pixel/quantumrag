# RELEASE_BOARD

*Owner: Vrushali. Legend: ☐ not started · ✎ drafting · 🔒 locked (G1) · ▶ in progress · ✅ done (G4) · ⛔ blocked*

## Where we are
**Phase:** Kickoff done (2026-12-08). **Now:** S2 🔒 — Vrushali builds it on branch `s2-skeleton`.

## Releases (D8: order fixed, pace dynamic)
| # | Release | Guide | Status | Done when | Apply to |
|---|---|---|---|---|---|
| R0 | Foundation | ~1 wk | ✎ | One command starts everything; CI green; works with no API keys | — |
| R1 | RAG | ~3 wk | outlined | Tag `v1`; eval table in README | GenAI / backend roles |
| R2 | Agent | ~2 wk | outlined | Tag `v2` | Agentic AI roles |
| R3 | GPU stack | ~2 wk | titled | Tag `v3`; ≥ 4 benchmark charts | AI Engineer roles |
| R4 | QEC + CUDA | ~2 wk | titled | Tag `v4`; blog + demo video | NVIDIA quantum / CUDA |

---

## Locked decisions
Reopening any row needs a change request (a short note + Vrushali's approval). Full text and reasoning: [`DECISIONS.md`](DECISIONS.md).

| ID | Decision | Locked |
|---|---|---|
| D1 | **Free-forever core.** Only open-source/self-hostable software in the core path; hosted/free-tier services are optional, behind an interface, with an open fallback. Test: works with no API keys. | 🔒 2026-12-08 |
| D3 | **Core stack:** FastAPI · Celery · Valkey · PostgreSQL + pgvector · Alembic | 🔒 2026-12-08 |
| D4 | **Dev machine:** Windows + WSL2 Ubuntu; repo in `~/code`; WSL capped ~8 GB; Ollama on Windows; no NVIDIA GPU | 🔒 2026-12-08 |
| D6 | **Budget ₹0:** no hardware, paid GPU hours, APIs or hosting | 🔒 2026-12-08 |
| D7 | **Models:** LLM Qwen3.5-4B (challengers SmolLM3-3B, Phi-4-mini) · embedding granite-embedding-small-english-r2 (bge-small, Qwen3-Embedding-0.6B) · reranker bge-reranker-v2-m3 (Qwen3-Reranker-0.6B, Ettin). Final pick by our R1 eval. Apache/MIT only in default path. | 🔒 2026-12-08 |
| D8 | **Release plan:** R0 → R4 as above; thin, tested slices; re-plan after each | 🔒 2026-12-08 |

## Open decisions
| Topic | Owner | Blocks |
|---|---|---|
| D9 Design system: [`DESIGN.md`](DESIGN.md) (API conventions now, demo page rules for R1) — proposed, lock with S3 | Vrushali | S3 (API errors), R1 demo |
| GitHub secret scanning + push protection (free; blocks pushes containing keys) — recommended yes | Vrushali | before any real secret exists (R1) |
| D5 GPU environment as code (`gpu/`, free notebooks as runners) | Vrushali | R3 |
| D2 NVIDIA libraries list (CUDA-Q, CUDA-QX, NeMo Guardrails, NeMo Agent Toolkit, cuVS, TensorRT-LLM, Triton, CCCL/CUTLASS) | Vrushali | R2–R4 |
| Deployment: Oracle free VM (needs card for a refundable verification hold) or laptop demo + video | Vrushali | R1 go-live |

---

## R0 · Foundation — stories
Full text in [`STORIES.md`](STORIES.md).
| Story | Title | Status |
|---|---|---|
| S1 | Dev machine ready | ✅ 2026-12-08 (interview answer due before G5) |
| S2 | Repo skeleton + quality tooling + CI | 🔒 2026-12-08 |
| S3 | Compose stack: api, worker, postgres+pgvector, valkey | ✎ |
| S4 | Schema v1 + Alembic | ✎ |
| S5 | Job lifecycle + recovery | ✎ |
| S6 | Model runtime wiring (D7 defaults, no API keys) | ✎ |
| S7 | API keys + rate limiting | ✎ |

**R0 go-live checklist:** all deferred interview answers written (S1) → fresh clone on the laptop → `make up` → `make check` green → `/health` all green with no `.env` keys → tag `v0.1`.
**Rollback:** R0 ships nothing public; rollback = revert the merge on `develop`.

## Delivery pipeline (outline — detailed and locked at R1 go-live)
Dev (laptop) → PR: CI `make check` (+ integration S3, migrations S4, eval gate R1) → merge to `develop`: build image, publish to GitHub Container Registry, tag = commit SHA → staging (G4) → `develop → main` + tag `vX.Y.Z` (G5): **same image** promoted, no rebuild → deploy: pull image, run additive-only migrations, restart → smoke test `/health` + one real question (G6), auto-rollback to previous tag on failure. Secrets in GitHub Secrets + server `.env`; HTTPS via Caddy; nightly DB dump, keep 7. Target (Oracle free VM vs laptop demo) is an open decision.

---

## R1 · RAG — rules outline (🔒 at G1 like a story)
| Feature | Rules |
|---|---|
| **Ingest** | A PDF becomes one `documents` row and many `chunks`, each with its page number. The same file (by content hash) is never stored twice. A document that fails never leaves partial chunks, and its error is visible. Chunk size is measured in the embedder's tokens, never above its limit. |
| **Parser comparison** | At least two PDF parsers are compared on the eval set; the winner and the numbers go into DECISIONS. Math-heavy pages are part of the comparison. |
| **Hybrid search + rerank** | A question is matched by keywords and by meaning; the merged candidates are reranked; the top k are returned with document, page and score. Only `done` documents are ever searched. Search always returns k results when at least k chunks exist. |
| **Answer + citations** | Every answer cites the chunks it used; if the context doesn't contain the answer, it says so. Retrieved text is treated as data, never as instructions (guardrails). |
| **Cache** | A cached answer is only served for the same question on the same corpus version; uploading or deleting a document invalidates it. Failures and "no documents" replies are never cached. |
| **Eval gate** | The eval set (≥ 25 questions) runs in CI on every PR; a drop beyond a set tolerance fails the PR. Every result records model names and versions (D7). |
| **Deadline** | No request runs longer than 30 s; slow LLM calls fail over within that budget. |
| **Demo** | A minimal page (DESIGN.md) to upload and ask; plus a recorded walkthrough. |

## R2 · Agent — rules outline
| Feature | Rules |
|---|---|
| **Agent loop** | The agent may only call registered tools (search, run CUDA-Q, list documents, benchmark). Every step, tool call and result is logged with the request ID. A loop stops after a fixed step and time budget. |
| **MCP tools** | The same tools are exposed over MCP so other agents can call them; tool inputs are validated before running. |
| **"Run it" sandbox** | LLM-written CUDA-Q code runs only in an isolated container: no network, CPU/memory/time limits, qubit cap. Code that imports anything beyond the allow-list is rejected before it runs. Results and the exact code are returned together. |
| **Prompt-injection safety** | Text from papers can never change which tools run or bypass the sandbox. |
| **Simulator experiment** | Statevector vs tensor-network on the laptop CPU: where each breaks (qubits, memory, time), written up with charts. |
| **Agent eval** | ≥ 15 prompts; % of generated programs that run and % with correct results, tracked in CI like the RAG eval. |

**What R0 must provide for R1/R2 (G1 check 6):** document/chunk tables that can grow (versioned schema), a job system with separate queues (ingest now, quantum later), request IDs in logs, model interfaces that can be swapped, and API-key auth that later tools reuse.

## R3 · GPU stack — titles
TensorRT embeddings · cuVS search · TensorRT-LLM tokens/s · CPU vs GPU CUDA-Q simulation

## R4 · QEC + CUDA — titles
Surface-code memory experiment (CUDA-Q QEC) · Custom CUDA similarity + top-k kernel · Nsight profiling · Blog + demo video

## Backlog
Hosted deployment (if decided) · NIM/Groq optional backends · Model fine-tuning (out of scope for now)
