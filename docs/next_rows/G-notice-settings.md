## INTENT
Add a small bridge that reads outbound notice settings (webhook URL and notice file path) from the central config and environment so the tell-people path uses one source of truth instead of scattered variables.

## OPEN ROWS
Builds on superleader.config (loads settings) and superleader.notice_config (validates sinks) and superleader.notify (sends); FILES are disjoint from every other row.

## DONE WHEN
- `superleader/notice_settings.py` defines `load(environ=None)` returning webhook_url and file_path read from config or the SUPERLEADER_WEBHOOK_URL and SUPERLEADER_NOTICE_FILE variables.
- `tests/test_notice_settings.py` passes under `python3 -m pytest -q`, covering missing, present, and malformed inputs without touching the network.

## FILES
- superleader/notice_settings.py (new)
- tests/test_notice_settings.py (new)

## CHECK
`python3 -m pytest -q tests/test_notice_settings.py`
