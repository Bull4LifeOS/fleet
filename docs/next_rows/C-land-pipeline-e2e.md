## INTENT
Add an end-to-end test that lands one good row and sends back one failing row through the whole landing queue.

## OPEN ROWS
landing_process wires queue, merge, runner, decide, apply and verify; the board receives the named FIX note.

## DONE WHEN
- tests/test_landing_pipeline_e2e.py (new) builds a temp git repo and lands a row whose tests pass on main.
- tests/test_landing_pipeline_e2e.py (new) sends back a row whose tests fail, naming the first failing test in the queue.
- `python3 -m pytest -q tests/test_landing_pipeline_e2e.py` passes.

## FILES
- tests/test_landing_pipeline_e2e.py (new)

## CHECK
python3 -m pytest -q tests/test_landing_pipeline_e2e.py
