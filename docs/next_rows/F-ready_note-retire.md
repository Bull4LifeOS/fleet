# F-ready_note-retire.md: retire the READY/SEEN note writer nothing runs

## INTENT

Retire superleader/ready_note.py, the kit's writer and parser for the READY, SEEN, FIX and LANDED
row notes (ready at :48, seen at :68, parse at :107, latest_ready at :133), because nothing that
runs needs it: a caller census of main 931145ff found no caller in burst/, study/ or .github/ and
no cli.py dispatch line. Its only kit importers are themselves unused: superleader/agent_run.py
(itself uncalled by the harness) formats with ready_note.ready at :95 the same one-line READY that
burst/supervisor.py already writes inline at :1365 inside run_row, and reads READY prefixes with
its own startswith checks at :148 and :381, never through ready_note.parse; and
superleader/landing_decide.py holds a ready_note import block at :39-45 with a module handle at
:60 that nothing in that file ever uses. The kit's landing gate judges notes without this module:
land_gate.py parses READY and SEEN lines with its own rules. So the module serves only unused kit
modules, and code nothing runs gains nothing.

## OPEN ROWS

none of the filed rows still open names these files, as far as the git record shows: the F-line
retire rows fed at a523944c (pass_ledger, rule_ledger) and c65053b6 (scale_sim) name other
modules, pace and precompact already landed (9103fb22, fdb3ef33), queue is live through the landed
F-queue-wire (a85b0e17), and evals/cases pins review (c03-env-bypass) and routing
(c10-weak-model-route), not ready_note. One collision to expect at feed time: the round-83 B row
B-journal-retire (fed at 2253eecd, filed or dropped, unverifiable without board access) edits
superleader/agent_run.py to drop its Journal import; this row edits the same file to drop its
ready_note import, so if that row is open, the feeder's disjointness rule drops one brief and the
refile follows the kit's standing pattern. The round-89 C row that named superleader/landing_decide.py
(C-landing-cluster-retire) was dropped at feed e3342235, so landing_decide.py is unclaimed.

## DONE WHEN

- superleader/ready_note.py is deleted, and `git grep -n ready_note -- superleader` prints nothing:
  the import at agent_run.py:13 and the call at :95 are replaced by a private helper carrying the
  exact ready() contract (sha at least 7 hex characters or ValueError, cut to 12, whitespace in
  branch folded to one token, BOM and control characters scrubbed), so tests/test_agent_run.py and
  tests/test_example_run_row.py pass with no edit; the dead import block and handle at
  landing_decide.py:39-45 and the handle at :60 are removed.
- Its own test files are deleted: tests/test_ready_note.py, tests/test_ready_note_edge.py,
  tests/test_ready_note_hardening.py, tests/test_git9_ready_note_colon_attached_1215.py.
- tests/test_review_8_14.py imports only routing, ledger, clean and review: the ready_note import
  leaves line 3 and the `# --- ready_note ---` block with its three tests (lines 75-94) is deleted.
- docs/howto/landing.md section 4 builds its two example notes from literal strings
  (`SEEN: tests pass after merging main` and `READY <branch> <sha12>`) instead of the module, and
  docs/howto/run-row.md drops its one prose mention of superleader/ready_note.py (line 33); both
  pages keep the live landing flow and run_row content, and tests/test_docs_landing.py and
  tests/test_docs_run_row.py stay green - their every-named-module-exists assertions are the trap
  that makes these page edits mandatory.
- tests/test_docs.py adds ready_note to RETIRED_BUT_STILL_NAMED: docs/OPERATING_MODEL.md keeps its
  example-brief prose as history and no row may edit docs/ outside docs/howto/.
- `python -m pytest -q tests/` passes whole.

## FILES

- superleader/ready_note.py
- tests/test_ready_note.py
- tests/test_ready_note_edge.py
- tests/test_ready_note_hardening.py
- tests/test_git9_ready_note_colon_attached_1215.py
- superleader/agent_run.py
- superleader/landing_decide.py
- tests/test_review_8_14.py
- docs/howto/landing.md
- docs/howto/run-row.md
- tests/test_docs.py

## CHECK

`python -m pytest -q tests/` (the whole suite, per a RETIRE row) and
`git grep -n ready_note -- superleader burst study .github` printing nothing.
