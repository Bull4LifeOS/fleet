INTENT: Retire superleader/retro.py, the repeated-fault ranker whose only entry point is cli.py's retro command; no live caller in burst/, study/ or .github/, and the live harness already turns failures into checks through land_gate and verify_gate, so nothing needs it.
OPEN ROWS: none known - no open row names these files (SL-PLAN rounds 74-82 run on other letters' lines).
DONE WHEN:
- superleader/retro.py and its tests (test_retro.py, test_retro_edge.py) are deleted.
- superleader/cli.py no longer imports retro or dispatches the retro command.
- tests/retired_modules.txt gains the line superleader/retro.py.
- python -m pytest -q passes.
FILES:
- superleader/retro.py
- tests/test_retro.py
- tests/test_retro_edge.py
- tests/test_review_1_7.py
- tests/retired_modules.txt
- superleader/cli.py
CHECK: `python -m pytest -q`
