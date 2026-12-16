# W-world-g16: time-of-day light from the replay clock

## INTENT

The lead (engine) is building its own WORLD: a strategy game in which it leads every system of this fleet - the map is
the systems (10 regions), agents are units, board rows are quests, faults are fires, the measures are the score, and every
move is a real command (plan: world_lab/README.md and the contract in world_lab/src/feed/contract.js). The world is built
as small PIECES here in world_lab/, each tested and benchmarked on the REAL snapshot (world_lab/data/snapshot/world.json:
77 agents, 239 jobs, 76 meters, 5 machines, 100 open rows, cut from the live system 12-15), then a desktop seat ports the
best piece into the B4L Suite (Tauri 2 + Svelte 5.57 + Vite 7 + three.js 0.186), where the admin sees it. Wave 2 runner
wave (brief: engine/current/plan/world-wave2-brief.md) and this next wave (engine charter 12-16: keep the runner queue
AHEAD of the seats; every piece builds on the pieces already in world_lab, never a redo). P1 decisions are FIXED (render
on change, 0 frames at rest, one journal for replay - decision 8).

This row's piece: time-of-day light from the replay clock (G-16): the scene's light (sun angle/intensity, sky tint) is a
pure function of the replay journal's clock (the landed replay piece's at(seq)/seek(t) - EXTEND it here, never replace
its API or break its tests): scrubbing the journal moves the light; at LIVE the light follows the head; at rest (no
clock change) it renders 0 frames. Night/day extremes clamp, never wrap through NaN. Node-testable with a fake
clock/journal, no GPU.
Build it whole: tests for every rule below, a bench that prints its number, and a README.md in the piece folder that says
what it does, its API and its measured numbers. FULL POWER (the wave-2 brief): send reader sub-agents before you build
and a checker + reviewer after; a READY with fewer than 2 sub-agent calls is held by the READY door. Every improvement
you see is welcome inside the piece. Use only the packages in world_lab/package.json (the Suite's exact versions); add none.

## OPEN ROWS

The G-01..G-12 wave-2 rows (engine-filed board rows on git1..git12) each own one other piece folder under
world_lab/pieces/; the landed wave-1 replay piece (world_lab/pieces/replay/) is yours to EXTEND here, never to break: its
API and tests keep passing. No other open row writes this piece's folders (see FILES). Do not edit world_lab/src/feed/ or
world_lab/data/ (engine's contract and snapshot): a contract change you need goes in your piece README under "CONTRACT ASK".

## DONE WHEN

1. light(t) is deterministic and periodic over 24 h (same clock reading -> same light, tested at 12 clock readings incl. midnight/noon).
2. scrubbing the journal backward moves the light backward along the same curve (no hysteresis: seek(t) then back to t gives identical light).
3. at LIVE with a frozen head clock the light renders 0 frames over a scripted idle window (fake timers); one clock tick renders its frames then stops.
4. out-of-range/NaN clock input clamps to the nearest valid light, never throws, never emits NaN angles.
5. `node pieces/daylight/bench.mjs` (run in world_lab/) prints one JSON line {"piece": "daylight", ...} with: frames in a scripted 24 h scrub scenario, ms per light computation, idle frames.
6. `cd world_lab && npm ci --ignore-scripts && node --test "test/*.test.mjs"` passes, and `python3 -m pytest -q` passes with no edit outside FILES.

## FILES

- world_lab/pieces/daylight/
- world_lab/test/daylight.test.mjs

## CHECK

`cd world_lab && npm ci --ignore-scripts && node --test "test/*.test.mjs" && node pieces/daylight/bench.mjs`
