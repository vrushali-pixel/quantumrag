# TASKS

*Two ▶ tasks never own the same file. 🔥 = hot file: coordinate before editing. Status: ☐ ▶ ✅ ⛔*

## R0 · Foundation
Solo builder, so one lane runs at a time; the second lane shows what *could* run in parallel once S3 is done.

| ID | Task | Story | Depends on | Files owned | Status | Owner |
|---|---|---|---|---|---|---|
| T1 | Machine setup + checks | S1 | — | none (local) | ☐ | Vrushali |
| T2 | Project skeleton, tooling, CI | S2 | T1 | `pyproject.toml` 🔥, `Makefile` 🔥, `.github/`, `app/**/__init__.py`, `tests/` | ☐ | Vrushali |
| T3 | Compose stack + /health + logging | S3 | T2 | `Dockerfile`, `docker-compose.yml` 🔥, `app/main.py` 🔥, `app/core/config.py` 🔥, `app/core/logging.py`, `app/api/health.py` | ☐ | Vrushali |
| T4 | Schema v1 + Alembic | S4 | T3 | `migrations/`, `app/db/` | ☐ | Vrushali |
| T5 | Job lifecycle + recovery | S5 | T4 | `app/jobs/` | ☐ | Vrushali |
| T6 | Model wiring | S6 | T3 (T4 for dim check) | `app/models/` | ☐ | Vrushali |
| T7 | API keys + rate limit | S7 | T3 | `app/core/auth.py`, `app/core/rate_limit.py` | ☐ | Vrushali |

Hot files 🔥 (`pyproject.toml`, `Makefile`, `docker-compose.yml`, `app/main.py`, `app/core/config.py`, `docs/DESIGN.md`): any story may need a line in them — add the line in the story's PR and mention it in the PR description.

```mermaid
graph LR
  T1[T1 · S1 machine] --> T2[T2 · S2 skeleton + CI]
  T2 --> T3[T3 · S3 compose + health]
  T3 --> T4[T4 · S4 schema]
  T4 --> T5[T5 · S5 jobs]
  T3 --> T6[T6 · S6 models]
  T4 -.dim check.-> T6
  T3 --> T7[T7 · S7 auth + rate limit]
  T5 --> R0((R0 ✅))
  T6 --> R0
  T7 --> R0
```

Suggested order: T1 → T2 → T3 → T4 → T5 → T6 → T7.
