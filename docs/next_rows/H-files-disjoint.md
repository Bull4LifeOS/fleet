# H-files-disjoint: Build the FILES-disjoint check so two open rows never edit the same file and builders do not collide.

## INTENT

Build the FILES-disjoint check so two open rows never edit the same file and builders do not collide. It builds on the modules already in superleader/ and repeats none of them. Standard library only; no network except 127.0.0.1.

## OPEN ROWS

None open touch these files. Reason it is needed: Briefs list their files but nothing compares the lists across open rows.

## DONE WHEN

- `superleader.files_disjoint.overlaps(briefs)` returns the pairs of briefs that share a file.
- Disjoint briefs return an empty list.
- A file marked (new) in two briefs counts as an overlap.
- The test file passes with the pytest command in CHECK.

## FILES

- superleader/files_disjoint.py (new)
- tests/test_files_disjoint.py (new)

## CHECK

`python -m pytest -q tests/test_files_disjoint.py`
