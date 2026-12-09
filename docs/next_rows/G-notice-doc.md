## INTENT
Document the tell-people path end to end so a new user can send an allowed direct message to a webhook or a file sink after reading one howto page.

## OPEN ROWS
Complements examples/howto_notify.py and superleader/notice, superleader/notify, superleader/webhook, superleader/dm_rules; matches the other docs/howto pages; FILES are disjoint from every other row.

## DONE WHEN
- `docs/howto/notify.md` exists and names the real modules superleader/notify.py, superleader/webhook.py and superleader/dm_rules.py with a runnable worked example.
- `tests/test_docs_notify.py` passes under `python3 -m pytest -q`, asserting the named modules exist and the doc text lints clean.

## FILES
- docs/howto/notify.md (new)
- tests/test_docs_notify.py (new)

## CHECK
`python3 -m pytest -q tests/test_docs_notify.py`
