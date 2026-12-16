# W-world-g15: asks lane for HQ, open admin asks by age

## INTENT

The lead (engine) is building its own WORLD: a strategy game in which it leads every system of this fleet - the map is
the systems (10 regions), agents are units, board rows are quests, faults are fires, the measures are the score, and every
move is a real command (plan: world_lab/README.md and the contract in world_lab/src/feed/contract.js). The world is built
as small PIECES here in world_lab/, each tested and benchmarked on the REAL snapshot (world_lab/data/snapshot/world.json:
77 agents, 239 jobs, 76 meters, 5 machines, 100 open rows, cut from the live system 12-15), then a desktop seat ports the
best piece into the B4L Suite (Tauri 2 + Svelte 5.57 + Vite 7 + three.js 0.186), where the admin sees it. Wave 2 runner
wave (brief: engine/current/plan/world-wave2-brief.md) and this next wave (engine charter 12-16: keep the runner queue
AHEAD of the seats; every piece builds on the pieces already in world_lab, never a redo). PRIVACY: an ask's text is never
shown beyond 80 chars and never quoted in full; account ids, names and fund figures never appear (wave-2 brief rule).

This row's piece: the asks lane for HQ (G-15): the admin's open asks as a lane feeding HQ - each ask with age, state
(open/answered/closed as the input shape carries it), owner where the shape has one, and the count + oldest-age summary
HQ shows. Built on the landed hud/feed shapes (the hud piece already formats numbers with source + age; reuse its shape,
never edit its folder). A fixture copies the shape of the live asks input - read it first, invent no fields.
Build it whole: tests for every rule below, a bench that prints its number, and a README.md in the piece folder that says
what it does, its API and its measured numbers. FULL POWER (the wave-2 brief): send reader sub-agents before you build
and a checker + reviewer after; a READY with fewer than 2 sub-agent calls is held by the READY door. Every improvement
you see is welcome inside the piece. Use only the packages in world_lab/package.json (the Suite's exact versions); add none.

## OPEN ROWS

The G-01..G-12 wave-2 rows (engine-filed board rows on git1..git12) each own one other piece folder under
world_lab/pieces/; no other open row writes this piece's folders (see FILES). Do not edit world_lab/src/feed/ or
world_lab/data/ (engine's contract and snapshot): a contract change you need goes in your piece README under "CONTRACT ASK".

## DONE WHEN

1. every open ask in the fixture appears in the lane exactly once, ordered oldest first, with age computed from its timestamp at a pinned read time.
2. no ask text exceeds 80 chars in any output and no ask text is ever emitted in full (planted long/private strings in the fixture prove the truncation + redaction).
3. the summary (open count, oldest age, answered-today count where the shape carries it) reconciles with the fixture counts exactly.
4. an ask with a missing/unparseable timestamp is counted as undated, never aged 0 or thrown on.
5. `node pieces/asks-lane/bench.mjs` (run in world_lab/) prints one JSON line {"piece": "asks-lane", ...} with: asks in, open count, undated count, ms to build the lane.
6. `cd world_lab && npm ci --ignore-scripts && node --test "test/*.test.mjs"` passes, and `python3 -m pytest -q` passes with no edit outside FILES.

## FILES

- world_lab/pieces/asks-lane/
- world_lab/test/asks-lane.test.mjs

## CHECK

`cd world_lab && npm ci --ignore-scripts && node --test "test/*.test.mjs" && node pieces/asks-lane/bench.mjs`
