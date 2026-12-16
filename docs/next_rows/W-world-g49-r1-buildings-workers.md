# W-world-g49: R1 buildings and workers, live with source and age

## INTENT

The lead (engine) is building its own WORLD: a strategy game in which it leads every system of this fleet - the map is
the systems (10 regions), agents are units, board rows are quests, faults are fires, the measures are the score, and every
move is a real command (plan: world_lab/README.md and the contract in world_lab/src/feed/contract.js). The world is built
as small PIECES here in world_lab/, each tested and benchmarked on the REAL snapshot (world_lab/data/snapshot/world.json:
77 agents, 239 jobs, 76 meters, 5 machines, 100 open rows, cut from the live system 12-15), then a desktop seat ports the
best piece into the B4L Suite (Tauri 2 + Svelte 5.57 + Vite 7 + three.js 0.186), where the admin sees it. Wave 2 runner
wave (brief: engine/current/plan/world-wave2-brief.md) and the queue-ahead waves (engine charter 12-16: keep the runner
queue AHEAD of the seats, two rows per seat; every piece builds on the pieces already in world_lab, never a redo). Landed
base: 53 pieces incl. weather(g04), region-scoreboard(g18), machine-cards(g27), replay, snapshot-diff(g24), diff-trend
(g38 if landed when you start - read main first), world-summary(g32), inventory-r1 (region R1's readings) - import them,
never edit another piece's folder.

This row's piece: R1 buildings and workers (G-49): region R1 (engine and hunts) has three elements in plan section 2;
two already have readers (inventory-r1 for readings, the units layer for agents), BUILDINGS has none - the world contract
has no buildings block, and no row has ever named them. The six named buildings (tools/gpu_coin_loop.py,
gpu_eval_server.py, desktop_stage2.py, loop_v2.py, the run gate (pueue), candles/) show nothing today, and R1 units
measure 0 (engine's unit is region R10; the workers and forge's runs ride only as jobs). Ship: the six buildings live
with state and age, and one worker line per live R1 job, from files that already exist (world.json's R1 jobs block,
jobs.json on/off + last tick, the six tool files' mtimes). A building with no feed (card-pool) is named 'no feed' and
counted, never an invented state or zero; a worker with no tick is 'no reader yet' and counted. Pure aggregation over
snapshot/journal-shaped input, no computation of truth of its own.
Build it whole: tests for every rule below, a bench that prints its number, and a README.md in the piece folder that says
what it does, its API and its measured numbers. FULL POWER (the wave-2 brief): send reader sub-agents before you build
and a checker + reviewer after; a READY with fewer than 2 sub-agent calls is held by the READY door. Every improvement
you see is wanted inside the piece when it serves the row's goal, finished and tested like the rest, or filed as its own
row or a note on the row when it does not. Use only the packages in world_lab/package.json (the Suite's exact versions);
add none.

## OPEN ROWS

The G-01..G-48 rows each own one other piece folder under world_lab/pieces/; no other open row writes this piece's
folders (see FILES). Do not edit world_lab/src/feed/ or world_lab/data/ (engine's contract and snapshot): a contract
change you need goes in your piece README under "CONTRACT ASK".

## DONE WHEN

1. the six buildings are listed in plan order (gpu_coin_loop.py, gpu_eval_server.py, desktop_stage2.py, loop_v2.py, the run gate, candles/) with state and age from their feeds; another region's buildings never leak in.
2. one worker line per live R1 job (19 at the measured clock 17:41Z), carrying on/off and last tick; a job with no tick yields an empty worker line counted 'no reader yet'.
3. a building with no feed (card-pool) yields 'no feed' named and counted, never an invented state or a zero.
4. the aggregation is a pure function of its input (same input, same buildings and workers, tested twice).
5. applying one new job tick updates only that worker line (others byte-identical).
6. `node pieces/r1-buildings/bench.mjs` (run in world_lab/) prints one JSON line {"piece": "r1-buildings", ...} with: buildings, workers, no-feed count, no-reader count, ms for a 10,000-job journal.
7. `cd world_lab && npm ci --ignore-scripts && node --test "test/*.test.mjs"` passes, and `python3 -m pytest -q` passes with no edit outside FILES.

## FILES

- world_lab/pieces/r1-buildings/
- world_lab/test/r1-buildings.test.mjs

## CHECK

`cd world_lab && npm ci --ignore-scripts && node --test "test/*.test.mjs" && node pieces/r1-buildings/bench.mjs`