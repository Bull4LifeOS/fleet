# D-lesson-packet-retire.md: retire the lesson-packet builder nothing feeds

## INTENT
Retire superleader/lesson_packet.py: it builds a bounded, read-only packet of fresh,
confirmed, applicable lessons from a MemoryPages store for one runner job (public
packet, render, counters, reset_counters). Nothing needs it. No caller exists anywhere
in burst/, study/, .github/ or superleader/cli.py's dispatch; it imports no other kit
module and no kit module imports it. The live harness builds each runner prompt in
burst/supervisor.py's kit_text/prompt_for (burst/supervisor.py:389-454) with no lesson
packet, and none of the measured gaps (47% of seat-hours left a commit, 41% went to
doors that ended with no change, a good turn's first write came after a median 1560 s)
is a missing-guidance gap - the dead doors are provider refusals, not absent lessons -
so the packet gains nothing. Its only reference outside itself is its own test file,
tests/test_sl_kit_k16_lesson_packet.py, which also imports superleader.memory_pages at
top level.

## OPEN ROWS
- D-memory-pages-retire (planned this round, must land AFTER this row):
  tests/test_sl_kit_k16_lesson_packet.py imports superleader.memory_pages unguarded at
  top level, so memory_pages.py cannot be deleted while that test file still exists.
  This row deletes the test file first; the memory-pages row then deletes its module.
  The two rows' FILES stay disjoint (this row: lesson_packet.py + the k16 test; that
  row: memory_pages.py + the k6 test).
- RUNNER-HOUR-CUT (open, a lead seat on burst/supervisor.py): names neither run_row nor
  run_agent; this row deletes a leaf module and its test only.

## DONE WHEN
- superleader/lesson_packet.py and tests/test_sl_kit_k16_lesson_packet.py are deleted,
  and `git grep -n lesson_packet -- superleader burst study .github tests` prints
  nothing.
- `python -m pytest -q tests/test_sl_kit_k6_memory_pages.py` still passes (memory_pages
  keeps its own test), and `python -m pytest -q` passes whole: no other test or module
  imports lesson_packet, its only importer being the deleted k16 test.

## FILES
- superleader/lesson_packet.py (deleted)
- tests/test_sl_kit_k16_lesson_packet.py (deleted)

## CHECK
python -m pytest -q
