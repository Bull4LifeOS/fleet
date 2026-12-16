# roadflow: pulses along roads for deltas only

Motion means change: when a delta makes the world flow between two regions — a row handed to a
seat in another region, a quest landing on the board — one pulse travels the road between those
regions for a fixed duration, then is gone. Many deltas on the same road inside one second merge
into that one pulse, which carries their count. No delta, no pulse, and therefore no frame: the
caller's render loop (see the `rest` piece) has nothing to draw at rest.

## STUDY note (FIRST-GO, five parts, written before the first code line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured in this checkout
2026-12-16: that file is absent (`tools/` holds other checks), the same absence sibling rows
record. Per that precedent the note ships inside this deliverable and the operative checks are the
row CHECK, the full `node --test` suite, `python3 -m pytest -q` and the gates in `GATES.md`.

- **ASKS:** Build `world_lab/pieces/roadflow/` + `world_lab/test/roadflow.test.mjs` only. Given a
  Delta (`src/feed/contract.js:47`) that touches two regions, spawn one pulse on the road between
  them for a fixed duration; no delta -> no pulse -> no frame. Batch: many deltas in one second
  merge into one pulse with a count. Tests: pulse lifetime, batching, no pulses at rest. Bench:
  500 deltas over 60 s -> frames drawn, one JSON line. At rest the piece draws NOTHING (no
  requestAnimationFrame loop without a pending change), proved in the bench. Pure logic in its own
  module (node --test, no DOM); the three.js part takes its THREE/scene host passed in. Never edit
  `src/feed/` or `data/`; a contract need goes below as CONTRACT ASK.
- **BEST:** No road/pulse code exists to extend (measured 2026-12-16: zero `pulse` hits for motion
  and no road/edge representation anywhere in `world_lab/`; region positions are derived by the
  `layout` piece, not stored — contract regions carry only `{id,key,name}`). So: derive each
  delta's touched-region sequence against the pre-delta snapshot (per op: the pre-image record's
  region, then the upsert's `value.region` when it changes it — the merge rule of
  `src/feed/apply.js:26`), collapse consecutive repeats, and pulse along each consecutive pair.
  This one rule covers both brief examples: a record whose region changes (old -> new are
  consecutive), and a multi-op delta spanning two regions (a claimed row: quest op in R8 plus the
  seat's unit op in R4, in op order). Road geometry = the straight segment between region centres
  from `layout` rects (caller may pass any positions). Motion is caller-clocked: the flow owns no
  timers and no rAF; `tick(atMs)` expires and reports, and `needsFrame(atMs)` is the exact boolean
  a `rest`-loop render returns to continue or stop. The three.js part mirrors the `units` piece:
  THREE injected, one InstancedMesh, no renderer needed to build or test it headless.
- **DATA:** Real snapshot `world_lab/data/snapshot/world.json` (schema `b4l-world/1`): 10 regions,
  records in 5 collections (`units/jobs/meters/machines/quests`). Deltas carry no region of their
  own (`contract.js:46-47`); regions exist only per record, and `applyDelta` merges upserts
  (`apply.js:26`), so the pre-image region must be read from the snapshot before the delta.
  Real deltas rarely change a record's `region` field, which is why the touched-sequence rule (not
  region-change-only) is the brief's "touches two regions". Positions: `layout(snapshot)` rects
  `{id,x,y,w,h}`; centre = `(x+w/2, y+h/2)`. Bench runs 500 real deltas through the real
  `applyDelta` + `layout` so the measured frame count is over engine's own shapes.
- **PLAN:** TDD, tests red first, one rule at a time. (1) Pure `roadflow.mjs`: `touchedRegions` /
  `deltaPairs` derivation; `createRoadFlow({durationMs=1200, batchMs=1000, positions})` with
  `applyDelta(before, delta, atMs)`, `spawn(from,to,atMs)`, `tick(atMs)`, `needsFrame(atMs)`,
  `positionAt`, `road`, `stats`. Merge rule: a crossing joins the youngest live pulse on the same
  ordered road when `atMs - bornAt < batchMs`; expiry is fixed at `bornAt + durationMs` and never
  extended by merges. Times must not go backwards. Unknown regions (no position / not in the
  contract) refuse the whole delta before anything spawns. (2) `layer.mjs`: injected-THREE
  InstancedMesh of pulsing spheres at `positionAt`, scale grows mildly with the merged count,
  `sync(atMs)` returns instances drawn and schedules nothing. (3) bench.mjs: 500 deltas over 60 s
  at 60 fps frame checks; frames drawn counted only while a pulse lives; idle head/tail must draw
  0. Then README numbers from the measured bench line, GATES, commit.
