# W-world-g13: sound-free notification layer for world events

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
replay, rest, units - import them, never edit another piece's folder.

This row's piece: a sound-free notification layer (G-13): world events (fire opened/cleared, quest landed, region
changed, ask answered) become visual notifications only - a stacking notice model with severity, source + age on every
notice, dedupe of repeats, expiry by age, and a hard cap on visible notices (state your cap; overflow is counted, never
silently dropped). No audio API, no timers that redraw without a change: notices appear/expire on events only. Built on
the landed feed/fires/hud shapes.
Build it whole: tests for every rule below, a bench that prints its number, and a README.md in the piece folder that says
what it does, its API and its measured numbers. FULL POWER (the wave-2 brief): send reader sub-agents before you build
and a checker + reviewer after; a READY with fewer than 2 sub-agent calls is held by the READY door. Every improvement
you see is welcome inside the piece. Use only the packages in world_lab/package.json (the Suite's exact versions); add none.

## OPEN ROWS

The G-01..G-12 wave-2 rows (engine-filed board rows on git1..git12) each own one other piece folder under
world_lab/pieces/; no other open row writes this piece's folders (see FILES). Do not edit world_lab/src/feed/ or
world_lab/data/ (engine's contract and snapshot): a contract change you need goes in your piece README under "CONTRACT ASK".

## DONE WHEN

1. each event kind (fire opened/cleared, quest landed, region changed) produces exactly one notice with source + age named; unknown kinds are counted, never crashed on.
2. a repeat of the same event while its notice is visible dedupes (one notice, refreshed age), never stacks duplicates.
3. visible notices never exceed the stated cap; overflow drops the LOWEST severity oldest first and the bench prints the dropped count.
4. expired notices leave without any timer redraw (event-driven expiry on the next event/clock read, tested with fake time).
5. `node pieces/notifications/bench.mjs` (run in world_lab/) prints one JSON line {"piece": "notifications", ...} with: events in, notices shown, deduped, dropped-overflow, ms per 1,000 events.
6. `cd world_lab && npm ci --ignore-scripts && node --test "test/*.test.mjs"` passes, and `python3 -m pytest -q` passes with no edit outside FILES.

## FILES

- world_lab/pieces/notifications/
- world_lab/test/notifications.test.mjs

## CHECK

`cd world_lab && npm ci --ignore-scripts && node --test "test/*.test.mjs" && node pieces/notifications/bench.mjs`
