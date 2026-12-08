# BUGS

Bugs found outside a story's acceptance criteria. A UI bug cites the `DESIGN.md` section it breaks.

Format:
```
### B<n> · <one-line title> — open | fixed in S<n> | won't fix
**Found:** YYYY-MM-DD, during S<n>
**Steps:** …
**Expected / actual:** …
**Severity:** 🔴 wrong result · 🟠 reliability · 🟡 polish
**Notes:** …
```

---

*No bugs yet.*

**Environment notes (not bugs):** an older local project (webhook-ingest) has stopped containers bound to ports 5432 and 6379 — keep them stopped while running QuantumRAG, or S3's compose will fail to bind.

Known from the draft-prototype audit (will be prevented by stories, not tracked here): cache stores failures (R1 cache rules), cache ignores corpus changes (R1), silent chunk truncation (S6 + R1 chunking), stuck jobs (S5), duplicate uploads (S4), over-retrying LLM calls (S6), server-clock rate limiting (S7).
