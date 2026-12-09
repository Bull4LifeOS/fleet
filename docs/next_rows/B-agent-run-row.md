# B: run one agent on one board row

## INTENT
Create superleader/agent_run.py that claims a board row, selects an adapter through agent_registry, runs it headless with an explicit timeout, and posts a READY, blocked or failed note back to the row, tying one agent run to one piece of work without a person in the loop.

## OPEN ROWS
Adapters and the registry already build commands and run agents, and board backends expose claim, row and note, but nothing connects an adapter run to a claimed row and posts its result, so a lead cannot hand a row to an agent programmatically. Sibling area B briefs touch agent_adapter, agent_registry and shell_adapter.

## DONE WHEN
- running on a row claims it, runs the adapter and posts a note carrying the result status
- a blocked or failed run posts that status instead of READY
- tests/test_agent_run.py passes

## FILES
- superleader/agent_run.py (new)
- tests/test_agent_run.py (new)

## CHECK
`python3 -m pytest -q tests/test_agent_run.py` then `python3 -m pytest -q`