# Run one agent on one board row

INTENT: Add superleader/agent_run_row.py that takes a board row, builds its prompt with agent_prompt, selects an adapter through agent_registry, runs it with a timeout and working directory, then posts a done or blocked note back to the board and returns a structured result.

OPEN ROWS: superleader/agent_prompt.py builds prompts from rows; superleader/agent_registry.py dispatches build_command and run; superleader/landing_runner captures subprocess output; board backends expose note and claim. No module ties these into one row run. Sibling area B briefs add the shell adapter and register it, but do not touch agent_run_row.py.

DONE WHEN:
- tests/test_agent_run_row.py passes with a fake adapter and an in-memory board, posting the result note, with no network
- the same test asserts done and blocked outcomes, timeout and failure handling, and that the prompt reaches the adapter
- `python3 -m pytest -q` passes with standard library only

FILES:
- superleader/agent_run_row.py (new)
- tests/test_agent_run_row.py (new)

CHECK: `python3 -m pytest -q tests/test_agent_run_row.py`