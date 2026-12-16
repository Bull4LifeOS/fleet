# piece: minimap-viewport — minimap viewport sync from saved camera presets

A saved scene preset (the scene-presets piece's shape) bookmarks a camera
`{target, azimuth, polar, radius}` (the landed camera piece's grammar). This
piece turns that camera into the minimap's viewport rectangle — pure projection,
no renderer — and maps a query rectangle back to the nearest preset whose
viewport matches within a stated tolerance, for click-to-jump in the minimap.

## STUDY note (FIRST-GO, five parts)

Written before the first code line of this row (2026-12-16). The kit preamble
names `tools/test_study_door.py` as this note's check; measured in this checkout
it is absent (per the minimap and scene-presets pieces' precedent), so the note
ships inside this README and the operative checks are the row CHECK, the full
`node --test "test/*.test.mjs"` suite, `python3 -m pytest -q`, and the gates in
`GATES.md`.

- **ASKS:** G-46: one piece in `world_lab/pieces/minimap-viewport/` plus
  `world_lab/test/minimap-viewport.test.mjs`. Pure logic (no three.js, no DOM,
  no renderer): (a) `cameraFrame` derives the world frame a preset camera sees
  on the ground plane from a stated derivation (orbit height above ground =
  `target.y + radius * cos(polar)`, viewport centred on the target's ground
  position, half-extent equal to that height); (b) `cameraToMinimapRect`
  projects that frame through the landed minimap piece's `frameToMinimapRect`
  and clamps to the scene bounds and the canvas, so extreme cameras yield no
  NaN and no negative sizes; (c) `nearestPreset` returns the nearest preset
  only within the stated tolerance (default 8 px), otherwise `null` plus the
  nearest distance — never a guessed preset; (d) `rectDistance` states the
  matching metric (centre distance plus width/height mismatch in pixels).
  Ship tests for every rule, a bench printing one JSON line, and this README.
  Import the landed minimap and scene-presets pieces; never edit their folders.
  No edit outside FILES; a contract change goes under CONTRACT ASK below.

- **BEST:** Reuse the landed grammars instead of inventing new ones (probed
  2026-12-16: no viewport-sync code exists anywhere in `world_lab/`): the
  minimap piece's uniform-scale projection and `frameToMinimapRect`
  (`pieces/minimap/minimap.mjs`), the scene-presets camera shape
  `{target: {x, y, z}, azimuth, polar, radius}` and the camera piece's orbit
  grammar (`pieces/camera/camera.mjs`, camera position at
  `target + radius * (sin(polar)*sin(azimuth), cos(polar), sin(polar)*cos(azimuth))`).
  Validation idiom shared by all sibling pieces: `TypeError` for wrong type or
  shape, `RangeError` for out of range, messages naming the dotted field path,
  unknown keys refused, nothing clamped silently.

- **DATA:** Real snapshot `data/snapshot/world.json` (schema `b4l-world/1`,
  cut 2026-12-15T19:34:26Z): 10 regions R1-R10, 77 units, 239 jobs, 76 meters,
  5 machines, 100 quests. Units carry no world positions, so the bench
  synthesizes deterministic presets (grid targets over the scene bounds, radii
  and polars spanning the camera limits, azimuths spread around the circle —
  no random numbers, so counts are exact). Node >= 22, ESM, Python standard
  library only for the repo's pytest suite; this piece imports nothing but the
  minimap piece (and Node stdlib in the bench).

- **PLAN:** TDD, one rule at a time, red first. (1) `minimap-viewport.mjs`:
  `cameraFrame` hand numbers and stated derivation; validation refusals;
  `cameraToMinimapRect` hand numbers against `frameToMinimapRect`, clamping
  under planted extremes (no NaN, no negative sizes, inside canvas), raw mode
  with `clamp: false`; `rectDistance` symmetry and zero-on-identical;
  `nearestPreset` exact match returns the preset at distance 0, a far query
  returns `null` plus the nearest distance, tolerance boundary in/out,
  ties resolve to array order, precomputed `{rect}` entries, validation of
  every input; round-trip identity for planted presets. (2) `bench.mjs` with
  guards before any number prints (clamp/gain/size, round-trip, far->null),
  one JSON line. (3) README numbers from the measured bench run, GATES.md,
  full suites, commit.

- **DONE-10/10:** (1) preset camera -> minimap rect matches the minimap piece's
  `frameToMinimapRect` for the same frame — pure tests cross-checking the
  exported math; (2) rect -> nearest preset within the stated tolerance,
  outside all tolerances `null` + nearest distance, never a guess — tests; (3)
  rects clamp to scene bounds under extreme cameras, planted extremes, no NaN,
  no negative sizes — tests; (4) round-trip preset->rect->preset is identity
  for planted presets within tolerance — tests; (5)
  `node pieces/minimap-viewport/bench.mjs` prints one JSON line
  `{"piece": "minimap-viewport", ...}` with presets projected, nearest lookups,
  ms per 1,000 projections — gate; (6) `cd world_lab && npm ci
  --ignore-scripts && node --test "test/*.test.mjs"` passes and
  `python3 -m pytest -q` passes, with no edit outside FILES — gates.

## API

Pure logic (`pieces/minimap-viewport/minimap-viewport.mjs`, no three, no DOM;
imports only `frameToMinimapRect` from the landed minimap piece):

```js
cameraFrame(camera)                                  // {minX, maxX, minZ, maxZ}
  // the world frame the preset camera sees on the ground plane, unclamped;
  // half-extent = target.y + radius * cos(polar) (camera height above ground),
  // centred on {target.x, target.z}; azimuth does not change the axis-aligned
  // bounds; invalid state throws TypeError/RangeError naming the field

cameraToMinimapRect(camera, projection, { clamp = true })
  // -> {x, y, w, h} minimap pixels, clamped to the scene bounds (projection.bounds)
  // and then to the canvas [0, width] x [0, height]; never NaN, never negative
  // sizes; clamp:false returns the raw projected rectangle

rectDistance(a, b)                                   // number (pixels)
  // hypot(centre dx, centre dy) + |dw| + |dh|, the stated matching metric

nearestPreset(queryRect, presets, { projection, tolerancePx = 8 })
  // -> {preset, distance, rect}
  // preset: the nearest entry {name?, camera} or {rect} within tolerancePx,
  //   else null; distance: the nearest distance (null when no presets);
  //   rect: the matched/nearest preset's viewport rect
  // outside all tolerances returns null + the nearest distance, never a guess

DEFAULT_TOLERANCE_PX = 8                             // the stated tolerance, pixels
```

`projection` is a result of the minimap piece's `makeProjection(bounds, size)`
(`pieces/minimap/minimap.mjs`). Entry forms for `nearestPreset`:
`{name: 'regional-overview', camera: {target, azimuth, polar, radius}}` or a
precomputed `{rect: {x, y, w, h}}` already in minimap pixel space.

## Bench (measured 2026-12-16, run in world_lab/ with `node pieces/minimap-viewport/bench.mjs`)

```
{"piece":"minimap-viewport","bounds":{"minX":-120,"maxX":120,"minZ":-80,"maxZ":80},"size":{"width":240,"height":160},"tolerance_px":8,"presets":400,"presets_projected":572000,"nearest_lookups":3000,"ms_per_1000_projections":0.437,"ms_per_1000_nearest_lookups":289.88}
```

400 deterministic presets over the scene, 572k timed projections and 3000
nearest lookups (each lookup projects all 400 presets). Counts are exact;
timing fields vary run to run. Guards run first: every rect finite, inside the
canvas, non-negative sizes; round-trip identity at distance 0; a far query
returns `null` with the nearest distance. The bench throws `bench broken:`
rather than print a rate on a broken workload.

## Tests

`world_lab/test/minimap-viewport.test.mjs` (node:test): `cameraFrame` hand
numbers against the stated derivation and validation refusals;
`cameraToMinimapRect` hand numbers cross-checked against the minimap piece's
`frameToMinimapRect`, clamping under planted extremes (no NaN, no negative
sizes, inside canvas), raw `clamp: false` mode; `rectDistance` symmetry,
zero on identical rects, positive otherwise; `nearestPreset` exact match at
distance 0, far query returns `null` plus nearest distance, tolerance boundary
in and out, ties to array order, precomputed rect entries, input validation;
round-trip identity for planted presets; determinism across repeated calls.

## CONTRACT ASK

None. The piece reads the landed minimap piece's projection
(`makeProjection`/`frameToMinimapRect`) and the scene-presets camera shape
through the camera piece's grammar, and writes neither `src/feed/` nor
`data/`. If engine later wants canonical camera viewports in the feed, that is
an engine decision; this piece needs no feed change.

## FILES

world_lab/pieces/minimap-viewport/minimap-viewport.mjs
world_lab/pieces/minimap-viewport/bench.mjs
world_lab/pieces/minimap-viewport/README.md
world_lab/pieces/minimap-viewport/GATES.md
world_lab/test/minimap-viewport.test.mjs
