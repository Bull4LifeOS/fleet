# D-memory-pages-retire.md: retire the memory-page store nothing reads live

## INTENT
Retire superleader/memory_pages.py: verification-gated, single-owner memory pages that
keep hypotheses, contradicted claims and receipts visible, where a canonical page
changes only after a source or held-out check passes (public MemoryPages). Nothing needs
it live. No caller exists anywhere in burst/, study/, .github/ or superleader/cli.py's
dispatch; it imports no other kit module and no kit module imports it. The live harness
keeps no kit memory store: burst/supervisor.py records each turn to
burst_out/<name>_<rid>.jsonl and to board notes via Hub.note, and none of the measured
gaps is a missing-memory gap. Its only two importers are its own test
(tests/test_sl_kit_k6_memory_pages.py) and tests/test_sl_kit_k16_lesson_packet.py - the
latter is deleted first by D-lesson-packet-retire, which must land before this row.

## OPEN ROWS
- D-lesson-packet-retire (planned this round, must land BEFORE this row):
  tests/test_sl_kit_k16_lesson_packet.py imports superleader.memory_pages unguarded at
  top level; that row deletes the test file, so by the time this row deletes
  memory_pages.py no test imports it. FILES stay disjoint (that row: lesson_packet.py +
  the k16 test; this row: memory_pages.py + the k6 test).
- docs/research/sl-q20.md and sl-q21.md cite memory_pages as a trust core for a future
  runner-memory service, but the memory-pages research row is landed (sl-q21.md names Q5
  a landed row), so no open row builds on it and nothing blocks the retire.
- RUNNER-HOUR-CUT (open, a lead seat on burst/supervisor.py): names neither run_row nor
  run_agent; this row deletes a leaf module and its test only.

## DONE WHEN
- superleader/memory_pages.py and tests/test_sl_kit_k6_memory_pages.py are deleted, and
  `git grep -n memory_pages -- superleader burst study .github tests` prints nothing
  (the k16 test that also imported it is already gone via D-lesson-packet-retire).
- `python -m pytest -q` passes whole: after the two rows land no test or module imports
  memory_pages, its only importers having been the k16 and k6 tests.

## FILES
- superleader/memory_pages.py (deleted)
- tests/test_sl_kit_k6_memory_pages.py (deleted)

## CHECK
python -m pytest -q
