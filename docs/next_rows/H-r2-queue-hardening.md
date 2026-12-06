# H: hardening for queue ranking inputs

INTENT: Add tests-only hardening for superleader/queue.py that pins how value, rank and biggest treat degenerate inputs such as zero or negative cost, missing score or cost, string numbers, and truthy blocked flags, so a future refactor cannot silently change which row a lead takes first.

OPEN ROWS: tests/test_queue.py already covers ordinary gain per cost, blocked rows and ties, and examples/howto_queue.py shows the happy path; this row adds only the degenerate-input cases beside them and changes no source file.

DONE WHEN:
- tests/test_queue_hardening.py passes and asserts value returns the score alone when cost is zero or negative, and that a score with a None cost still counts the score alone
- tests/test_queue_hardening.py passes and asserts a None score with a None cost counts as zero and that string numbers are coerced so the value of {"score": "9", "cost": "2"} is 4.5
- tests/test_queue_hardening.py passes and asserts a truthy blocked flag excludes a row while a zero or empty blocked flag keeps it, and that a set age_h outranks a missing age_h on an equal value
- `python3 -m pytest tests/test_queue_hardening.py -q` passes
- `python3 -m pytest -q` is green

FILES:
- tests/test_queue_hardening.py (new)

CHECK: `python3 -m pytest tests/test_queue_hardening.py -q`
