INTENT: Retire superleader/rule_ledger.py, the rule-to-check ledger with no caller anywhere outside its own test; the live harness already gates rows through land_gate and verify_gate, so the module gains nothing.
OPEN ROWS: none known - no open row names these files (SL-PLAN rounds 74-82 run on other letters' lines).
DONE WHEN:
- superleader/rule_ledger.py and its test (test_sl_kit_k5_rule_ledger.py) are deleted.
- tests/retired_modules.txt gains the line superleader/rule_ledger.py.
- python -m pytest -q passes.
FILES:
- superleader/rule_ledger.py
- tests/test_sl_kit_k5_rule_ledger.py
- tests/retired_modules.txt
CHECK: `python -m pytest -q`