- **DONE-10/10:** (1) pulse lifetime: born at the delta, t=0 -> 1 over the fixed duration, gone
  at `bornAt+durationMs`, merges never extend it — tests + gate; (2) batching: many deltas on one
  road within 1 s = one pulse with count, opposite direction separate, boundary at exactly
  `bornAt+batchMs` spawns anew — tests + gate; (3) no pulses at rest: no delta / single-region /
  empty / remove-only / insert-only deltas spawn nothing, and a `rest`-loop driven by
  `needsFrame` renders 0 frames in 60 s idle and stops after expiry — tests + gate; (4) bench:
  500 deltas over 60 s prints one JSON line with frames drawn and 0 idle frames — gate;
  (5) full `node --test "test/*.test.mjs"`, `python3 -m pytest -q`, no file outside FILES — gates.

## API

```js
import { createRoadFlow, touchedRegions, deltaPairs, pulseScaleForCount } from './roadflow.mjs';
import { createRoadPulseLayer } from './layer.mjs';

const flow = createRoadFlow({
  durationMs: 1200,    // fixed pulse lifetime (must be > 0)
  batchMs: 1000,       // merge window anchored at a pulse's birth (must be >= 0; 0 = never merge)
  positions,           // optional: Map/object id->{x,y}|[x,y], layout regions [{id,x,y,w,h}]
                       // (centre used), [{id,x,y}], or a function (regionId) -> entry
});
flow.applyDelta(snapshotBefore, delta, atMs);  // pulses spawned/merged by this delta (snapshots)
flow.spawn(fromRegion, toRegion, atMs);        // direct primitive applyDelta uses per pair
flow.tick(atMs);                               // live pulse snapshots at atMs (expires old ones)
flow.needsFrame(atMs);                         // true iff a pulse lives at atMs: rest-loop hook
flow.positionAt(pulse, atMs);                  // {x, y, t} along the road, or null without positions
flow.road(fromRegion, toRegion);               // {from, to, fromPos, toPos, length} or null length
flow.positionOf(regionId);                     // {x, y} copy or undefined
flow.stats();                                  // {deltas, pairs, spawned, merged, expired, active, lastAt}
touchedRegions(snapshotBefore, delta);         // distinct regions, first-touched order (pure)
deltaPairs(snapshotBefore, delta);             // [{from, to}] consecutive pairs of the collapsed sequence
pulseScaleForCount(count);                     // merged-count -> scale multiplier (1, grows, capped 2)
```

- **Which deltas pulse.** For each op, in order, take the record's `region` as the ops have left
  it so far — the pre-image region from `snapshotBefore` for a first touch, then each upsert's
  merged region (exactly `applyDelta`'s sequential merge, so a second op on the same record
  reads the region the first op set and never echoes a spurious reverse pulse) — then for an
  upsert the new `value.region` when present (else the current region). `remove` has no new
  region. Collapse consecutive duplicates; each consecutive pair is one road crossing, directed
  first -> second: a region-changing upsert pulses old -> new, and spans of several ops pulse
  along their region sequence. A delta touching zero or one region (empty ops, insert-only,
  remove-only, single-region edits) spawns nothing. Direction follows op order — the roadflow
  cannot know causality beyond it; a Suite caller that knows better calls `spawn(from, to, atMs)`.
- **Lifetime is fixed.** A pulse lives on `[bornAt, bornAt + durationMs)`; at `bornAt` it is at the
  `from` centre (`t=0`), halfway it is at the road midpoint, and at `bornAt + durationMs` it is
  expired (counted in `stats().expired`, never drawn again). Merging never extends it.
- **Batching.** A crossing on an ordered road (from -> to) arriving with
  `atMs - bornAt < batchMs` joins the youngest live pulse on that road: its `count` grows by one
  per delta (a delta contributes at most once per road). The reverse road is a different road.
  At exactly `bornAt + batchMs` the window has closed and a new pulse spawns beside the old one.
- **No pulses at rest, no loops here.** The flow owns no timer and no requestAnimationFrame.
  Callers advance it only by calling `tick`/`needsFrame`/`applyDelta` with their own clock (the
  `rest` piece's render info, or a test's manual times), and expiry is swept lazily on those
  calls. Times must not go backwards (`RangeError`). Returned pulses are frozen snapshots;
  mutating one cannot corrupt flow state.
- **Refusals are whole-delta.** Bad options, a malformed delta envelope (`schema`/`at`/`seq` per
  the contract, or a `seq` that is not `snapshotBefore.seq + 1` when the snapshot carries one —
  the same ordering rule `applyDelta` enforces), a malformed op, an unknown collection, a
  non-string region, a duplicate record id in a touched snapshot collection, a region with no
  position (when positions were supplied) or outside the contract's ten (when they were not)
  throw before anything spawns or counts — like `layout` and `applyDelta`, never a silent partial
  flow. Record *field* validity on merged records stays `applyDelta`'s check (roadflow reads
  regions only and applies nothing); positions are captured once at construction, so a moved
  layout needs a new flow.
