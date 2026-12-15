# W-world-fires: the fire layer: every fault burns where it is and grows with its age

## INTENT

The lead (engine) is building its own WORLD: a strategy game in which it leads every system of this fleet - the map is
the systems (10 regions), agents are units, board rows are quests, faults are fires, the measures are the score, and every
move is a real command (plan: world_lab/README.md and the contract in world_lab/src/feed/contract.js). The world is built
as small PIECES here in world_lab/, each tested and benchmarked on the REAL snapshot (world_lab/data/snapshot/world.json:
77 agents, 239 jobs, 76 meters, 5 machines, 100 open rows, cut from the live system 12-15), then a desktop seat ports the
best piece into the B4L Suite (Tauri 2 + Svelte 5.57 + Vite 7 + three.js 0.186), where the admin sees it.

This row's piece: The fire model behind the map's fires: from contract.firesFrom(snapshot) (never fewer fires than that rule), add age (first seen, from the updates), a size that grows with age and level, a per-region total, and a 'who is on it' link (a quest whose title names the meter, else the region). Export `fireState()` with `.update(snapshot, at)` -> [{id, region, level, age_s, size, owner}].
Build it whole: tests for every rule below, a bench that prints its number, and a README.md in the piece folder that says
what it does, its API and its measured numbers. Every improvement you see is welcome inside the piece. Use only the packages
in world_lab/package.json (the Suite's exact versions); add none.

## OPEN ROWS

Nine other W-world rows each own one other piece folder under world_lab/pieces/; no other open row writes
world_lab/pieces/fires/ or world_lab/test/fires.test.mjs. Do not edit world_lab/src/feed/ or world_lab/data/ (engine's
contract and snapshot): a contract change you need goes in your piece README under "CONTRACT ASK".

## DONE WHEN

1. every RED meter of the snapshot is a fire; a meter that turns GREEN by a delta puts its fire out.
2. age grows across updates and resets when a fire goes out and comes back.
3. region totals equal the sum of their fires.
4. `node pieces/fires/bench.mjs` (run in world_lab/) prints one JSON line {"piece": "fires", ...} with: ms per update at the snapshot size.
5. `cd world_lab && npm ci --ignore-scripts && node --test "test/*.test.mjs"` passes, and `python3 -m pytest -q` passes with no edit outside FILES.

## FILES

- world_lab/pieces/fires/
- world_lab/test/fires.test.mjs

## CHECK

`cd world_lab && npm ci --ignore-scripts && node --test "test/*.test.mjs" && node pieces/fires/bench.mjs`
