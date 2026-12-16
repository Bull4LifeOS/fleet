# route-planner: cheapest route between regions over the landed road graph

The route planner answers one question over the world map — *what is the cheapest way from
region A to region B?* — as pure graph logic with no renderer, no clock and no DOM: a route
list, a total cost, the legs it uses with their per-leg cost breakdown, the closed legs it
excluded (named), and the no-route case as an explicit result, never a throw and never a
partial fake route. It builds its graph on the landed terrain piece's roads, prices a leg by
its length, and lets road-flow congestion and weather load raise a leg's price through
multipliers, so a storm-hit or congested direct road loses to a detour exactly when the
detour becomes cheaper.

## Fixed in this row (t_261216081233bb8c1a)

planRoute closed the wrong leg for space-containing node ids: the leg-pair index was keyed by `${a} ${b}`, so closing ['a', 'b c'] resolved to leg ('a b', 'c') instead of refusing an unknown leg; pair keys are now the endpoint pair (a, b) in a nested map, so space-containing ids collide with nothing and unknown pairs are refused by name.

## STUDY note (FIRST-GO, five parts, written before the first code line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured in this checkout
2026-12-16: that file is absent (`tools/` holds other checks, e.g. `tools/study_freshness_check.py`),
the same absence sibling rows record. Per that precedent the note ships inside this deliverable and
the operative checks are the row CHECK, the full `node --test` suite, `python3 -m pytest -q` and
the gates in `GATES.md`.

- **ASKS:** Build `world_lab/pieces/route-planner/` + `world_lab/test/route-planner.test.mjs` only.
  Shortest/cheapest route between any two regions over the landed terrain road graph (G-01) or the
  landed layout's adjacency, with per-leg costs from the road-flow/weather shapes where they exist:
  a congested or storm-hit leg costs more, a closed leg is excluded and named. Pure graph logic,
  node-tested without a renderer: route list, total cost, excluded legs, and the no-route case as an
  explicit result, never a throw. DONE WHEN: (1) all 90 ordered pairs routed on the full graph,
  optimal brute-force-checked in tests; (2) closing a leg excludes+names it and re-routes optimally,
  closing a cut-set yields explicit no-route; (3) flow/weather costs flip the route exactly when the
  cheaper-through-detour condition holds, planted case both directions; (4) route(a,a) empty cost 0,
  reversed routes mirror images with equal cost; (5) bench prints one JSON line with pairs routed,
  ms for all 90 pairs, excluded legs in the planted case; (6) full node suite + pytest pass, no edit
  outside FILES. Never edit `world_lab/src/feed/` or `world_lab/data/`; a contract need goes below
  as CONTRACT ASK. Copying Dijkstra's *canonical-orientation* idea is a method, not a contract
  change.
- **BEST:** No shortest-path code exists to extend (measured 2026-12-16 by two reader sweeps: no
  Dijkstra/A*/BFS/adjacency implementation anywhere in `world_lab/`; the only "shortest" is the
  camera piece's angular arc, `pieces/camera/camera.mjs:104`). So the planner is new, small, and
  rides the landed shapes instead of inventing a second graph: nodes and legs from
  `buildTerrain`'s `regions`/`roads` (`pieces/terrain/terrain.mjs:319-328` — undirected region
  pairs with `shared/jobs/quests` counts and `from/to` patch centres), leg length = the same
  `Math.hypot(to-from)` the terrain renderer (`terrain.mjs:412-414`) and roadflow's `road()`
  (`pieces/roadflow/roadflow.mjs:383-389`) already derive — the contract (`src/feed/contract.js`)
  carries no distance/cost field at all, so length is a labelled derivation, not feed data.
  Congestion reuses roadflow's landed count curve `pulseScaleForCount`
  (`roadflow.mjs:34` — 1, then 1+0.2*log2(count), capped 2); weather reuses the weather piece's
  per-region `load_pct` (`pieces/weather/weather.mjs:176-201`, mean of reporting machines, null =
  no reading, never 0). Algorithm: Dijkstra from the **lower-ranked endpoint to the higher**
  (rank = node order), tie-break (total cost, hops, lexicographic path by node rank in that
  canonical orientation), then reverse for output — this makes reversed routes exact mirror
  images with bit-equal cost, which source-first tie-breaking cannot guarantee. Brute-force
  exhaustive simple-path enumeration is the test oracle only, never the shipped search.
