# piece: firefx — the fire effect, drawn only on change

## STUDY note (FIRST-GO, five parts, written before the first code line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; in this checkout it is absent
(measured 2026-12-16, the same absence the sibling pieces record), so per that precedent the note ships
inside this README and the operative checks are the row CHECK, the full `node --test` suite and
`python3 -m pytest -q`.

- **ASKS:** Build the fire effect as its own piece in `world_lab/pieces/firefx/`, from the output of
  `pieces/fires` (which decides which fires exist): a cheap flame/smoke effect per fire, instanced,
  sized by the fire's age class and coloured by its kind, animating only for N seconds after a fire
  appears or grows and then frozen (0 frames). Tests for the settle window, instance freeing on
  removal, and the size/colour mapping in `world_lab/test/firefx.test.mjs`; a bench over a simulated
  60 s with 10 steady fires and with 1 growing fire; this README and a GATES.md. No edit outside the
  row's FILES; a contract change becomes a CONTRACT ASK below, never an edit to `src/feed/`.
- **BEST:** Build on the siblings, never beside them. The fire list, its sizes and its age rule come
  from `pieces/fires` (`fireState().update()` -> `{id, region, level, age_s, size, owner}`, and its
  exported `sizeOf` for contract fires that carry no size); the two-InstancedMesh layer with injected
  THREE, caller positions, grid fallback and doubling capacity copies `pieces/units`; the
  animate-only-while-dirty discipline and the simulated-clock proof copy `pieces/rest`. Measured
  2026-12-16: no `firefx` exists anywhere in the tree, and no piece maps a fire to a 3D position, so
  positions are caller-supplied exactly as the units layer takes them.
