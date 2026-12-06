# Merge a decided-land branch into main

INTENT: Actually merge a row branch that landing_decide has marked land into the main branch, because decide only records a status and the work never reaches the main line. The new module refuses a dirty main checkout or a wrong current branch, merges the row branch, verifies the row head is an ancestor of the new main head, records the landed sha in the landing queue, and on conflict aborts the merge so main is left clean and unchanged. Standard library only, driving git with subprocess in the pattern landing_merge already uses.

OPEN ROWS: Builds on landing_queue and landing_decide from the first C round; C-r2-landing-process will call this module, and its tests skip cleanly with pytest.importorskip while it is absent.

DONE WHEN:
- tests/test_landing_apply.py covers a clean merge into main, a conflict that aborts leaving the main sha and clean status unchanged, refusal of a dirty main checkout, and refusal when the decision is not land, using temp git repos in tmp_path
- `python3 -m pytest -q tests/test_landing_apply.py` passes

FILES: superleader/landing_apply.py (new), tests/test_landing_apply.py (new)

CHECK: python3 -m pytest -q tests/test_landing_apply.py
