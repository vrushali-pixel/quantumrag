# DESIGN

*Proposed as D9 — lock with S3. Binding like a locked decision once locked. A change lands in the same PR as its `DECISIONS.md` entry.*

QuantumRAG is an API first. Until R1's demo page, "design" means how the API looks to whoever calls it.

## 1. API conventions
| Rule | Why |
|---|---|
| JSON in and out; `snake_case` field names | Consistent with Python models |
| Resources are plural nouns: `/documents`, `/documents/{id}` | Predictable URLs |
| `POST` returns `201` (created) or `202` (accepted for background work) with the resource's `id` and `status` | Caller knows whether work is finished |
| Times are ISO 8601 UTC (`2026-12-08T16:00:00Z`) | No timezone ambiguity |
| Every response carries `X-Request-ID` | Trace any request through the logs |
| Lists are paginated with `limit` (max 100) and `cursor` | No unbounded responses |

## 2. Error format
Every error, from every endpoint:
```json
{ "error": { "code": "rate_limited", "message": "Too many requests. Try again in 12 seconds.", "request_id": "…" } }
```
| HTTP | `code` examples |
|---|---|
| 400 | `invalid_input`, `unsupported_file` |
| 401 | `missing_api_key`, `invalid_api_key` |
| 404 | `not_found` |
| 409 | `duplicate_document` |
| 413 | `file_too_large` |
| 429 | `rate_limited` (+ `Retry-After` header) |
| 503 | `dependency_down` (message names which one) |
| 504 | `timeout` |

## 3. Copy rules (messages people read)
- Say what happened and what to do next, in one or two plain sentences.
- Never blame the user; never show stack traces, keys, internal hostnames or SQL.
- Name the thing: "This PDF was already uploaded (document 12)", not "Conflict".
- Numbers with units: "max 50 MB", "try again in 12 seconds".

## 4. Demo page (R1) — rules to detail at R1
- One page: upload a PDF, see its status, ask a question, see the answer with clickable citations (document + page).
- Plain HTML + minimal CSS served by the API; no frontend framework (out of scope).
- **Accessibility floor:** text contrast ≥ 4.5:1, every control reachable by keyboard with a visible focus ring, form fields have labels, status changes announced (`aria-live`), works at 200% zoom.
- **Tokens** (the tokens file in code must match): font system-ui 16 px base; spacing scale 4/8/16/24/32 px; radius 6 px; colours: text #1a1a1a, background #ffffff, accent #76b900, error #b00020, muted #5f6368.
- States to design: empty (no documents), processing, failed (with reason), answer, "not in the sources".
