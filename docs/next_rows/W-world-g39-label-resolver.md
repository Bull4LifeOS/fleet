# W-world-g39: label collision resolver for the budget's visible set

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
world-summary(g32), picking, quests, replay, rest, units - import them, never edit another piece's folder.

This row's piece: the label collision resolver (G-39): given the landed label-budget piece's visible candidate set
(builds ON its output shape; never edit its folder), nudge label anchor offsets so no two visible labels overlap
(axis-aligned boxes you define), within a stated maximum nudge distance; labels that cannot be placed within budget
(drop by the budget piece's priority rule) are reported dropped-by-collision, counted. Deterministic: same input, same
placement. Pure geometry, node-tested without a renderer.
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

1. resolver output boxes are pairwise non-overlapping (asserted over planted sets incl. full-cluster and chain cases).
2. every placed label is within the stated max nudge from its anchor; labels beyond it are dropped-by-collision (counted, named by id).
3. dropping follows the budget piece's priority (lowest priority dropped first); a planted priority inversion proves it.
4. same input twice -> identical placement (deterministic, tested); removing one label never moves already-placed higher-priority labels.
5. `node pieces/label-resolver/bench.mjs` (run in world_lab/) prints one JSON line {"piece": "label-resolver", ...} with: labels in, placed, dropped-by-collision, ms to resolve the max-budget set (40) x100.
6. `cd world_lab && npm ci --ignore-scripts && node --test "test/*.test.mjs"` passes, and `python3 -m pytest -q` passes with no edit outside FILES.

## FILES

- world_lab/pieces/label-resolver/
- world_lab/test/label-resolver.test.mjs

## CHECK

`cd world_lab && npm ci --ignore-scripts && node --test "test/*.test.mjs" && node pieces/label-resolver/bench.mjs`