- **DATA:** The real snapshot (`data/snapshot/world.json`, cut 2026-12-15T19:34:26Z) derives 24 fires
  through `pieces/fires`: 18 meter (3 RED, 15 AMBER), 4 stopped units, 2 machines, 0 blocked quests.
  On first sighting every fire has age_s 0, so all 24 start in the newest age class at size 4 (RED) or
  1 (AMBER). The fires output carries no `kind`, no position and no age class: kind is recoverable
  only from the id prefix (`meter:`, `unit:`, `machine:`, `quest:`), positions only from the caller,
  and age class is this piece's bucketing of the continuous age_s. Node v22.23.5; `npm ci
  --ignore-scripts` from the pinned lockfile supplies three 0.186.1.
- **PLAN:** TDD, one rule at a time, each test watched red first. (1) Pure mapping: kind from source
  or id prefix, age classes over age_s, colour by kind, size = fires size (or the level rule) scaled
  by age class. (2) Settle state machine: a fire animates for settleMs after it appears, grows by ten
  percent, or upgrades age class; identical resyncs and shrinks never re-arm; removal frees the
  instance and a return is a new birth. (3) Three.js layer: one flame cone and one smoke sphere
  InstancedMesh, caller positions with grid fallback, ranged uploads for changed instances only, and
  a `step` that writes nothing once every window has closed. (4) Bench on a simulated clock, then
  this README with the measured line.
- **DECIDED:** Settle window 8000 ms (DEFAULT_SETTLE_MS), growth re-arm at a 1.10 size ratio against
  the size the fire last armed at, age classes new/young/established/ancient at 300/3600/21600
  seconds with scales 0.8/1.0/1.4/1.9 - because the fires piece doubles a fire's size per hour of age,
  a ten-percent growth re-arm lands roughly every six minutes of ageing rather than every sync, and
  the hourly class boundaries keep the effect's step tied to the size rule's own clock.
- **DONE-10/10:** (1) settle window ends the frames and identical resyncs never re-arm - tests plus
  gates G1/G2; (2) a removed fire frees its instances and returns newborn - test plus gate G3;
  (3) size by age class and colour by kind - tests plus gate G4; (4) the layer animates only inside
  the window and writes nothing after it - test plus gate G5; (5) `node pieces/firefx/bench.mjs`
  prints one JSON line with 0 steady frames after settle - gate G7; (6) the whole world_lab suite and
  `python3 -m pytest -q` pass with no edit outside FILES - gates G8-G10. Remaining gates: G6 the
  whole piece test file, G11/G12 this README, G13 the commit.

## API

`world_lab/pieces/firefx/firefx.mjs` — pure logic (no DOM, no three.js import) plus the injected-THREE
layer. Constants: `DEFAULT_SETTLE_MS` (8000), `GROWTH_RATIO` (1.1), `KIND_COLORS`, `SMOKE_COLORS`,
`UNKNOWN_KIND_COLOR`, `UNKNOWN_SMOKE_COLOR`, `AGE_CLASSES` (`new`, `young`, `established`, `ancient`),
`AGE_CLASS_SCALE` (0.8 / 1.0 / 1.4 / 1.9).

- `kindOf(fire)` -> `'meter'|'unit'|'machine'|'quest'|'unknown'`: the contract `source` when present,
  else a `kind` field, else the id prefix before `:` (the pieces/fires output drops `source`).
- `ageClassOf(fireOrAgeS)` -> the age class of a fire's `age_s` (or of bare seconds): new under 300 s,
  young under 3600 s, established under 21600 s, ancient beyond; missing/non-finite reads as new.
- `colorForFire(fire)` -> flame hex by kind; `sizeForFire(fire)` -> visual size: the fire's `size`
  (or `pieces/fires` `sizeOf(level, age_s)` when absent) times its age-class scale.
- `poseFor(instance, nowMs)` -> `{phase, flameScale, flameY, smokeScale, smokeY}` for a state
  descriptor at a simulated time: flame flicker is a deterministic function of the fire id, smoke
  rises and swells across the settle window; outside the window the phase clamps to its end pose.
- `createFireFxState({settleMs}?)` -> the pure settle machine:
  - `.sync(fires, nowMs?)` -> `{added, removed, changed, animating}`: new fires are born animating;
    a base-size growth to `GROWTH_RATIO` times the last armed size, or an age-class upgrade, re-arms;
    identical resyncs and shrinks never do; absent fires free their instance. `changed` is the
    caller's one-static-frame signal (a shrink still redraws once, without animating).
  - `.step(nowMs)` -> true while any fire is inside its settle window, false after — the 0-frames
    signal; `.animating(nowMs?)` peeks without advancing; `.instances()` -> descriptor copies
    (`{id, kind, level, ageClass, age_s, baseSize, size, color, smokeColor, settleMs, animStartMs,
    animUntilMs, armSize}`); `.count`, `.settleMs`.
- `createFireFxLayer(THREE, fires, {positions?, settleMs?, nowMs?}?)` -> the scene layer:
  - `.mesh` / `.smokeMesh`: the flame-cone and smoke-sphere InstancedMeshes (add both to the scene).
  - `.count` / `.capacity`, `.ids()`, `.idAt(i)`, `.indexOfId(id)`, `.instanceOf(id)`.
  - `.sync(fires, nowMs?)`: reconciles like the state (births/growths re-arm, removals free and
    shift survivors down keeping order), rewriting only changed instances with ranged uploads.
    `positions` is caller layout — Map, id-keyed object, `(id, fire, index)` function, or
    index-aligned array of `[x,y,z]`/`{x,y,z}`; a position on the fire itself is honoured next,
    then a unique grid slot (16 columns, spacing 2, y = 0; freed slots are reused).
  - `.step(nowMs)` -> while any fire is inside its window, rewrites only the still-animating fires'
    poses and returns true (a settled fire's buffer stays frozen even beside an animating neighbour);
    after every window closes, writes nothing and returns false. `.animating(nowMs?)` mirrors it as a peek.
  - A survivor keeps the spot resolved at its birth: caller-position changes are re-read only for
    fires that newly appear (a moved fire is a removal plus a birth to this layer).

Composition belongs to the caller, as in every sibling piece: on a world delta, feed the new
`fireState().update()` list to `sync` and render once if `changed`; while `animating` holds, keep the
render loop running (pieces/rest) and call `step(nowMs)` per frame, drawing when it returns true.

## Builds on

- `pieces/fires` — the fire set, `age_s`, the `size` rule and `sizeOf`; this piece shows its fires,
  never re-derives or shrinks the set.
- `pieces/units` — the injected-THREE InstancedMesh pattern, caller positions with a deterministic
  grid fallback, doubling capacity on stable mesh identity, and ranged per-instance uploads.
- `pieces/rest` — render only on change: this piece's step/animating pair is its frame source, proven
  on a simulated clock exactly as rest proves its idle frames.
- `src/feed/contract.js` (via pieces/fires) — fire kinds and levels; never edited here.

## Bench (measured 2026-12-16, run in world_lab/ with `node pieces/firefx/bench.mjs`)

```
{"piece":"firefx","settle_ms":8000,"frame_ms":50,"simulated_ms":60000,"steady_fires":10,"steady_frames":160,"steady_frames_after_settle":0,"steady_syncs":60,"growing_fires":1,"growing_frames":960,"growing_rearms":6,"snapshot_fires":24,"instances_peak":10,"ms":37.121}
```

Over a simulated 60 s at 50 ms ticks: 10 steady fires re-synced identically every second animate only
their opening 8 s window — 160 frames, then 0 frames for the remaining 52 s, and the 60 identical
resyncs never re-arm. One fire growing at 10 s intervals (size 1 to 6) re-arms six times and animates
960 frames (six windows of 160). Both counts are exact settle arithmetic, guarded in the bench: a
wrong count throws instead of printing. `snapshot_fires` (24) is derived live through pieces/fires
from the real snapshot and guarded at 24. `ms` is the wall time of the two simulated scenarios and
varies by run; the frame counts do not.

## Tests

Every rule of the brief has a test in `world_lab/test/firefx.test.mjs` (node --test, headless):
pinned kind/smoke hex values and age scales, colour by kind (source and id prefix agree, kinds
distinct, unknown falls back), age-class boundaries, size-by-age-class scaling and the level
fallback, the settle window ending, no re-arm on identical resync or shrink, re-arm on ten-percent
growth (including the float boundary) and on age-class upgrade, the frozen end pose, removal freeing
the instance and rebirth, independent per-fire windows, a settled fire staying untouched in the
layer while a neighbour animates, capacity doubling on the same meshes, exact grid-slot reuse,
zero-fire handling, input validation, caller positions and the grid fallback, THREE validation, and
the bench driving a simulated clock with no frame loop.

## CONTRACT ASK

1. No fire carries a position anywhere in the contract or the pieces/fires output — only a `region`
   string. This piece takes caller positions like the units layer; a region layout (or record
   coordinates) in the contract would let the Suite port place meter/machine/quest fires without
   reinventing the mapping per screen. Engine decides.
2. The pieces/fires output drops the contract fire's `source`/`ref`/`why`, so kind here is recovered
   by parsing the id prefix. Carrying `source` (or an explicit `kind`) on the enriched fire would
   make the colour mapping exact instead of parse-based. Engine decides.
3. There is no age class in the contract or the fires output — age is the continuous `age_s`. The
   classes and scales here are this piece's visual bucketing; if the engine wants canonical age
   classes every piece shares, the bounds belong in the contract beside `sizeOf`. Engine decides.

## History

2026-12-16: built whole in one row — pure settle state, injected-THREE instanced flame+smoke layer,
simulated-clock bench (160 steady frames then 0; 960 growing frames over 6 arms), 27 tests green
alongside the full world_lab suite.
Independent review caught settled fires still flickering beside an animating neighbour (raw-clock
flicker); the pose now runs on the clamped settle clock and step rewrites only still-animating
fires, pinned by test.
2026-12-16 (row t_2612160812317fa518, phone review): the grid-slot bookkeeping in `syncLayer` was
non-atomic against a throwing positions function — slots freed or allocated before the throw
persisted in `usedGridSlots` while `records`/`descriptors` stayed stale, so a later successful sync
could give two live fires the same fallback grid slot and spot. Layer sync now applies frees and
allocations to a scratch copy and publishes `usedGridSlots` only after every new instance resolves,
leaving the bookkeeping untouched on a throw; pinned by a test that fails on the old line.
