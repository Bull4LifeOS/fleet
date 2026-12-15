# W-world-inventory-r2: the R2 THE BOT AND THE FUND inventory panel: every reading of the region with its source and age

## INTENT

The lead (engine) is building its own WORLD: a strategy game in which it leads every system of this fleet - the map is
the systems (10 regions), agents are units, board rows are quests, faults are fires, the measures are the score, and every
move is a real command (plan: world_lab/README.md and the contract in world_lab/src/feed/contract.js). The world is built
as small PIECES here in world_lab/, each tested and benchmarked on the REAL snapshot (world_lab/data/snapshot/world.json:
77 agents, 239 jobs, 76 meters, 5 machines, 100 open rows, cut from the live system 12-15), then a desktop seat ports the
best piece into the B4L Suite (Tauri 2 + Svelte 5.57 + Vite 7 + three.js 0.186), where the admin sees it.

This row's piece: an inventory panel MODULE for R2 THE BOT AND THE FUND (the bot lane READ-ONLY: units/jobs/meters of region R2 as data only - this panel never proposes an action on the bot or the fund). Export `panelData(snapshot, regionId)` returning {region, readings, fires, moves}: readings = one entry per unit/job/meter/machine/quest of this region present in the snapshot, each {"name", "value", "source", "at"} where source/at come from snapshot.sources (never invented, never a number without its source); fires = firesFrom(snapshot) filtered to this region; moves = the move names the plan section 2 lists for this region, as data only (this piece executes nothing). Export `renderText(panel)` returning one line per reading: "<name> = <value> [<source> @ <at>]" - plain text, no DOM, no renderer, so a Suite port is a copy.
Build it whole: tests for every rule below, a bench that prints its number, and a README.md in the piece folder that says
what it does, its API and its measured numbers. Every improvement you see is welcome inside the piece. Use only the packages
in world_lab/package.json (the Suite's exact versions); add none.

## OPEN ROWS

Ten inventory rows (r1..r10) each own one piece folder; no other open row writes world_lab/pieces/inventory-r2/ or world_lab/test/inventory-r2.test.mjs. The nine other W-world pieces and W-world-feed own their own folders. Do not edit world_lab/src/feed/ or world_lab/data/ (engine's
contract and snapshot): a contract change you need goes in your piece README under "CONTRACT ASK".

## DONE WHEN

1. panelData lists every R2 THE BOT AND THE FUND entity in the snapshot and none from other regions (counts cross-checked against the snapshot in the test).
2. Every reading carries source and at from snapshot.sources; a collection with no source yields a reading flagged missing-source, never a made-up one.
3. fires contains exactly the region fires from firesFrom(snapshot); moves are strings only - nothing is executed.
4. renderText emits one line per reading in the "<name> = <value> [<source> @ <at>]" shape.
5. `node pieces/inventory-r2/bench.mjs` (run in world_lab/) prints one JSON line {"piece": "inventory-r2", ...} with: readings for this region and ms to build all ten regions' panels.
6. `cd world_lab && npm ci --ignore-scripts && node --test "test/*.test.mjs"` passes, and `python3 -m pytest -q` passes with no edit outside FILES.

## FILES

- world_lab/pieces/inventory-r2/
- world_lab/test/inventory-r2.test.mjs

## CHECK

`cd world_lab && npm ci --ignore-scripts && node --test "test/*.test.mjs" && node pieces/inventory-r2/bench.mjs`
