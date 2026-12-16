# piece: scene-presets — saved scene presets (camera, layers, label budget, scrub) as data

## STUDY note (FIRST-GO, five parts)

Written before the first code line of this row (2026-12-16). The kit preamble names
`tools/test_study_door.py` as this note's check; measured in this checkout it is absent (per the
scene piece's precedent, `pieces/scene/README.md`), so the note ships inside this README and the
operative checks are the row CHECK, the full `node --test` suite, `python3 -m pytest -q`, and the
gates in `GATES.md`.

- **ASKS:** G-30: named, shareable bookmarks of a scene view as pure data — camera state (in the
  landed camera piece's grammar), visible layers, label budget view, and scrub position (borrowed
  from replay/scrubbar) — with save/apply/list/delete over an in-memory store and a serialisable
  form. Applying a preset is one camera/layer set, never an animation loop of its own: the camera
  piece's transition rules govern movement, so apply lands in one step. Invalid preset data
  (unknown region, out-of-bounds zoom, unknown layer, malformed scrub) is refused with the field
  named, never clamped silently, and nothing partially applies. Ship the pure module, `bench.mjs`
  (one JSON line), this README, `GATES.md`, and `world_lab/test/scene-presets.test.mjs`. Keep every
  other piece, `src/feed/` and `data/` untouched; import siblings, never edit them.
- **BEST:** Reuse the landed grammars instead of inventing new ones (probed 2026-12-16, no preset
  or bookmark implementation exists anywhere in `world_lab/`): camera state
  `{target:{x,y,z}, azimuth, polar, radius}` frozen and clamped at build time by the camera piece
  (`pieces/camera/camera.mjs:25-44,154-195`), landed exactly via `planFocus(..., {steps:1}).at(1)`
  (endpoint-exact, `camera.mjs:507-544`) or `applyToCamera` (`camera.mjs:645-666`); region ids from
  the contract's single source `REGION_IDS` (`src/feed/contract.js:13-25`), never a copied list;
  visible layers are the scene's four mounted groups `regions/units/fires/quests`
  (`pieces/scene/scene.mjs:367`), toggled through the plain `visible` flag every three.js group
  carries; label budget bounded by the labels piece's `MAX_LABELS = 40`
  (`pieces/labels/labels.mjs:14`), which a preset refuses beyond rather than borrowing its silent
  clamp (`labels.mjs:123-125`); scrub borrowed as `{live, tMs}` from the scrubbar model's
  `{live, tMs, fraction, ...}` cursor (`pieces/scrubbar/scrubbar.js:248-255,360-370`), applied via
  its `seekTime`/`goLive` without the scrubber's own silent clamping being relied on — bounds are
  refused up front instead (`scrubbar.js:266-275` clamps; a shared bookmark must not drift).
  Validation idiom shared by all sibling pieces: `TypeError` for wrong type/shape, `RangeError`
  for out-of-range values, messages naming the dotted field path.
- **DATA:** Real snapshot `data/snapshot/world.json` (schema `b4l-world/1`, cut 2026-12-15,
  probed 2026-12-16): 10 regions R1-R10, 77 units, 239 jobs, 76 meters, 5 machines, 100 quests.
  The contract carries region ids only — no camera, layer, label, scrub or preset fields at all
  (`src/feed/contract.js:10-119`), and no positions (`contract.js:33-35`), so rects for the
  region-preset builder come from the layout piece (`pieces/layout/layout.mjs`), exactly as the
  camera piece does. Camera defaults probed: radius [1, 10000], polar [0.15, 1.4],
  azimuth wrapped to [-pi, pi) (`pieces/camera/camera.mjs:25-31,97-102`). Node >= 22, ESM,
  three 0.186.1 pinned in `world_lab/package.json` (this piece itself imports no three).
