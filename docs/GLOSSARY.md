# GLOSSARY

One plain line per term. When a story's **Learn** block names a concept, it's here. Add a line whenever you meet a new term — writing the definition yourself is the fastest way to learn it.

## Project language
| Term | Meaning here |
|---|---|
| Document | One uploaded PDF. A row in `documents`. |
| Chunk | A small piece of a document's text, with its page number and an embedding. A row in `chunks`. |
| Corpus | All `done` documents together. |
| Corpus version | A counter that goes up whenever the corpus changes; used to invalidate cached answers. |
| Citation | The document + page a sentence in an answer came from. |
| Eval set | Fixed questions with known answers, used to measure the system on every change. |
| Eval gate | CI step that fails a PR if the eval score drops. |
| "Run it" mode | The agent writes CUDA-Q code and runs it in a sandbox (R2). |
| Release (R0–R4) | A thin, usable, tested slice of the project, tagged in git. |
| Story / gate | A unit of work with rules and tests; gates G1–G6 are the checks it passes (AGENTS.md). |

## RAG and LLMs
| Term | Meaning |
|---|---|
| RAG | Retrieval-Augmented Generation: find relevant text first, then let the LLM answer using only that text. |
| LLM | Large language model; generates text one token at a time. |
| Token | The unit models read and write — roughly ¾ of an English word. |
| Context window / max tokens | The most tokens a model can read at once; text beyond it is cut off. |
| Embedding | A list of numbers representing a text's meaning; similar meaning → nearby vectors. |
| Dimension | How many numbers are in one embedding (e.g. 384). The database column must match it. |
| Cosine similarity | How closely two vectors point the same way (1 = same direction). |
| Top-k | The k most similar chunks to a question. |
| Hybrid search | Keyword search (exact words) + vector search (meaning), merged. |
| BM25 | A classic keyword-ranking formula. |
| Reranker / cross-encoder | A model that reads question + chunk together and scores relevance more accurately than embeddings alone. |
| Hit rate@k | Share of eval questions where a correct chunk appears in the top k. |
| Faithfulness | Share of answers fully supported by the cited text. |
| Hallucination | A confident answer not supported by the sources. |
| Prompt injection | Text inside a document that tries to give the LLM instructions. |
| Guardrails | Checks before/after the LLM that block unsafe inputs or outputs. |
| Quantization (Q4) | Storing model weights in 4 bits instead of 16 to save memory, with a small quality cost. |
| Agent | An LLM in a loop that picks tools to call until a task is done. |
| MCP | Model Context Protocol: a standard way to expose tools so any agent can call them. |

## Backend and infra
| Term | Meaning |
|---|---|
| WSL2 | A real Linux kernel running inside Windows. |
| Container / image | An image is a packaged app + its dependencies; a container is a running copy of it. |
| Docker Compose | Starts several containers together from one file. |
| Healthcheck / readiness | A check that a service can actually do its job (e.g. the database answers a query). |
| Named volume | Docker storage that survives container restarts. |
| Migration | A versioned script that changes the database schema. |
| Constraint | A rule the database enforces (unique, check, foreign key). |
| Idempotent | Doing it twice has the same effect as doing it once. |
| State machine | A fixed set of states and the only allowed moves between them. |
| Queue / worker | Jobs wait in a queue; workers take and run them in the background. |
| At-least-once delivery | A job may run more than once, so it must be idempotent. |
| Outbox pattern | Save "send this job" in the same database transaction as the data, so neither is lost. |
| Sweeper / reaper | A periodic job that finds stuck work and fixes it. |
| Exponential backoff | Waiting longer after each failed retry (1 s, 2 s, 4 s…). |
| Request ID | A unique ID attached to one request and every log line it causes. |
| Token bucket | Rate limiter: a bucket refills at a fixed rate; each request takes a token. |
| Fail open / fail closed | When a dependency is down, allow everything (open) or block (closed). |
| CI | Continuous integration: automatic checks on every push/PR. |
| HNSW | A graph-based index for fast approximate nearest-neighbour vector search. |

## Quantum
| Term | Meaning |
|---|---|
| Qubit | Two-level quantum system; state a\|0⟩ + b\|1⟩ with \|a\|² + \|b\|² = 1. |
| Statevector | The full list of 2ⁿ complex amplitudes for n qubits. At 16 bytes each: 28 qubits = 4 GB. |
| Tensor-network / MPS simulation | Simulates circuits without storing all 2ⁿ amplitudes; efficient when entanglement is low. |
| Gate | An operation on qubits (unitary matrix), e.g. H, CNOT. |
| Bell / GHZ state | Maximally entangled 2-qubit / n-qubit states. |
| CUDA-Q | NVIDIA's open-source platform for quantum programs (Python/C++), on CPU, GPU or real QPUs. |
| `sample` / `observe` | CUDA-Q: get measurement counts / get an expectation value of an operator. |
| VQE / QAOA | Hybrid quantum-classical algorithms: chemistry ground states / combinatorial optimisation (e.g. MaxCut). |
| QEC | Quantum error correction: encode one logical qubit in many physical ones to detect and fix errors. |
| Surface code | A QEC code on a 2D grid using repeated stabilizer measurements. |
| Decoder | Classical algorithm that turns error-syndrome measurements into a correction. |

## GPU (R3–R4)
| Term | Meaning |
|---|---|
| CUDA | NVIDIA's platform for programming GPUs. |
| Kernel | A function that runs on the GPU across many threads at once. |
| TensorRT | NVIDIA's inference optimiser for trained models. |
| cuVS | NVIDIA's GPU vector-search library. |
| Nsight Systems / Compute | NVIDIA profilers: whole-program timeline / single-kernel detail. |
