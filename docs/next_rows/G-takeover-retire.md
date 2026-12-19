# G-takeover-retire.md: retire the typed takeover receipt builder nothing runs

## INTENT
superleader/takeover.py builds a compact takeover state, replays executable evidence through a caller-supplied runner, refuses false or unverified claims at admission, and checks a first action that is not a done action or failed attempt, exposing receipts_built, evidence_replayed and related counters. Nothing needs it live: it has no importer in superleader/, burst/, study/ or .github/, and the live harness performs no typed takeover (burst/supervisor.py and study/worker.py do not import it). Its only mentions inside superleader/ are comments in superleader/handoff.py, which does not import it. The measured gaps (47 % of seat-hours left a commit, 41 % went to doors that ended with no change, a good turn's first write at a median 1560 s) are not a missing takeover receipt, so this dead module and its test are retired.

## OPEN ROWS
none among filed rows for the files this row names. B-handoff is planned in the B line and may mention takeover in comments; the two rows are disjoint.

## DONE WHEN
- superleader/takeover.py and tests/test_sl_kit_k11_takeover.py are deleted.
- No import of takeover remains under superleader/: `git grep -n "takeover" -- superleader` prints only the word in comments and docstrings.
- `python -m pytest -q tests/` passes whole.

## FILES
- superleader/takeover.py (deleted)
- tests/test_sl_kit_k11_takeover.py (deleted)

## CHECK
python -m pytest -q tests/