# B-agent-adapter-hardening: pin runner edge cases

## INTENT
`superleader.agent_adapter` has happy-path coverage, but edge cases such as an empty argv,
a non-zero exit, and partial output after a timeout are not pinned. Add
`tests/test_agent_adapter_hardening.py` covering those cases without changing
`agent_adapter.py`, so a runner regression cannot hide a failed or timed-out agent.

## OPEN ROWS
`superleader/agent_adapter.py` is owned by the runner row; this row adds tests only and does
not edit it. Existing `tests/test_agent_adapter.py` and `tests/test_agent_adapter_edge.py`
cover the current contract.

## DONE WHEN
- `tests/test_agent_adapter_hardening.py` proves an empty command reports `failed` without raising.
- It proves a timed-out run keeps partial output in the result.
- `python3 -m pytest tests/test_agent_adapter_hardening.py -q` passes.
- `python3 -m pytest -q` stays green.

## FILES
- tests/test_agent_adapter_hardening.py (new)

## CHECK
`python3 -m pytest tests/test_agent_adapter_hardening.py -q`