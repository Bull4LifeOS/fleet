# W-world-g48: world summary delta against the previous read

## INTENT

The lead (engine) is building its own WORLD: a strategy game in which it leads every system of this fleet - the map is
the systems (10 regions), agents are units, board rows are quests, faults are fires, the measures are the score, and every
move is a real command (plan: world_lab/README.md and the contract in world_lab/src/feed/contract.js). The world is built
as small PIECES here in world_lab/, each tested and benchmarked on the REAL snapshot (world_lab/data/snapshot/world.json:
77 agents, 239 jobs, 76 meters, 5 machines, 100 open rows, cut from the live system 12-15), then a desktop seat ports the
best piece into the B4L Suite (Tauri 2 + Svelte 5.57 + Vite 7 + three.js 0.186), where the admin sees it. Wave 2 runner
wave (brief: engine/current/plan/world-wave2-brief.md) and the queue-ahead waves (engine charter 12-16: keep the runner
queue AHEAD of the seats, two rows per seat; every piece builds on the pieces already in world_lab, never a redo). Landed
base: 53 pieces incl. world-summary(g32), snapshot-diff(g24), hud - import them, never edit another piece's folder.

This row's piece: the summary delta (G-48): given two world-summary reads (the landed g32 piece's output shape - build
on it, never edit its folder), the delta line: per-slot signed changes (seats working, quests by stage top counts, fires
worst class, oldest silent age) rendered in the same bounded template family, with gaps on either side counted and
rendered as markers, never as invented zeros. delta(b,a) negates delta(a,b) exactly; delta(x,x) is all-zero (tested).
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

1. delta(x,x) is all-zero and delta(b,a) == -delta(a,b) slot-for-slot on planted summary pairs (incl. age slots).
2. a gap slot on either side renders the gap marker and increments the gap count; the other slots still delta exactly.
3. every number in the delta line reconciles with the two input summaries (asserted in tests against the fixture).
4. the delta line length is bounded by the stated template (planted extremes asserted).
5. `node pieces/summary-delta/bench.mjs` (run in world_lab/) prints one JSON line {"piece": "summary-delta", ...} with: pairs diffed, slots changed, gaps counted, ms per 1,000 deltas.
6. `cd world_lab && npm ci --ignore-scripts && node --test "test/*.test.mjs"` passes, and `python3 -m pytest -q` passes with no edit outside FILES.

## FILES

- world_lab/pieces/summary-delta/
- world_lab/test/summary-delta.test.mjs

## CHECK

`cd world_lab && npm ci --ignore-scripts && node --test "test/*.test.mjs" && node pieces/summary-delta/bench.mjs`
