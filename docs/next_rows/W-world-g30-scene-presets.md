# W-world-g30: saved scene presets, camera and layers as data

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

This row's piece: scene presets (G-30): named, shareable bookmarks of (camera state per the landed camera piece's
grammar, visible layers, label budget view, scrub position where borrowed from replay) as pure data: save/apply/list/
delete over an in-memory store with a serialisable form. Applying a preset is one camera/layer set (no animation loop
of its own; the camera piece's transition rules govern movement). Invalid preset data (unknown region, out-of-bounds
zoom, unknown layer) is refused with the field named, never clamped silently.
Build it whole: tests for every rule below, a bench that prints its number, and a README.md in the piece folder that says
what it does, its API and its measured numbers. FULL POWER (the wave-2 brief): send reader sub-agents before you build
and a checker + reviewer after; a READY with fewer than 2 sub-agent calls is held by the READY door. Every improvement
you see is welcome inside the piece. Use only the packages in world_lab/package.json (the Suite's exact versions); add none.

## OPEN ROWS

The G-01..G-12 wave-2 rows (engine-filed board rows on git1..git12) each own one other piece folder under
world_lab/pieces/; no other open row writes this piece's folders (see FILES). Do not edit world_lab/src/feed/ or
world_lab/data/ (engine's contract and snapshot): a contract change you need goes in your piece README under "CONTRACT ASK".

## DONE WHEN

1. save->apply round-trips exactly (camera + layers + scrub position identical after serialise/deserialise, tested on planted presets).
2. every invalid-field plant (unknown region, zoom out of bounds, unknown layer, malformed scrub) is refused with the field named; nothing partially applies.
3. applying a preset to a different camera state lands exactly on the preset state (no drift, no NaN) via the camera piece's apply path.
4. delete removes exactly that preset; listing is sorted by name; duplicate-name save overwrites atomically or refuses (state your rule, test it).
5. `node pieces/scene-presets/bench.mjs` (run in world_lab/) prints one JSON line {"piece": "scene-presets", ...} with: presets stored, ms per save/apply cycle, invalid plants refused.
6. `cd world_lab && npm ci --ignore-scripts && node --test "test/*.test.mjs"` passes, and `python3 -m pytest -q` passes with no edit outside FILES.

## FILES

- world_lab/pieces/scene-presets/
- world_lab/test/scene-presets.test.mjs

## CHECK

`cd world_lab && npm ci --ignore-scripts && node --test "test/*.test.mjs" && node pieces/scene-presets/bench.mjs`
