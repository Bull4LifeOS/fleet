INTENT: add an agent_run_row helper that fetches one board row, builds its prompt, selects an adapter by name, runs it with a timeout, and returns the agent result plus updated status.
OPEN ROWS: agent_prompt, agent_registry and board backends already exist; adapters run through agent_adapter. This row adds agent_run_row.py and its tests only.
DONE WHEN:
- running a fake agent on a board row returns a done result
- the helper does not mutate the input row
- tests/test_agent_run_row.py passes
FILES: superleader/agent_run_row.py (new), tests/test_agent_run_row.py (new)
CHECK: python3 -m pytest tests/test_agent_run_row.py -q
