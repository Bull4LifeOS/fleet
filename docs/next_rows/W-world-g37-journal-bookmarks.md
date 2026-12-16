# W-world-g37: named bookmarks over the replay journal

## INTENT

The lead (engine) is building its own WORLD: a strategy game in which it leads every system of this fleet - the map is
the systems (10 regions), agents are units, board rows are quests, faults are fires, the measures are the score, and every
move is a real command (plan: world_lab/README.md and the contract in world_lab/src/feed/contract.js). The world is built
as small PIECES here in world_lab/, each tested and benchmarked on the REAL snapshot (world_lab/data/snapshot/world.json:
77 agents, 239 jobs, 76 meters, 5 machines, 100 open rows, cut from the live system 12-15), then a desktop seat ports the
best piece into the B4L Suite (Tauri 2 + Svelte 5.57 + Vite 7 + three.js 0.186), where the admin sees it. Wave 2 runner
wave (brief: engine/current/plan/world-wave2-brief.md) and this next wave (engine charter 12-16: keep the runner queue
AHEAD of the seats; every piece builds on the pieces already in world_lab, never a redo). P1 decision 8 (one journal
for replay) is FIXED.

This row's piece: named journal bookmarks (G-37): named seq/time marks over the landed replay journal (extend it -
never replace its API or break its tests): add/list/goto/delete bookmarks, with goto seeking via the replay piece's
at(seq)/seek(t); a bookmark whose seq has been trimmed reports 'trimmed' with the oldest retained seq, never a silent
wrong seek. Bookmarks serialise as plain data (name, seq, time, note<=80 chars counted).
Build it whole: tests for every rule below, a bench that prints its number, and a README.md in the piece folder that says
what it does, its API and its measured numbers. FULL POWER (the wave-2 brief): send reader sub-agents before you build
and a checker + reviewer after; a READY with fewer than 2 sub-agent calls is held by the READY door. Every improvement
you see is wanted inside the row when it serves the row's goal, finished and tested like the rest, or filed as its own
row or a note on the row when it does not. Use only the packages in world_lab/package.json (the Suite's exact versions);
add none.

## OPEN ROWS

The G-01..G-32 rows each own one other piece folder under world_lab/pieces/; the landed wave-1 replay piece
(world_lab/pieces/replay/) is yours to EXTEND here, never to break: its API and tests keep passing. No other open row
writes this piece's folders (see FILES). Do not edit world_lab/src/feed/ or world_lab/data/ (engine's contract and
snapshot): a contract change you need goes in your piece README under "CONTRACT ASK".

## DONE WHEN

1. goto(bookmark) seeks exactly to its seq on a fake journal (head/middle/oldest tested); after trim past it, goto reports 'trimmed' + oldest retained seq and seeks nowhere.
2. duplicate-name add follows the stated rule (overwrite or refuse - your README states it, tests pin it); list is seq-sorted.
3. serialise->parse round-trips all bookmarks exactly; a note over 80 chars is refused or truncated-counted per your stated rule (tested).
4. a bookmark at a seq that never existed (future seq) is refused with the valid range named.
5. `node pieces/journal-bookmarks/bench.mjs` (run in world_lab/) prints one JSON line {"piece": "journal-bookmarks", ...} with: bookmarks, gotos, trimmed hits, ms per 1,000 operations.
6. `cd world_lab && npm ci --ignore-scripts && node --test "test/*.test.mjs"` passes, and `python3 -m pytest -q` passes with no edit outside FILES.

## FILES

- world_lab/pieces/journal-bookmarks/
- world_lab/test/journal-bookmarks.test.mjs

## CHECK

`cd world_lab && npm ci --ignore-scripts && node --test "test/*.test.mjs" && node pieces/journal-bookmarks/bench.mjs`
