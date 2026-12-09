# B: Shared agent adapter runner

## INTENT
Implement superleader.agent_adapter, the shared runner every headless adapter builds on: run a command list with a timeout, capture stdout and stderr separately, derive done/blocked/failed from a RESULT line with exit code as fallback, kill the whole process group on timeout, and run a shell command string. This unblocks the adapter modules and their tests.

## OPEN ROWS
New module plus its existing tests. No other row touches agent_adapter.py. Adapters import it lazily, so they start working once it lands.

## DONE WHEN
- tests/test_agent_adapter.py passes in full, including timeout process-group cleanup and run_shell.
- AgentResult is constructable positionally and by keyword with the fields the adapters expect.

## FILES
- superleader/agent_adapter.py (new)
- tests/test_agent_adapter.py

## CHECK
`python3 -m pytest -q tests/test_agent_adapter.py`