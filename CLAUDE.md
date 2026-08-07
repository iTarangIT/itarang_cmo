# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this repo is

This is the **profile directory of a deployed marketing agent**, not a library. Its canonical
runtime location is `/opt/data/profiles/itarang_cmo` on a Linux host running the Hermes agent
framework (`/opt/hermes/.venv/bin/python`, `/opt/hermes/.venv/bin/hermes`). Nearly every script
hardcodes that absolute path as `PROFILE`/`PROFILE_DIR`/`PROFILE`; a few accept
`CMO_DASHBOARD_PROFILE_DIR` as an override. Code here reads and mutates live business state.

`SOUL.md` is the agent's system prompt **and** the behavioural spec that this code enforces. Read
it before changing anything in `cmo_runtime/`. Section numbers in SOUL.md (`section 4` = task
schema, `section 7` = approval card) are referenced directly from docstrings and CLI help.

Stdlib-only Python 3.12+. No dependency manifest, no packaging, no `__init__.py` — `cmo_runtime`
is an implicit namespace package resolved from the repo root on `sys.path`. The only optional
third-party deps are `google-auth`/`google-api-python-client`, imported lazily inside
`dashboard_server._fetch_gsc()` and degrading to `status: unavailable` when absent.

## Platform constraint

`fcntl.flock` is used for the single-writer lock in `task_file.py`, `agent_runtime.py`,
`decisions.py`, `approval_cards.py`, `dashboard_server.py`, `hourly-cycle.py`,
`morning-seo-job.py`, and `spend-tracker.py` — **imported at module top level**. On Windows only
`cmo_runtime/skill_loader.py` and `dashboard/preview_metrics.py` import at all; everything else
raises `ModuleNotFoundError: No module named 'fcntl'`. Reason about and edit the code locally, but
run it on Linux/WSL.

## Commands

Tests are `unittest`, split across two suites with different working directories.

```bash
# Runtime suite (repo root on sys.path). Note: -t tests, not -t .
python -m unittest discover -s tests -t tests

# One file / one test
python -m unittest discover -s tests -t tests -p "test_task_file.py"
python -m unittest discover -s tests -t tests -p "test_task_file.py" -k test_name

# Dashboard suite — must run from dashboard/, which imports `dashboard_server` and
# `preview_metrics` as top-level modules. dashboard_server.py does
# `sys.path.insert(0, CMO_DASHBOARD_PROFILE_DIR)` at import time to find cmo_runtime,
# so point that at the repo root outside the deployed host.
cd dashboard && CMO_DASHBOARD_PROFILE_DIR=.. python -m unittest discover -s . -t .
```

Tests are hermetic: they `patch.object` the module-level path constants onto `tempfile`
directories rather than touching `/opt/data`. The exception is `dashboard/test_hourly_cycle.py`,
which `importlib`-loads `scripts/hourly-cycle.py`; that script does an unconditional
`sys.path.insert(0, "/opt/data/profiles/itarang_cmo")` with no env override, so its module-level
imports only resolve on the deployed host.

CLIs (all `--profile`/`--file` aware, all print JSON):

```bash
python -m cmo_runtime.cmo_agent --profile . plan|execute|review TASK-nnn|approval-card TASK-nnn
python -m cmo_runtime.cmo_agent --profile . comment TASK-nnn "text"
python -m cmo_runtime.cmo_agent --evidence plan        # sys.addaudithook proof of skills NOT read
python -m cmo_runtime.task_file --file tasks.md validate   # exit 2 if any issue
python -m cmo_runtime.task_file --file tasks.md move TASK-nnn "CMO Review"
python -m cmo_runtime.skill_loader seo --evidence          # proves exactly one skill file opened
python -m cmo_runtime.approval_cards TASK-nnn              # emits the single Discord card
scripts/spend-tracker.py morning|weekly|credits|paused
scripts/hourly-cycle.py --once
scripts/morning-seo-job.py --due          # gated to >=08:00 IST, once per day; --force to test
```

Services (Linux host only, tmux-managed via the vendored `bin/tmux` wrapper):

```bash
bin/run-dashboard            # tmux session cmo-dashboard -> dashboard/run-dashboard -> :8080
bin/dashboard-session-healthy cmo-dashboard 8080 <server.py>   # session+process+port owner
```

`--evidence` flags are not debug switches. They install `sys.addaudithook` to produce auditable
proof of a SOUL.md constraint (e.g. `plan` must load zero skills; `cmo_agent` exits 3 if a skill
file was read during `plan`). Keep them working.

## Architecture

### Two generations of the system live here at once

**v1 — decommissioned 2026-08-04, deliberately bricked.** Five persistent tmux sessions
(`cmo-social`, `cmo-seo`, `cmo-ads`, `cmo-content`, `cmo-ops`), each running
`bin/cmo-agent-worker <role>` as a read-loop that shells out to `hermes -z` for a fresh context per
dispatch. `scripts/hourly-cycle.py` orchestrated them by writing `dispatch/<role>/*.prompt` and
`tmux send-keys`, polling `results/<role>/*.summary`. `bin/start-cmo-agents` and
`bin/ensure-cmo-agents` now `exit 1` on line 2 with the reason (two parallel stacks ran against one
`tasks.md` for 11 days). The dead code below the exit is left in place as the record — **do not
re-enable or "clean up" either script.** `scripts/ensure-cmo-agents.sh` is the older, still-live
variant of the same self-heal check.

