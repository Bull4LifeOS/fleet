# Process the landing queue in one pass

INTENT: Wire the landed pieces into one pass over the landing queue: for each queued record in order, merge the newest main into the row branch with landing_merge, run the tests in the row worktree with landing_runner, decide with landing_decide against the row notes, and merge into main with landing_apply on a land verdict. A failing test or a merge conflict stops only that row, named with the failing test or the conflicting files, so a lead runs one call per wake instead of wiring five modules by hand. Standard library only; tests use temp git repos and a fake board, never the network.

OPEN ROWS: Needs landing_apply (C-r2-landing-apply); tests skip cleanly with pytest.importorskip if it is missing. Builds on landing_queue, landing_merge, landing_runner and landing_decide; the CLI land brief is its caller.

DONE WHEN:
- tests/test_landing_process.py covers a passing row landing into main, a failing test sending the row back with the test named and main unchanged, a merge conflict stopping that row with files named and main unchanged, and an empty queue returning empty counts and touching nothing
- `python3 -m pytest -q tests/test_landing_process.py` passes

FILES: superleader/landing_process.py (new), tests/test_landing_process.py (new)

CHECK: python3 -m pytest -q tests/test_landing_process.py
