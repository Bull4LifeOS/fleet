# B-howto-run-row: document one agent run tied to one board row

## INTENT
`superleader.agent_run.run_row` claims a row, builds the shared prompt, runs a
named adapter with a timeout, and posts READY, blocked or failed back on the
row, but the agent how-to page never mentions it. A lead reading the docs sees
only direct adapter calls and may wire a run to the wrong row. This row adds a
page with a fake board and a fake executable so a new user can see the whole
loop offline.

## OPEN ROWS
- B-agent-runner supplies the process runner the page demonstrates.
- B-agent-run-hardening changes how a failed note is posted, and the page
  should describe the statuses rather than internal error handling.
- B-howto-registry is the sibling page for choosing the agent name.

## DONE WHEN
- `python3 -m pytest -q tests/test_docs_run_row.py` passes, checking the page names `run_row`, `claim`, `note` and the three statuses.
- The page has a runnable fenced example and a word count between 250 and 700.
- `python3 -m pytest -q` stays green.

## FILES
- docs/howto/run-row.md (new)
- tests/test_docs_run_row.py (new)

## CHECK
`python3 -m pytest -q tests/test_docs_run_row.py && python3 -m pytest -q`
