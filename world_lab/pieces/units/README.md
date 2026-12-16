# piece: units — one InstancedMesh layer for every unit, updated by deltas

STUDY-QUALITY 12-10 (stale info is poison). Sources dated; anything outside its window sits under History.

## STUDY note (FIRST-GO, five parts, written before the first code line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured in this checkout on
2026-12-16 it is absent, the same absence the fires piece records (`pieces/fires/README.md:5-11`).
Per that precedent the note ships inside the deliverable (this file) and the operative checks are the
row CHECK, the full `node --test` suite and `python3 -m pytest -q`; no claim is made that the named
door test passes.

- **ASKS:** Build the unit layer as its own piece in `world_lab/pieces/units/`: ONE three.js 0.186.1
  `InstancedMesh` for all units, color by `alive` (working/waiting/stopped), size by public rating, a
  ring when `full_power` is false. A delta update writes ONLY the changed instances
  (instanceMatrix/instanceColor update ranges), never the whole buffer. Node-testable without a GPU
  (build the mesh, read its buffers; no renderer). Export `createUnitLayer(THREE, units, positions)`
  with `.apply(delta)` and `.idAt(instanceId)`. Tests for every rule, a bench printing one JSON line
  with the ms to apply a 10-unit delta to 1,000 units, and this README. No edit outside the row's
  FILES; a contract change becomes a CONTRACT ASK below, never an edit to `src/feed/` or `data/`.
- **BEST:** Reuse the engine's shapes, invent no second source. Unit fields and the delta shape are
  `src/feed/contract.js:33-47` (dated 12-15); the merge rule is `src/feed/apply.js:26`
  (`{...existing, ...value, id}`) and its seq rule is `apply.js:15`. Piece conventions come from the
  sibling pieces (probed 2026-12-16): role-named module, named exports, JSDoc
  (`pieces/fires/fires.mjs`, `pieces/replay/replay.js`), one-JSON-line benches with `piece` first and
  the snapshot read via `new URL(...)` (`pieces/replay/bench.mjs:8,53`), flat `node:test` tests over
  the real snapshot (`test/replay.test.mjs`). three 0.186.1 API verified against the published
  tarball sources on 2026-12-16 (no local install existed yet): `InstancedMesh.setColorAt` creates
  `instanceColor` on first call, `BufferAttribute.updateRanges` takes array-element ranges via
  `addUpdateRange(start, count)`, and `needsUpdate = true` only bumps `version` — both calls are
  required for a ranged upload (History below).
- **DATA:** The real snapshot (`world_lab/data/snapshot/world.json`, cut 2026-12-15T19:34:26Z,
  measured 2026-12-16): 77 units; `alive` working 17 / waiting 56 / stopped 4; `full_power` true 4 /
  false 10 / null 63 (null is the runner tail and is NOT false); `rating` present for 27 units
  (integers 4–10), null for all 50 runners; `score` present for 73 units (2.2–9.1). The contract has
  NO position field (`contract.js:33-35,56-58`; none in the snapshot or its generator), so positions
  are caller-supplied presentation layout with a deterministic grid fallback — see DECIDED. No
  `world_lab/node_modules` existed; `npm ci --ignore-scripts` installs the Suite's exact versions
  (`package.json:19`, three 0.186.1).
- **PLAN:** TDD, one rule at a time, each test watched red first. (1) `createUnitLayer` builds one
  unit `InstancedMesh` (exact capacity = unit count) plus a ring `InstancedMesh` at the same
  indices; color by alive, scale by rating, ring scale non-zero iff `full_power === false`.
  (2) `apply(delta)` accepts a contract Delta, a single Op, an array of either, or a bare partial
  unit; filters to `coll:'units'`; merges partial upserts like `apply.js:26`; validates everything
  (schema when present, seq when present: first seq-bearing delta is the baseline, then strictly
  +1, gap/stale refused atomically with no mutation) before writing any instance; rewrites only
  touched instances and registers exactly their update ranges. Append grows capacity (meshes rebuilt
  at the new capacity, `layer.mesh` read after a structural apply); remove is order-preserving and
  rewrites the shifted tail. (3) `idAt(i)` reads the internal id table, null outside the live range.
  (4) Bench: 1,000 units, one 10-unit delta applied repeatedly, ms per apply. (5) This README with
  measured numbers, then the commit.
- **DECIDED:** positions are piece-internal layout, not feed truth — accepted as a Map, a plain
  object keyed by id, a function `(id, unit, index)`, or an array aligned by index, entries `[x,y,z]`
  or `{x,y,z}`; a missing/invalid entry falls back to a deterministic 16-column grid (spacing 2) so a
  delta-appended unit always lands somewhere stable. A delta `value.position`/`value.pos`/`{x,y,z}`
  overrides the stored spot. Ring: a second `InstancedMesh` (torus) sharing the unit indices — the
  "one InstancedMesh" rule is one mesh for every unit body, never a mesh per unit; a ring cannot be
  shown per-instance inside the body mesh. Size: `rating` if finite, else `score` if finite, else the
  default 1; clamped to 0–10, scale `0.6 + 0.08 * clamped` (0.6–1.4), so all 50 runners (rating null,
  score present) still size by a real number. Colors: working `#35d46a`, waiting `#f5b942`,
  stopped `#e5484d`, unknown alive `#8a8f98`, set through `THREE.Color` so the Suite's color
  pipeline reads them as authored.
