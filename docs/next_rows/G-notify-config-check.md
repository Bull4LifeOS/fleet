# G-notify-config-check: validate settings before send

## INTENT
Wire superleader.notice_config.problems into superleader.notify so an invalid webhook URL or notice file path is reported before any send is attempted, and a bad setting returns the problem list instead of contacting a sink. Standard library only, and no network is used.

## OPEN ROWS
superleader/notice_config.py and superleader/notify.py both exist with their own tests; notify currently dispatches without consulting notice_config.problems. This row changes only notify and adds one test file.

## DONE WHEN
- tests/test_notify_config_check.py calls notify with a bad webhook URL and asserts a non-empty problems list and no sink write
- tests/test_notify_config_check.py calls notify with valid settings and asserts an empty problems list
- `python3 -m pytest -q tests/test_notify_config_check.py` passes

## FILES
- superleader/notify.py
- tests/test_notify_config_check.py (new)

## CHECK
`python3 -m pytest -q tests/test_notify_config_check.py`