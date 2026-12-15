# W-world-replay: replay the last 24 hours of the world

## INTENT

The lead (engine) is building its own WORLD: a strategy game in which it leads every system of this fleet - the map is
the systems (10 regions), agents are units, board rows are quests, faults are fires, the measures are the score, and every
move is a real command (plan: world_lab/README.md and the contract in world_lab/src/feed/contract.js). The world is built
as small PIECES here in world_lab/, each tested and benchmarked on the REAL snapshot (world_lab/data/snapshot/world.json:
77 agents, 239 jobs, 76 meters, 5 machines, 100 open rows, cut from the live system 12-15), then a desktop seat ports the
best piece into the B4L Suite (Tauri 2 + Svelte 5.57 + Vite 7 + three.js 0.186), where the admin sees it.

This row's piece: A replay store: keep the deltas of the last 24 h (and a snapshot every N minutes) in a ring, and seek(t) rebuilds the world as it was at time t; the memory budget is stated and measured. This is how a replan reads change, not one snapshot (plan section 1, TIME).
Build it whole: tests for every rule below, a bench that prints its number, and a README.md in the piece folder that says
what it does, its API and its measured numbers. Every improvement you see is welcome inside the piece. Use only the packages
in world_lab/package.json (the Suite's exact versions); add none.

## OPEN ROWS

Nine other W-world rows each own one other piece folder under world_lab/pieces/; no other open row writes
world_lab/pieces/replay/ or world_lab/test/replay.test.mjs. Do not edit world_lab/src/feed/ or world_lab/data/ (engine's
contract and snapshot): a contract change you need goes in your piece README under "CONTRACT ASK".

## DONE WHEN

1. seek(t) equals applying every delta up to t to the snapshot before it, at 50 random t.
2. memory stays under the stated budget for 24 h at 1 delta per second (measured).
3. anything older than 24 h is dropped.
4. `node pieces/replay/bench.mjs` (run in world_lab/) prints one JSON line {"piece": "replay", ...} with: seek ms (worst case) and MB held for 24 h at 1 delta/s.
5. `cd world_lab && npm ci --ignore-scripts && node --test "test/*.test.mjs"` passes, and `python3 -m pytest -q` passes with no edit outside FILES.

## FILES

- world_lab/pieces/replay/
- world_lab/test/replay.test.mjs

## CHECK

`cd world_lab && npm ci --ignore-scripts && node --test "test/*.test.mjs" && node pieces/replay/bench.mjs`
