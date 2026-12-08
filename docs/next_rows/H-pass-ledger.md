# H-pass-ledger: Build a pass-only feature ledger plus a keep-or-revert record

## INTENT

Build a pass-only feature ledger plus a keep-or-revert record, so that only a verified pass can change a feature and each change is kept or reverted by its meter. It builds on the modules already in superleader/ and repeats none of them. Standard library only; no network except 127.0.0.1.

## OPEN ROWS

None open touch these files. Reason it is needed: The failed-approach ledger exists, but no ledger holds a feature list where only the passes field may change.

## DONE WHEN

- `superleader.pass_ledger.mark(path, feature, passes)` changes only the passes field of that feature.
- Any other field edit raises an error.
- `superleader.pass_ledger.decide(before, after)` returns keep when the meter improved and revert otherwise.
- The test file passes with the pytest command in CHECK.

## FILES

- superleader/pass_ledger.py (new)
- tests/test_pass_ledger.py (new)

## CHECK

`python -m pytest -q tests/test_pass_ledger.py`
