# STUDY: Retire superleader/routing.py

## ASKS
- Retire `superleader/routing.py` and its associated tests.
- Update `docs/howto/queue.md`.
- Update `tests/retired_modules.txt`.
- Ensure all tests pass.

## FILES
- superleader/routing.py
- tests/test_routing.py
- tests/test_routing_edge.py
- tests/test_git9_routing_nan_cost_1215.py
- tests/test_git16_routing_nan_cost_1215.py
- tests/test_git20_routing_nan_cost_cycle501_1215.py
- tests/test_git39_routing_huge_int_coercion_cycle495.py
- tests/test_review_8_14.py
- tests/test_sl_kit_k3_state_admission.py
- tests/test_exam_c10_weak_model_route.py
- tests/retired_modules.txt
- docs/howto/queue.md
- evals/cases/c10-weak-model-route.json (FIX note)

## BEST
- The brief is clear about what to delete.
- Must ensure that deleting these tests doesn't cause the overall suite to fail due to import errors or dependency issues.
- Must follow the instructions: verify existence, delete, update documentation, and run tests.

## DATA
- Files exist:
  - `superleader/routing.py`
  - `tests/test_routing.py`
  - ... and the others listed.
- Need to check `docs/howto/queue.md` for references.
- Need to check `evals/cases/c10-weak-model-route.json` for the fix mentioned.

## PLAN
1. Read `docs/howto/queue.md` to identify references to `superleader/routing.py`.
2. List all files to be deleted to confirm they exist.
3. Run `python3 -m pytest -q` to confirm the baseline.
4. Delete the files.
5. Update `docs/howto/queue.md`.
6. Append `superleader/routing.py` to `tests/retired_modules.txt`.
7. Verify `evals/cases/c10-weak-model-route.json` as requested by the lead.
8. Run `python3 -m pytest -q` to confirm everything passes.

## DONE-10/10
- All files deleted.
- Documentation updated.
- Retired list updated.
- Tests pass.
