# How-to page for running headless agents

INTENT: Add one how-to page showing a new user how to run a single agent headless on one board row with the kit: pick one of the landed adapters, build its command from a row with build_command, check the executable with shutil.which, run it with an explicit timeout and read the done, blocked or failed status from the result, with a worked fake executable example under a temp folder that starts no real agent, so area B is usable without reading four adapter source files.

OPEN ROWS: Builds on the landed opencode, claude, codex and aider adapter modules and changes no module. It names the shared runner module path only if superleader/agent_adapter.py exists when the page is written, names the agent CLI command only if it exists then, and otherwise describes the runner and command in words, so the page is correct whichever sibling B-r2 rows have landed. No other B-r2 brief lists docs/howto/agents.md or its test, and the other planner areas write their own docs under their own letters only.

DONE WHEN:
- `python3 -m pytest -q tests/test_docs_agents.py` passes asserting the page exists, is 300 to 900 words, names superleader/opencode_adapter.py, superleader/claude_adapter.py, superleader/codex_adapter.py and superleader/aider_adapter.py, and every superleader module path named in the page exists in the repo
- tests/test_docs_agents.py asserts the worked example writes a fake executable under a temp folder, passes a timeout and contains the literal line `RESULT: done`, and that the page contains timeout, build_command and shutil.which and no external web address
- `python3 -m pytest -q` stays green with standard library only and no network

FILES:
- docs/howto/agents.md (new)
- tests/test_docs_agents.py (new)

CHECK: `python3 -m pytest -q tests/test_docs_agents.py`
