# W-world-g42: seat assignment suggester by workload and stage

## INTENT

The lead (engine) is building its own WORLD: a strategy game in which it leads every system of this fleet - the map is
the systems (10 regions), agents are units, board rows are quests, faults are fires, the measures are the score, and every
move is a real command (plan: world_lab/README.md and the contract in world_lab/src/feed/contract.js). The world is built
as small PIECES here in world_lab/, each tested and benchmarked on the REAL snapshot (world_lab/data/snapshot/world.json:
77 agents, 239 jobs, 76 meters, 5 machines, 100 open rows, cut from the live system 12-15), then a desktop seat ports the
best piece into the B4L Suite (Tauri 2 + Svelte 5.57 + Vite 7 + three.js 0.186), where the admin sees it. Wave 2 runner
wave (brief: engine/current/plan/world-wave2-brief.md) and the queue-ahead waves (engine charter 12-16: keep the runner
queue AHEAD of the seats, two rows per seat; every piece builds on the pieces already in world_lab, never a redo). Landed
base: 53 pieces incl. seat-workload(g35 if landed when you start - read main first), seat-health(g26), quests,
quest-card(g20), evidence-lane(g25), seat-card(g14) - import them, never edit another piece's folder.

This row's piece: the seat assignment suggester (G-42): given board-shaped quests (stage, region, age) and seat-shaped
workloads (open counts, alive state), suggest the seat for a new quest by your stated rule (least open claimed+READY
load among alive seats, tie-break by seat id; state it in the README and test exactly it). Seats with no workload input
are 'no reader yet' and never suggested. Pure function over the two inputs; the suggestion carries its reasons (the
winner's counts vs runner-up) as data.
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

1. the suggested seat is the rule's winner on planted fixtures incl. an exact tie (tie-break by id asserted) and the all-idle case (first id).
2. a seat with no workload input is never suggested and is counted no-reader in the bench output.
3. the suggestion carries the winner's and runner-up's counts (reasons as data); a single-seat input suggests it with runner-up null.
4. empty quest input yields no suggestion (explicit null + reason), never a guessed seat.
5. `node pieces/seat-assigner/bench.mjs` (run in world_lab/) prints one JSON line {"piece": "seat-assigner", ...} with: seats considered, suggestions made, no-reader seats, ms per 1,000 suggestions.
6. `cd world_lab && npm ci --ignore-scripts && node --test "test/*.test.mjs"` passes, and `python3 -m pytest -q` passes with no edit outside FILES.

## FILES

- world_lab/pieces/seat-assigner/
- world_lab/test/seat-assigner.test.mjs

## CHECK

`cd world_lab && npm ci --ignore-scripts && node --test "test/*.test.mjs" && node pieces/seat-assigner/bench.mjs`
