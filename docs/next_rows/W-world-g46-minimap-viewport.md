# W-world-g46: minimap viewport sync from camera presets

## INTENT

The lead (engine) is building its own WORLD: a strategy game in which it leads every system of this fleet - the map is
the systems (10 regions), agents are units, board rows are quests, faults are fires, the measures are the score, and every
move is a real command (plan: world_lab/README.md and the contract in world_lab/src/feed/contract.js). The world is built
as small PIECES here in world_lab/, each tested and benchmarked on the REAL snapshot (world_lab/data/snapshot/world.json:
77 agents, 239 jobs, 76 meters, 5 machines, 100 open rows, cut from the live system 12-15), then a desktop seat ports the
best piece into the B4L Suite (Tauri 2 + Svelte 5.57 + Vite 7 + three.js 0.186), where the admin sees it. Wave 2 runner
wave (brief: engine/current/plan/world-wave2-brief.md) and the queue-ahead waves (engine charter 12-16: keep the runner
queue AHEAD of the seats, two rows per seat; every piece builds on the pieces already in world_lab, never a redo). Landed
base: 53 pieces incl. minimap(g11), scene-presets(g30), camera(g07), drilldown(g10), camera-tour(g40 if landed when you
start), layout - import them, never edit another piece's folder.

This row's piece: minimap viewport sync (G-46): the minimap's viewport rectangle derived from a saved preset's camera
(the landed scene-presets piece's camera shape - read it on main, build on it, never edit its folder): preset -> minimap
rect (pure projection), rect -> nearest preset whose rect matches within stated tolerance (for click-to-jump in the
minimap). Deterministic, clamped to the scene bounds, no renderer needed for tests.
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

1. preset camera -> minimap rect matches the landed minimap piece's own projection for the same camera (cross-checked in tests against its exported math or a stated re-derivation).
2. rect -> nearest preset returns the preset whose rect is within the stated tolerance; outside all tolerances returns null + the nearest distance, never a guessed preset.
3. rects clamp to scene bounds under extreme cameras (planted extremes, no NaN, no negative sizes).
4. round-trip preset->rect->preset is identity for planted presets (within tolerance).
5. `node pieces/minimap-viewport/bench.mjs` (run in world_lab/) prints one JSON line {"piece": "minimap-viewport", ...} with: presets projected, nearest lookups, ms per 1,000 projections.
6. `cd world_lab && npm ci --ignore-scripts && node --test "test/*.test.mjs"` passes, and `python3 -m pytest -q` passes with no edit outside FILES.

## FILES

- world_lab/pieces/minimap-viewport/
- world_lab/test/minimap-viewport.test.mjs

## CHECK

`cd world_lab && npm ci --ignore-scripts && node --test "test/*.test.mjs" && node pieces/minimap-viewport/bench.mjs`