- **DATA:** Measured 2026-12-16 on the real snapshot (`world_lab/data/snapshot/world.json`,
  schema `b4l-world/1`, cut 12-15): 10 regions R1..R10 (`contract.js:13-25`), terrain at
  1200x800 seed 7 yields **18 roads** and **one connected component over all 10 regions**
  (R1-R4:7, R1-R5:30, R1-R10:17, R2-R10:4, R3-R4:1, R3-R10:3, R4-R5:1, R4-R7:5, R4-R8:26,
  R4-R9:3, R4-R10:13, R5-R6:1, R5-R8:8, R5-R10:4, R6-R10:3, R7-R10:8, R8-R10:81, R9-R10:3 shared
  rows) — so DONE-WHEN 1's "a route exists for every pair on the full graph" holds on the
  terrain graph itself, no invented edges needed; the layout's rect adjacency (17 shared-border
  pairs, also connected) is the documented fallback if a future snapshot's roads disconnect,
  and the planner's explicit no-route result is what covers that case honestly. Weather on the
  real snapshot: `weatherByRegion` returns only R7 (5 machines, load 54.52) — every other
  region is no-reading, so weather multipliers default to 1 everywhere except legs touching
  R7, which is exactly "where they exist". Freshness: library usage = the pinned versions in
  `world_lab/package.json` (node >=22, no new packages — the planner imports only
  `../terrain` and `../roadflow` logic plus node builtins, and prices weather from the
  weather piece's `load_pct` shape, which the tests import for real); the algorithm is proven math (Dijkstra,
  1959 — History, any age); no FAST subject (models/prices/APIs) is decided by this piece.
