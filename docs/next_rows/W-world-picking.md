# W-world-picking: click picking of a unit on the instanced layer

## INTENT

The lead (engine) is building its own WORLD: a strategy game in which it leads every system of this fleet - the map is
the systems (10 regions), agents are units, board rows are quests, faults are fires, the measures are the score, and every
move is a real command (plan: world_lab/README.md and the contract in world_lab/src/feed/contract.js). The world is built
as small PIECES here in world_lab/, each tested and benchmarked on the REAL snapshot (world_lab/data/snapshot/world.json:
77 agents, 239 jobs, 76 meters, 5 machines, 100 open rows, cut from the live system 12-15), then a desktop seat ports the
best piece into the B4L Suite (Tauri 2 + Svelte 5.57 + Vite 7 + three.js 0.186), where the admin sees it.

This row's piece: Click picking: given a camera and a screen point, return the unit id under it, using three's Raycaster against the InstancedMesh (instanceId) - no WebGL needed in the test. Then a cheaper path for 1,000+ units (a 2D grid or BVH over unit positions) and compare both. Export `pick(scene, camera, x, y)` and `makePicker(positions)`.
Build it whole: tests for every rule below, a bench that prints its number, and a README.md in the piece folder that says
what it does, its API and its measured numbers. Every improvement you see is welcome inside the piece. Use only the packages
in world_lab/package.json (the Suite's exact versions); add none.

## OPEN ROWS

Nine other W-world rows each own one other piece folder under world_lab/pieces/; no other open row writes
world_lab/pieces/picking/ or world_lab/test/picking.test.mjs. Do not edit world_lab/src/feed/ or world_lab/data/ (engine's
contract and snapshot): a contract change you need goes in your piece README under "CONTRACT ASK".

## DONE WHEN

1. both pickers return the same id on 200 random clicks over the real snapshot layout.
2. a click on empty ground returns null.
3. the fast picker is at least 5x faster at 1,000 units, or the README says why not with the numbers.
4. `node pieces/picking/bench.mjs` (run in world_lab/) prints one JSON line {"piece": "picking", ...} with: picks per ms, raycast vs the fast picker, at 77 and 1,000 units.
5. `cd world_lab && npm ci --ignore-scripts && node --test "test/*.test.mjs"` passes, and `python3 -m pytest -q` passes with no edit outside FILES.

## FILES

- world_lab/pieces/picking/
- world_lab/test/picking.test.mjs

## CHECK

`cd world_lab && npm ci --ignore-scripts && node --test "test/*.test.mjs" && node pieces/picking/bench.mjs`
