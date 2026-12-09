# B: shared agent adapter runner

## INTENT
Create superleader/agent_adapter.py implementing run_command (and the AgentResult it returns) plus parse_status and run_shell, so every headless adapter can start a process, enforce a timeout, capture stdout and stderr separately, kill the process group on timeout, and report done, blocked or failed from a RESULT line or exit code.

## OPEN ROWS
opencode, claude, codex and aider adapters all import agent_adapter, and tests/test_agent_adapter.py plus adapter tests are currently skipped because the module is absent; the adapters themselves already build commands. The sibling B registry, run-row and shell-adapter briefs assume this API and guard their run tests with importorskip until it lands.

## DONE WHEN
- superleader.agent_adapter imports and run_command matches tests/test_agent_adapter.py
- a RESULT line overrides the exit code and a timeout reports failed with the process group killed
- tests/test_agent_adapter.py and tests/test_agent_adapter_edge.py pass

## FILES
- superleader/agent_adapter.py (new)
- tests/test_agent_adapter.py
- tests/test_agent_adapter_edge.py (new)

## CHECK
`python3 -m pytest -q tests/test_agent_adapter.py tests/test_agent_adapter_edge.py` then `python3 -m pytest -q`