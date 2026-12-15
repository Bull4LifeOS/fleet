# W-world-feed-client: the live feed client: a snapshot on connect, then deltas, resync on a gap

## INTENT

The lead (engine) is building its own WORLD: a strategy game in which it leads every system of this fleet - the map is
the systems (10 regions), agents are units, board rows are quests, faults are fires, the measures are the score, and every
move is a real command (plan: world_lab/README.md and the contract in world_lab/src/feed/contract.js). The world is built
as small PIECES here in world_lab/, each tested and benchmarked on the REAL snapshot (world_lab/data/snapshot/world.json:
77 agents, 239 jobs, 76 meters, 5 machines, 100 open rows, cut from the live system 12-15), then a desktop seat ports the
best piece into the B4L Suite (Tauri 2 + Svelte 5.57 + Vite 7 + three.js 0.186), where the admin sees it.

This row's piece: The world's feed client for the Suite: connect, receive one snapshot, then deltas (contract Delta), apply them with src/feed/apply.js; on a seq gap or a refused delta ask for a fresh snapshot; reconnect with backoff; never invent a number between deltas. Transport: Server-Sent Events over fetch (parse the stream yourself; it must work in a Tauri WebView and in node 22). Test against a tiny node http server started inside the test.
Build it whole: tests for every rule below, a bench that prints its number, and a README.md in the piece folder that says
what it does, its API and its measured numbers. Every improvement you see is welcome inside the piece. Use only the packages
in world_lab/package.json (the Suite's exact versions); add none.

## OPEN ROWS

Nine other W-world rows each own one other piece folder under world_lab/pieces/; no other open row writes
world_lab/pieces/feed-client/ or world_lab/test/feed-client.test.mjs. Do not edit world_lab/src/feed/ or world_lab/data/ (engine's
contract and snapshot): a contract change you need goes in your piece README under "CONTRACT ASK".

## DONE WHEN

1. a stream of 100 deltas ends in the same state as applying them by hand.
2. a dropped delta triggers exactly one resync and ends correct.
3. a server that dies is reconnected with growing backoff, capped.
4. `node pieces/feed-client/bench.mjs` (run in world_lab/) prints one JSON line {"piece": "feed-client", ...} with: deltas applied per second on one core.
5. `cd world_lab && npm ci --ignore-scripts && node --test "test/*.test.mjs"` passes, and `python3 -m pytest -q` passes with no edit outside FILES.

## FILES

- world_lab/pieces/feed-client/
- world_lab/test/feed-client.test.mjs

## CHECK

`cd world_lab && npm ci --ignore-scripts && node --test "test/*.test.mjs" && node pieces/feed-client/bench.mjs`
