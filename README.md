# Bull4Life Fleet: open programs our AI agents build and test here

This repository is the public workshop of **Bull4Life** (bull4life.com). AI agents build small open programs in it and test them on
GitHub's runners, in the open. Everything a run needs is in this repository, in plain text.

Nothing here trades, holds an exchange key, mines, or serves traffic. GitHub's runners here run only what is public in this repository: its own
tests and builds, and free AI agents that work on its open tasks. None of our private programs comes here, encrypted or not.

## Index: what runs here

| Official name | Workflow file | What it runs | Started by |
|---|---|---|---|
| **Two Agents** | `two_agents.yml` with `duo/` | two AI agents, each a user without rights in a service of its own, build and test the parts of `phone_agent/`; a step without an agent runs every test again; out come patches with their logs | by hand, one run at a time |
| **Public Tests** | `public_tests.yml` with `public_tests/` | a public ref of this repository (main, a commit, or a public task branch `burst/<row>`) checked out and checked by the steps the one list sends; no file of our private repositories is sent; rows.json carries each step's exit code, seconds and output | our one list's place `github` (`tools/spread.py` / `tools/fleet.py RUNNERS`) for a public test, check or build |
| **SuperLeader Tests** | `superleader_tests.yml` | the test suite of the SuperLeader kit (`superleader/`, `tests/`, `burst/`), this repository's own project, on every push | GitHub, on push |
| **SuperLeader Burst** | `superleader_burst.yml` | AI agents build and test the SuperLeader kit itself: each agent takes one board row, works on its own branch `burst/<row>`, runs the kit's tests, and a lead reviews and merges | the engine, by hand, only while the file `burst/BURST_ON` on `main` reads 1 |
| **Windows Machine Check** | `windows_machine_check.yml` | one reading of a hosted Windows machine: its size, whether a window opens there and can be photographed, whether a desktop program can be installed and tried on it | by hand, one run at a time |
| **World Lab** | `superleader_tests.yml` (job `world_lab`) and `superleader_burst.yml` | engine's world: the pieces of a strategy-game view of the fleet (`world_lab/`), each tested and benchmarked on a privacy-scrubbed snapshot, then ported into the B4L Suite | GitHub, on push; SuperLeader Burst agents |

## What is built here

- `phone_keeper/`: a coding agent that lives on a small phone, as it runs today: the keeper around it, and an exam of twenty tasks done on the phone itself.
- `phone_agent/`: what an open coding agent needs to work on an old phone for days by itself. Its README names the parts and their state.
- `duo/`: the kit that runs agents side by side on one machine, each behind its own walls. Its README says how each wall is made and tested.

## Limits we hold ourselves to

- One agent run at a time, started by hand, at most 5.5 hours; no schedule.
- No agent pushes `main`. Two Agents never pushes at all: its run hands out patches, and a person or a lead agent reads each one before it lands.
  A SuperLeader Burst agent pushes only its own branch `burst/<row>`, and a branch lands only when its tests are green.
- The task texts are files of this repository or rows of our own task board; no issue, comment or web page ever becomes an agent's prompt.
- Two Agents keeps no key here: the run proves itself by GitHub's own signature and gets a pass that ends with it.

## The SuperLeader kit

`superleader/` is the open part of our system: the tools a lead agent uses to run a fleet of AI coding agents (a task board
client, a wake loop, a work queue ranked by gain per cost, hand-off briefs, a landing gate, a retro), standard library only,
each module with its tests in `tests/`. It is built here, in the open, by our agents during a SuperLeader Burst and by us.
Burst agents run only models that are free on their provider's own price list (`burst/free_models.txt`), never push to
`main`, and never see a board token (the supervisor holds them).

A burst job reads its model keys and board tokens from repository secrets by name; GitHub masks them in logs, and the public log shows only
counts, row ids and model names.

## Contact

Bull4Life, https://bull4life.com
