## INTENT
Document landing_events so a lead can see every land, send-back and rollback as one ordered event stream.

## OPEN ROWS
landing_events.py records outcomes; the meter and the fleet reports read the same event log afterwards.

## DONE WHEN
- docs/howto/landing-events.md (new) names each event kind and the module that emits it with its fields.
- `python3 -m pytest -q` passes (the new doc adds no code and breaks no existing test).

## FILES
- docs/howto/landing-events.md (new)

## CHECK
python3 -m pytest -q
