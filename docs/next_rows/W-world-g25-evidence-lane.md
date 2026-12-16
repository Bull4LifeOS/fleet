# W-world-g25: evidence lane, READY and FIX events over time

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
picking, quests, replay, rest, units - import them, never edit another piece's folder.

This row's piece: the evidence lane (G-25): the burst's evidence events (SEEN/READY/LANDED/FIX/RED per row, as the
board notes carry them - read the note shapes, copy them, invent nothing) as one timeline per piece/region: first-try
lands, fix rounds (READY->FIX->new READY per K05), and time-to-land per row where timestamps exist. Events without a
timestamp are counted undated, never ordered by guessing. Pure aggregation over an events input shaped like board notes.
Build it whole: tests for every rule below, a bench that prints its number, and a README.md in the piece folder that says
what it does, its API and its measured numbers. FULL POWER (the wave-2 brief): send reader sub-agents before you build
and a checker + reviewer after; a READY with fewer than 2 sub-agent calls is held by the READY door. Every improvement
you see is welcome inside the piece. Use only the packages in world_lab/package.json (the Suite's exact versions); add none.

## OPEN ROWS

The G-01..G-12 wave-2 rows (engine-filed board rows on git1..git12) each own one other piece folder under
world_lab/pieces/; no other open row writes this piece's folders (see FILES). Do not edit world_lab/src/feed/ or
world_lab/data/ (engine's contract and snapshot): a contract change you need goes in your piece README under "CONTRACT ASK".

## DONE WHEN

1. given planted board-note-shaped events, the lane groups them per row in timestamp order and counts first-try lands (READY never followed by FIX) exactly.
2. a READY->FIX->READY sequence counts as one fix round on that row (K05 shape), and a FIX with no following READY counts as still-open.
3. undated events are counted separately and excluded from time-to-land, never silently ordered or aged.
4. per-region/per-piece rollups reconcile with the per-row counts (sum of lanes = total events classified).
5. `node pieces/evidence-lane/bench.mjs` (run in world_lab/) prints one JSON line {"piece": "evidence-lane", ...} with: events in, rows, first-try lands, fix rounds, undated, ms for 10,000 planted events.
6. `cd world_lab && npm ci --ignore-scripts && node --test "test/*.test.mjs"` passes, and `python3 -m pytest -q` passes with no edit outside FILES.

## FILES

- world_lab/pieces/evidence-lane/
- world_lab/test/evidence-lane.test.mjs

## CHECK

`cd world_lab && npm ci --ignore-scripts && node --test "test/*.test.mjs" && node pieces/evidence-lane/bench.mjs`
