# F-precompact-retire.md: retire the pre-compaction handoff writer nothing calls

## INTENT
Retire superleader/precompact.py (writes the lead's handoff to disk before a compaction) because nothing calls it: a
census of main 1cd21c6b found no caller for it in burst/, study/, .github/ or superleader/ (setup_check.py's hits are
name-matching heuristics for check names, not imports, and setup_check itself is being retired by the filed
G-setup-check-retire), neither burst/supervisor.py nor study/worker.py writes a pre-compaction handoff (grep for
handoff/compact/precompact in both: no matches), and no runner seat compacts - the seat-time gaps this round measures
(commit share, no-change doors, first-write latency) say nothing about compaction. The lead's handoff duty stays where
the kit's rules put it (the lead reads and keeps the handoff on disk after every compaction, H09); this module is code
that nothing runs and gains nothing.

## OPEN ROWS
- G-setup-check-retire (open, filed round 71): deletes superleader/setup_check.py, whose only connection to precompact is
  its name-matching lists; this row deletes no file that row touches, so the FILES stay disjoint.

## DONE WHEN
- superleader/precompact.py is deleted and `grep -rn "precompact" superleader/ burst/ study/ .github/` returns no
  import of it: the only remaining hits are the filed G-setup-check-retire brief's text and comments.
- Its own test file is deleted with it: tests/test_precompact.py. tests/test_git50_precompact_torn_write_cycle516_1215.py
  stays - its imports are handoff, brief_lint and _atomic_write, not precompact.
- `python3 -m pytest -q` passes whole: no superleader/ module imported precompact, so no other test changes.

## FILES
- superleader/precompact.py (deleted)
- tests/test_precompact.py (deleted)

## CHECK
python -m pytest -q