- **PLAN:** TDD, tests red first. (1) `route-planner.mjs`: `buildRouteGraph` (terrain shape or
  generic `{nodes, legs}` → validated normalised graph), `buildRouteGraphFromSnapshot`,
  `planRoute(graph, from, to, {closedLegs, flowByLeg, weatherByLeg})` → found/no-route result,
  `planAllRoutes`, `legIdFor`, `effectiveLegCost`, and the multiplier helpers
  `flowMultiplierForCount` / `flowMultipliersByLeg` / `weatherMultiplierForLoad` /
  `weatherMultipliersByLeg`. Stated cost model: effective = baseCost (length) × flow × weather.
  (2) Tests: independent exhaustive-DFS oracle over raw fixtures (never the planner's search);
  90-pair optimality + mirror + self-route on the real graph; planted threshold triangle
  (direct 10 vs detour 6+6: flip above ×1.2, tie at exactly ×1.2 → fewer hops wins) under flow,
  weather, both orders; closing/reroute/cut-set; validation refusals; purity. (3) `bench.mjs`:
  all 90 pairs timed + planted excluded-legs case, one JSON line, guards throw on a lying line.
  (4) README numbers from the measured bench line, GATES, commit.
- **DONE-10/10:** (1) 90/90 ordered pairs found on the real terrain graph and equal to the
  brute-force oracle's optimum (cost, hops, canonical path) — test + gate; (2) closing any leg
  of an optimal route names it in `excludedLegs`, excludes it, and re-routes at the new optimum;
  closing a cut-set (all legs incident to one region) yields `{status:'no-route', totalCost:null}`
  by result, never a throw — tests + gate; (3) planted triangle flips direct→detour iff effective
  direct cost > detour cost, checked below/at/above the ×1.2 threshold for flow and weather
  separately and in both orders; (4) route(a,a) = `{path:[a], legs:[], totalCost:0}` and every
  reversed pair mirrors with equal cost — tests + gate; (5) bench one JSON line
  `{"piece":"route-planner", pairs routed, ms for 90 pairs, planted excluded legs}` — gate;
  (6) `node --test "test/*.test.mjs"` and `python3 -m pytest -q` pass, zero files outside FILES,
  STUDY + measured numbers in this README.

## API

```js
import {
  buildRouteGraph,            // terrain {regions, roads} OR generic {nodes, legs} -> {nodes, legs}
  buildRouteGraphFromSnapshot,// (snapshot, terrainOptions) -> buildTerrain + buildRouteGraph
  planRoute,                  // (graph, fromId, toId, scenario?) -> one route result
  planAllRoutes,              // (graph, scenario?) -> 90 ordered-pair results (n*(n-1) in general)
  legIdFor,                   // (a, b, nodes) -> canonical "<lo>-<hi>" leg id by node rank
  effectiveLegCost,           // (leg, {flowMultiplier?, weatherMultiplier?}?) -> priced leg
  flowMultiplierForCount,     // merged crossings -> x[1,2] (roadflow's pulseScaleForCount curve)
  flowMultipliersByLeg,       // (graph, countsByLeg) -> {legId: multiplier} for every leg
  weatherMultiplierForLoad,   // load_pct 0-100 | null -> 1 + load/100  (null reading -> 1)
  weatherMultipliersByLeg,    // (graph, weatherByRegion(...)|Map|object) -> {legId: multiplier}
} from './route-planner.mjs';
```

- **Graph.** `buildRouteGraph` normalises either landed shape into `{nodes, legs}` with legs
  `{id, a, b, baseCost, length, shared, jobs, quests, kind, closed, flowMultiplier,
  weatherMultiplier}` — `a`/`b` canonicalised to rank order, `id` the canonical `<lo>-<hi>`
  unless the leg carries its own, legs sorted by (rank a, rank b). For a terrain road,
  `baseCost = length` = `hypot(to - from)` between patch centres and `shared/jobs/quests` are
  copied; for a generic leg, base cost falls back `baseCost -> cost -> length`. Inputs are
  never mutated; every call returns fresh objects. Duplicate nodes, duplicate pairs (either
  orientation), duplicate ids, self-loops, unknown endpoints, and non-positive/non-finite
  costs are refused by name (`route-planner: ...`). `buildRouteGraphFromSnapshot(snapshot,
  {width, height, seed})` pins the same terrain options the scene uses, so centres agree.
- **Cost model (the stated model every test checks).** Effective leg cost =
  `baseCost × flowMultiplier × weatherMultiplier`. Scenario multipliers (`flowByLeg`,
  `weatherByLeg` in `planRoute`) *replace* a leg's own multiplier for that query; they never
  stack on it. Helpers derive multipliers from landed shapes: flow reuses roadflow's
  `pulseScaleForCount` (1, then 1+0.2·log2(count), capped 2); weather is `1 + load/100` per
  region taken as the **worse endpoint** of the leg, with a no-reading region at ×1. On the
  real snapshot only R7 reports load (54.52), so exactly legs `R4-R7` and `R7-R10` price at
  ×1.5452… and the other 16 legs at ×1 — storm pricing only where weather exists.
- **Result.** `planRoute` returns a fresh
  `{status, from, to, path, legs, totalCost, hops, excludedLegs, reason}`:
  `status: 'found'` with `path` from `from` to `to`, `legs` the travel-direction records
  `{id, from, to, a, b, baseCost, flowMultiplier, weatherMultiplier, cost}` along it,
  `totalCost` summed in canonical lo→hi order (so a reversed route is bit-equal), and
  `reason: null`; or `status: 'no-route'` with `path: [], legs: [], totalCost: null, hops: 0,
  reason: 'disconnected'` — an explicit result, never a throw, never a partial route.
  `route(a, a)` is found with `path: [a], legs: [], totalCost: 0, hops: 0` even for an
  isolated node. Tie-break, in order: lower total cost, fewer hops, lexicographically smaller
  canonical path by node rank. Search is Dijkstra from the lower-ranked endpoint (reversed
  for output), which is what makes mirrors exact.
- **Closures.** `scenario.closedLegs` accepts a leg id, an `[a, b]` pair, `{id}`, `{a, b}` or
  `{from, to}` entries (any orientation; a bare string is one entry; a Set works), plus legs
  built with `closed: true`. Closed legs leave the graph before the search and are **named**
  in every result's `excludedLegs` (canonical order), found or no-route. An entry naming no
  leg is refused by name, as are unknown nodes and unknown multiplier keys — a typo must never
  silently route over a closed road or price it empty.
- **Refusals vs results.** Throws (`TypeError` for malformed values, `RangeError` for unknown
  ids, both prefixed `route-planner:`) are for *input* errors only: unknown node/leg/region,
  duplicate node/pair/id, self-loop, zero/negative/NaN/Infinity cost or multiplier, load
  outside 0–100. Disconnection — including a closed cut-set and an isolated node — is a
  `no-route` result. Worked examples on the real graph: `R8->R10` direct at cost 924.4 (1 hop,
  the distance beats every detour despite its 81 shared rows — shared counts rows, not price);
  `R2->R3` via `R10` at 1007.1; longest shortest route is 3 hops (`R3->R6` via `R4 > R5`).

## Bench measured

Measured 2026-12-16, `cd world_lab && node pieces/route-planner/bench.mjs` (one timed
`planAllRoutes` batch over the real snapshot graph, terrain build excluded from the timer;
repeat runs read 13–24 ms):

```
{"piece":"route-planner","nodes":10,"legs":18,"pairs_total":90,"pairs_routed":90,"ms_90_pairs":21.32,"longest_hops":3,"planted_excluded_legs":["A-B"],"planted_route":["A","C","B"],"planted_total_cost":12}
```

90/90 pairs routed, longest optimal route 3 hops, and the planted triangle prices its closed
direct leg out (`planted_excluded_legs` is `["A-B"]`, route `A-C-B` at 12). The bench guards
throw before printing if any of that stops holding, so a printed line is never a lie.

## Tests

`world_lab/test/route-planner.test.mjs` (22 tests, `node --test test/route-planner.test.mjs`):

- **DONE 1:** all 90 ordered pairs found on the real 18-leg graph; every pair equal to an
  independent exhaustive-DFS oracle (cost, hops, canonical path and legs) — plus 12 seeded
  random 7-node graphs with flow multipliers checked against the same oracle, so optimality
  is not a property of one fixture.
- **DONE 4:** `route(a,a)` empty at cost 0 for every region (and for an isolated node);
  every reversed pair mirrors path and legs with bit-equal cost.
- **DONE 2:** closing each leg of an optimal route names it in `excludedLegs`, excludes it,
  never improves the optimum, and matches the oracle under the closure; closing R2's only
  road (its one-leg cut-set) yields the explicit no-route result without throwing, while
  routes not touching R2 are unaffected; pairs closed by id, reversed pair, or `{from,to}`
  all resolve to the same named leg.
- **DONE 3:** planted triangle (direct 10 vs detour 6+6) stays direct below ×1.2, ties to
  direct (fewer hops) at exactly ×1.2, and flips to the detour above — for flow and weather
  separately, in both orders; congesting the detour flips it back; the derived helpers
  (`flowMultiplierForCount(16) = 1.8`, load 100% = ×2) drive the same thresholds; a real
  weather scenario (only R7 loaded) stays oracle-optimal under closure.
- **Builders/validation/purity:** terrain pricing equals centre-distance hypot with
  `shared/jobs/quests` carried (including the region-centre fallback when a road carries no
  `from`/`to`); snapshot builder equals terrain+builder; generic legs
  normalise (`cost` alias, canonical orientation/ids); unknown nodes/legs/regions, bad
  costs/multipliers, duplicates, self-loops refused by name; deep-frozen inputs unmutated
  and results fresh; every documented input form (bare-string/Set/`{id}` closures, Map
  multipliers and counts, Map/object weather) exercised; the README's example routes
  (`R8->R10` 924.4, `R2->R3` 1007.1, `R3->R6` 3 hops) and the R7 load (54.52) pinned by
  assertion so the numbers cannot go stale silently.

## CONTRACT ASK

None. This piece needs no feed change: regions/roads come from the landed terrain piece,
flow counts and region loads are caller-supplied scenario inputs (the shapes already landed
in roadflow/weather), and closures are a query-time exclusion, not stored state. Two honest
notes for the engine, neither blocking: (1) if a future snapshot's terrain roads disconnect
some region, this planner says so (`no-route`) rather than inventing edges — falling back to
the layout's rect adjacency would be an engine decision recorded here, not smuggled in;
(2) if the Suite later wants closures or leg prices to persist across sessions, those belong
in the planner's caller (or a future CONTRACT ASK for a legs/closures collection), not in a
feed guess.