- **DONE-10/10:** (1) buffers hold one instance per unit with the right color per alive — tests +
  gate G1. (2) a 1-unit delta touches only that instance (update ranges checked) — test + gate G2.
  (3) `idAt()` maps every instance back — test + gate G3. (4) bench prints one JSON line with ms for
  a 10-unit delta on 1,000 units — gate G4. (5) full node suite and `python3 -m pytest -q` pass, no
  edit outside FILES — gate G5. Remaining gates: G6 size/ring, G7 delta forms and atomicity,
  G8 this README and the commit.

## STUDY note — phone-review fix (row t_261216082215c2d4d9, written before the first code line)

Same FIRST-GO precedent as the note above: `tools/test_study_door.py` is absent in this checkout
(measured 2026-12-16), so the row CHECK, the full `node --test` suite and `python3 -m pytest -q` are
the operative checks; no claim is made that the named door test passes.

- **Fixed (the one line):** the constructor walked the caller's `units` with `forEach`, and
  `forEach` skips holes, so `units[1]={id:'later'}` with a hole at 0 stored `indexById
  'later'->1` while `records` compacted to index 0 — `indexOfId` went out of range and a later
  upsert to `later` crashed in `writeInstance` on an undefined spot; every slot is now read, so a
  hole fails the same per-unit validation as any other invalid unit.
- **ASKS:** make the phone seat's quoted defect impossible, RED test first in
  `world_lab/test/units.test.mjs`, fix only that defect, and keep every other rule, test and file
  exactly as they are.
