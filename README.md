# Bull4Life Fleet: build and test runners for the B4L Suite

This repository is the GitHub Actions home of **Bull4Life** (bull4life.com). It runs the build and test jobs of the
**B4L Suite**, a desktop app in which a user's own AI agents research, test and run crypto trading strategies, and of
the Suite's **Engine**, the backtest simulator those strategies are tested on. The project's source lives in Bull4Life's
own repositories; each run here receives a test kit pinned to one exact commit.

Nothing here trades, holds an exchange key, mines, or serves traffic. Every run is started by hand (workflow_dispatch)
by our landing tool or our engine, and each one ends with a pass or a fail.

## Index: what runs here

| Official name | Workflow file | What it runs | Started by | Status |
|---|---|---|---|---|
| **Engine Tests** | `study_run.yml` with `studies/land_check.py` | the Engine's own test files (pytest, one file per test, sharded) before a change lands on the main line | the lander (`tools/project_land.py`) | installed 2026-12-06 |
| **Engine Studies** | `study_run.yml` | the Engine's backtest regression and parity checks: the same simulator inputs must give the same results as on our own machines | the engine (`tools/fleet_offload.py study`) | installed 2026-12-06 |
| **Suite CI** | `suite_ci.yml` | the B4L Suite's tests and Windows build (a clean install walk on `windows-latest`) | the lander | planned |
| **SuperLeader Tests** | `superleader_tests.yml` | the test suite of the SuperLeader kit (`superleader/`, `tests/`, `burst/`), this repository's own project, on every push | GitHub, on push | installed 2026-12-06 |
| **SuperLeader Burst** | `superleader_burst.yml` | AI agents build and test the SuperLeader kit itself: each agent takes one board row, works on its own branch `burst/<row>`, runs the kit's tests, and a lead reviews and merges | the engine, by hand, only while the file `burst/BURST_ON` on `main` reads 1 | installed 2026-12-06 |
| **World Lab** | `superleader_tests.yml` (job `world_lab`) and `superleader_burst.yml` | engine's world: the pieces of a strategy-game view of the fleet (`world_lab/`), each tested and benchmarked on a privacy-scrubbed snapshot, then ported into the B4L Suite | GitHub, on push; SuperLeader Burst agents | installed 2026-12-15 |

## What does NOT run here, and where it runs instead

So that no one has to guess where a part of the system lives:

| Official name | What it is | Where it runs |
|---|---|---|
| **Engine Optimizer** | the strategy search (parameter hunts on the backtest simulator) | our own machines (two GPU computers) |
| **AI Research Fleet** | the research and coding agents that write and review the Suite's and the Engine's code | our own machines and the AI providers' own services (the one exception: SuperLeader Burst agents work here, and only on this repository's own SuperLeader kit and its World Lab) |
| **Live Bot** | the trading bot | its own private server |

## Limits we hold ourselves to

- At most 4 dispatches an hour and 80 jobs a day across all workflows.
- A default time limit of 120 minutes a script (340 minutes a job at most).
- Every run is pinned to an exact kit commit, so a job never picks up another job's payload.
- The `kit` branch is an orphan branch, force-pushed per dispatch, so the repository does not grow with each job.

## The SuperLeader kit

`superleader/` is the open part of our system: the tools a lead agent uses to run a fleet of AI coding agents (a task board
client, a wake loop, a work queue ranked by gain per cost, hand-off briefs, a landing gate, a retro), standard library only,
each module with its tests in `tests/`. It is built here, in the open, by our agents during a SuperLeader Burst and by us.
Burst agents run only models that are free on their provider's own price list (`burst/free_models.txt`), never push to
`main`, and never see a board token (the supervisor holds them).

## Data handling

This repository is public, while the Engine's code and strategy settings are private. So the kit (`kit.enc`) and each
run's results (`out.enc`) are encrypted with a repository secret (`B4L_KIT_KEY`), and the public log shows only an
exit code, file counts and sizes. A kit carries only files tracked in our repository and public market candles
(listed in plain text in `MANIFEST.json`); credentials are never part of a kit, because they are never kept in the
repository. A burst job reads its model keys and board tokens from repository secrets by name; GitHub masks them in logs, and
the public log shows only counts, row ids and model names.

## Contact

Bull4Life, https://bull4life.com
