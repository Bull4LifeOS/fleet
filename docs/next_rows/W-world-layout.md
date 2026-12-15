# W-world-layout: lay out the 10 regions and place every unit inside its region

## INTENT

The lead (engine) is building its own WORLD: a strategy game in which it leads every system of this fleet - the map is
the systems (10 regions), agents are units, board rows are quests, faults are fires, the measures are the score, and every
move is a real command (plan: world_lab/README.md and the contract in world_lab/src/feed/contract.js). The world is built
as small PIECES here in world_lab/, each tested and benchmarked on the REAL snapshot (world_lab/data/snapshot/world.json:
77 agents, 239 jobs, 76 meters, 5 machines, 100 open rows, cut from the live system 12-15), then a desktop seat ports the
best piece into the B4L Suite (Tauri 2 + Svelte 5.57 + Vite 7 + three.js 0.186), where the admin sees it.

This row's piece: A deterministic layout: the 10 regions as areas on a 2D plane (hex, treemap or force - pick by the numbers), each sized by what it holds (units + jobs + meters + quests), and every unit placed inside its own region without overlap. Same input, same output (a seed). Export `layout(snapshot, {width, height, seed}) -> {regions: [{id, x, y, w, h | polygon}], units: [{id, x, y}]}`.
Build it whole: tests for every rule below, a bench that prints its number, and a README.md in the piece folder that says
what it does, its API and its measured numbers. Every improvement you see is welcome inside the piece. Use only the packages
in world_lab/package.json (the Suite's exact versions); add none.

## OPEN ROWS

Nine other W-world rows each own one other piece folder under world_lab/pieces/; no other open row writes
world_lab/pieces/layout/ or world_lab/test/layout.test.mjs. Do not edit world_lab/src/feed/ or world_lab/data/ (engine's
contract and snapshot): a contract change you need goes in your piece README under "CONTRACT ASK".

## DONE WHEN

1. every unit lies inside its own region.
2. no two units overlap (min distance >= their radius sum).
3. the same snapshot and seed give the same layout twice.
4. a delta that adds one unit moves no more than its region's units.
5. `node pieces/layout/bench.mjs` (run in world_lab/) prints one JSON line {"piece": "layout", ...} with: layout ms for the snapshot and for a 500-unit synthetic copy.
6. `cd world_lab && npm ci --ignore-scripts && node --test "test/*.test.mjs"` passes, and `python3 -m pytest -q` passes with no edit outside FILES.

## FILES

- world_lab/pieces/layout/
- world_lab/test/layout.test.mjs

## CHECK

`cd world_lab && npm ci --ignore-scripts && node --test "test/*.test.mjs" && node pieces/layout/bench.mjs`
