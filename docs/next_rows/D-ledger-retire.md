# D-ledger-retire.md: retire the failed-approach ledger nothing consults

## INTENT
Retire superleader/ledger.py, the JSONL ledger of refuted approaches (Ledger.add /
entries / do_not_repeat) whose purpose is to stop an agent retrying an approach that
already failed. Nothing runs it: a census of fleet main found no caller for it in
burst/, study/, .github/ or in superleader/cli.py's dispatch (the cli imports loop and
meter but not ledger), and no superleader/ module imports it (git grep for
superleader.ledger, `from . import ledger` and `import ledger` returns only its own
tests plus two multi-module edge-case test files). The live harness already keeps its
own record of what each seat tried and what came of it: burst/supervisor.py's run_row
returns one verdict per row ('cut' at burst/supervisor.py:1318, 'nothing' at :1321)
and agent_loop tallies those verdicts per seat (burst/supervisor.py:1545), while a
door that refused is cooled per key by cool() (burst/supervisor.py:1048) so a seat
does not walk into it twice. None of the measured gaps - only 47 % of seat-hours left
a commit, 41 % went to doors that ended with no change, a good turn's first write came
after a median 1560 s - is a missing do-not-repeat ledger over approaches: the dead
doors are provider refusals that cool() already rests, not absent lessons, so the
module gains nothing by staying.

## OPEN ROWS
- The board is not readable from this worktree (no .superleader config on disk, gh is
  not authenticated, GitHub issues empty), the same situation the round-86 D briefs
  and the round-90 area-G planner recorded. From git history: feed cc1821a6 (round 79)
  filed two of five briefs and dropped three, and feed e31687b2 (round 86) filed one
  of its two D briefs and dropped the other, but which D briefs were filed is not
  recorded on disk. This row re-files the ledger retire so a dropped brief still yields
  a row; if an open row already names superleader/ledger.py, the feeder's
  FILES-disjointness rule (MASTER_GOAL rule 2) drops this brief as a duplicate and no
  second row is made.
- Its only importers beyond its own tests are tests/test_paths.py (import line :4) and
  tests/test_review_8_14.py (import line :3), which import ledger next to other
  modules; no filed row I can read touches either file, so this row's edits to them
  stay disjoint. The other four test files that mention the word "ledger" in prose
  (tests/test_dispatch_caps_1210.py, tests/test_git17_atomic_write_study_cycle504_1215.py,
  tests/test_reference_conflicts_1210.py, tests/test_validate_next_rows.py) do not
  import ledger, so they are untouched.
- RUNNER-HOUR-CUT (open, a lead seat on burst/supervisor.py) names neither run_row nor
  run_agent; this row deletes a leaf module and its tests only.

## DONE WHEN
- superleader/ledger.py is deleted and `git grep -n -E "superleader\.ledger\b|from \. import .*ledger\b|import superleader\.ledger" -- superleader burst study .github`
  prints nothing: no superleader/, burst/, study/ or .github/ file imported it before or after.
- Its own test files are deleted with it: tests/test_ledger.py, tests/test_ledger_edge.py,
  tests/test_git8_ledger_unicode_nfc_cycle496.py, tests/test_git11_ledger_min_overlap_huge_int_cycle497_1215.py,
  tests/test_git12_ledger_huge_int_cycle497.py, tests/test_git15_ledger_approach_type_confusion_cycle514_1215.py,
  and `git grep -l -E "from superleader import .*ledger|import superleader\.ledger" -- tests` then lists only
  tests/test_paths.py and tests/test_review_8_14.py (the two files edited below; no test imports rule_ledger,
  pass_ledger or finding_ledger by that form, so the grep names no other module).
- tests/test_paths.py drops `ledger` from its `from superleader import clean, config, events, handoff, ledger`
  line and removes only test_ledger_write_read_str_and_path and test_ledger_crlf_same_as_lf; tests/test_review_8_14.py
  drops `ledger` from its `from superleader import routing, ledger, clean, ready_note, review` line and removes only
  test_ledger_missing_and_empty_file, test_ledger_unicode_words_counted and test_ledger_bad_utf8_file_does_not_crash.
  Every other test in both files (clean, config, events, handoff, pace, routing, ready_note, review) is unchanged and passes.
- `python -m pytest -q tests/` passes whole: after the deletions and the two edits no remaining test or module imports ledger.

## FILES
- superleader/ledger.py (deleted)
- tests/test_ledger.py, tests/test_ledger_edge.py, tests/test_git8_ledger_unicode_nfc_cycle496.py,
  tests/test_git11_ledger_min_overlap_huge_int_cycle497_1215.py, tests/test_git12_ledger_huge_int_cycle497.py,
  tests/test_git15_ledger_approach_type_confusion_cycle514_1215.py (deleted)
- tests/test_paths.py (ledger import and its two ledger tests removed), tests/test_review_8_14.py (ledger import and its three ledger tests removed)

## CHECK
python -m pytest -q tests/