## INTENT
Retire superleader/agent_prompt.py: its only caller is superleader/agent_run.py, which is itself retired this round, and burst/supervisor.py builds its prompt in prompt_for without it; prompt scrubbing is not a measured gap (47% commit rate, 41% no-change doors, 1560s first write), so the module gains nothing.

## OPEN ROWS
none (no open row touches these files).

## DONE WHEN
- Delete superleader/agent_prompt.py and the test files listed below.
- Remove every import of agent_prompt inside superleader/ (including any cli.py dispatch line).
- The full test suite passes.

## FILES
- superleader/agent_prompt.py
- tests/test_agent_prompt.py
- tests/test_agent_prompt_edge.py
- tests/test_agent_prompt_safe_text.py
- superleader/agent_run.py (import of agent_prompt removed)

## CHECK
python -m pytest -q
