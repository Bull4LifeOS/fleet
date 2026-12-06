## SL-NEXT-01 Row note scanner
INTENT: Scan row notes for required tokens.
OPEN: No rows block this module.
DONE WHEN: tests/test_scan.py ok.
FILES: superleader/scan.py, tests/test_scan.py
CHECK: python3 -m pytest -q tests/test_scan.py
## SL-NEXT-02 Event log
INTENT: Add an append-only event log.
OPEN: No rows block this module.
DONE WHEN: tests/test_event_log.py ok.
FILES: superleader/event_log.py, tests/test_event_log.py
CHECK: python3 -m pytest -q tests/test_event_log.py
## SL-NEXT-03 Config loader
INTENT: Load kit settings from env and files.
OPEN: No rows block this module.
DONE WHEN: tests/test_config.py ok.
FILES: superleader/config.py, tests/test_config.py
CHECK: python3 -m pytest -q tests/test_config.py
## SL-NEXT-04 Retry helper
INTENT: Retry flaky board calls with backoff.
OPEN: No rows block this module.
DONE WHEN: tests/test_retry.py ok.
FILES: superleader/retry.py, tests/test_retry.py
CHECK: python3 -m pytest -q tests/test_retry.py
## SL-NEXT-05 Timeout guard
INTENT: Cancel work that runs too long.
OPEN: No rows block this module.
DONE WHEN: tests/test_timeout.py ok.
FILES: superleader/timeout.py, tests/test_timeout.py
CHECK: python3 -m pytest -q tests/test_timeout.py
## SL-NEXT-06 Snapshot store
INTENT: Save and restore board state.
OPEN: No rows block this module.
DONE WHEN: tests/test_snapshot.py ok.
FILES: superleader/snapshot.py, tests/test_snapshot.py
CHECK: python3 -m pytest -q tests/test_snapshot.py
## SL-NEXT-07 Diff helper
INTENT: Diff two text blocks in notes.
OPEN: No rows block this module.
DONE WHEN: tests/test_diff.py ok.
FILES: superleader/diff.py, tests/test_diff.py
CHECK: python3 -m pytest -q tests/test_diff.py
## SL-NEXT-08 Lock file
INTENT: Prevent two agents claiming one row.
OPEN: No rows block this module.
DONE WHEN: tests/test_lock.py ok.
FILES: superleader/lock.py, tests/test_lock.py
CHECK: python3 -m pytest -q tests/test_lock.py
## SL-NEXT-09 Summary builder
INTENT: Build compact row status reports.
OPEN: No rows block this module.
DONE WHEN: tests/test_summary.py ok.
FILES: superleader/summary.py, tests/test_summary.py
CHECK: python3 -m pytest -q tests/test_summary.py
## SL-NEXT-10 Cache
INTENT: Cache board reads with expiry.
OPEN: No rows block this module.
DONE WHEN: tests/test_cache.py ok.
FILES: superleader/cache.py, tests/test_cache.py
CHECK: python3 -m pytest -q tests/test_cache.py
## SL-NEXT-11 Review board client
INTENT: Review board client edge cases.
OPEN: Existing tests cover happy path.
DONE WHEN: tests/test_board.py covers bad input.
FILES: superleader/board.py, tests/test_board.py
CHECK: python3 -m pytest -q tests/test_board.py
## SL-NEXT-12 Review queue ranking
INTENT: Review queue ranking ties.
OPEN: Existing tests cover basic rank.
DONE WHEN: tests/test_queue.py covers ties.
FILES: superleader/queue.py, tests/test_queue.py
CHECK: python3 -m pytest -q tests/test_queue.py
## SL-NEXT-13 Review brief lint
INTENT: Review brief lint headings.
OPEN: Existing tests cover standard briefs.
DONE WHEN: tests/test_brief_lint.py covers quotes.
FILES: superleader/brief_lint.py, tests/test_brief_lint.py
CHECK: python3 -m pytest -q tests/test_brief_lint.py
## SL-NEXT-14 Review wake loop
INTENT: Review wake loop empty inputs.
OPEN: Existing tests cover normal wakes.
DONE WHEN: tests/test_wake.py covers idle.
FILES: superleader/wake.py, tests/test_wake.py
CHECK: python3 -m pytest -q tests/test_wake.py
## SL-NEXT-15 Review landing gate
INTENT: Review landing gate prefixes.
OPEN: Existing tests cover ready notes.
DONE WHEN: tests/test_land_gate.py covers fixes.
FILES: superleader/land_gate.py, tests/test_land_gate.py
CHECK: python3 -m pytest -q tests/test_land_gate.py
## SL-NEXT-16 Review ledger
INTENT: Review ledger broken lines.
OPEN: Existing tests cover normal entries.
DONE WHEN: tests/test_ledger.py covers corrupt lines.
FILES: superleader/ledger.py, tests/test_ledger.py
CHECK: python3 -m pytest -q tests/test_ledger.py
## SL-NEXT-17 Review retro
INTENT: Review retro ignored rules.
OPEN: Existing tests cover basic groups.
DONE WHEN: tests/test_retro.py covers hooks.
FILES: superleader/retro.py, tests/test_retro.py
CHECK: python3 -m pytest -q tests/test_retro.py
## SL-NEXT-18 Review routing
INTENT: Review routing pinned seats.
OPEN: Existing tests cover basic routes.
DONE WHEN: tests/test_routing.py covers pins.
FILES: superleader/routing.py, tests/test_routing.py
CHECK: python3 -m pytest -q tests/test_routing.py
## SL-NEXT-19 Usage guide
INTENT: Write a usage guide for modules.
OPEN: No usage doc exists yet.
DONE WHEN: docs/USAGE.md explains each module.
FILES: docs/USAGE.md
CHECK: python3 -m pytest -q
## SL-NEXT-20 Architecture notes
INTENT: Write architecture notes for modules.
OPEN: No architecture doc exists yet.
DONE WHEN: docs/ARCHITECTURE.md describes flow.
FILES: docs/ARCHITECTURE.md
CHECK: python3 -m pytest -q
## SL-NEXT-21 Handoff example
INTENT: Add a runnable handoff example.
OPEN: No example script exists yet.
DONE WHEN: examples/handoff_example.py runs.
FILES: examples/handoff_example.py
CHECK: python3 examples/handoff_example.py
## SL-NEXT-22 Queue example
INTENT: Add a runnable queue example.
OPEN: No example script exists yet.
DONE WHEN: examples/queue_example.py runs.
FILES: examples/queue_example.py
CHECK: python3 examples/queue_example.py
## SL-NEXT-23 Lead loop
INTENT: Tie wake, queue, routing, handoff.
OPEN: No loop module exists yet.
DONE WHEN: tests/test_loop.py ok.
FILES: superleader/loop.py, tests/test_loop.py
CHECK: python3 -m pytest -q tests/test_loop.py
## SL-NEXT-24 Command line
INTENT: Drive board and briefs from cli.
OPEN: No cli module exists yet.
DONE WHEN: tests/test_cli.py ok.
FILES: superleader/cli.py, tests/test_cli.py
CHECK: python3 -m pytest -q tests/test_cli.py
## SL-NEXT-25 Loop and CLI end to end
INTENT: Test loop and cli together.
OPEN: No end to end test exists yet.
DONE WHEN: tests/test_end_to_end.py ok.
FILES: tests/test_end_to_end.py
CHECK: python3 -m pytest -q tests/test_end_to_end.py
