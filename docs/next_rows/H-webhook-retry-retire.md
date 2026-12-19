## INTENT
Retire superleader/webhook_retry.py: it has no caller anywhere in burst/, study/, .github/, superleader/ or cli dispatch, and the live harness posts notices directly without retrying webhooks.

## OPEN ROWS
none open in this worktree.

## DONE WHEN
- Delete superleader/webhook_retry.py, tests/test_webhook_retry.py and tests/test_webhook_retry_edge.py.
- Remove every import of webhook_retry inside superleader/ (none expected) and the cli dispatch entry (none expected).
- `python3 -m pytest -q` passes with the full suite green.

## FILES
- superleader/webhook_retry.py
- tests/test_webhook_retry.py
- tests/test_webhook_retry_edge.py

## CHECK
python -m pytest -q