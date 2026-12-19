# G-scope-lease-retire.md: retire the atomic path-scope lease nothing calls

## INTENT
superleader/scope_lease.py leases a row its paths atomically with an expiring (area, path-glob) claim, generation fencing and waits on overlapping live leases, copying StackEvolve, Kith and sea-lite. Nothing needs it live: it has no importer in superleader/, burst/, study/ or .github/, and burst/supervisor.py serialises work per seat with files_disjoint.files_of instead of path leases. Its only mention inside superleader/ is a docstring reference in superleader/journal.py, and B-journal-retire deletes journal.py, so the mention goes with it. The measured gaps (47 % of seat-hours left a commit, 41 % went to doors that ended with no change, a good turn's first write at a median 1560 s) are not a missing path lease.

## OPEN ROWS
none among filed rows for the files this row names. B-journal-retire (round 72) deletes superleader/journal.py, which mentions scope_lease only in a docstring, so the two rows are disjoint.

## DONE WHEN
- superleader/scope_lease.py and tests/test_sl_kit_k7_scope_lease.py are deleted.
- No import of scope_lease remains under superleader/: `git grep -n "scope_lease" -- superleader` prints nothing.
- `python -m pytest -q tests/` passes whole.

## FILES
- superleader/scope_lease.py (deleted)
- tests/test_sl_kit_k7_scope_lease.py (deleted)

## CHECK
python -m pytest -q tests/