# Harden notice_file.py: edge cases and bad input

## INTENT
Add edge-case tests for `superleader/notice_file.py` covering bad paths, modes, encoding, append behaviour, directories and file sinks, so the file sink hardening matches the other notice modules and a bad path is reported instead of crashing a wake.

## OPEN ROWS
`superleader/notice_file.py` already implements `write`, `write_notice` and `FileSink`; `superleader/notify.py` uses it for the file sink. `tests/test_notice_file.py` pins the happy paths. No other row touches notice_file now.

## DONE WHEN
- `tests/test_notice_file_edge.py` passes, covering missing and None paths, directory paths, append mode, text and JSON formats, encoding, newlines, empty payloads and a path under a file parent
- a failed write reports a problem instead of raising, and an empty batch writes nothing
- `python3 -m pytest -q` stays green with the standard library only

## FILES
- tests/test_notice_file_edge.py (new)

## CHECK
`python3 -m pytest -q tests/test_notice_file_edge.py tests/test_notice_file.py` then `python3 -m pytest -q`