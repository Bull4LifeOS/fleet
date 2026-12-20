# A-fleet-data-cluster-retire.md: retire the fleet-report tail nothing runs

## INTENT
Retire the last three fleet-report modules as one dead cluster (r7): superleader/fleet_data.py (collect: normalizes board rows and event-log events into one report - assignments, lead waits, idle minutes, landed per hour), superleader/fleet_html.py (render: that report as one self-contained HTML page) and superleader/fleet_markdown.py (render: the same report as markdown). Nothing in the live harness calls any of them: the bare-word grep over burst/, study/ and .github/ prints nothing for all three, superleader/cli.py's dispatch never names them, and no surviving superleader/ module imports them at module level. The live harness already meters its own work without a report generator: burst/supervisor.py run_agent (:329) meters retries, gaps and goodput per turn, agent_loop (:1493) tallies per-row verdicts and logs the JSON summary, and study/worker.py push_outbox (:184) posts each result straight out. None of the measured gaps - 47 % of seat time left a commit, 41 % went to doors that ended with no change, a good turn's first write at a median 1560 s - is a missing static fleet report, so this retires, not wires. The family's other eight members are already retired on main (finding_ledger, fleet_aging, fleet_command, fleet_diff, fleet_enrich, fleet_files, fleet_orphans, fleet_rate); this row is that family's tail.

## OPEN ROWS
- The board is not readable from this worktree (no board config on disk, the same situation rounds 86, 90, 97, 99, 108 and 110 recorded), so this row states what the tree shows: on main docs/next_rows holds only README.md, no filed row file names fleet_data, fleet_html or fleet_markdown, and the three modules are still on disk. Rounds 105, 108, 110 and 117 each re-planned this cluster and their briefs were dropped at feeds 151635bc, e8248b04, 00d297b8 and 676e4adb (round 117's failed brief_lint with "empty: OPEN" and "done when is thin"); no builder commit in the tree's history retires any of the three, so this row re-plans the cluster.
- This row's FILES are exclusive to the cluster. docs/howto/fleet.md and docs/howto/fleet-enrich.md pin only cluster or already-retired modules (fleet_command, fleet_files, fleet_enrich, fleet_rate, fleet_aging, fleet_orphans are gone from main) and no test file mentions either page, so both are deleted with it. docs/howto/landing-events.md also covers live modules (events, landing_events, meter, loop) so it stays byte-unchanged; only tests/test_docs_landing_events.py's RETIRED_BUT_STILL_NAMED set gains fleet_data, exactly as A-fleet-rate-retire did for fleet_rate.
- STATUS-PREFLIGHT and RUNNER-HOUR-CUT touch burst/supervisor.py's run_row and run_agent; this row names neither file.

## DONE WHEN
- superleader/fleet_data.py, superleader/fleet_html.py and superleader/fleet_markdown.py are deleted, and `git grep -nE "(from|import).*(fleet_data|fleet_html|fleet_markdown)" -- superleader burst study .github` prints nothing.
- The twelve test files listed under FILES are deleted with the modules, including tests/test_howto_fleet.py, which runs examples/howto_fleet.py as a subprocess and that example imports all three at :24; examples/howto_fleet.py is deleted with them (RETIRE-SCOPE 12-20).
- docs/howto/fleet.md and docs/howto/fleet-enrich.md are deleted (they pin only cluster or already-retired modules); docs/howto/landing-events.md stays byte-unchanged.
- tests/test_docs_landing_events.py lists fleet_data among RETIRED_BUT_STILL_NAMED (the landing-events page still names superleader/fleet_data.py at :18 and is not this row's file), and its commit message carries the line 'TEST-CHANGE-OK: retires fleet_data'.
- tests/retired_modules.txt gains one line each for superleader/fleet_data.py, superleader/fleet_html.py and superleader/fleet_markdown.py (union-merged, so a concurrent retire never conflicts).
- `python -m pytest -q tests/` passes whole, with only the intended deletions and no other file changed.

## FILES
- superleader/fleet_data.py, superleader/fleet_html.py, superleader/fleet_markdown.py (deleted)
- tests/test_fleet_data.py, tests/test_fleet_data_edge.py, tests/test_git22_fleet_data_idle_minutes_huge_int_cycle495.py, tests/test_git5_fleet_data_idle_fast_path_1215.py, tests/test_fleet_html.py, tests/test_fleet_html_edge.py, tests/test_git41_fleet_html_number_grammar_cycle534_1215.py, tests/test_fleet_markdown.py, tests/test_fleet_markdown_edge.py, tests/test_git39_fleet_markdown_huge_int_cycle516_1215.py, tests/test_git49_fleet_markdown_number_grammar_cycle534_1215.py, tests/test_howto_fleet.py (deleted)
- examples/howto_fleet.py (deleted)
- docs/howto/fleet.md, docs/howto/fleet-enrich.md (deleted)
- tests/test_docs_landing_events.py (edited: fleet_data joins RETIRED_BUT_STILL_NAMED)
- tests/retired_modules.txt (edited)

## CHECK
python -m pytest -q tests/
