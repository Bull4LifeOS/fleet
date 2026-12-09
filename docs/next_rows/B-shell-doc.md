# B-shell-doc: document the plain shell agent

## INTENT
The shell adapter is the fallback for any agent a user has wrapped in a command
of their own, but a new user will not guess that `shell` is a registry name or
that the prompt becomes the last argv element. This row adds a how-to page that
shows the built command, the timeout, the statuses, and a fake script so the
example runs with only Python. It makes the simplest adapter discoverable.

## OPEN ROWS
- B-shell-adapter provides the module and registry name this page documents.
- B-example-shell is the runnable companion script.
- B-adapter-preflight is the check the page should show before a run.

## DONE WHEN
- `python3 -m pytest -q tests/test_docs_shell_agent.py` passes, checking the page names `superleader/shell_adapter.py`, `shell`, `build_command`, `timeout` and the three statuses.
- The page contains no external URL and a word count between 250 and 700.
- `python3 -m pytest -q` stays green.

## FILES
- docs/howto/shell-agent.md (new)
- tests/test_docs_shell_agent.py (new)

## CHECK
`python3 -m pytest -q tests/test_docs_shell_agent.py && python3 -m pytest -q`
