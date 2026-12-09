INTENT: apply the verify gate to a landing decision so a row lands only when an independent check passed after the builder's ready note
OPEN: verify_gate.py defines an allow or refuse verdict based on check notes; landing_decide.py uses land_gate but never consults verify_gate; no landing_verify module exists
DONE WHEN:
- tests/test_landing_verify.py passes
- a land verdict requires verify_gate to allow
FILES: superleader/landing_verify.py (new), tests/test_landing_verify.py (new)
CHECK: python3 -m pytest tests/test_landing_verify.py -q
