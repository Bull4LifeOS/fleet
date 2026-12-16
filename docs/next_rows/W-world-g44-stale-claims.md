# W-world-g44: stale claimed quests, claimed too long without moving

## INTENT

The lead (engine) is building its own WORLD: a strategy game in which it leads every system of this fleet - the map is
the systems (10 regions), agents are units, board rows are quests, faults are fires, the measures are the score, and every
move is a real command (plan: world_lab/README.md and the contract in world_lab/src/feed/contract.js). The world is built
as small PIECES here in world_lab/, each tested and benchmarked on the REAL snapshot (world_lab/data/snapshot/world.json:
77 agents, 239 jobs, 76 meters, 5 machines, 100 open rows, cut from the live system 12-15), then a desktop seat ports the
best piece into the B4L Suite (Tauri 2 + Svelte 5.57 + Vite 7 + three.js 0.186), where the admin sees it. Wave 2 runner
wave (brief: engine/current/plan/world-wave2-brief.md) and the queue-ahead waves (engine charter 12-16: keep the runner
queue AHEAD of the seats, two rows per seat; every piece builds on the pieces already in world_lab, never a redo). Landed
base: 53 pieces incl. quests, quest-card(g20), quest-dwell(g34 if landed when you start), evidence-lane(g25),
seat-workload(g35 if landed), replay - import them, never edit another piece's folder.

This row's piece: stale claimed quests (G-44): claimed quests whose stage has not moved for longer than a stated
threshold (from journal stage events: last stage-change time per quest), listed oldest-stale first with seat, stage,
dwell-at-read-time; threshold is data (stated in README), boundary tested both sides. Quests with no stage history are
'no reader yet' counted, never called stale by guess.
Build it whole: tests for every rule below, a bench that prints its number, and a README.md in the piece folder that says
what it does, its API and its measured numbers. FULL POWER (the wave-2 brief): send reader sub-agents before you build
and a checker + reviewer after; a READY with fewer than 2 sub-agent calls is held by the READY door. Every improvement
you see is wanted inside the row when it serves the row's goal, finished and tested like the rest, or filed as its own
row or a note on the row when it does not. Use only the packages in world_lab/package.json (the Suite's exact versions);
add none.

## OPEN ROWS

The G-01..G-40 rows each own one other piece folder under world_lab/pieces/; no other open row writes this piece's
folders (see FILES). Do not edit world_lab/src/feed/ or world_lab/data/ (engine's contract and snapshot): a contract
change you need goes in your piece README under "CONTRACT ASK".

## DONE WHEN

1. a planted quest crossing the threshold appears exactly at/after the boundary (both sides tested); non-claimed stages never appear.
2. ordering is longest-stale first with deterministic tie-break by id; dwell times are exact at a pinned read time.
3. a quest that moved stage recently (journal event) drops off the list; a re-claimed quest restarts its dwell from the new claim event.
4. quests without stage history are counted no-reader and never listed as stale.
5. `node pieces/stale-claims/bench.mjs` (run in world_lab/) prints one JSON line {"piece": "stale-claims", ...} with: claimed quests read, stale count, no-reader count, ms for a 10,000-event journal.
6. `cd world_lab && npm ci --ignore-scripts && node --test "test/*.test.mjs"` passes, and `python3 -m pytest -q` passes with no edit outside FILES.

## FILES

- world_lab/pieces/stale-claims/
- world_lab/test/stale-claims.test.mjs

## CHECK

`cd world_lab && npm ci --ignore-scripts && node --test "test/*.test.mjs" && node pieces/stale-claims/bench.mjs`
