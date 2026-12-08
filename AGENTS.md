# AGENTS.md — working agreement

Owner and sole approver of every gate: **Vrushali**. Every rule here carries its reason, so you can tell when it matters and when an exception is safe.

## 1. Roles
| Who | Does | Why |
|---|---|---|
| Vrushali | Writes the code a story's **Learn** block covers, runs and reviews everything, approves every gate | The goal is to be able to build and explain every part without help |
| Claude Code (terminal, on the story branch) | Pair programmer: writes boilerplate/setup when asked (config, Makefile, CI, Docker, scaffolding) and explains every line; reviews and hints on Learn code; runs `make check` | Speed on the parts that aren't the learning goal |
| Claude (chat project) | Planning, G1 checks, decisions, reviewing every PR diff before G3; edits only `docs/` on `develop` | Second pair of eyes; one writer per file avoids conflicts |

**The line between them:** anything the current story's Learn block covers — the concepts an interviewer will ask about — Vrushali writes first; Claude may review, question and hint, not write it. Boilerplate and setup Claude may write on request, explained line by line, reviewed before commit. *Why: speed where it doesn't cost learning; you can only defend code whose core you wrote yourself.* (DECISIONS 2026-12-08, "Claude Code as pair programmer".)

## 2. Read order (every session)
1. `CLAUDE.md` → this file → `CONTEXT.md` → `docs/RELEASE_BOARD.md`
2. The story being worked, in `docs/STORIES.md` — including its **Learn** block
3. `docs/DESIGN.md` sections the story names, only if it touches UI

*Why: stale context causes rework; the board and the story are the source of truth, not memory.*

## 3. Machine setup (once) — D4
All work happens inside **WSL2 Ubuntu**. *Why: CUDA-Q needs Linux and prod is Linux.*

1. PowerShell (Admin): `wsl --install -d Ubuntu`, restart.
2. Create `C:\Users\<you>\.wslconfig`:
   ```ini
   [wsl2]
   memory=8GB
   swap=8GB
   ```
   *Why: leaves ~7 GB for Windows, browser and Ollama on a 16 GB laptop.*
3. Docker Desktop → Settings → General → "Use the WSL 2 based engine"; Resources → WSL integration → Ubuntu on.
4. VS Code + the **WSL** extension. Open the repo with `code .` from inside Ubuntu.
5. In Ubuntu:
   ```bash
   sudo apt update && sudo apt install -y git make curl
   curl -LsSf https://astral.sh/uv/install.sh | sh     # Python + package manager
   git config --global user.name "Vrushali"
   git config --global user.email "<id>+vrushali-pixel@users.noreply.github.com"   # GitHub → Settings → Emails
   mkdir -p ~/code && cd ~/code && git clone https://github.com/vrushali-pixel/quantumrag && cd quantumrag
   git checkout develop
   ```
   *Why `~/code`, not `/mnt/c`: Docker and git are many times slower on the Windows drive.*
6. Ollama stays on **Windows** (already installed). Docker reaches it at `http://host.docker.internal:11434`.

Checks: `git config user.email` shows the noreply address; `gh auth status` (if you install GitHub CLI) shows your account. *Why noreply: the repo is public and commit emails can't be removed later.*

## 4. Git
| Rule | Why |
|---|---|
| `main` = released only. `develop` = integration. Work on `s<n>-<slug>` branches from `develop` (e.g. `s3-compose-stack`) | `main` always matches the last tagged release |
| One story per branch, one PR into `develop` | Small reviews; easy to revert |
| Commit messages: `S3: add valkey service to compose` | History reads as the story log |
| Never commit `.env`, keys, model files, uploaded PDFs | Secrets leak forever once pushed; big files bloat the repo |
| `develop → main` only at release (G5) | Release is a deliberate act |

## 5. Gates
| Gate | When | Passes when |
|---|---|---|
| **G1 Story lock** | ✎ → 🔒 | Rules, acceptance criteria and test checklist written; G1 check run and every finding closed; Vrushali says "lock" |
| **G2 Ready** | ☐ → ▶ | Story 🔒, dependencies ✅, no file collision with another ▶ task |
| **G3 PR approval** | PR → `develop` | CI green (lint, types, tests, eval once it exists), checklist ticked, Claude review done, no secrets |
| **G4 Verify** | after merge | Acceptance criteria checked on the running stack (laptop = staging until a server exists) |
| **G5 Release** | `develop → main` | All release stories G4-signed, go-live checklist done, rollback known |
| **G6 Prod verify** | after deploy/tag | Smoke test; release marked ✅ |

No gate is skipped. A failed gate sends the work back one step with a note on the board.

## 6. Completion of a story
1. Code + tests written by Vrushali
2. `make check` passes (lint + types + tests) — from R0-S2 on
3. Test checklist ticked
4. Vrushali answers the story's **interview question** in her own words in the PR description. *Why: if you can't explain it yet, it's not done.*
5. Claude reviews the diff → PR merged → `docs/DECISIONS.md` entry if anything was decided or changed

## 7. Schema changes
Every schema change is an Alembic migration, merged only when Vrushali says so. Before merging, list: what can't be undone, migration order vs other open PRs, and what only a real run proves. *Why: there are no down migrations; a bad one is fixed by a second migration.*

## 8. Bugs
A bug outside the current story's acceptance criteria goes to `docs/BUGS.md`, not into the story. *Why: stories stay small and finishable.*

## 9. Dependencies (D1, D6)
Nothing paid. Anything hosted or free-tier sits behind an interface with an open-source fallback, and the stack must work with **no API keys**. New dependency = check its licence and add a `DECISIONS.md` line.
