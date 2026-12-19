# B-journal-retire.md: retire the fenced-lease journal nothing calls

## INTENT
superleader/journal.py records claim, compaction, handoff and result entries with monotonic lease generations and stale-write fencing. Nothing needs it live: its only importer is superleader/agent_run.py (from .journal import Journal, agent_run.py:14), and agent_run has no caller in burst/, study/ or .github/. The live harness never fences leases: burst/supervisor.py and study/worker.py do not import journal, and the measured gaps (47 % of seat-hours left a commit, 41 % went to doors that ended with no change, a good turn's first write at a median 1560 s) are not a missing lease journal. Retiring it edits agent_run.py to drop the Journal import and the journal branch of run_row, leaving agent_run's default behaviour unchanged.

## OPEN ROWS
none among filed rows for the files this row names.

## DONE WHEN
- superleader/journal.py and tests/test_sl_kit_k1_fenced_journal.py are deleted.
- superleader/agent_run.py no longer imports Journal and no longer references it (the `if journal is not None` block in run_row is removed); `python -m pytest -q tests/test_agent_run.py tests/test_agent_run_edge.py` passes with no test file changed.
- No import of journal remains under superleader/: `git grep -n "journal" -- superleader` prints nothing except the word in comments and docstrings.
- `python -m pytest -q tests/` passes whole.

## FILES
- superleader/journal.py (deleted)
- tests/test_sl_kit_k1_fenced_journal.py (deleted)
- superleader/agent_run.py (edited)

## CHECK
python -m pytest -q tests/