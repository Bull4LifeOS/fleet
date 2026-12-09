## INTENT
Add hardening tests for landing_verify.verify_landed so a broken main is never left standing after a land succeeds.

## OPEN ROWS
landing_apply and landing_process call verify_landed; the wake loop depends on its verified or rolled_back verdict.

## DONE WHEN
- tests/test_landing_verify_harden.py (new) asserts verify_landed refuses an applied result whose status is not yet landed.
- tests/test_landing_verify_harden.py (new) asserts a dirty main checkout makes verify_landed refuse without any reset happening.
- `python3 -m pytest -q tests/test_landing_verify_harden.py` passes.

## FILES
- tests/test_landing_verify_harden.py (new)

## CHECK
python3 -m pytest -q tests/test_landing_verify_harden.py
