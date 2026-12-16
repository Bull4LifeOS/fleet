# W-world-g31: alert bands over readings, warn and critical crossings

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
picking, quests, replay, rest, units - import them, never edit another piece's folder. REAL DATA ONLY: every reading
names its source and its age; thresholds are stated data, never hidden constants in code paths.

This row's piece: alert bands (G-31): configurable warn/critical bands over the world's readings (machine load, seat
silence age, fire age/size, open-quest age where the shapes carry them): each reading classified ok/warn/critical/
no-reader, crossings counted (enter warn, enter critical, recover), current breach list oldest-first. Band definitions
are plain data (field, warn-at, crit-at, direction) validated at load: inverted or equal bands are refused with the
field named. Pure functions over reading inputs; a delta reclassifies only the changed readings.
Build it whole: tests for every rule below, a bench that prints its number, and a README.md in the piece folder that says
what it does, its API and its measured numbers. FULL POWER (the wave-2 brief): send reader sub-agents before you build
and a checker + reviewer after; a READY with fewer than 2 sub-agent calls is held by the READY door. Every improvement
you see is welcome inside the piece. Use only the packages in world_lab/package.json (the Suite's exact versions); add none.

## OPEN ROWS

The G-01..G-12 wave-2 rows (engine-filed board rows on git1..git12) each own one other piece folder under
world_lab/pieces/; no other open row writes this piece's folders (see FILES). Do not edit world_lab/src/feed/ or
world_lab/data/ (engine's contract and snapshot): a contract change you need goes in your piece README under "CONTRACT ASK".

## DONE WHEN

1. every reading classifies exactly (boundary values tested both sides of warn-at and crit-at, both directions).
2. crossings are counted exactly (ok->warn, warn->crit, crit->ok recoveries) over a planted sequence; staying in-band counts no crossing.
3. inverted/equal band definitions and unknown fields are refused at load with the field named; a refused band set applies nothing.
4. a reading with no value classifies no-reader and is counted, never ok-by-default.
5. `node pieces/alert-bands/bench.mjs` (run in world_lab/) prints one JSON line {"piece": "alert-bands", ...} with: readings classified, crossings by kind, no-reader count, ms per 1,000 readings.
6. `cd world_lab && npm ci --ignore-scripts && node --test "test/*.test.mjs"` passes, and `python3 -m pytest -q` passes with no edit outside FILES.

## FILES

- world_lab/pieces/alert-bands/
- world_lab/test/alert-bands.test.mjs

## CHECK

`cd world_lab && npm ci --ignore-scripts && node --test "test/*.test.mjs" && node pieces/alert-bands/bench.mjs`
