# W-world-hud: the region HUD panel as a Svelte 5 component, rendered server-side in the test

## INTENT

The lead (engine) is building its own WORLD: a strategy game in which it leads every system of this fleet - the map is
the systems (10 regions), agents are units, board rows are quests, faults are fires, the measures are the score, and every
move is a real command (plan: world_lab/README.md and the contract in world_lab/src/feed/contract.js). The world is built
as small PIECES here in world_lab/, each tested and benchmarked on the REAL snapshot (world_lab/data/snapshot/world.json:
77 agents, 239 jobs, 76 meters, 5 machines, 100 open rows, cut from the live system 12-15), then a desktop seat ports the
best piece into the B4L Suite (Tauri 2 + Svelte 5.57 + Vite 7 + three.js 0.186), where the admin sees it.

This row's piece: The HUD a region shows when selected: its units (alive, model, rating, power), its fires, its quests (counts, sitting), its meters - and for EVERY number its source and age (from snapshot.sources). Svelte 5.57 (runes), no CSS framework; rendered in the test with svelte/server render() to HTML and checked. Readable at 1707x960 (the admin's screen).
Build it whole: tests for every rule below, a bench that prints its number, and a README.md in the piece folder that says
what it does, its API and its measured numbers. Every improvement you see is welcome inside the piece. Use only the packages
in world_lab/package.json (the Suite's exact versions); add none.

## OPEN ROWS

Nine other W-world rows each own one other piece folder under world_lab/pieces/; no other open row writes
world_lab/pieces/hud/ or world_lab/test/hud.test.mjs. Do not edit world_lab/src/feed/ or world_lab/data/ (engine's
contract and snapshot): a contract change you need goes in your piece README under "CONTRACT ASK".

## DONE WHEN

1. the HTML for each of the 10 regions names every number's source and age.
2. a region with no fires shows none (no placeholder fire).
3. the component compiles with no warnings (svelte/compiler).
4. `node pieces/hud/bench.mjs` (run in world_lab/) prints one JSON line {"piece": "hud", ...} with: server render ms per region.
5. `cd world_lab && npm ci --ignore-scripts && node --test "test/*.test.mjs"` passes, and `python3 -m pytest -q` passes with no edit outside FILES.

## FILES

- world_lab/pieces/hud/
- world_lab/test/hud.test.mjs

## CHECK

`cd world_lab && npm ci --ignore-scripts && node --test "test/*.test.mjs" && node pieces/hud/bench.mjs`
