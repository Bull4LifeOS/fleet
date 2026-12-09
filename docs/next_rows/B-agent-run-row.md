# Run one named agent on one board row

## INTENT
Add `superleader/agent_run.py`, whose `run(board, row_id, name=None, timeout=None,
executable=None, cwd=None, env=None)` lets a lead hand one board row to one named agent and
read what came back: it reads the row through the board, claims it for the agent, builds the
prompt with `agent_prompt.build_prompt`, runs the adapter named in `agent_registry` with an
explicit timeout, posts the outcome as one note on the row, and returns the runner's result.
Today the kit can build an agent's command line and post board notes, but nothing joins the
two, so running an agent on a real row means writing the glue by hand every time and the row
never learns what its agent found, which is the gap that keeps a fleet from working a board
without a person.

## OPEN ROWS
This row creates the one module and changes no existing file. It builds on
`superleader/board.py` (the five calls), `agent_registry.run`, `agent_prompt.build_prompt`
and the runner `superleader/agent_adapter.py` created by sibling brief B-agent-adapter-runner;
its own run tests guard on that module with `pytest.importorskip` so the suite stays green if
the runner row has not landed yet, and the note-writing and row-reading tests run against a
local SQLite board file under `tmp_path` either way. No brief in this round lists
`superleader/cli.py` for this command, so this row leaves the command line to the other
planners' CLI briefs and stays a library row. Sibling B-registry-edge-tests adds tests to the
registry only; none of the three touches the same file.

## DONE WHEN
- `python3 -m pytest -q tests/test_agent_run.py` passes against a real `SqliteBoard` file under `tmp_path` and a fake executable written by the test, proving a done run claims the row for the agent, posts exactly one note carrying the status and the adapter name, and returns a result whose status is `done` with the captured stdout
- the new test proves a blocked run posts a note whose text carries `RESULT: blocked` and that the row is left claimed rather than reopened, that a row another agent already claimed is not re-claimed and the returned result says so with no process started, and that a missing row id raises `BoardError` before any process starts
- the new test proves the prompt handed to the adapter is the one `agent_prompt.build_prompt` builds from the row, and that the timeout is passed through to the adapter's run
- `python3 -m pytest -q` stays green with the standard library only, no network, and no real agent executable started by any test

## FILES
- superleader/agent_run.py (new)
- tests/test_agent_run.py (new)

## CHECK
`python3 -m pytest -q tests/test_agent_run.py` then `python3 -m pytest -q`