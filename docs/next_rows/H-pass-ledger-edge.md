## INTENT
Harden superleader/pass_ledger.py against an empty ledger, a duplicate entry, and a non-integer count so pass tracking stays correct on a repo with no history yet.

## OPEN ROWS
Tests superleader/pass_ledger only; FILES are disjoint from every other row.

## DONE WHEN
- `tests/test_pass_ledger_edge.py` passes under `python3 -m pytest -q` with cases for an empty file, a repeated row id, and a None entry.
- The new tests import superleader.pass_ledger and assert safe totals, not a crash.

## FILES
- tests/test_pass_ledger_edge.py (new)

## CHECK
`python3 -m pytest -q tests/test_pass_ledger_edge.py`
