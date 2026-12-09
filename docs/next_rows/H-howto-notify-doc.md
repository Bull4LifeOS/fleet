# H-howto-notify-doc: how-to for outbound notices

## INTENT
Add docs/howto/notify.md, a short how-to page that walks a new user through outbound notices using superleader/dm_rules.py, superleader/notice.py, superleader/notify.py, superleader/webhook.py and superleader/notice_file.py, mirroring examples/howto_notify. Standard library only, no network.

## OPEN ROWS
examples/howto_notify.py exists and shows the tell-people path; docs/howto has no notify page although the notice modules and tests are landed. This row adds only the doc and its test.

## DONE WHEN
- docs/howto/notify.md exists
- tests/test_docs_howto_notify.py passes and asserts every superleader module path named in the page exists
- `python3 -m pytest -q tests/test_docs_howto_notify.py` passes

## FILES
- docs/howto/notify.md (new)
- tests/test_docs_howto_notify.py (new)

## CHECK
`python3 -m pytest -q tests/test_docs_howto_notify.py`