- **The three.js layer schedules nothing.** `createRoadPulseLayer(THREE, flow, {capacity, radius,
  color, toVector3, scene})` returns `{mesh, sync(atMs), dispose()}` over one InstancedMesh (sphere
  per pulse, `frustumCulled=false` because instances move). Pass `scene` and the mesh is added to
  it at construction; otherwise the caller adds `mesh` itself. `sync(atMs)` places each live pulse
  at `flow.positionAt`, scales it by `pulseScaleForCount(count) * radius`, sets `mesh.count`,
  flags the buffer, and returns how many instances it drew — 0 at rest. Default mapping puts
  layout `(x, y)` at three `(x, y, 0)`; a Suite ground-plane scene passes `toVector3`. `sync`
  advances the flow clock via `tick` first, so even a refused sync has swept expiries at its
  `atMs`; sync on a disposed layer throws. Exceeding `capacity` live pulses throws `RangeError`
  instead of silently dropping motion.

## Bench (measured)

Run: `node pieces/roadflow/bench.mjs` (from `world_lab/`). It lays out the real snapshot, then
plays 500 deltas 100 ms apart from t=5 s to t=54.9 s (one real quest bouncing R8 <-> R4 through
the real `applyDelta`, seq 1..500), checking a 60 fps frame clock over exactly 60 s: a frame is
drawn iff `flow.tick(frameTime)` is non-empty after the deltas due at that time. Measured
2026-12-16:

```
{"piece":"roadflow","deltas":500,"simulated_ms":60000,"frames_checked":3600,"frames_drawn":3018,"last_expiry_ms":55300,"idle_frames_checked":582,"idle_frames_drawn":0,"pairs":500,"pulses_spawned":100,"merged":400,"expired":100,"process_ms":42.17}
```

3018 of 3600 checked frames drew — exactly the frames while a pulse lived (deltas run t=5 s to
54.9 s; the last pulse, born at 54.1 s on the reverse road, expires at 55.3 s — merges never
extend it). Idle is counted exactly, post-hoc: frames before t=5 s plus frames at/after that
55.3 s expiry = 582 checked, 0 drawn. 500 crossings on 2 roads (R8<->R4, alternating every
100 ms) merged into 100 spawned pulses (400 merges, ~1 s batch cadence per direction), all 100
expired by 60 s.

## Tests

`world_lab/test/roadflow.test.mjs` (node:test; pure flow plus the injected-THREE layer over real
three 0.186.1, no renderer; 30 tests): no pulses at rest over 60 s (`needsFrame` false throughout);
single-region, empty-ops, remove-only and insert-only deltas spawn nothing; a region-changing
upsert pulses old -> new for exactly its fixed duration (t and midpoint checked, gone at the
boundary); a two-region delta pulses in op order; `touchedRegions`/`deltaPairs` derivation
(crossing collapse, remove/insert, three-region chain, null snapshot, same-record sequential
ops echoing no reverse pulse, duplicate snapshot ids refused); batching merges 5 deltas
in 1 s into one pulse of count 5, the boundary at exactly `bornAt+batchMs` spawns beside it, the
reverse road stays separate, and merges never extend the lifetime; pulses on different roads
expire independently; positions from real `layout` rect centres (road length + midpoint) and in
Map/object/pair/function forms; a missing position refuses the whole delta atomically (nothing
spawned, nothing counted); malformed options/delta envelopes (schema, seq type/order, at),
ops, unknown regions, backwards time all throw; one delta revisiting a road counts once on it;
`positionAt` uses the pulse's own lifetime across flows; returned pulses are frozen snapshots; a
real `rest` render loop driven by `needsFrame` renders 0 frames in 60 s idle, animates while the
pulse lives and stops after expiry; the layer draws interpolated instance positions and 0 at
rest, scales merged pulses (capped), honours a caller `toVector3` and a passed-in `scene`,
disposes its geometry, refuses sync after dispose, and refuses a position-less flow, an exceeded
capacity and an incomplete THREE; a real quest region change on the real snapshot pulses
old region -> R4.

## CONTRACT ASK

None for the flow itself: it derives regions from the existing snapshot+delta boundary and needs
no new feed field. One proposal for engine, not required: region *positions* are not in the
contract (only `layout` derives them), so every port must redo the layout->centre step; a feed
field naming each region's map position would let roadflow (and any other geometry piece) read
the road instead of recomputing it. Until then `positions` above is the seam.
