# F-ready_note-retire.md: retire the SEEN/READY note parser the live harness already spells itself

## INTENT
Retire superleader/ready_note.py, the one parser and writer for SEEN and READY notes (it scrubs evidence text, cuts a READY sha to twelve hex characters and recognises the READY/SEEN/FIX/LANDED kinds). The live harness already does this job itself: burst/supervisor.py reads a row's notes in notes_of and matches its own `READY ` lines (burst/supervisor.py:118,148,425), and superleader/land_gate.py parses the newest READY, SEEN and FIX into a land or hold verdict. Nothing in burst/, study/ or .github/ imports ready_note, and note spelling is not one of the measured gaps (47% of seat time leaving a commit, 41% to doors with no change, a median 1560 s to a good turn's first write). Its only superleader importer is the module the open row t_2612201214274f846d retires (I-agent-registry-cluster-retire, which also retires the example that runs it); this row builds only after that row lands.

## OPEN ROWS
none: no open row touches these files

## DONE WHEN
- superleader/ready_note.py, tests/test_ready_note.py, tests/test_ready_note_edge.py, tests/test_ready_note_hardening.py and tests/test_git9_ready_note_colon_attached_1215.py are deleted, and `git grep -nE "^\s*(from|import)\b.*\bready_note\b" -- superleader examples` prints nothing once t_2612201214274f846d has deleted the last importer (tests/test_packaging.py imports every superleader module, so it is red until then).
- tests/retired_modules.txt carries the added line superleader/ready_note.py (union-merged, so concurrent retires never conflict), and `grep -n "superleader/ready_note.py" tests/retired_modules.txt` finds it.
- docs/howto/landing.md no longer names ready_note (its module bullet, its code sample and its prose go), tests/test_docs_landing.py drops it from LANDING_MODULES and from the flow asserts, and `python3 -m pytest -q tests/test_docs_landing.py` passes.
- docs/howto/run-row.md's READY sentence no longer names superleader/ready_note.py, and `python3 -m pytest -q tests/test_docs_run_row.py` passes.
- tests/test_review_8_14.py imports only routing, ledger and clean, tests/test_docs.py lists ready_note in RETIRED_BUT_STILL_NAMED (docs/OPERATING_MODEL.md keeps its stale example mentions, as it already does for pace and review), and `python3 -m pytest -q tests/test_review_8_14.py tests/test_docs.py` passes.
- examples/walkthrough.py's sample GOOD_BRIEF names a live module pair instead of ready_note, and `python3 -m pytest -q tests/test_walkthrough.py` passes.
- The row's commit message carries the line TEST-CHANGE-OK: retires ready_note (three tests are edited, not deleted) and `python3 -m pytest -q` passes whole.

## FILES
- superleader/ready_note.py (deleted)
- tests/test_ready_note.py (deleted)
- tests/test_ready_note_edge.py (deleted)
- tests/test_ready_note_hardening.py (deleted)
- tests/test_git9_ready_note_colon_attached_1215.py (deleted)
- tests/test_review_8_14.py (edited)
- tests/test_docs_landing.py (edited)
- tests/test_docs.py (edited)
- tests/retired_modules.txt (edited)
- docs/howto/landing.md (edited)
- docs/howto/run-row.md (edited)
- examples/walkthrough.py (edited)

## CHECK
python3 -m pytest -q tests/
