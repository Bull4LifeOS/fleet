# H-lander-bisect: Build bisection for a failed batch so a bad branch is found and rejected alone while the good ones land.

## INTENT

Build bisection for a failed batch so a bad branch is found and rejected alone while the good ones land. It builds on the modules already in superleader/ and repeats none of them. Standard library only; no network except 127.0.0.1.

## OPEN ROWS

None open touch these files. Reason it is needed: The landing modules gate and merge one branch at a time and cannot isolate the bad one in a batch.

## DONE WHEN

- `superleader.landing_bisect.find_bad(branches, check)` returns the bad branches with at most log2(n) plus 1 checks for one bad branch.
- With no bad branch it returns an empty list after one check.
- The check is a callable, so tests need no git.
- The test file passes with the pytest command in CHECK.

## FILES

- superleader/landing_bisect.py (new)
- tests/test_landing_bisect.py (new)

## CHECK

`python -m pytest -q tests/test_landing_bisect.py`
