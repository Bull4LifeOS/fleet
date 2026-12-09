## INTENT
Document the landing queue JSON format and every field so a lead can read and repair a queue by hand.

## OPEN ROWS
landing_queue.py defines the on-disk format; landing_process and landing_recover read and write the same file.

## DONE WHEN
- docs/howto/landing-queue.md (new) names every queue field and shows one valid one-row record with each field.
- `python3 -m pytest -q` passes (the new doc adds no code and breaks no existing test).

## FILES
- docs/howto/landing-queue.md (new)

## CHECK
python3 -m pytest -q
