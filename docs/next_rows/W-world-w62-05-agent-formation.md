# W-world-w62-05: agent-formation - where each agent figure stands, so its place says its state

## INTENT

World A is the lead's (engine's) command map of every system it leads, in the admin's B4L Suite app (three.js 0.186):
every agent a unit, every row a quest, every fault a fire. On 12-17 he rated it 3/10: walls of text and no charts, rockets
as an ugly mass, agents idle while rows wait and he cannot see it, a laggy app, and no sight of how the world helps the
lead lead. The lead's new Suite console is landing now and is not this row; this wave builds the world's own parts.

This row: the FORMATION piece, pure code with no renderer: where every agent figure stands, so its position alone says
its state. `formation(snapshot, layoutResult, opts)` returns `{slots, pads, overflow, counts}`:
- `slots`: one `{id, region, model, pose, idleWithWork, x, y, z, rotY}` per placed unit; `pads`: one `{id, x, z}`
  per runner; `overflow`: per region, the units not placed; `counts`: per model and pose, plus `fallback`.
- model by unit kind: lead -> `lead-engine`, `lead-site` or `lead-bot` by unit id (another lead id ->
  `worker-paid`, named in counts.fallback); paid_seat and server -> `worker-paid`; free_seat -> `worker-free`;
  phone_seat -> `phone-mast`; runner -> `runner-drone` on its own `runner-pad`. pose = the unit's `alive`.
- three zones inside each region's ground rect: a WORK RING round the rect centre (working, facing inward), a WAIT
  LINE in rows along the rect's front edge (waiting, facing the camera: the line's length is the idleness), and a
  STOPPED BAY in a back corner. Runners: one fixed pad per runner on a grid (stable by id order); the drone sits on
  its pad when waiting or stopped and hovers above it (y = 0.35) when working.
- `idleWithWork`: true for a waiting unit when the board holds a todo quest whose `assignee` is that unit. The same
  rule drives W-world-w62-07 (idle-board); both READMEs state it in one line.

World A fault it fixes: idle agents are invisible and the rockets read as a mass. Here a long wait line is idleness
the admin sees from across the map.

## OPEN ROWS

- W-world-w62-01..04 make the figure models named above (sizes: worker 1.0 m, drone pad 1.1 m, mast 1.3 m, lead 1.9 m);
  W-world-w62-06 (agent-crowd) draws these slots. Use the model names exactly; none writes another's folder.
- Build on the landed pieces, never edit them: `pieces/layout/layout.mjs` (`layout`), `pieces/scene/plan.mjs`
  (`groundRect`, `unitGroundPositions`), `src/feed/contract.js`, `src/feed/apply.js`. The landed `units` piece keeps
  its own positions; this piece is the figure placement.

## DONE WHEN

- `cd world_lab && npm ci --ignore-scripts && node --test pieces/agent-formation/formation.test.mjs` passes, with a
  test for each rule, each watched failing first:
- every slot lies inside its region's ground rect; no two slots closer than 1.2 x the larger footprint; checked on the
  real snapshot (world_lab/data/snapshot/world.json, 77 units) and on a synthetic 300-unit world.
- per model and pose counts equal an independent recount from the snapshot (never hard-coded numbers).
- a delta that changes one unit's `alive` moves only that unit; every other slot is bit-identical.
- at most `opts.maxFigures` (default 80) slots; the rest are counted per region in `overflow`, never dropped silently.
- `idleWithWork` is true exactly for waiting units with a todo quest assigned to them (planted cases both ways).
- the same input gives the same output (deterministic, no clock, no randomness without a seed).
- `node world_lab/pieces/agent-formation/bench.mjs` prints one JSON line: units, slots, overflow, and ms for 1,000
  units and for a one-unit delta.
- README.md: the API, the zone rule with a small ASCII sketch, the idle rule line and the measured bench.

## FILES

- world_lab/pieces/agent-formation/formation.mjs (new)
- world_lab/pieces/agent-formation/formation.test.mjs (new)
- world_lab/pieces/agent-formation/bench.mjs (new)
- world_lab/pieces/agent-formation/README.md (new)
