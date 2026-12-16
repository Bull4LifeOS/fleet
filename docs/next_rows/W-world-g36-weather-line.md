# W-world-g36: one-line weather per region from machines and load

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
notifications(g13), seat-card(g14), asks-lane(g15), daylight(g16), perf-hud(g17), region-scoreboard(g18), fire-card(g19),
quest-card(g20), unit-trails(g21), route-planner(g22), region-compare(g23), snapshot-diff(g24), evidence-lane(g25),
seat-health(g26), machine-cards(g27), ask-card(g28), journal-export(g29), scene-presets(g30), alert-bands(g31),
world-summary(g32), picking, quests, replay, rest, units - import them, never edit another piece's folder. REAL DATA
ONLY: every number names its source and its age.

This row's piece: the per-region weather line (G-36): ONE bounded text line per region summarising its weather (the
landed weather piece's per-region load/heat + machine count + gap count) for HUD/label use, built from the weather
piece's output shape (import it; never edit its folder) - same input, same line (pinned read time), length bounded by
the stated template, missing weather renders the gap marker counted in the breakdown.
Build it whole: tests for every rule below, a bench that prints its number, and a README.md in the piece folder that says
what it does, its API and its measured numbers. FULL POWER (the wave-2 brief): send reader sub-agents before you build
and a checker + reviewer after; a READY with fewer than 2 sub-agent calls is held by the READY door. Every improvement
you see is wanted inside the row when it serves the row's goal, finished and tested like the rest, or filed as its own
row or a note on the row when it does not. Use only the packages in world_lab/package.json (the Suite's exact versions);
add none.

## OPEN ROWS

The G-01..G-32 rows each own one other piece folder under world_lab/pieces/; no other open row writes this piece's
folders (see FILES). Do not edit world_lab/src/feed/ or world_lab/data/ (engine's contract and snapshot): a contract
change you need goes in your piece README under "CONTRACT ASK".

## DONE WHEN

1. the line for each region contains exactly the stated slots, reconciling with the weather breakdown (load/heat/machines/gaps) asserted in tests.
2. a region with missing weather renders the gap marker in its slot and increments the gap count; removing one region's input flips only its line.
3. the line is deterministic at a pinned read time and length-bounded (asserted max length across planted extremes).
4. ages in the line compute from the weather input timestamps; undated weather is counted, never shown as fresh.
5. `node pieces/weather-line/bench.mjs` (run in world_lab/) prints one JSON line {"piece": "weather-line", ...} with: regions lined, gaps counted, ms to build all 10 lines from the snapshot.
6. `cd world_lab && npm ci --ignore-scripts && node --test "test/*.test.mjs"` passes, and `python3 -m pytest -q` passes with no edit outside FILES.

## FILES

- world_lab/pieces/weather-line/
- world_lab/test/weather-line.test.mjs

## CHECK

`cd world_lab && npm ci --ignore-scripts && node --test "test/*.test.mjs" && node pieces/weather-line/bench.mjs`
