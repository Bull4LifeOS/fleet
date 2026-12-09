## INTENT
Harden the file notice sink against Windows backslash paths, non-UTF-8 bytes, and hostile payload objects whose string forms raise, so a notice never crashes the sender on a real machine.

## OPEN ROWS
Tests superleader/notice_file only; FILES are disjoint from the notice_file build row and from every other edge row.

## DONE WHEN
- `tests/test_notice_file_edge.py` passes under `python3 -m pytest -q` with cases for a Windows-style backslash path, a bytes payload, and an object whose __str__ raises.
- The new tests import superleader.notice_file and never touch the network or a real webhook.

## FILES
- tests/test_notice_file_edge.py (new)

## CHECK
`python3 -m pytest -q tests/test_notice_file_edge.py`
