# B-adapter-preflight: say an agent executable is missing before a run

## INTENT
The agent how-to page tells a reader to call `shutil.which` by hand before
running an adapter, because starting a missing executable ends in a raw
`OSError` from deep inside the process layer. A lead should get one clear
preflight answer instead. This row adds a small module that resolves a named
adapter's executable and reports whether it is installed, without starting it.

## OPEN ROWS
- B-agent-runner is the runner whose errors this module prevents.
- B-shell-adapter registers a new name that preflight must resolve.
- B-howto-registry documents the names this check accepts.

## DONE WHEN
- `python3 -m pytest -q tests/test_agent_preflight.py` passes, including a fake executable found on PATH and a missing name reported as not ok.
- The same test proves an unknown adapter name raises the registry's `ValueError` and never starts a process.
- `python3 -m pytest -q` stays green.

## FILES
- superleader/agent_preflight.py (new)
- tests/test_agent_preflight.py (new)

## CHECK
`python3 -m pytest -q tests/test_agent_preflight.py && python3 -m pytest -q`
