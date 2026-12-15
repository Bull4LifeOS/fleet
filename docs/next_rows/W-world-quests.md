# W-world-quests: quests per region: stage, age heat and the sitting detector

## INTENT

The lead (engine) is building its own WORLD: a strategy game in which it leads every system of this fleet - the map is
the systems (10 regions), agents are units, board rows are quests, faults are fires, the measures are the score, and every
move is a real command (plan: world_lab/README.md and the contract in world_lab/src/feed/contract.js). The world is built
as small PIECES here in world_lab/, each tested and benchmarked on the REAL snapshot (world_lab/data/snapshot/world.json:
77 agents, 239 jobs, 76 meters, 5 machines, 100 open rows, cut from the live system 12-15), then a desktop seat ports the
best piece into the B4L Suite (Tauri 2 + Svelte 5.57 + Vite 7 + three.js 0.186), where the admin sees it.

This row's piece: The quest model: open rows (contract Quest) per region and stage (todo/claimed/blocked), an age heat (hours open), and a SITTING detector: a claimed quest whose age passes the normal time for its difficulty (state the rule and its source in the README) is sitting. Export `questBoard(snapshot)` -> per region {todo, claimed, blocked, sitting: [ids], oldest_h}.
Build it whole: tests for every rule below, a bench that prints its number, and a README.md in the piece folder that says
what it does, its API and its measured numbers. Every improvement you see is welcome inside the piece. Use only the packages
in world_lab/package.json (the Suite's exact versions); add none.

## OPEN ROWS

Nine other W-world rows each own one other piece folder under world_lab/pieces/; no other open row writes
world_lab/pieces/quests/ or world_lab/test/quests.test.mjs. Do not edit world_lab/src/feed/ or world_lab/data/ (engine's
contract and snapshot): a contract change you need goes in your piece README under "CONTRACT ASK".

## DONE WHEN

1. the per-region counts equal a plain count over the snapshot.
2. sitting is stable for the same input and changes only with age or status.
3. an empty region gives zeros, never a crash.
4. `node pieces/quests/bench.mjs` (run in world_lab/) prints one JSON line {"piece": "quests", ...} with: ms per board at the snapshot size.
5. `cd world_lab && npm ci --ignore-scripts && node --test "test/*.test.mjs"` passes, and `python3 -m pytest -q` passes with no edit outside FILES.

## FILES

- world_lab/pieces/quests/
- world_lab/test/quests.test.mjs

## CHECK

`cd world_lab && npm ci --ignore-scripts && node --test "test/*.test.mjs" && node pieces/quests/bench.mjs`
