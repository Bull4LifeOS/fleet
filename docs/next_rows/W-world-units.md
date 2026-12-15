# W-world-units: one three.js InstancedMesh layer for every unit, updated by deltas

## INTENT

The lead (engine) is building its own WORLD: a strategy game in which it leads every system of this fleet - the map is
the systems (10 regions), agents are units, board rows are quests, faults are fires, the measures are the score, and every
move is a real command (plan: world_lab/README.md and the contract in world_lab/src/feed/contract.js). The world is built
as small PIECES here in world_lab/, each tested and benchmarked on the REAL snapshot (world_lab/data/snapshot/world.json:
77 agents, 239 jobs, 76 meters, 5 machines, 100 open rows, cut from the live system 12-15), then a desktop seat ports the
best piece into the B4L Suite (Tauri 2 + Svelte 5.57 + Vite 7 + three.js 0.186), where the admin sees it.

This row's piece: The unit layer: ONE InstancedMesh (three 0.186.1) for all units, color by alive (working/waiting/stopped), size by public rating, a ring when full_power is false. An update from a delta writes ONLY the changed instances (instanceMatrix/instanceColor update ranges), never the whole buffer. Node-testable without a GPU (build the mesh and read its buffers; no renderer). Export `createUnitLayer(THREE, units, positions)` with `.apply(delta)` and `.idAt(instanceId)`.
Build it whole: tests for every rule below, a bench that prints its number, and a README.md in the piece folder that says
what it does, its API and its measured numbers. Every improvement you see is welcome inside the piece. Use only the packages
in world_lab/package.json (the Suite's exact versions); add none.

## OPEN ROWS

Nine other W-world rows each own one other piece folder under world_lab/pieces/; no other open row writes
world_lab/pieces/units/ or world_lab/test/units.test.mjs. Do not edit world_lab/src/feed/ or world_lab/data/ (engine's
contract and snapshot): a contract change you need goes in your piece README under "CONTRACT ASK".

## DONE WHEN

1. the buffers hold one instance per unit with the right color per alive state.
2. apply() of a 1-unit delta touches only that instance (check the update ranges).
3. idAt() maps every instance back to its unit id.
4. `node pieces/units/bench.mjs` (run in world_lab/) prints one JSON line {"piece": "units", ...} with: ms to apply a 10-unit delta to 1,000 units.
5. `cd world_lab && npm ci --ignore-scripts && node --test "test/*.test.mjs"` passes, and `python3 -m pytest -q` passes with no edit outside FILES.

## FILES

- world_lab/pieces/units/
- world_lab/test/units.test.mjs

## CHECK

`cd world_lab && npm ci --ignore-scripts && node --test "test/*.test.mjs" && node pieces/units/bench.mjs`
