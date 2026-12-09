# G: hardening for notice_file writer

## INTENT
Add edge-case and bad-input tests for superleader.notice_file covering None paths, bytes and path-like inputs, empty payloads, unicode text, malformed format options, missing parents and Windows-style separators so the file sink stays robust for every caller and every alias forwards arguments unchanged.

## OPEN ROWS
Builds only on superleader.notice_file, which already exists; no code changes are expected, and this row only adds tests/test_notice_file_edge.py. It touches no module claimed by the other briefs in this set.

## DONE WHEN
- tests/test_notice_file_edge.py passes
- python3 -m pytest -q is green
- every public alias handles None, empty and unicode inputs without raising
- no file or parent directory is created when a write is rejected

## FILES
- tests/test_notice_file_edge.py (new)

## CHECK
`python3 -m pytest tests/test_notice_file_edge.py -q`
