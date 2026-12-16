# W-world-g17: perf HUD with frames and CPU numbers

## INTENT

The lead (engine) is building its own WORLD: a strategy game in which it leads every system of this fleet - the map is
the systems (10 regions), agents are units, board rows are quests, faults are fires, the measures are the score, and every
move is a real command (plan: world_lab/README.md and the contract in world_lab/src/feed/contract.js). The world is built
as small PIECES here in world_lab/, each tested and benchmarked on the REAL snapshot (world_lab/data/snapshot/world.json:
77 agents, 239 jobs, 76 meters, 5 machines, 100 open rows, cut from the live system 12-15), then a desktop seat ports the
best piece into the B4L Suite (Tauri 2 + Svelte 5.57 + Vite 7 + three.js 0.186), where the admin sees it. Wave 2 runner
wave (brief: engine/current/plan/world-wave2-brief.md) and this next wave (engine charter 12-16: keep the runner queue
AHEAD of the seats; every piece builds on the pieces already in world_lab, never a redo). REAL DATA ONLY: every number
names its source and its age. P1 decisions are FIXED (render on change, 0 frames at rest).

This row's piece: the perf HUD (G-17): frames rendered (and rendered-at-rest = 0 as its own proof), frame time, and CPU%
per piece/scene, each number with its source (the counter that produced it) and age, computed from a ring of frame/CPU
samples fed by the scene (the landed rest piece's render-on-change discipline: the HUD itself adds 0 frames at rest -
it updates on sample events only). A missing counter reads 'no reader yet' and is counted, never faked with a 0 that
looks measured. Node-testable with fake clocks/counters, no GPU.
Build it whole: tests for every rule below, a bench that prints its number, and a README.md in the piece folder that says
what it does, its API and its measured numbers. FULL POWER (the wave-2 brief): send reader sub-agents before you build
and a checker + reviewer after; a READY with fewer than 2 sub-agent calls is held by the READY door. Every improvement
you see is welcome inside the piece. Use only the packages in world_lab/package.json (the Suite's exact versions); add none.

## OPEN ROWS

The G-01..G-12 wave-2 rows (engine-filed board rows on git1..git12) each own one other piece folder under
world_lab/pieces/; the landed wave-1 rest piece (world_lab/pieces/rest/) is yours to BUILD ON, never to edit. No other
open row writes this piece's folders (see FILES). Do not edit world_lab/src/feed/ or world_lab/data/ (engine's contract
and snapshot): a contract change you need goes in your piece README under "CONTRACT ASK".

## DONE WHEN

1. frames-rendered counts only actual renders (scripted scenario: known renders in, exact count out; idle window = 0).
2. frame-time and CPU% are computed from the sample ring with stated windows; a ring with no samples reads 'no reader yet', counted.
3. every HUD number carries source + age; stale (> stated age) readings are marked stale, never presented as live.
4. the HUD adds 0 renders of its own at rest (its updates ride sample events only, fake-timer tested).
5. `node pieces/perf-hud/bench.mjs` (run in world_lab/) prints one JSON line {"piece": "perf-hud", ...} with: samples in, frames counted, no-reader-yet count, ms per 1,000 samples folded.
6. `cd world_lab && npm ci --ignore-scripts && node --test "test/*.test.mjs"` passes, and `python3 -m pytest -q` passes with no edit outside FILES.

## FILES

- world_lab/pieces/perf-hud/
- world_lab/test/perf-hud.test.mjs

## CHECK

`cd world_lab && npm ci --ignore-scripts && node --test "test/*.test.mjs" && node pieces/perf-hud/bench.mjs`
