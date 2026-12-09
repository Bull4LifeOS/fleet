## INTENT
Harden superleader/files_disjoint.py against Windows separators, case-only differences, and duplicate entries so two rows are never wrongly judged disjoint on a real checkout.

## OPEN ROWS
Tests superleader/files_disjoint only; FILES are disjoint from every other row.

## DONE WHEN
- `tests/test_files_disjoint_edge.py` passes under `python3 -m pytest -q` with cases for backslash paths, same-name different-case files, and repeated entries.
- The new tests import superleader.files_disjoint and assert correct disjoint verdicts, not a crash.

## FILES
- tests/test_files_disjoint_edge.py (new)

## CHECK
`python3 -m pytest -q tests/test_files_disjoint_edge.py`
