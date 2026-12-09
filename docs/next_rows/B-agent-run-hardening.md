# B-agent-run-hardening: never hide the original runner error

## INTENT
When the shared runner raises inside `agent_run.run_row`, the code posts a
failed note and re-raises the runner error. If posting that note also raises,
the board error replaces the runner error and the lead loses the real cause.
This row makes the failed-note attempt best effort and re-raises the original
error, with the note failure attached only as context, so a diagnosis is never
destroyed.

## OPEN ROWS
- B-agent-runner is the runner whose errors must survive this path.
- B-howto-run-row documents the statuses and should stay accurate.
- B-board-doctor inspects a row after a failed note attempt.

## DONE WHEN
- `python3 -m pytest -q tests/test_agent_run_edge.py` passes, including a board whose `note` raises while the runner also raises.
- The same test proves the runner exception is the one a caller sees and that one failed-note attempt was made.
- A successful run still posts exactly one READY note.
- `python3 -m pytest -q` stays green.

## FILES
- superleader/agent_run.py
- tests/test_agent_run_edge.py (new)

## CHECK
`python3 -m pytest -q tests/test_agent_run_edge.py && python3 -m pytest -q`