- **PLAN:** TDD, one rule at a time, red first. (1) This note and `GATES.md`, then
  `test/scene-presets.test.mjs`: save->apply and save->serialise->deserialise->apply round-trips
  exactly on planted presets (camera + layers + labels + scrub); every invalid-field plant
  (unknown region, zoom/polar/azimuth out of bounds, unknown or missing layer, label max out of
  range, malformed scrub, unknown keys, bad version/name) refused with the field named and the
  store/host env untouched; applying to a different camera state lands exactly via the camera
  piece (planFocus steps:1, controller focus+step, and a real three PerspectiveCamera through
  `applyToCamera`); delete removes exactly one preset, listing sorted by name, duplicate-name
  save atomic-overwrite-after-validation; store serialise/load round-trip and atomic failed load;
  region presets built through `poseForRegion` over real layout rects. (2) `scene-presets.mjs`:
  strict `parsePreset`, `createPreset`/`createPresetForRegion`, `serializePreset`/
  `deserializePreset`, `applyPreset` (pure resolve plus duck-typed host adapters, all validated
  before any side effect), and `createPresetStore`. (3) `bench.mjs` with guards before any rate
  prints: 10 region presets from the real snapshot, round-trip and exact-landing guards, invalid
  plants counted, then a timed save/apply cycle. (4) Measured numbers here, gates filled, commit.
- **DONE-10/10:** save->apply and serialise round-trips are exact — test + G1/G2. Every invalid
  plant refused with its field named and nothing partially applies (store and host env unchanged)
  — test + G3. Applying from a different camera state lands exactly, no drift, no NaN, through the
  camera piece's apply paths (plan, controller, three camera) — test + G4. Delete removes exactly
  that preset, listing sorted by name, duplicate save overwrites atomically after validation
  (DECIDED below) — test + G5. Bench prints one JSON line with presets stored, ms per save/apply
  cycle, invalid plants refused — test + G6. The whole `node --test "test/*.test.mjs"` suite and
  `python3 -m pytest -q` pass with no edit outside FILES — gates G7/G8/G9.

DECIDED: duplicate-name save **overwrites atomically** — the incoming preset is fully validated
before the stored entry is touched, so a refused overwrite leaves the previous preset intact
(tested). DECIDED: preset azimuth must already lie in [-pi, pi) — the camera piece wraps azimuth
on build (`camera.mjs:97-102`), so a saved camera state is always in range; an out-of-range
azimuth in shared data is refused naming `camera.azimuth` rather than silently re-wrapped, which
would make the stored numbers lie about the landed pose. DECIDED: layers use the scene-group
vocabulary `regions/units/fires/quests`, not the scene dirty-part vocabulary
`layout/units/fires/quests` (`pieces/scene/plan.mjs:17`) — a preset toggles mounted groups, and
`regions` is the group a host sets `.visible` on (`scene.mjs:367`).

## API

`world_lab/pieces/scene-presets/scene-presets.mjs` is pure data logic: it imports the contract's
region ids, the camera piece's grammar/limits/apply paths, and the labels piece's budget cap. It
imports no three.js and no DOM, never mutates a preset or state it is handed, and returns frozen
copies. Applying a preset through host adapters is described under `applyPreset` below.

**Stored preset shape** (the serialisable form; key order is canonical):

```js
{
  version: 1,
  name: 'engine-wide',                 // key in the store; non-empty, not all whitespace
  region: 'R1',                        // null, or a contract region id (focus context)
  camera: {                            // camera piece grammar, already clamped at save time
    target: { x: 0, y: 0, z: 0 },
    azimuth: 0,                        // [-pi, pi)
    polar: 0.65,                       // [minPolar, maxPolar] of the configured limits
    radius: 120,                       // [minRadius, maxRadius] — zoom bounds, refused beyond
  },
  layers: { regions: true, units: true, fires: false, quests: true },
  labels: { max: 20 },                 // integer 0..MAX_LABELS (40)
  scrub: { live: false, tMs: 1765830000000 },  // or { live: true, tMs: null }, or null
}
```

