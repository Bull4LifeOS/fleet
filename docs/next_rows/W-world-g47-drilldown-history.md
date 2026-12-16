# W-world-g47: drill-down visit history with back navigation

## INTENT

The lead (engine) is building its own WORLD: a strategy game in which it leads every system of this fleet - the map is
the systems (10 regions), agents are units, board rows are quests, faults are fires, the measures are the score, and every
move is a real command (plan: world_lab/README.md and the contract in world_lab/src/feed/contract.js). The world is built
as small PIECES here in world_lab/, each tested and benchmarked on the REAL snapshot (world_lab/data/snapshot/world.json:
77 agents, 239 jobs, 76 meters, 5 machines, 100 open rows, cut from the live system 12-15), then a desktop seat ports the
best piece into the B4L Suite (Tauri 2 + Svelte 5.57 + Vite 7 + three.js 0.186), where the admin sees it. Wave 2 runner
wave (brief: engine/current/plan/world-wave2-brief.md) and the queue-ahead waves (engine charter 12-16: keep the runner
queue AHEAD of the seats, two rows per seat; every piece builds on the pieces already in world_lab, never a redo). Landed
base: 53 pieces incl. drilldown(g10), camera(g07), scene-presets(g30), minimap(g11) - import them, never edit another
piece's folder.

This row's piece: drill-down visit history (G-47): the stack of regions the user has drilled into (world -> region ->
sub-view) with back/forward navigation over the landed drilldown piece's transitions (builds ON its shapes/states;
never edit its folder): push on drill-in, pop on back, forward cache invalidated on a fresh drill-in from mid-stack
(browser semantics, stated in README). History is plain serialisable data (region ids + camera snapshots as the
drilldown piece carries them); cycles (A->B->A) are kept as visited, not deduped silently.
Build it whole: tests for every rule below, a bench that prints its number, and a README.md in the piece folder that says
what it does, its API and its measured numbers. FULL POWER (the wave-2 brief): send reader sub-agents before you build
and a checker + reviewer after; a READY with fewer than 2 sub-agent calls is held by the READY door. Every improvement
you see is wanted inside the row when it serves the row's goal, finished and tested like the rest, or filed as its own
row or a note on the row when it does not. Use only the packages in world_lab/package.json (the Suite's exact versions);
add none.

## OPEN ROWS

The G-01..G-40 rows each own one other piece folder under world_lab/pieces/; no other open row writes this piece's
folders (see FILES). Do not edit world_lab/src/feed/ or world_lab/data/ (engine's contract and snapshot): a contract
change you need goes in your piece README under "CONTRACT ASK".

## DONE WHEN

1. push/back/forward semantics match the stated browser rules on planted walks incl. mid-stack drill-in (forward cleared) and cycles kept.
2. back at the root and forward at the tip are no-ops returning the current state (never throw, never underflow).
3. serialise/restore round-trips the full stack (regions + camera snapshots) exactly; a corrupted entry is refused with its index named.
4. stack depth is capped at the stated maximum (oldest dropped from the bottom, counted; current position preserved).
5. `node pieces/drilldown-history/bench.mjs` (run in world_lab/) prints one JSON line {"piece": "drilldown-history", ...} with: pushes, backs, forwards, dropped-oldest count, ms per 1,000 operations.
6. `cd world_lab && npm ci --ignore-scripts && node --test "test/*.test.mjs"` passes, and `python3 -m pytest -q` passes with no edit outside FILES.

## FILES

- world_lab/pieces/drilldown-history/
- world_lab/test/drilldown-history.test.mjs

## CHECK

`cd world_lab && npm ci --ignore-scripts && node --test "test/*.test.mjs" && node pieces/drilldown-history/bench.mjs`
