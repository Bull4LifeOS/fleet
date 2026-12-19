# B-gap-rows-retire.md: retire the row miner nothing calls

## INTENT
superleader/gap_rows.py mines board rows from live failures using an executable artifact or gate spec, admitting a proposal only while its verdict refuses and reusing files_disjoint and rule_ledger for scope and verdicts. Nothing needs it live: it has no importer in superleader/, burst/, study/ or .github/, and the live harness never mines rows (burst/supervisor.py works the rows the board gives it and study/worker.py runs study shards). The measured gaps (47 % of seat-hours left a commit, 41 % went to doors that ended with no change, a good turn's first write at a median 1560 s) are not a missing row miner, so this dead module and its only test are retired.

## OPEN ROWS
none among filed rows for the files this row names.

## DONE WHEN
- superleader/gap_rows.py and tests/test_gap_rows.py are deleted.
- No import of gap_rows remains under superleader/: `git grep -n "gap_rows" -- superleader` prints nothing.
- `python -m pytest -q tests/` passes whole.

## FILES
- superleader/gap_rows.py (deleted)
- tests/test_gap_rows.py (deleted)

## CHECK
python -m pytest -q tests/