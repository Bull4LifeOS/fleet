# E-opencode-adapter-retire.md: retire the headless opencode adapter the harness builds around

## INTENT
Retire superleader/opencode_adapter.py (turns a row and a prompt into an `opencode run <prompt>` command line for a
headless seat) because the live harness already does that job its own way: burst/supervisor.py builds the opencode
command itself for every runner turn (the `opencode run -m` line at burst/supervisor.py:1072 with its own config, doors
and chain handling around it), study/worker.py never spawns opencode, and a census of main 1cd21c6b found no caller for
the adapter anywhere in burst/, study/, .github/ or the rest of superleader/ - it is one of the 45 modules with no caller
at all, so it gains nothing sitting unused beside the harness's own, door-aware command builder.

## OPEN ROWS
none - no open row in docs/next_rows history or on the board names superleader/opencode_adapter.py; the round-67
research rows (sl-q1..q25) name other modules, and the filed retire rounds (70-72) touch other letters.

## DONE WHEN
- superleader/opencode_adapter.py is deleted and `grep -rn "opencode_adapter" superleader/ burst/ study/ .github/` is
  empty: nothing imported it before and nothing imports it after.
- Its test files are deleted with it: tests/test_opencode_adapter.py, tests/test_opencode_adapter_edge.py and
  tests/audit/test_opencode_adapter_audit.py.
- `python3 -m pytest -q` passes whole: burst/supervisor.py's own `opencode run -m` command building
  (burst/supervisor.py:1072 and its helpers) is untouched and its tests (tests/test_supervisor_*.py) stay green.

## FILES
- superleader/opencode_adapter.py (deleted)
- tests/test_opencode_adapter.py, tests/test_opencode_adapter_edge.py, tests/audit/test_opencode_adapter_audit.py
  (deleted)

## CHECK
python -m pytest -q
