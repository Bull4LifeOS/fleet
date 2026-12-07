# Agent prompt from a row and its brief

INTENT: Add superleader.agent_prompt.build_prompt(row, brief=None), turning one board row given as a mapping or an attribute object plus an optional brief string into the single prompt string a headless agent receives: the row id when present, then title, then body (using a non-empty prompt, message or text field as the body when no body field exists), then the brief text verbatim, then one final instruction line to print exactly one final RESULT line in the form RESULT: done, blocked or failed, so every adapter sends the row id, the work and the brief CHECK command instead of improvising from title and body alone.

OPEN ROWS: The four landed adapters each carry private prompt extraction with slightly different field precedence; this module is the shared builder a later row can adopt and it changes none of those adapters now. An empty row that yields no id, title, body or prompt-alias text raises ValueError, and the input row is never mutated. The B-r2 CLI brief is its first caller; no other B-r2 brief lists superleader/agent_prompt.py or its test.

DONE WHEN:
- `python3 -m pytest -q tests/test_agent_prompt.py` passes covering a mapping row, an attribute row, a prompt-alias field, a brief string carrying a CHECK line, and ValueError for an empty mapping and for None
- tests/test_agent_prompt.py asserts the prompt contains the row id, keeps title before body, contains the CHECK command from the brief, contains exactly one line containing RESULT: as its final instruction, and leaves the input row unchanged
- `python3 -m pytest -q` stays green with standard library only and no network

FILES:
- superleader/agent_prompt.py (new)
- tests/test_agent_prompt.py (new)

CHECK: `python3 -m pytest -q tests/test_agent_prompt.py`
