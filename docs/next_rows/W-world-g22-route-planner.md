# W-world-g22: route planner over the road graph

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

This row's piece: the route planner (G-22): shortest/cheapest route between any two regions over the landed terrain
road graph (G-01's roads or the landed layout's adjacency - read what exists on main and build on it), with per-leg
costs from the road-flow/weather shapes where they exist (a congested or storm-hit leg costs more; a closed leg is
excluded and named). Pure graph logic, node-tested without a renderer: route list, total cost, excluded legs, and the
no-route case as an explicit result, never a throw.
Build it whole: tests for every rule below, a bench that prints its number, and a README.md in the piece folder that says
what it does, its API and its measured numbers. FULL POWER (the wave-2 brief): send reader sub-agents before you build
and a checker + reviewer after; a READY with fewer than 2 sub-agent calls is held by the READY door. Every improvement
you see is welcome inside the piece. Use only the packages in world_lab/package.json (the Suite's exact versions); add none.

## OPEN ROWS

The G-01..G-12 wave-2 rows (engine-filed board rows on git1..git12) each own one other piece folder under
world_lab/pieces/; no other open row writes this piece's folders (see FILES). Do not edit world_lab/src/feed/ or
world_lab/data/ (engine's contract and snapshot): a contract change you need goes in your piece README under "CONTRACT ASK".

## DONE WHEN

1. for every ordered region pair (90 pairs), a route exists on the full graph and is optimal under the stated cost model (brute-force-checked on the 10-region graph in tests).
2. closing a leg excludes it (named in the result) and the planner re-routes optimally around it; closing a cut-set yields the explicit no-route result, never a throw or a partial fake route.
3. leg costs from flow/weather inputs change the chosen route exactly when the cheaper-through-detour condition holds (planted case, both directions tested).
4. route(a,a) is the empty route with cost 0; reversed routes are mirror images with equal cost.
5. `node pieces/route-planner/bench.mjs` (run in world_lab/) prints one JSON line {"piece": "route-planner", ...} with: pairs routed, ms for all 90 pairs, excluded-legs in the planted case.
6. `cd world_lab && npm ci --ignore-scripts && node --test "test/*.test.mjs"` passes, and `python3 -m pytest -q` passes with no edit outside FILES.

## FILES

- world_lab/pieces/route-planner/
- world_lab/test/route-planner.test.mjs

## CHECK

`cd world_lab && npm ci --ignore-scripts && node --test "test/*.test.mjs" && node pieces/route-planner/bench.mjs`
