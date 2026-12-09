# B-agent-runner: land the shared process runner the adapters build on

## INTENT
Every headless adapter imports `superleader.agent_adapter`, but that module is
absent, so the adapter run tests skip and no agent can actually be started.
This row implements the shared runner the existing tests already describe: one
`run_command` that starts an argv, enforces a timeout, captures stdout and
stderr separately, kills a timed-out process group, and returns an
`AgentResult` whose status is `done`, `blocked` or `failed`.

## OPEN ROWS
- B-shell-adapter, B-adapter-preflight, B-agent-run-hardening and
  B-example-run-row all import this runner, so it must land first.
- B-prompt-safe-text keeps the prompt argv-safe for this runner.
- The existing `tests/test_agent_adapter.py` is the contract this row makes run.

## DONE WHEN
- `python3 -m pytest -q tests/test_agent_adapter.py tests/test_agent_adapter_runner.py` passes with zero skips.
- A fake executable that sleeps past the timeout is reported `failed` with `timed_out` true and its process group gone.
- A `RESULT: blocked` line wins over exit code zero, and no `RESULT` line falls back to the exit code.
- `python3 -m pytest -q` stays green.

## FILES
- superleader/agent_adapter.py (new)
- tests/test_agent_adapter_runner.py (new)

## CHECK
`python3 -m pytest -q tests/test_agent_adapter.py tests/test_agent_adapter_runner.py && python3 -m pytest -q`
