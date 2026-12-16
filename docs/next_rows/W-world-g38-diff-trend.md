# W-world-g38: diff trend over successive snapshots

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

This row's piece: the diff trend (G-38): fold the landed snapshot-diff piece's per-step diffs over a SEQUENCE of
snapshots into a trend: per-kind net change, peak/trough, and direction (rising/falling/flat by your stated rule) per
counted kind (units alive, open quests, open fires). Builds ON the landed snapshot-diff output shape (import it; never
edit its folder). A gap in the sequence (missing snapshot) breaks the trend segment - counted, never interpolated.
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

1. net change per kind over a planted sequence equals last-minus-first exactly; peaks/troughs match hand-computed values.
2. direction follows the stated rule at boundaries (flat when net 0, tested) and never flips on a single-step wobble the rule excludes.
3. a missing snapshot in the sequence splits segments (counted) and no trend spans the gap.
4. per-step diffs fed in must reconcile: sum of step nets = overall net per kind (asserted in tests on planted data).
5. `node pieces/diff-trend/bench.mjs` (run in world_lab/) prints one JSON line {"piece": "diff-trend", ...} with: snapshots folded, kinds trended, gaps counted, ms for a 1,000-snapshot sequence.
6. `cd world_lab && npm ci --ignore-scripts && node --test "test/*.test.mjs"` passes, and `python3 -m pytest -q` passes with no edit outside FILES.

## FILES

- world_lab/pieces/diff-trend/
- world_lab/test/diff-trend.test.mjs

## CHECK

`cd world_lab && npm ci --ignore-scripts && node --test "test/*.test.mjs" && node pieces/diff-trend/bench.mjs`
