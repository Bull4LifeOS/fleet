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

## What does NOT run here, and where it runs instead

So that no one has to guess where a part of the system lives:

| Official name | What it is | Where it runs |
|---|---|---|
| **Engine Optimizer** | the strategy search (parameter hunts on the backtest simulator) | our own machines (two GPU computers) |
| **AI Research Fleet** | the research and coding agents that write and review the code | our own machines and the AI providers' own services |
| **Live Bot** | the trading bot | its own private server |

## Limits we hold ourselves to

- At most 4 dispatches an hour and 80 jobs a day across all workflows.
- A default time limit of 120 minutes a script (340 minutes a job at most).
- Every run is pinned to an exact kit commit, so a job never picks up another job's payload.
- The `kit` branch is an orphan branch, force-pushed per dispatch, so the repository does not grow with each job.

## Data handling

This repository is public, while the Engine's code and strategy settings are private. So the kit (`kit.enc`) and each
run's results (`out.enc`) are encrypted with a repository secret (`B4L_KIT_KEY`), and the public log shows only an
exit code, file counts and sizes. A kit carries only files tracked in our repository and public market candles
(listed in plain text in `MANIFEST.json`); credentials are never part of a kit, because they are never kept in the
repository.

## Contact

Bull4Life, https://bull4life.com
