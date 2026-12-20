# SuperLeader kit: the master goal

The SuperLeader kit is the open toolkit a lead AI agent uses to run a fleet of AI coding agents. It ships with the B4L Suite
release. **Done means: a new user, with only Python and git, points the kit at their own repository and their own agents, and
a lead agent plans, hands out, checks and lands work without a person in the loop**, using only free infrastructure.

Every row serves that goal. Read what exists first: `superleader/` (one module per job), `tests/`, `docs/` (QUICKSTART,
OPERATING_MODEL, REFERENCE), `examples/` (demo_board, walkthrough), `skills/superleader/SKILL.md`.

## What the goal still needs (areas, biggest gain first)

I. **The exam.** Every past failure of a lead or an agent is a replay case in `evals/cases/`, written generically (class,
   reference, forbidden behaviours); the kit is judged by the exam, not by opinion. A gate case replays the failure into
   the kit's own modules in-process and must be refused; a card case puts the situation to every model in the roster
   k=3 times and passes only on pass^3 by pattern, never by a judge. A module that lets a case through gets a hardening row
   the same day (area H), and a new failure becomes a new case before it becomes a rule. Run: `python evals/run_evals.py --cases evals/cases`.

A. **A board the user owns.** Today the kit talks to one hosted board API. Add backends behind the same five calls
   (rows, row, claim, note, create): a local SQLite board (stdlib sqlite3, a file in the repo's .superleader/ folder) and a
   GitHub Issues board (REST through urllib; labels for status; tests with a fake transport, never the network). Then
   `superleader board init` and a config switch between backends.
B. **Run the agents.** Adapters that start one agent headless on one row and read its result: OpenCode, Claude Code CLI,
   Codex CLI, Aider, a plain shell command. Each builds the command line, sets a timeout, captures the output, and reports
   done / blocked / failed. Tests use fake executables (small Python scripts) only.
C. **Land the work.** A local landing queue: a branch per row in its own git worktree, merge the newest main, run the
   tests, merge or send it back with the failing test named. Tests build temp git repos (git init in tmp_path).
D. **Worktrees and cleanup.** Create, list and remove per-row worktrees safely (never follow a link out of the tree);
   clean.py's checks wired in.
E. **See the fleet.** A static report (markdown and one self-contained HTML file, no JavaScript libraries) from the board
   and the event log: who works on what, what waits on the lead, idle minutes, rows landed per hour.
F. **Pick models by public data.** Read a models file in the models.dev api.json shape plus a leaderboard numbers file, and
   pick a model per task kind by score per cost, free models first. Never a task set of our own to score a model.
G. **Tell people.** Outbound notices (Slack- or Discord-compatible webhook JSON, or a file) for the messages the fleet
   allows to go out, with a dry-run mode.
H. **Docs and examples** for each area as it lands; **hardening** rows for any module (edge cases, bad input, Windows paths).

## How a planner writes rows

A planner row writes NEW files under `docs/next_rows/`, one brief per file, named `<area letter>-<short-slug>.md`
(e.g. `A-sqlite-board.md`). Each brief has these parts, in this order, as level-2 headings or bold labels:
INTENT (12+ words: what and why, for this goal), OPEN ROWS (what else touches it), DONE WHEN (2+ checkable items, each a
test or a command), FILES (every file it may create or change; mark new ones "(new)"), CHECK (the command that decides).

Rules the lead's feeder enforces before a brief becomes a row (a brief that breaks one is dropped, with the reason on the
planner's row):
1. It passes `superleader.brief_lint.lint(text, repo_root=".")` with no problems.
2. Its FILES are disjoint from every open row's FILES, except tests/ files of its own. One row = one new module plus its test,
   or tests only, or one doc. `superleader/cli.py` is changed only by a row whose title starts "CLI:", one at a time.
3. Standard library only; no network in tests except 127.0.0.1; no names of people, accounts or companies.
4. It builds on what exists (imports it); it never repeats a module that exists.