- **BEST:** the validation line itself is right — only its iteration skipped slots. Reading
  `units[i]` through an index loop makes a hole `undefined`, which the existing `!u` check already
  refuses, so the fix adds no new rule, no new message and no behavior change for a well-formed
  array (the snapshot's 77 units and every delta path are untouched).
- **DATA (measured 2026-12-16 in this checkout):** baseline `node --test test/units.test.mjs` =
  18/18 green before the edit; at the base piece the new test fails because the layer is wrongly
  built from a hole (`indexById` holds index 1 while `records` holds one record); hole-skipping
  reproduced with `[unit('first'), , unit('later')]` and with a hole at 0.
- **PLAN:** (1) regression test asserting a hole is refused with `units[<i>] needs a non-empty
  string id`, watched red at the old line; (2) replace the `forEach` with an index loop; (3) run the
  piece suite, the whole `world_lab` suite, the bench and `python3 -m pytest -q`; (4) record this
  note and the one-line fix here; (5) commit only the two FILES.
- **DONE-10/10:** (1) the new test is red at the old line and green on the fix; (2) all 18 existing
  tests untouched and green; (3) the whole world_lab suite is green, privacy included; (4)
  `python3 -m pytest -q` is green; (5) no file outside the row's FILES is created, changed or
  committed; (6) the piece README carries this note and the one-line fix claim; (7) the bench still
  prints its one JSON line and its guard holds at 1,000 units; (8) no new rule, cap or message is
  added by the diff; (9) the row CHECK command (`npm ci --ignore-scripts` then
  `node --test "test/*.test.mjs"`) runs end to end; (10) the commit names the row and the fix.

## API

`world_lab/pieces/units/units.mjs`:

- `createUnitLayer(THREE, units, positions?)` -> a layer:
  - `.mesh` — the one unit `THREE.InstancedMesh` (box geometry, white basic material so
    `instanceColor` shows exact); `.ringMesh` — the ring `THREE.InstancedMesh` at the same
    indices (torus geometry), its instance scale non-zero iff the unit's `full_power === false`.
    Both mesh objects keep their identity for the layer's life: an append that outgrows capacity
    swaps larger buffers in underneath them (live floats copied across; a fresh buffer uploads
    whole on its next render), so a mesh already added to a scene never needs re-adding.
  - `.count` — live unit count; `.capacity` — allocated instance capacity (>= count).
  - `.idAt(instanceId)` -> the unit id string at that instance, or `null` for any non-integer or
    out-of-live-range id.
  - `.indexOfId(id)` -> live index or -1; `.unit(id)` -> a copy of the stored record or `undefined`;
    `.ids()` -> a copy of the live id list in instance order.
  - `.apply(delta)` -> the ids whose instance was rewritten, in op order. Accepts a contract
    `Delta` (`{schema?, at?, seq?, ops}`), a single `Op`, an array of ops/partial units, or one bare
    partial unit (`{id, ...fields}`). Ops for other collections are ignored. Upserts merge
    (`{...old, ...value, id}`); removes splice (order-preserving, shifted tail rewritten). Schema
    (when present) must be `b4l-world/1`; seq (when present, an integer) must follow the last seen
    seq by +1 — a validation refusal changes nothing and consumes no seq. Only touched instances
    get update ranges (a unit named twice in one delta is ranged once).
- `ALIVE_COLORS` — frozen `{working, waiting, stopped}` hex; `UNKNOWN_ALIVE_COLOR` — the fallback.
- `sizeForUnit(unit)` — the size rule above, exported for benches and tests.

The piece never edits the engine's contract or snapshot; it adds nothing outside
`pieces/units/` and its test file. Caller-owned `units` and `positions` are never mutated.

## Bench (measured 2026-12-16, run in world_lab/ with `node pieces/units/bench.mjs`, node v22.23.5)

```
{"piece":"units","units":1000,"delta_units":10,"repeats":2000,"ms":0.0154,"total_ms":30.86,"construction_ms":8.53}
```

At 1,000 units, one `apply()` of a 10-unit delta — 10 upserts cycling alive, rating and
full_power across 10 spread instances — costs **0.015 ms** (total ÷ 2000 repeats; three runs gave
0.0129–0.0154 ms). That is the whole delta path: normalize, validate, merge, rewrite the 10 touched
instances and register their ranges — the other 990 instances' floats are never written. Building
the 1,000-unit layer (two InstancedMeshes, 1,000 matrix/colour/ring writes) measured 8–11 ms
across runs and is startup cost, paid once. The bench guards itself: it refuses to print if the
layer does not hold 1,000 units or a delta does not change exactly 10.

## Tests

Every rule of the brief has a test in `world_lab/test/units.test.mjs` (node --test, the repo's
convention): buffer counts and per-alive colors (synthetic and the real 77-unit snapshot, plus
prototype-key alive values), the 1-unit-delta update ranges, `idAt` over every instance,
size-by-rating and the ring rule (including ring removal by delta), delta forms,
mixed-collection filtering, partial merge, append/remove, growth with stable mesh identity and
faithful copies, fallback-grid slot reuse after a remove, atomic seq/schema/malformed-op refusal,
position forms and fallback, input purity, and the phone-review fix: a sparse `units` array
(a hole) is refused by the per-unit validation instead of skipping it.

## CONTRACT ASK

1. Canonical positions in the feed vs caller-supplied layout: the contract `Unit` has no position
   field (`contract.js:33-35`) and the snapshot generator allowlist has none either, so this piece
   treats positions as presentation layout supplied by the caller (with a grid fallback). If the
   Suite port needs one canonical layout shared by every piece, engine decides a `Unit` position
   field (validator + generator); until then each piece accepts its own `positions`.
2. Seq ownership for a units-only layer: the snapshot file carries no `seq`, so this piece makes the
   first seq-bearing delta its baseline and then requires +1 (mirroring `apply.js:15`); a delta with
   no `seq` field applies without a seq check. If engine wants the layer to refuse seq-less deltas
   outright, that is a one-line contract decision — say so and the piece tightens.
3. `full_power` (and `harness`, `machine`, `why`, `held`, `row_now`, `subagents`) is in the `Unit`
   typedef but absent from the validator's `FIELDS.units` (`contract.js:56-58`), so a delta can carry
   a junk `full_power` past `validateRecord`. This piece reads it strictly (`=== false` rings,
   `=== true` does not, anything else does not), but engine may want the validator to type it.
4. Which field is the canonical public rating, and its range: `rating` (null for all 50 runners in
   the snapshot) and `score` (2.2–9.1, present for 73/77) both exist with no enforced range. This
   piece sizes by `rating`, falling back to `score`, clamped 0–10. Engine naming one canonical
   field+range would let the fallback go.

## History

- 2026-12-16, phone-review fix (row t_261216082215c2d4d9): the constructor's `forEach` skipped holes
  in the caller's `units` array, so `records` compacted past the index `indexById` stored and a
  later upsert crashed in `writeInstance`; an index loop now reads every slot and the same
  validation refuses a hole. Regression test added; benchmark unchanged.

- three 0.186.1 (the Suite's pinned version, `world_lab/package.json:19`) verified 2026-12-16 against
  the published tarball sources: `src/objects/InstancedMesh.js` (`setColorAt` lazily creates
  `instanceColor`, `instanceMatrix` itemSize 16, `instanceColor` itemSize 3, neither setter marks
  an update), `src/core/BufferAttribute.js` (`updateRanges` array of `{start, count}` in
  array-element units via `addUpdateRange`; `needsUpdate` bumps `version` only). Context7 had no
  0.186.1-indexed docs on 2026-12-16, so the tarball sources are the deciding source.
