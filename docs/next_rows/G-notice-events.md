## INTENT
Record every outbound notice outcome (sent, or refused with its dm_rules reason) to the kit event log so a lead can audit what the fleet told people without re-reading sinks.

## OPEN ROWS
Builds on superleader.events.append and superleader.notify / superleader.webhook; pairs with the notice settings bridge; FILES are disjoint from every other row.

## DONE WHEN
- `superleader/notice_log.py` exposes `record(path, status, text, reason=None, row=None, agent=None)` that calls `events.append` with kind "notice" and the captured fields.
- `tests/test_notice_log.py` passes under `python3 -m pytest -q` for sent, refused, and missing-path cases using a temporary event file.

## FILES
- superleader/notice_log.py (new)
- tests/test_notice_log.py (new)

## CHECK
`python3 -m pytest -q tests/test_notice_log.py`
