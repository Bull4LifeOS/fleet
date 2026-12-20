# D-memory-pages-retire.md: retire the memory-page store nothing reads live

## INTENT
Retire superleader/memory_pages.py: verification-gated, single-owner memory pages
that keep hypotheses, contradicted claims and receipts visible, where a canonical
page changes only after a source and held-out check pass (public MemoryPages with
create_page / page / propose / promote and a counters property). Nothing needs it
live. No caller exists in burst/, study/, .github/ or superleader/cli.py's dispatch
(the cli imports loop and meter but not memory_pages); the module imports no other
kit module (only stdlib copy.deepcopy, memory_pages.py:14) and no kit module imports
it, so its single importer is its own test, tests/test_sl_kit_k6_memory_pages.py. The
live harness keeps no kit memory store: burst/supervisor.py records each turn to its
per-seat burst_out log (OUT at burst/supervisor.py:35; run_row opens and appends each
seat's %s_%s.jsonl at :1294) and posts each outcome to the board through Hub.note
(burst/supervisor.py:106, used at :1139 and :1319), while study/worker.py keeps each
study slot's own output in its encrypted out/<rid>/<label>.enc shard
(study/worker.py:18). None of the measured
gaps - only 47 % of seat-hours left a commit, 41 % went to doors that ended with no
change, a good turn's first write came after a median 1560 s - is a missing-memory
gap, so the store gains nothing by staying.

## OPEN ROWS
- The board is not readable from this worktree (no .superleader config on disk, gh is
  not authenticated, GitHub issues empty), the same situation the round-86 D briefs
  and the round-90 area-G planner recorded. From git history: feed 7afd8a9f (round
  70) DROPPED the round-70 D-memory-pages-retire brief, and feed e31687b2 (round 86)
  filed one of its two D briefs and dropped the other, but which one is not recorded
  on disk. This row re-files the memory-pages retire so a dropped brief still yields
  a row; if feed e31687b2 filed this same retire, the feeder's FILES-disjointness
  rule (MASTER_GOAL rule 2) drops this brief as a duplicate and no second row is made.
- No open row I can read names superleader/memory_pages.py or
  tests/test_sl_kit_k6_memory_pages.py; the module's only importer is its own test, so
  this row's deletion leaves no importer behind.
- RUNNER-HOUR-CUT (open, a lead seat on burst/supervisor.py) names neither run_row
  nor run_agent; this row deletes a leaf module and its test only.

## DONE WHEN
- superleader/memory_pages.py and tests/test_sl_kit_k6_memory_pages.py are deleted,
  and `git grep -n memory_pages -- superleader burst study .github tests` prints
  nothing: no module, workflow, supervisor, worker or test names it after the two
  deletions.
- `python -m pytest -q tests/` passes whole: after the two deletions no test or module
  imports memory_pages, its only remaining importer having been the deleted k6 test.

## FILES
- superleader/memory_pages.py (deleted)
- tests/test_sl_kit_k6_memory_pages.py (deleted)

## CHECK
python -m pytest -q tests/