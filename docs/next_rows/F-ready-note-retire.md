INTENT: Retire superleader/ready_note.py, the SEEN/READY note writer whose only importers are dead kit modules (agent_run, landing_decide) and docs/howto/landing.md; the live harness writes READY notes itself in burst/supervisor.py:1394, so the module gains nothing.
OPEN ROWS: none known - no open row names these files (SL-PLAN rounds 74-82 run on other letters' lines).
DONE WHEN:
- superleader/ready_note.py and its tests (test_ready_note.py, test_ready_note_edge.py, test_ready_note_hardening.py, test_git9_ready_note_colon_attached_1215.py) are deleted.
- superleader/agent_run.py and superleader/landing_decide.py no longer import ready_note.
- docs/howto/landing.md no longer references ready_note.
- tests/retired_modules.txt gains the line superleader/ready_note.py.
- python -m pytest -q passes.
FILES:
- superleader/ready_note.py
- tests/test_ready_note.py
- tests/test_ready_note_edge.py
- tests/test_ready_note_hardening.py
- tests/test_git9_ready_note_colon_attached_1215.py
- tests/test_review_8_14.py
- tests/test_agent_run.py
- tests/test_landing_decide.py
- tests/test_landing_decide_edge.py
- tests/retired_modules.txt
- superleader/agent_run.py
- superleader/landing_decide.py
- docs/howto/landing.md
CHECK: `python -m pytest -q`
