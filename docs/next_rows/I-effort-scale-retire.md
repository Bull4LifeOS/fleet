# I-effort-scale-retire.md: retire the unused per-row agent cap

## INTENT
Retire superleader/effort_scale.py (agents_for: picks an agent count per row kind - fact 1, compare 3, research 12, DEFAULT_CAP 12). Nothing runs it: git grep finds no importer in superleader/, burst/, study/, .github/ or examples/ (only docs/research/ prose references it), and the measured gaps (47% of seat time left a commit, 41% went to no-change doors, a good turn's first write after a median 1560 s) are not a missing per-row agent cap. The live harness sizes its own runs from the model chain and the supervisor's --agents flag (burst/supervisor.py:72-74, :1589); no seat-time gap touches agent fan-out.

## OPEN ROWS
none: no open row or filed row file names effort_scale.py.

## DONE WHEN
- superleader/effort_scale.py is deleted; `git grep -w effort_scale -- superleader burst study .github examples` prints nothing (only docs/research/ prose may remain).
- Deleted tests: tests/test_effort_scale.py, tests/test_effort_scale_inf_cap_1215.py, tests/test_git9_effort_scale_cap_cycle496.py, tests/test_git17_effort_scale_cap_1215.py, tests/test_git20_effort_scale_audit_cycle496_1215.py.
- tests/retired_modules.txt gains one line (superleader/effort_scale.py), union-merged.
- `python3 -m pytest -q tests/` passes whole.

## FILES
- superleader/effort_scale.py (deleted)
- tests/test_effort_scale.py (deleted)
- tests/test_effort_scale_inf_cap_1215.py (deleted)
- tests/test_git9_effort_scale_cap_cycle496.py (deleted)
- tests/test_git17_effort_scale_cap_1215.py (deleted)
- tests/test_git20_effort_scale_audit_cycle496_1215.py (deleted)
- tests/retired_modules.txt (edited)

## CHECK
python3 -m pytest -q tests/
