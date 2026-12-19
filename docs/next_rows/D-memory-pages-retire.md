# D-memory-pages-retire.md: retire the memory-page store nothing reads live

## INTENT
Retire superleader/memory_pages.py: verification-gated, single-owner memory pages
that keep hypotheses, contradicted claims and receipts visible, where a canonical
page changes only after a source or held-out check passes (public MemoryPages with
add / candidate / promote / contradictions / counters). Nothing needs it live. No
caller exists anywhere in burst/, study/, .github/ or superleader/cli.py's dispatch
(the cli imports loop and meter but not memory_pages); the module imports no other
kit module (only stdlib copy.deepcopy, memory_pages.py:14) and no kit module imports
it. Its only two importers were its own test and tests/test_sl_kit_k16_lesson_packet.py,
the latter already deleted by the landed D-lesson-packet-retire (9d807312), so today
the single remaining importer is its own test. The live harness keeps no kit memory
store: burst/supervisor.py records each turn to its per-seat burst_out log and posts
to the board through Hub.note (burst/supervisor.py:106, :1139), and none of the
measured gaps - only 47 % of seat-hours left a commit, 41 % went to doors that ended
with no change, a good turn's first write came after a median 1560 s - is a
missing-memory gap, so the store gains nothing by staying.

## OPEN ROWS
- The round-70 D-memory-pages-retire brief was DROPPED, never filed: feed 7afd8a9f
  ("2 planned briefs filed as board rows, 1 dropped") consumed C-landing-bisect-retire,
  D-lesson-packet-retire and this brief, and the first two are the rows that landed
  (ce4d0d01 and 9d807312), so this brief was the one dropped. No open row names
  superleader/memory_pages.py or tests/test_sl_kit_k6_memory_pages.py, so this row
  re-files the dropped retire.
- D-lesson-packet-retire has landed (9d807312), deleting tests/test_sl_kit_k16_lesson_packet.py,
  the only other importer of memory_pages; this row's deletion therefore leaves no importer.
- RUNNER-HOUR-CUT (open, a lead seat on burst/supervisor.py) names neither run_row nor
  run_agent; this row deletes a leaf module and its test only.

## DONE WHEN
- superleader/memory_pages.py and tests/test_sl_kit_k6_memory_pages.py are deleted, and
  `git grep -n memory_pages -- superleader burst study .github tests` prints nothing
  (the k16 test that also imported it is already gone via D-lesson-packet-retire).
- `python -m pytest -q tests/` passes whole: after the two deletions no test or module
  imports memory_pages, its only remaining importer having been the deleted k6 test.

## FILES
- superleader/memory_pages.py (deleted)
- tests/test_sl_kit_k6_memory_pages.py (deleted)

## CHECK
python -m pytest -q tests/
