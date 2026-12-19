# G-takeover-retire

## INTENT

Retire superleader/takeover.py, which verifies a typed takeover receipt and then resumes without repeating known work. The live harness already resumes exactly that way without it: burst/supervisor.py resumes an attempt from the pushed branch (resumable, resume_ref and resume_text at supervisor.py:358-386) and continues a turn cut at its budget from the recorded session id (cut_sessions and resume_sid at supervisor.py:1057-1076). Nothing under superleader/ imports takeover - handoff.py and precompact.py only carry a receipt field in prose - and no measured seat-time gap names a receipt, so nothing needs it.

## OPEN ROWS

RUNNER-HOUR-CUT owns session resume in burst/supervisor.py; this row deletes only superleader/takeover.py and its test, so its files are disjoint from that row's burst/supervisor.py and supervisor tests. No other open row is known to touch these files.

## DONE WHEN

- superleader/takeover.py and tests/test_sl_kit_k11_takeover.py are deleted, and a grep over superleader/, burst/, study/ and .github/ finds no remaining import of takeover (its only other mentions are prose in handoff.py, precompact.py and the research notes, none of which import it).
- `python -m pytest -q tests/` passes as the whole suite.

## FILES

- superleader/takeover.py (deleted)
- tests/test_sl_kit_k11_takeover.py (deleted)

## CHECK

`python -m pytest -q tests/`