**v2 — current, per SOUL.md.** One agent, five *skill files* it loads one at a time.
`cmo_runtime/` is the whole of it. There are no sub-agents and no roles; `SKILL:`/`Owner:` on a
card names a skill to load, not a colleague to message.

Note the seam: `dashboard_server._queue_approved_work()` still dispatches approvals into the v1
tmux sessions. A dashboard approve on a live host will fail at the `tmux send-keys` call.

### The v2 pipeline (`cmo_runtime/`)

`cmo_agent.py` (CLI) → `agent_runtime.Runtime` → `BoardStore` → `task_file.TaskFile` (locking,
validation, atomic write). `RunAccountant` appends one JSONL row per run to `logs/spend.log`,
including on failure, before re-raising.

- `Runtime.plan()` deliberately creates nothing. It reports what to do next from the existing
  board, preferring to drain `CMO Review` over creating new work. Budget discipline (SOUL §1) is
  why: `plan` loads no skill files and re-reads no history.
- `Runtime.execute()` takes the top `Backlog` card and fails closed in a fixed order — disabled
  skill → `Required tool` not `none` → `KPI gate` not approved/not-required → `Work type` not
  `internal-board-summary`. Each returns the card to `Backlog` with a `Change status` and an
  explicit "no output was fabricated" reason. The only work type with an executor today is the
  internal board summary; everything else is blocked by design, not by omission.
- `Runtime.review()` shells out to `python -m cmo_runtime.review_worker` and pipes it **only** the
  card fields and the artifact text over stdin. That subprocess boundary *is* the cold-context
  guarantee of SOUL §6 — the reviewer cannot see the transcript that produced the work. Do not
  inline it for speed.
- `Runtime.mark_approved()` / `mark_completed()` exist only to raise `AuthorityError`. Human
  approval enters through `DecisionStore` or the dashboard, never through the agent.

### tasks.md — one file, two incompatible formats

The live board uses **v1 sectioned cards**: `### TASK-072 — Title` followed by `- Field: value`
list lines, grouped under `## Backlog | In Progress | CMO Review | Human Approval | Completed` in
that order. `validate_structure()`, `parse_cards()`, `_moved_board()`, `_set_board_field()`,
`BoardStore`, `DecisionStore`, `approval_cards`, `hourly-cycle`, and the dashboard all speak this
format.

`TaskFile._read_record()` speaks a **different** format — the SOUL §4 verbatim block, `### TASK-nnn`
plus exactly 8 fixed-width `TITLE:        `-style lines. Consequently `TaskFile.add()`,
`top_open()`, `get()`, `set_status()`, and `_active_task_id()` **cannot read the live board** and
raise `invalid task heading` on its first line. `next_id()` silently degrades too: `_highest_id()`
fullmatches `^### TASK-(\d+)$`, which the `— Title` suffix defeats, so it falls back to the
`tasks.id-floor` file (absent → `TASK-001`). Use `BoardStore`/`move`/`set_change_status` for
anything touching the real board; treat the record-based API as legacy.

### Every write to tasks.md follows the same protocol

Do not add a write path that skips a step:

1. `flock(state/tasks.lock, LOCK_EX)` — the single lock for the board, `state/human-approvals.json`,
   `state/approval-card.json`, and `logs/approvals.log` across all surfaces.
2. Build the full candidate text in memory.
3. `validate_structure()` it via a temp file; abort without writing if there are issues.
4. Atomic write: temp file in the same dir → `fsync` → preserve mode → `os.replace` → `fsync` the
   directory.
5. Re-read and re-validate the persisted file; on any mismatch restore the original and raise.

Mirrored field pairs must agree on every write, enforced by `validate_structure()`: physical
section ↔ `Status`, `Owner` ↔ `Skill`, `Last updated` ↔ `Updated`. The **physical section is
authoritative** — never edit `Status` to follow a move; move the card and update both together.
`_set_board_field()` refuses to touch a duplicated field. Only one card may sit in `## In Progress`.

### Human approval and the two gates

`decisions.DecisionStore.decide()` is the single locked writer for human decisions from every
surface (`discord`, `dashboard`), and it commits three files together with rollback:
`tasks.md`, `state/human-approvals.json`, `logs/approvals.log`. First decision wins; a second
raises `DecisionConflict` and is logged as `refused`.

- Non-website approve → `Completed`.
- Website approve → stays in `Human Approval` with `Change status: awaiting Gate 2`. Never a sixth
  lane. Website approvals additionally require the card's `Change commit` to still match the SHA
  the card was issued for; a moved branch raises `BranchMovedError` and the card must be re-issued.
- `send_back` → `Backlog` with `Change status: revision requested`, which is what distinguishes
  returned work from never-started work.
