# CLAUDE.md

This file is a pointer. Everything that governs work in this repo lives in [`AGENTS.md`](AGENTS.md).

Read order before any work: `AGENTS.md` → `CONTEXT.md` → `docs/RELEASE_BOARD.md` → the story being worked (including its **Learn** block) → `docs/DESIGN.md` sections the story names (UI work only).

## Rules that matter most

1. **Who writes what** (AGENTS.md §1):
   - **Claude may write** boilerplate and setup when Vrushali asks: config files (`pyproject.toml`, ruff/mypy/pytest settings), `Makefile`, CI workflows, Dockerfiles, compose files, folder scaffolding, docstrings. **Explain every line** after writing; Vrushali reviews before committing.
   - **Vrushali writes first** anything the current story's **Learn** block covers (the concepts an interviewer will ask about — e.g. the chunker, top-k, the job state machine, the rate limiter, retry policy, the agent loop). Claude reviews, asks questions and gives hints, but does not write that code for her. If unsure whether something is "Learn" code, ask.
   - Vrushali answers each story's interview question herself — never write it for her.
2. **One story at a time**, on its own branch (`s<n>-<slug>`). Stop after each and ask before continuing.
3. **Only the story branch.** Don't edit `docs/` here unless the story says so — planning docs are maintained from the chat project on `develop`.
4. Before declaring a step done, run `make check` (from S2 on) and show the result.
