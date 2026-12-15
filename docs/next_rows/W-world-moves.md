# W-world-moves: the move registry: every lever as a move with a preview and the four hard refusals

## INTENT

The lead (engine) is building its own WORLD: a strategy game in which it leads every system of this fleet - the map is
the systems (10 regions), agents are units, board rows are quests, faults are fires, the measures are the score, and every
move is a real command (plan: world_lab/README.md and the contract in world_lab/src/feed/contract.js). The world is built
as small PIECES here in world_lab/, each tested and benchmarked on the REAL snapshot (world_lab/data/snapshot/world.json:
77 agents, 239 jobs, 76 meters, 5 machines, 100 open rows, cut from the live system 12-15), then a desktop seat ports the
best piece into the B4L Suite (Tauri 2 + Svelte 5.57 + Vite 7 + three.js 0.186), where the admin sees it.

This row's piece: The command layer model (plan section 4), with NO execution: a registry of moves {id, region, tool, args schema, preview(args) -> text, undo?}, seeded with these levers: b4l_run submit/log/cancel, cc say/publish, route_row, ready_post, land, site_jobs --set enabled, agent restart/pause/wake, gpu loop pace, burst on/off, phone pause/resume. A move is REFUSED before its preview when it touches one of the four hard lines: money or a payment, a key value, the live bot or its orders, a new public post or account. Export `moves`, `preview(id, args)`, `refusal(id, args)`.
Build it whole: tests for every rule below, a bench that prints its number, and a README.md in the piece folder that says
what it does, its API and its measured numbers. Every improvement you see is welcome inside the piece. Use only the packages
in world_lab/package.json (the Suite's exact versions); add none.

## OPEN ROWS

Nine other W-world rows each own one other piece folder under world_lab/pieces/; no other open row writes
world_lab/pieces/moves/ or world_lab/test/moves.test.mjs. Do not edit world_lab/src/feed/ or world_lab/data/ (engine's
contract and snapshot): a contract change you need goes in your piece README under "CONTRACT ASK".

## DONE WHEN

1. each seeded move previews its exact command line.
2. every hard-line plant is refused with its reason (a payment, a key value in args, an order or a bot restart, a public post).
3. no move executes anything (the test stubs child_process and asserts zero calls).
4. `node pieces/moves/bench.mjs` (run in world_lab/) prints one JSON line {"piece": "moves", ...} with: the move count and the refusal count.
5. `cd world_lab && npm ci --ignore-scripts && node --test "test/*.test.mjs"` passes, and `python3 -m pytest -q` passes with no edit outside FILES.

## FILES

- world_lab/pieces/moves/
- world_lab/test/moves.test.mjs

## CHECK

`cd world_lab && npm ci --ignore-scripts && node --test "test/*.test.mjs" && node pieces/moves/bench.mjs`
