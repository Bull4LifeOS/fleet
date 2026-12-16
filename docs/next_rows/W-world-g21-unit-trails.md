# W-world-g21: unit trails from replay deltas

## INTENT

The lead (engine) is building its own WORLD: a strategy game in which it leads every system of this fleet - the map is
the systems (10 regions), agents are units, board rows are quests, faults are fires, the measures are the score, and every
move is a real command (plan: world_lab/README.md and the contract in world_lab/src/feed/contract.js). The world is built
as small PIECES here in world_lab/, each tested and benchmarked on the REAL snapshot (world_lab/data/snapshot/world.json:
77 agents, 239 jobs, 76 meters, 5 machines, 100 open rows, cut from the live system 12-15), then a desktop seat ports the
best piece into the B4L Suite (Tauri 2 + Svelte 5.57 + Vite 7 + three.js 0.186), where the admin sees it. Wave 2 runner
wave (brief: engine/current/plan/world-wave2-brief.md) and this next wave (engine charter 12-16: keep the runner queue
AHEAD of the seats; every piece builds on the pieces already in world_lab, never a redo). P1 decisions are FIXED (render
on change, 0 frames at rest, one journal for replay).

This row's piece: unit trails (G-21): each unit's recent path across regions read from the landed replay journal's
deltas (region-change events per unit id), drawn as a fading trail in the scene model - as pure data (ordered points +
ages) the scene can render; the piece owns the trail computation, not the renderer. A unit with no journal history has
an empty trail, counted. Extend the landed replay/units shapes; never edit their folders or break their APIs/tests.
Build it whole: tests for every rule below, a bench that prints its number, and a README.md in the piece folder that says
what it does, its API and its measured numbers. FULL POWER (the wave-2 brief): send reader sub-agents before you build
and a checker + reviewer after; a READY with fewer than 2 sub-agent calls is held by the READY door. Every improvement
you see is welcome inside the piece. Use only the packages in world_lab/package.json (the Suite's exact versions); add none.

## OPEN ROWS

The G-01..G-12 wave-2 rows (engine-filed board rows on git1..git12) each own one other piece folder under
world_lab/pieces/; no other open row writes this piece's folders (see FILES). Do not edit world_lab/src/feed/ or
world_lab/data/ (engine's contract and snapshot): a contract change you need goes in your piece README under "CONTRACT ASK".

## DONE WHEN

1. each unit's trail is its region-change events from the journal in seq order (fake journal fixture), ending at its current region; other units' events never leak in.
2. trail length is capped at the stated maximum (oldest dropped, counted); aging/fading values are pure functions of event age at a pinned read time.
3. a unit with no history yields an empty trail and increments the no-history count (printed by the bench).
4. applying one new delta extends only that unit's trail (check the changed trails), and a no-change delta changes none.
5. `node pieces/unit-trails/bench.mjs` (run in world_lab/) prints one JSON line {"piece": "unit-trails", ...} with: units trailed, total points, no-history count, ms to build all trails from a scripted journal.
6. `cd world_lab && npm ci --ignore-scripts && node --test "test/*.test.mjs"` passes, and `python3 -m pytest -q` passes with no edit outside FILES.

## FILES

- world_lab/pieces/unit-trails/
- world_lab/test/unit-trails.test.mjs

## CHECK

`cd world_lab && npm ci --ignore-scripts && node --test "test/*.test.mjs" && node pieces/unit-trails/bench.mjs`
