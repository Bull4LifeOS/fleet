## INTENT
Document landing_verify's rollback insurance so a lead understands exactly when main is reset after a land.

## OPEN ROWS
landing_verify.py calls the runner on main; landing_apply records the pre-land sha that verify resets to.

## DONE WHEN
- docs/howto/landing-verify.md (new) describes verified, rolled_back, refused and failed with their triggers.
- `python3 -m pytest -q` passes (the new doc adds no code and breaks no existing test).

## FILES
- docs/howto/landing-verify.md (new)

## CHECK
python3 -m pytest -q
