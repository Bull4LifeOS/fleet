# W-world-g14: seat detail card per unit

## INTENT

The lead (engine) is building its own WORLD: a strategy game in which it leads every system of this fleet - the map is
the systems (10 regions), agents are units, board rows are quests, faults are fires, the measures are the score, and every
move is a real command (plan: world_lab/README.md and the contract in world_lab/src/feed/contract.js). The world is built
as small PIECES here in world_lab/, each tested and benchmarked on the REAL snapshot (world_lab/data/snapshot/world.json:
77 agents, 239 jobs, 76 meters, 5 machines, 100 open rows, cut from the live system 12-15), then a desktop seat ports the
best piece into the B4L Suite (Tauri 2 + Svelte 5.57 + Vite 7 + three.js 0.186), where the admin sees it. Wave 2 runner
wave (brief: engine/current/plan/world-wave2-brief.md) and this next wave (engine charter 12-16: keep the runner queue
AHEAD of the seats; every piece builds on the pieces already in world_lab, never a redo). Landed base: feed, feed-client,
fires, hud, inventory-r1..r10, layout, moves, terrain(g01), scene(g02), fire-fx(g03), weather(g04), roads-flow(g05),
labels(g06), camera(g07), scrub(g08), move-panel(g09), drilldown(g10), minimap(g11), coverage(g12), picking, quests,
replay, rest, units - import them, never edit another piece's folder. REAL DATA ONLY: every number names its source (the
hub rel or the tool) and its age; a fixture copies the shape of the live file, never invented fields; no account ids,
names, fund figures.

This row's piece: a seat detail card per unit (G-14): given a unit (agent) from the landed units/feed shapes, the card
view-model shows exactly what the snapshot/live-shaped input carries - alive state, model + public rating, full_power,
current quest/row, sessions/child sessions where the shape has them - and marks every field the shape does NOT carry as
'no reader yet' (counted), never invented.
Build it whole: tests for every rule below, a bench that prints its number, and a README.md in the piece folder that says
what it does, its API and its measured numbers. FULL POWER (the wave-2 brief): send reader sub-agents before you build
and a checker + reviewer after; a READY with fewer than 2 sub-agent calls is held by the READY door. Every improvement
you see is welcome inside the piece. Use only the packages in world_lab/package.json (the Suite's exact versions); add none.

## OPEN ROWS

The G-01..G-12 wave-2 rows (engine-filed board rows on git1..git12) each own one other piece folder under
world_lab/pieces/; no other open row writes this piece's folders (see FILES). Do not edit world_lab/src/feed/ or
world_lab/data/ (engine's contract and snapshot): a contract change you need goes in your piece README under "CONTRACT ASK".

## DONE WHEN

1. for every unit in the snapshot fixture, the card carries each field the shape has (alive, model, rating, full_power, quest) with source + age, and every missing field reads 'no reader yet'.
2. the count of 'no reader yet' fields per card is printed by the bench and equals the fields the shape lacks (no hidden inventions).
3. an unknown unit id yields an explicit empty card (never another unit's data).
4. the card view-model is a pure function of its input (same input, same card, tested twice; mutating the input after the fact changes nothing).
5. `node pieces/seat-card/bench.mjs` (run in world_lab/) prints one JSON line {"piece": "seat-card", ...} with: units carded, fields per card, no-reader-yet total, ms to build all cards from the snapshot.
6. `cd world_lab && npm ci --ignore-scripts && node --test "test/*.test.mjs"` passes, and `python3 -m pytest -q` passes with no edit outside FILES.

## FILES

- world_lab/pieces/seat-card/
- world_lab/test/seat-card.test.mjs

## CHECK

`cd world_lab && npm ci --ignore-scripts && node --test "test/*.test.mjs" && node pieces/seat-card/bench.mjs`
