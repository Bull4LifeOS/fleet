INTENT: make sqlite claim exclusive and atomic across processes by checking and setting status inside one transaction, so two agents cannot claim the same row.
OPEN ROWS: sqlite_board.claim currently overwrites status under an in-process lock only; board contract expects claimed status; github claim uses label replacement. Only this row changes sqlite_board.py.
DONE WHEN:
- a second claim on an already claimed row raises BoardError or returns the existing claim
- concurrent claims from two processes cannot both succeed
- tests/test_sqlite_exclusive_claim.py passes
FILES: superleader/sqlite_board.py, tests/test_sqlite_exclusive_claim.py (new)
CHECK: python3 -m pytest tests/test_sqlite_exclusive_claim.py -q
