# W-world-g28: single ask detail card, privacy-capped

## INTENT

The lead (engine) is building its own WORLD: a strategy game in which it leads every system of this fleet - the map is
the systems (10 regions), agents are units, board rows are quests, faults are fires, the measures are the score, and every
move is a real command (plan: world_lab/README.md and the contract in world_lab/src/feed/contract.js). The world is built
as small PIECES here in world_lab/, each tested and benchmarked on the REAL snapshot (world_lab/data/snapshot/world.json:
77 agents, 239 jobs, 76 meters, 5 machines, 100 open rows, cut from the live system 12-15), then a desktop seat ports the
best piece into the B4L Suite (Tauri 2 + Svelte 5.57 + Vite 7 + three.js 0.186), where the admin sees it. Wave 2 runner
wave (brief: engine/current/plan/world-wave2-brief.md) and this next wave (engine charter 12-16: keep the runner queue
AHEAD of the seats; every piece builds on the pieces already in world_lab, never a redo). PRIVACY (wave-2 brief, hard):
an ask's text is never shown beyond 80 chars and never quoted in full; account ids, names, fund figures in $ and emails
never appear in any output, test fixture or README.

This row's piece: the single ask detail card (G-28): one admin ask expanded - age at a pinned read time, state, owner
where the shape carries one, its linked row/quest where the shape names one, and at most 80 chars of its text, truncated
with the truncation counted. Built on the asks-lane shape (G-15 if landed when you start; else the live asks input shape
directly - read it first). Planted private strings (long text, fake money figures, email-shaped strings) in the fixture
must never survive into any card field (tested, red-first).
Build it whole: tests for every rule below, a bench that prints its number, and a README.md in the piece folder that says
what it does, its API and its measured numbers. FULL POWER (the wave-2 brief): send reader sub-agents before you build
and a checker + reviewer after; a READY with fewer than 2 sub-agent calls is held by the READY door. Every improvement
you see is welcome inside the piece. Use only the packages in world_lab/package.json (the Suite's exact versions); add none.

## OPEN ROWS

The G-01..G-12 wave-2 rows (engine-filed board rows on git1..git12) each own one other piece folder under
world_lab/pieces/; no other open row writes this piece's folders (see FILES). Do not edit world_lab/src/feed/ or
world_lab/data/ (engine's contract and snapshot): a contract change you need goes in your piece README under "CONTRACT ASK".

## DONE WHEN

1. no card field ever exceeds 80 chars of ask text, and planted private strings ($ figures, email shapes, long text) appear in NO output field (asserted in tests over the whole card JSON).
2. age/state/owner/linked-row reconcile with the fixture exactly; a missing link reads 'no reader yet', counted.
3. an ask with a missing/unparseable timestamp is counted undated, never aged 0.
4. truncation is explicit: a truncated card carries truncated=true and the original length bucket, never the full text.
5. `node pieces/ask-card/bench.mjs` (run in world_lab/) prints one JSON line {"piece": "ask-card", ...} with: asks carded, truncated count, undated count, ms to build all cards.
6. `cd world_lab && npm ci --ignore-scripts && node --test "test/*.test.mjs"` passes, and `python3 -m pytest -q` passes with no edit outside FILES.

## FILES

- world_lab/pieces/ask-card/
- world_lab/test/ask-card.test.mjs

## CHECK

`cd world_lab && npm ci --ignore-scripts && node --test "test/*.test.mjs" && node pieces/ask-card/bench.mjs`
