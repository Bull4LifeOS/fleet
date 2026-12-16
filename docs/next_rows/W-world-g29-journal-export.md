# W-world-g29: replay journal export with contract check

## INTENT

The lead (engine) is building its own WORLD: a strategy game in which it leads every system of this fleet - the map is
the systems (10 regions), agents are units, board rows are quests, faults are fires, the measures are the score, and every
move is a real command (plan: world_lab/README.md and the contract in world_lab/src/feed/contract.js). The world is built
as small PIECES here in world_lab/, each tested and benchmarked on the REAL snapshot (world_lab/data/snapshot/world.json:
77 agents, 239 jobs, 76 meters, 5 machines, 100 open rows, cut from the live system 12-15), then a desktop seat ports the
best piece into the B4L Suite (Tauri 2 + Svelte 5.57 + Vite 7 + three.js 0.186), where the admin sees it. Wave 2 runner
wave (brief: engine/current/plan/world-wave2-brief.md) and this next wave (engine charter 12-16: keep the runner queue
AHEAD of the seats; every piece builds on the pieces already in world_lab, never a redo). P1 decision 8 (one journal for
replay) is FIXED.

This row's piece: the journal export (G-29): export the landed replay piece's journal (extend it - never replace its API
or break its tests) as newline-delimited JSON lines, one line per delta, each line validated against the contract shape
in world_lab/src/feed/contract.js before it is written; invalid lines are counted and skipped with their seq named,
never silently dropped and never exported raw. Re-importing an export through the replay piece round-trips to the same
seekable states (tested at planted seqs).
Build it whole: tests for every rule below, a bench that prints its number, and a README.md in the piece folder that says
what it does, its API and its measured numbers. FULL POWER (the wave-2 brief): send reader sub-agents before you build
and a checker + reviewer after; a READY with fewer than 2 sub-agent calls is held by the READY door. Every improvement
you see is welcome inside the piece. Use only the packages in world_lab/package.json (the Suite's exact versions); add none.

## OPEN ROWS

The G-01..G-12 wave-2 rows (engine-filed board rows on git1..git12) each own one other piece folder under
world_lab/pieces/; the landed wave-1 replay piece (world_lab/pieces/replay/) is yours to EXTEND here, never to break: its
API and tests keep passing. No other open row writes this piece's folders (see FILES). Do not edit world_lab/src/feed/ or
world_lab/data/ (engine's contract and snapshot): a contract shape gap you hit goes in your piece README under
"CONTRACT ASK", never an edit to the contract.

## DONE WHEN

1. export of a planted journal yields exactly one NDJSON line per delta, in seq order, each line passing the contract check.
2. planted invalid lines (wrong shape, missing seq, private-word fields) are counted, named by seq in the report, and absent from the export.
3. round-trip: re-importing the export into the replay piece seeks to identical states at every planted seq (state equality asserted).
4. an empty journal exports empty output with zeros counted (never throws); a trimmed journal exports only retained seqs and says so.
5. `node pieces/journal-export/bench.mjs` (run in world_lab/) prints one JSON line {"piece": "journal-export", ...} with: lines exported, invalid skipped, ms to export 10,000 planted deltas.
6. `cd world_lab && npm ci --ignore-scripts && node --test "test/*.test.mjs"` passes, and `python3 -m pytest -q` passes with no edit outside FILES.

## FILES

- world_lab/pieces/journal-export/
- world_lab/test/journal-export.test.mjs

## CHECK

`cd world_lab && npm ci --ignore-scripts && node --test "test/*.test.mjs" && node pieces/journal-export/bench.mjs`