Validation is strict and refuse-never-clamp (contrast the camera piece, which clamps states it
builds, and the labels piece, which clamps its cap — a shared bookmark must not silently change
meaning): unknown keys in the preset data at any level (unknown validation-options keys are
likewise refused; keys inside a `limits` object follow the camera piece's `normalizeLimits`),
missing fields, non-finite numbers, out-of-bounds
radius/polar/azimuth, a target outside configured `limits.bounds`, unknown region or layer,
non-boolean layer visibility, non-integer or out-of-range `labels.max`, and malformed scrub
(`live` not boolean, `tMs` present while live, missing/non-integer/negative `tMs` while not
live, `tMs` outside configured `scrubBounds`) all throw — `TypeError` for wrong type/shape,
`RangeError` for out-of-range values — with the dotted field path in the message
(`camera.radius`, `layers.weather`, `scrub.tMs`, ...). Options throughout:
`{limits, regions, layers, scrubBounds}` — `regions` defaults to the contract `REGION_IDS`,
`layers` to `LAYER_IDS`, `limits` to the camera piece's `DEFAULT_LIMITS`, `scrubBounds` to none
(shape-only scrub validation).

- `LAYER_IDS` — the scene groups a preset toggles, canonical order:
  `['regions', 'units', 'fires', 'quests']`. `PRESET_VERSION = 1`, `PRESET_FORMAT = 'scene-presets/1'`.
- `parsePreset(data, options?)` -> a frozen deep copy of a complete stored preset, validated.
  This is the deserialise-side gate: anything loaded from JSON goes through here.
- `createPreset(name, view, options?)` -> a stored preset built from a live view
  `{camera, region?, layers?, labels?, scrub?}`. Defaults: `region: null`, all layers visible,
  `labels: {max: MAX_LABELS}`, `scrub: null`. `camera` is required. The built preset is validated
  by `parsePreset`, so a live camera state outside the configured limits is refused here — save
  states the camera piece already clamped.
- `createPresetForRegion(name, regionId, rects, view?, options?)` -> a preset whose camera is the
  camera piece's `poseForRegion(regionId, {regions: rects})` pose (rect centre, fitted radius)
  with `view.azimuth`/`view.polar` (defaults 0 / 0.65) and the usual view defaults for layers,
  labels and scrub; `region` records `regionId`. `rects` is a layout-rect collection (array,
  Map or object) as `poseForRegion` accepts.
- `serializePreset(preset, options?)` -> canonical JSON string of the validated preset.
  `deserializePreset(textOrObject, options?)` -> validated frozen preset from a JSON string or a
  plain object (copied, never aliased).
- `applyPreset(preset, env?, options?)` -> the resolved view
  `{name, region, camera, layers, labels, scrub}` (frozen; `camera` is a new frozen camera state).
  The preset is fully validated before anything else happens. `env` selects the apply path:
  omitted/null resolves purely (camera built with the camera piece's `createCameraState`); a bare
  camera state is treated as `{currentState}` and the preset lands through
  `planFocus(current, preset.camera, {steps: 1, limits}).at(1)` — one camera step, no animation loop of
  this piece's own, exactly on the preset pose whatever the start. A host env object may carry
  duck-typed adapters, all shape-checked before the first side effect (so a refused preset or a
  malformed adapter changes nothing):
  - `currentState` — the camera state the resolved camera is computed from (a bare camera state
    passed as `env` is shorthand for this; a bare state that also carries adapter keys is
    refused as ambiguous). A controller always focuses from its own internal state;
  - `cameraController` — a camera-piece-style controller: it must expose its landed `.state`
    and accept `focus(pose, {steps, limits})`. It is driven `focus(preset.camera, {steps: 1,
    limits})` then one `step()` under the apply limits — a controller whose own `.limits`
    differ from the apply limits is refused before it moves, and a landing off the preset pose
    is detected naming the differing camera field. `camera` (a three-camera duck type) is then
    posed from the resolved camera via the camera piece's `applyToCamera` when both are given;
  - `groups` — the scene's layer groups as a plain object or `Map` keyed by layer id; each
    preset layer's group must exist with a boolean `visible`, and is set to the preset value;
  - `scrub` — a scrubbar-shaped model `{seekTime, goLive?, bounds?/state?}` (a replay store's
    `range()` bounds are also read): a live preset needs `goLive` or a seek with readable bounds
    (it seeks the newest bound), a timed one `seekTime`/`seek`; when bounds are readable, an
    out-of-bounds `scrub.tMs` is refused before any side effect, bounds are re-read at seek
    time, and the landed cursor is verified from the adapter's `state()` when it exposes one;
  - `setLabelBudget(max)` — optional hook called with `labels.max` (a host that ranks labels
    itself can ignore this and read `labels.max` from the resolved view);
  - `invalidate()` — optional, called once after the adapters above when at least one adapter
    was applied (e.g. a scene handle's invalidate so the next frame draws the new view).
  Adapters apply in a fixed order: scrub first (its bounds can slide and its seek can fail on
  a model with nothing kept, so it lands before the camera or groups move), then camera,
  groups, label budget, and `invalidate()` last. Other env keys are ignored, so a host may
  pass a larger handle carrying these adapters. Adapter errors thrown mid-apply by the host
  itself propagate; preset and adapter validation are atomic.
- `createPresetStore(options?)` -> an in-memory store keyed by preset name:
  - `save(presetData)` -> validates, then stores; a duplicate name overwrites atomically (the
    incoming preset is fully validated before the stored entry is touched, so a refused save
    leaves the previous preset intact). Returns the stored frozen preset.
  - `saveView(name, view)` -> `createPreset` + `save`.
  - `get(name)` -> the stored frozen preset, or `undefined`. `has(name)` -> boolean.
  - `delete(name)` -> `true` iff that exact preset existed and was removed.
  - `list()` -> preset names sorted ascending (code-unit order, locale-independent).
  - `apply(name, env?, options?)` -> `applyPreset` of the stored preset, with `options` merged
    over the store's options for that one apply; an unknown name is a `RangeError` naming `name`.
  - `serialize()` -> `{"format":"scene-presets/1","presets":[...]}` with presets in `list()` order.
  - `load(textOrObject)` -> replaces the whole store from that envelope, atomically: every preset
    is validated and duplicate names refused before anything is swapped; a refused load leaves
    the current contents intact. Returns `list()`.
  - `size` — number of stored presets.

## Bench (measured 2026-12-16, run in world_lab/ with `node pieces/scene-presets/bench.mjs`)

```
{"piece":"scene-presets","presets_stored":10,"regions":10,"units":77,"invalid_plants_refused":12,"cycles":9755,"ms_per_save_apply_cycle":0.026}
```

One preset per real region (10 stored of the snapshot's 10 regions / 77 units), built through
`createPresetForRegion` over the real layout rects with varied scrub shapes, label budgets and
layer sets. All 12 invalid plants (unknown region, zoom above/below bounds, polar and azimuth
out of bounds, non-numeric target, unknown and missing layer, label budget above the cap and
fractional, malformed scrub live-with-tMs and negative tMs) were refused with the field named,
and every refused apply against the bench's counting host env (groups + label-budget hook)
fired no adapter and changed no group — the bench throws `bench broken:` rather than print if
any guard fails. Counts above
are exact; cycles and ms per save/apply cycle move with machine load (a cycle is one atomic
overwrite-plus-apply), on the order of a few hundredths of a millisecond.

## Tests

`world_lab/test/scene-presets.test.mjs` covers: `createPreset` defaults and deep freezing (input
never aliased or mutated); exact save/apply round-trips (pure, from a bare camera state, and via
the store); exact serialise/deserialise round-trips standalone and through the store envelope;
30 invalid-field plants (unknown region, zoom/polar/azimuth out of bounds or NaN, malformed
target, unknown/missing/non-boolean layers, label budget out of range or fractional, six
malformed-scrub shapes, bad version, empty/blank name, unknown fields at every level) each
refused with the field named via `parsePreset`, via `store.save` (previous preset intact), and
via `applyPreset` against a counting host env (no adapter fires, groups and controller state
unchanged), plus scrub bounds refused against explicit `scrubBounds` and against a real
scrubbar model's own window; exact landing from a different camera state through all three
camera-piece paths (planFocus steps:1, a real controller's focus+step, and `applyToCamera` on a
real three PerspectiveCamera, with finite/no-drift checks); delete removing exactly one preset,
sorted listing, and atomic-overwrite duplicate saves; `createPresetForRegion` over the real
snapshot's layout rects; group/label-budget/scrub/invalidate adapters firing exactly once;
atomic refused store loads (bad preset, duplicate names, bad format, invalid JSON); custom
limits/regions/layers and target-bounds refusals; one preset per real region round-tripping
through the store envelope and landing on its rect centre; malformed host adapters refused
before anything moves (mismatched controller limits, frozen or non-writable groups, a frozen
camera, stateless or stale-state controllers, an ambiguous bare-state env); scrub adapter
shapes (`range()`/`seek`, live-via-seek, bounds sliding between validation and seek, an empty
scrub model); `-0` normalisation; and custom-config stores with per-apply option merges.

## CONTRACT ASK

None for this piece's own work: region ids come from the contract
(`src/feed/contract.js:13-25`) and no feed field carries camera, layer, label-budget or scrub
state — presets are per-seat view bookmarks, serialisable so a seat can share one by JSON. If the
Suite ever wants presets as feed truth (shared/admin-mirrored views), that is a feed addition
engine should decide explicitly; see the camera piece's CONTRACT ASK, which this piece inherits.
