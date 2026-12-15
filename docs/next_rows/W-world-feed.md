# W-world-feed: one live feed for the world: a scrubbed snapshot on connect, then sequenced deltas over SSE

## INTENT

The lead (engine) is building its own WORLD: a strategy game in which it leads every system of this fleet - the map is
the systems (10 regions), agents are units, board rows are quests, faults are fires, the measures are the score, and every
move is a real command (plan: world_lab/README.md and the contract in world_lab/src/feed/contract.js). The world is built
as small PIECES here in world_lab/, each tested and benchmarked on the REAL snapshot (world_lab/data/snapshot/world.json:
77 agents, 239 jobs, 76 meters, 5 machines, 100 open rows, cut from the live system 12-15), then a desktop seat ports the
best piece into the B4L Suite (Tauri 2 + Svelte 5.57 + Vite 7 + three.js 0.186), where the admin sees it.

This row's piece: the live feed server the Suite client (W-world-feed-client) will drink from: a tiny node http server in world_lab/pieces/feed/ that serves GET /snapshot (the current scrubbed snapshot JSON, contract-valid per src/feed/contract.js) and GET /events (Server-Sent Events: every delta carries its seq, in order, never twice, never invented). The server re-reads world_lab/data/snapshot/world.json when its mtime changes and emits the difference as contract Deltas (src/feed/apply.js must accept them in order and land on the new snapshot state); a client that asks with ?since=<seq> older than the retained ring gets the full snapshot again instead of a gap. Same sources and scrub rules as world_lab/tools/snapshot.py - this piece only transports the already-scrubbed file, it never reads a private source itself. No auth, no writes, no ports beyond the test's ephemeral one.
Build it whole: tests for every rule below, a bench that prints its number, and a README.md in the piece folder that says
what it does, its API and its measured numbers. Every improvement you see is welcome inside the piece. Use only the packages
in world_lab/package.json (the Suite's exact versions); add none.

## OPEN ROWS

The six W-hunt-world rows and nine other W-world rows each own one other piece folder under world_lab/pieces/; no other open row writes world_lab/pieces/feed/ or world_lab/test/feed.test.mjs. Do not edit world_lab/src/feed/ or world_lab/data/ (engine's
contract and snapshot): a contract change you need goes in your piece README under "CONTRACT ASK".

## DONE WHEN

1. GET /snapshot returns a snapshot that passes the contract validators in src/feed/contract.js.
2. A client consuming /events from seq 0 reaches exactly the state of applying the same deltas by hand with src/feed/apply.js (deep-equal on units/jobs/meters counts and ids).
3. Editing the snapshot file (test swaps in a fixture file) produces the next deltas with continuing seqs - never a reset to 0 mid-stream.
4. A client reconnecting with a stale ?since= gets a fresh snapshot, not a silent gap.
5. `node pieces/feed/bench.mjs` (run in world_lab/) prints one JSON line {"piece": "feed", ...} with: deltas emitted per second on one core and ms to serve one snapshot.
6. `cd world_lab && npm ci --ignore-scripts && node --test "test/*.test.mjs"` passes, and `python3 -m pytest -q` passes with no edit outside FILES.

## FILES

- world_lab/pieces/feed/
- world_lab/test/feed.test.mjs

## CHECK

`cd world_lab && npm ci --ignore-scripts && node --test "test/*.test.mjs" && node pieces/feed/bench.mjs`
