# B-shell-adapter-edge: pin shell adapter messy input and timeout

## INTENT
`superleader.shell_adapter` has happy-path coverage, but messy input coercion and timeout
behavior are not pinned. Add `tests/test_shell_adapter_edge.py` covering `None`, empty, and
non-string fields without changing `shell_adapter.py`, so a shell adapter regression
cannot crash on bad input or hang past its timeout.

## OPEN ROWS
`superleader/shell_adapter.py` is owned by the shell adapter row; this row adds tests only
and does not edit it. Existing `tests/test_shell_adapter.py` covers the current contract.

## DONE WHEN
- `tests/test_shell_adapter_edge.py` proves messy inputs coerce to strings without raising.
- It proves a timed-out shell command returns a failed status.
- `python3 -m pytest tests/test_shell_adapter_edge.py -q` passes.
- `python3 -m pytest -q` stays green.

## FILES
- tests/test_shell_adapter_edge.py (new)

## CHECK
`python3 -m pytest tests/test_shell_adapter_edge.py -q`