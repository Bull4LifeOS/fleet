# B-handoff-retire.md: retire the hand-off brief builder nothing calls live

## INTENT
superleader/handoff.py renders a hand-off brief (INTENT, OPEN, DONE WHEN, FILES, CHECK) from its fields and parses one back, but nothing live calls it: burst/supervisor.py imports only files_disjoint and queue, and study/worker.py runs study shards. Its only importers are tests and itself (it imports live superleader/brief_lint). Retire the builder and its tests, edit docs/howto/briefs.md so it no longer names superleader/handoff.py, and drop the handoff import from the tests that still import it, leaving brief_lint and cli.py untouched.

## OPEN ROWS
none among filed rows for the files this row names, apart from sharing test_sl_kit_k11_takeover.py with the handoff_gate retire row - each row edits that file to drop a different import (handoff vs handoff_gate), so the edits are disjoint. superleader/brief_lint stays live (cli.py dispatches through it), so no row retires it.

## DONE WHEN
- superleader/handoff.py, tests/test_handoff.py and tests/test_handoff_edge.py are deleted.
- tests/test_exam_c06_passing_endpoint.py, tests/test_sl_kit_k11_takeover.py and tests/test_sl_kit_k8_goal_contract.py no longer import handoff.
- docs/howto/briefs.md no longer contains superleader/handoff.py and tests/test_docs_howto_briefs.py still passes.
- superleader/brief_lint.py and superleader/cli.py are unchanged and still import clean.
- python -m pytest -q tests/ passes whole.

## FILES
- superleader/handoff.py (deleted)
- tests/test_handoff.py (deleted)
- tests/test_handoff_edge.py (deleted)
- tests/test_exam_c06_passing_endpoint.py (edited)
- tests/test_sl_kit_k11_takeover.py (edited)
- tests/test_sl_kit_k8_goal_contract.py (edited)
- docs/howto/briefs.md (edited)

## CHECK
python -m pytest -q tests/
