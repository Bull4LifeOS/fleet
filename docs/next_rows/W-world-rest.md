# W-world-rest: render only on change: 0 frames at rest and when hidden

## INTENT

The lead (engine) is building its own WORLD: a strategy game in which it leads every system of this fleet - the map is
the systems (10 regions), agents are units, board rows are quests, faults are fires, the measures are the score, and every
move is a real command (plan: world_lab/README.md and the contract in world_lab/src/feed/contract.js). The world is built
as small PIECES here in world_lab/, each tested and benchmarked on the REAL snapshot (world_lab/data/snapshot/world.json:
77 agents, 239 jobs, 76 meters, 5 machines, 100 open rows, cut from the live system 12-15), then a desktop seat ports the
best piece into the B4L Suite (Tauri 2 + Svelte 5.57 + Vite 7 + three.js 0.186), where the admin sees it.

This row's piece: The render loop controller every scene of the world uses (plan section 3 rule 2): render on demand (a dirty flag set by a delta, a hover or a camera move), animate only while something animates, and stop when document.visibilityState is hidden or the canvas is off screen (IntersectionObserver). Test with a fake requestAnimationFrame and fake timers.
Build it whole: tests for every rule below, a bench that prints its number, and a README.md in the piece folder that says
what it does, its API and its measured numbers. Every improvement you see is welcome inside the piece. Use only the packages
in world_lab/package.json (the Suite's exact versions); add none.

## OPEN ROWS

Nine other W-world rows each own one other piece folder under world_lab/pieces/; no other open row writes
world_lab/pieces/rest/ or world_lab/test/rest.test.mjs. Do not edit world_lab/src/feed/ or world_lab/data/ (engine's
contract and snapshot): a contract change you need goes in your piece README under "CONTRACT ASK".

## DONE WHEN

1. 60 s with no change renders 0 frames.
2. one delta renders exactly the frames its animation needs, then stops.
3. hidden renders 0 frames whatever arrives, and catches up with ONE frame when shown.
4. `node pieces/rest/bench.mjs` (run in world_lab/) prints one JSON line {"piece": "rest", ...} with: frames rendered in a scripted 60 s scenario (idle, 3 deltas, hidden 10 s).
5. `cd world_lab && npm ci --ignore-scripts && node --test "test/*.test.mjs"` passes, and `python3 -m pytest -q` passes with no edit outside FILES.

## FILES

- world_lab/pieces/rest/
- world_lab/test/rest.test.mjs

## CHECK

`cd world_lab && npm ci --ignore-scripts && node --test "test/*.test.mjs" && node pieces/rest/bench.mjs`
