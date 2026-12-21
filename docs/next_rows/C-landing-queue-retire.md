# C-landing-queue-retire

## INTENT
Retire superleader/landing_queue.py, the file-backed JSON queue of row branches awaiting land. It has no caller in burst/, study/ or .github/ (only an optional import in landing_runner and a config string field), so nothing in the live harness uses it and the module gains nothing. Delete the module, its two tests, the optional import in landing_runner, its entry in tests/test_docs_landing.py, and record it in tests/retired_modules.txt. TEST-CHANGE-OK: retires landing_queue.

## OPEN ROWS
- t_261220203355e7e9ac (SL-F F-ready_note-retire) also edits tests/test_docs_landing.py; this row must land after it (or coordinate that edit) so the two do not conflict.

## DONE WHEN
- superleader/landing_queue.py, tests/test_landing_queue.py and tests/test_landing_queue_edge.py are deleted.
- superleader/landing_runner.py no longer imports landing_queue and still imports cleanly.
- tests/retired_modules.txt contains superleader/landing_queue.py.
- tests/test_docs_landing.py no longer names landing_queue.
- python -m pytest -q passes for the whole suite.

## FILES
- superleader/landing_queue.py
- tests/test_landing_queue.py
- tests/test_landing_queue_edge.py
- superleader/landing_runner.py
- tests/retired_modules.txt
- tests/test_docs_landing.py

## CHECK
`python -m pytest -q`
