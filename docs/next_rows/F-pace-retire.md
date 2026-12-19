# F-pace-retire.md: retire the weekly-allowance pace meter nothing reads

## INTENT
Retire superleader/pace.py (says whether a weekly usage allowance is spent too fast, too slow or on pace) because
nothing runs it: a census of main 1cd21c6b found no caller for it anywhere in burst/, study/, .github/ or superleader/
itself (the only kit hits are unrelated 'pace' key names in stall.py and test files of the burst engine's own seat
pacing), the live harness has no allowance meter to feed it, and usage pacing is not one of this round's measured gaps
(47% of seat time leaving a commit, 41% to doors with no change, a median 1560 s to a good turn's first write). The free
fleet's own limits come from each provider's rule for the exact model id (C10), never from a cap of ours, so a
spend-pacing module is code that nothing runs and gains nothing.

## OPEN ROWS
none - no open row names superleader/pace.py; the round-67 research rows for this line (E-q14, F-q15, F-q16) name other
modules, and no filed retire round touches pace.

## DONE WHEN
- superleader/pace.py is deleted and `grep -rn "import pace|from superleader import.*pace|superleader\.pace"
  superleader/ burst/ study/ .github/` is empty: nothing imported it before and nothing imports it after.
- Its own test files are deleted with it: tests/test_pace.py and tests/test_pace_edge.py, plus
  tests/test_git46_pace_audit_cycle496_1215.py whose only superleader import is pace. The burst-engine pacing tests that
  merely carry 'pace' in their names (tests/test_git36_round49_filing_pace_1214.py,
  tests/test_git29_seat_wave2_pace_1214.py, tests/test_git43_seat_second_wave_pace_1214.py) import files_of and stay.
- `python3 -m pytest -q` passes whole: no superleader/ module referenced pace, so no other test changes.

## FILES
- superleader/pace.py (deleted)
- tests/test_pace.py, tests/test_pace_edge.py, tests/test_git46_pace_audit_cycle496_1215.py (deleted)

## CHECK
python -m pytest -q