- Any human reply that is not an approval word is treated as a rejection carrying that comment.

`approval_cards.ApprovalCardEmitter` posts exactly one card at a time to
`APPROVAL_TARGET = discord:1526833186657796153`, refusing to emit without a real metric, 3–5
decision bullets, and an attachment that exists and passes Hermes' MEDIA delivery filter. Its
counterpart `DiscordApprovalReplyHandler` is registered by `plugins/cmo-approval-cards/` on the
Hermes `pre_gateway_dispatch` hook and only accepts a reply to that message from the single
configured `DISCORD_ALLOWED_USERS` id. Both reach into the host framework
(`tools.send_message_tool`, `gateway.platforms.base`) via lazily-imported defaults that tests
override — keep those seams injectable.

### Website change pipeline

Branch is always `cmo-changes`; production is `iTarangIT/website` `main`. Baseline Lighthouse
metrics are captured *before* dispatch (`preview_metrics.capture_metrics(task, "baseline")`), the
worker commits to `cmo-changes` and returns strict JSON
(`{"commit": "...", "look": ["...", "...", "..."]}` — exactly three reviewer lines, enforced by
`parse_implementation_result`). Gate 1 (human, dashboard/Discord) deploys the *existing* commit to
the fixed Vercel preview. Gate 2 (human, GitHub merge) is detected by `merged_into_main()`; after
`CMO_LIVE_SETTLE_SECONDS` (default 600) the cycle captures live metrics and attaches before/after
evidence, and only then completes the card. Automation never merges.

`is_website_change()` reads the explicit `Change type: website` field only — it must never be
inferred from free text, and there is a test pinning that.

### Dashboard

`dashboard/dashboard_server.py` is a single-file `ThreadingHTTPServer` on `:8080` with Basic Auth,
no database, re-reading `tasks.md` per request. `GET /`, `/api/state`, `/api/attachment?task=`,
`/api/events` (SSE, keyed on an mtime signature). The **only** writable endpoint is
`POST /api/approval`; PUT/PATCH/DELETE return 405, and `CMO_DASHBOARD_PREVIEW=1` makes even POST
return 403. Attachment serving is path-confined to the profile dir (`PermissionError` → 403) and
served under a locked-down CSP.

## Runtime state (not in the repo)

`state/` (`tasks.lock`, `human-approvals.json`, `approval-card.json`, `hourly-active.json`,
`website-metrics/`, various markers), `logs/` (`spend.log`, `approvals.log`, `hourly-cycle.log`,
`morning-review.log`), `artifacts/`, `dispatch/<skill>/`, `results/<skill>/`. Created on demand by
the code. `state/human-approvals.json` and `logs/approvals.log` are created mode `600` via
`O_EXCL`.

## Configuration

Secrets are environment-only, loaded from mode-`600` dotenv files, never passed on a command line.
`.env` at the profile root holds `FIRECRAWL_API_KEY`, `GSC_CREDENTIALS_PATH`, `GSC_PROPERTY`, and
the Discord bot/allowlist vars. `dashboard/.env` holds `CMO_DASHBOARD_USERNAME`,
`CMO_DASHBOARD_PASSWORD`, `GITHUB_TOKEN`. Vercel/Lighthouse/Discord-webhook vars
(`VERCEL_DEPLOY_HOOK_URL`, `VERCEL_TOKEN`, `CMO_PREVIEW_URL`, `CMO_LIVE_URL`, `LIGHTHOUSE_BIN`,
`CMO_DISCORD_WEBHOOK_URL`) are read **at call time**, not at import, so they can be patched in
tests and rotated without a restart — preserve that. Deploy-hook responses are deliberately never
persisted or returned, because providers echo request metadata that would leak the token into task
state and Discord.

Spend has two independent ledgers: `RunAccountant` writes `record_type: "run"` rows and
`scripts/spend-tracker.py` writes `record_type: "call"` rows, both to `logs/spend.log`; the readers
filter by `record_type`. `spend-tracker.py` enforces a $50/month API cap with a $40 warning and
pauses the morning crawl at the cap until `resume` is run.

## Current repo state

- **Zero commits.** `git ls-files` is empty; everything is untracked on `main`.
- `dashboard/test_preview_metrics.py` describes a newer contract than `dashboard/preview_metrics.py`
  implements — 3 failures + 2 errors, all genuine drift rather than platform noise: the tests expect
  relative `Affected pages` resolved against the live URL, a `_fetch_seo_elements` helper and a
  `seo_elements` key (impl uses `seo`), `evidence_message` to raise on fewer than three reviewer
  lines (impl pads), `_record_spend` to take a cost argument, and `weekly_summary(at=...)` with
  current-week filtering (impl signature is `_as_of` and it filters nothing). Decide which side is
  right before touching either file.
- `cmo_skills/ops.skill` is intentionally `skill disabled` and `SkillLoader` raises a specific
  `DisabledSkillError` for it. `ads.skill` is draft-only with no approved budget. All five skill
  files have empty `KPIS:` — no human-approved KPI set exists yet, which is why `execute()` blocks
  on the KPI gate.
