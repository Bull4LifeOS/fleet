# Build the shared agent adapter runner

## INTENT
Add superleader/agent_adapter.py implementing run_command, run_shell, parse_status and the AgentResult dataclass per tests/test_agent_adapter.py, so the four headless adapters stop skipping their run tests and every agent run enforces timeouts, captures stdout and stderr separately and derives done, blocked or failed status from a RESULT line.

## OPEN ROWS
The four adapters and agent_registry already import agent_adapter defensively and skip their run tests when it is absent, so this row unblocks them. tests/test_agent_adapter.py already exists from the earlier adapter-base row; this row adds the missing module plus a new edge test file.

## DONE WHEN
- superleader/agent_adapter.py exists and tests/test_agent_adapter.py no longer skips
- tests/test_agent_adapter_edge.py adds coverage for empty argv, missing executables and default timeout behaviour
- `python3 -m pytest -q tests/test_agent_adapter.py tests/test_agent_adapter_edge.py` passes with standard library only and no network

## FILES
- superleader/agent_adapter.py (new)
- tests/test_agent_adapter_edge.py (new)

## CHECK
`python3 -m pytest -q tests/test_agent_adapter.py tests/test_agent_adapter_edge.py`
