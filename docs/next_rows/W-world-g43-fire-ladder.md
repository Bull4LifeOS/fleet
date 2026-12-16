# W-world-g43: fire age ladder, open fires by size class

## INTENT

The lead (engine) is building its own WORLD: a strategy game in which it leads every system of this fleet - the map is
the systems (10 regions), agents are units, board rows are quests, faults are fires, the measures are the score, and every
move is a real command (plan: world_lab/README.md and the contract in world_lab/src/feed/contract.js). The world is built
as small PIECES here in world_lab/, each tested and benchmarked on the REAL snapshot (world_lab/data/snapshot/world.json:
77 agents, 239 jobs, 76 meters, 5 machines, 100 open rows, cut from the live system 12-15), then a desktop seat ports the
best piece into the B4L Suite (Tauri 2 + Svelte 5.57 + Vite 7 + three.js 0.186), where the admin sees it. Wave 2 runner
wave (brief: engine/current/plan/world-wave2-brief.md) and the queue-ahead waves (engine charter 12-16: keep the runner
queue AHEAD of the seats, two rows per seat; every piece builds on the pieces already in world_lab, never a redo). Landed
base: 53 pieces incl. fires, fire-card(g19), fire-history(g33 if landed when you start), alert-bands(g31), hud - import
them, never edit another piece's folder.

This row's piece: the fire age ladder (G-43): open fires bucketed by size class (<1h, <6h, <24h, older - the landed fires
piece's classes) at a pinned read time, oldest first per bucket, with per-bucket counts reconciling to the open-fire
total; undated fires counted separately, never bucketed by guess. Builds on the landed fires/fire-card shapes.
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

1. bucket counts sum exactly to dated open fires; boundary ages (exactly 1h/6h/24h) land in the stated bucket (both sides tested).
2. within each bucket, fires are oldest-first with deterministic tie-break by id.
3. undated fires are counted undated and appear in no bucket; cleared fires never appear.
4. advancing the pinned read time moves fires between buckets exactly when they cross (planted crossing tested).
5. `node pieces/fire-ladder/bench.mjs` (run in world_lab/) prints one JSON line {"piece": "fire-ladder", ...} with: open fires, per-bucket counts, undated count, ms to ladder 10,000 planted fires.
6. `cd world_lab && npm ci --ignore-scripts && node --test "test/*.test.mjs"` passes, and `python3 -m pytest -q` passes with no edit outside FILES.

## FILES

- world_lab/pieces/fire-ladder/
- world_lab/test/fire-ladder.test.mjs

## CHECK

`cd world_lab && npm ci --ignore-scripts && node --test "test/*.test.mjs" && node pieces/fire-ladder/bench.mjs`
