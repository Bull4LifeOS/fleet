## INTENT
Document the landing recovery flow so a lead can restore a half-landed queue without losing any row.

## OPEN ROWS
landing_recover.py replays records; landing_apply and landing_queue record the landed sha per row for rollback.

## DONE WHEN
- docs/howto/landing-recover.md (new) explains each recovery step with the modules and commands involved.
- `python3 -m pytest -q` passes (the new doc adds no code and breaks no existing test).

## FILES
- docs/howto/landing-recover.md (new)

## CHECK
python3 -m pytest -q
