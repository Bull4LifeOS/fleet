## INTENT
Extend docs/research/sl-q1.md's generation-fenced journal with durable process identity and live-process reconciliation, so resume cannot trust a reused pid or act on a stale holder; Source 5 measured lost-response duplicates falling from 8/32 to 0/32, while Source 4 measured 0.55% median Git overhead.

## OPEN ROWS
none. Landed SL-KIT r1 K1 FENCED-JOURNAL is the base this row extends, not an open row.

## DONE WHEN
- Add optional `process=None` to `Journal.claim(self, row, holder, branch=None, head_sha=None, evidence=None, obligations=None, effect=None, process=None)` and `Journal.append(self, row, holder, generation, kind, branch=None, head_sha=None, evidence=None, obligations=None, effect=None, process=None)`. Persist the JSON value as `process` at claim, compaction, hand-off and result; module-level wrappers must forward it. In `test_journal_persists_process_identity_at_every_boundary`, plant `{"pid": 41, "started_at": 1000, "cmdline": "agent r1"}` at all four boundaries and assert that `entries()` returns those four kinds in order, each carrying that exact identity at generation 1. This test fails before the change with an unexpected-keyword error.
- Extend `Journal.reconcile(self, row, head_sha, live_holders, live_processes=None)` and `reconcile(path, row, head_sha, live_holders, live_processes=None)` to compare each current holder's recorded and live pid, start time and cmdline after the existing generation, effect and head checks. In `test_reconcile_requires_the_same_live_process`, the planted identity above with generation 1, unchanged head and an identical live read returns `action == "proceed"`; a missing process or changed `started_at` returns `action == "re-read"` and names the holder in `why`, while legacy entries with no process keep their current verdict. This test fails before the change because the live-process argument and comparison do not exist.

## FILES
- superleader/journal.py (extended)
- tests/test_sl_kit_k1_fenced_journal.py (extended)

## CHECK
python -m pytest -q tests/test_sl_kit_k1_fenced_journal.py
