# W-world-g32: one-line world summary from the snapshot numbers

## INTENT

The lead (engine) is building its own WORLD: a strategy game in which it leads every system of this fleet - the map is
the systems (10 regions), agents are units, board rows are quests, faults are fires, the measures are the score, and every
move is a real command (plan: world_lab/README.md and the contract in world_lab/src/feed/contract.js). The world is built
as small PIECES here in world_lab/, each tested and benchmarked on the REAL snapshot (world_lab/data/snapshot/world.json:
77 agents, 239 jobs, 76 meters, 5 machines, 100 open rows, cut from the live system 12-15), then a desktop seat ports the
best piece into the B4L Suite (Tauri 2 + Svelte 5.57 + Vite 7 + three.js 0.186), where the admin sees it. Wave 2 runner
wave (brief: engine/current/plan/world-wave2-brief.md) and this next wave (engine charter 12-16: keep the runner queue
AHEAD of the seats; every piece builds on the pieces already in world_lab, never a redo). Landed base: feed,
feed-client, fires, hud, inventory-r1..r10, layout, moves, terrain(g01), scene(g02), fire-fx(g03), weather(g04),
roads-flow(g05), labels(g06), camera(g07), scrub(g08), move-panel(g09), drilldown(g10), minimap(g11), coverage(g12),
picking, quests, replay, rest, units - import them, never edit another piece's folder. REAL DATA ONLY: every number in
the line names its source; numbers only (no $ figures, no names, no account ids).

This row's piece: the one-line world summary (G-32): from a snapshot/feed-shaped read, ONE deterministic status line -
seats alive/working, open quests by stage top counts, fires open by worst size class, oldest silent seat age, machines
loaded - in a fixed template you state in the README, plus the structured breakdown behind it. Missing sections render
as counted gaps in the breakdown and '?' slots in the line, never guessed numbers. Same input, same line (pinned read
time); the line's numbers reconcile with the breakdown exactly.
Build it whole: tests for every rule below, a bench that prints its number, and a README.md in the piece folder that says
what it does, its API and its measured numbers. FULL POWER (the wave-2 brief): send reader sub-agents before you build
and a checker + reviewer after; a READY with fewer than 2 sub-agent calls is held by the READY door. Every improvement
you see is welcome inside the piece. Use only the packages in world_lab/package.json (the Suite's exact versions); add none.

## OPEN ROWS

The G-01..G-12 wave-2 rows (engine-filed board rows on git1..git12) each own one other piece folder under
world_lab/pieces/; no other open row writes this piece's folders (see FILES). Do not edit world_lab/src/feed/ or
world_lab/data/ (engine's contract and snapshot): a contract change you need goes in your piece README under "CONTRACT ASK".

## DONE WHEN

1. the line for the snapshot fixture contains exactly the stated slots with numbers reconciling to the structured breakdown (asserted in tests).
2. removing any one input section flips exactly its slots to the gap marker and increments the gap count (tested per section).
3. the line is deterministic at a pinned read time (same input twice -> identical string) and its length is bounded by the template (no unbounded text ever).
4. ages (oldest silent, oldest open quest/fire) compute from timestamps at the pinned read time; undated items are counted, never aged 0.
5. `node pieces/world-summary/bench.mjs` (run in world_lab/) prints one JSON line {"piece": "world-summary", ...} with: summary line, gaps counted, ms to build from the snapshot.
6. `cd world_lab && npm ci --ignore-scripts && node --test "test/*.test.mjs"` passes, and `python3 -m pytest -q` passes with no edit outside FILES.

## FILES

- world_lab/pieces/world-summary/
- world_lab/test/world-summary.test.mjs

## CHECK

`cd world_lab && npm ci --ignore-scripts && node --test "test/*.test.mjs" && node pieces/world-summary/bench.mjs`
