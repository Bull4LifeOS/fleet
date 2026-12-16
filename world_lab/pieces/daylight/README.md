# piece: daylight — time-of-day light from the replay clock

The scene's light (sun angle and intensity, sky tint) as a pure function of the replay journal's
clock: scrubbing `seek(t)` moves the light along one fixed 24 h curve, at LIVE the light follows
the journal head, and at rest (the clock does not move) it renders 0 frames. Extends the landed
replay piece (`../replay/`) additively — its `at(seq)`/`seek(t)` API and tests are untouched.

## STUDY note (FIRST-GO, five parts, 2026-12-16)

- **ASKS** (the brief's DONE WHEN, restated as testable rules):
  1. `light(t)` deterministic and periodic over 24 h — same clock reading, same light; tested at
     12 clock readings incl. midnight and noon.
  2. Scrubbing the journal backward moves the light backward along the same curve: `seek(t)` then
     back to `t` gives identical light (no hysteresis).
  3. At LIVE with a frozen head clock the light renders 0 frames over a scripted idle window
     (fake timers); one clock tick renders its frames, then stops.
  4. Out-of-range/NaN clock input clamps to the nearest valid light, never throws, never emits
     NaN angles.
  5. `node pieces/daylight/bench.mjs` prints one JSON line `{"piece":"daylight",...}` with the
     frames of a scripted 24 h scrub, ms per light computation, and idle frames.
  6. `cd world_lab && npm ci --ignore-scripts && node --test "test/*.test.mjs"` passes, and
     `python3 -m pytest -q` passes with no edit outside `FILES`.
- **BEST** (what the readers found, 2026-12-16, in-repo):
  - Replay is pull-only: *"Pure in-memory; no I/O, no timers"* (`../replay/replay.js:8`); stream
    time is epoch ms (`#newestAtMs`, `replay.js:58`), `seek(t)` has floor semantics and throws
    `RangeError` outside the kept range (`replay.js:223-233`). There is no clock/LIVE/frame API in
    replay or in the contract (`../../src/feed/contract.js`) — LIVE is the scrubber's cursor
    state (`../scrubbar/scrubbar.js:206,272,298-305`), so daylight extends replay from outside
    (additive new module + controller), never by changing `seek`. Clamping belongs in the
    daylight controller, because scrubbar's re-clamp-on-`RangeError` retry depends on `seek`
    throwing (`scrubbar.js:230-241`).
  - House pure-piece shape: imports nothing, frozen result objects
    (`../camera/camera.mjs:1,84-91`), frozen constant tables (`pieces/weather/weather.mjs:25,49`),
    caller-owned render loop invalidated once per change, 0 frames at rest
    (`../rest/rest.js:1-8`; `../weather/README.md` render-on-change pattern), fake time via
    `createManualClock` (`rest.js:222-268`), bench = one JSON line with hard guards that throw
    instead of printing a lying rate (every sibling bench).
  - No daylight/sun/lighting code exists anywhere in the repo (grep 2026-12-16); all scene
    materials are unlit `MeshBasicMaterial` (`../scene/scene.mjs:221,227,233`), so the pure
    numbers are the deliverable and a three.js rig is an optional applicator (see History).
  - Sun model (reader-prototyped 2026-12-16, anchors computed by executing the formulas):
    stylized equinox arc — hour angle `φ = π·(h−12)/12`, elevation `(π/3)·cos φ` (±60°),
    compass azimuth `π+φ` wrapped, sun direction `(cos ε·sin α, sin ε, −cos ε·cos α)`,
    `dayFactor = clamp01(sin ε / sin(π/3))`, twilight band 12° around the horizon, sky tint by
    piecewise-linear keyframes symmetric about noon. Exact anchors: noon ε=60° intensity 3.0;
    06:00/18:00 ε=0° due east/west; 08:00 intensity √3 ≈ 1.732.
- **DATA**: real snapshot `../../data/snapshot/world.json` (read 2026-12-16): `at`
  `2026-12-15T19:34:26Z`, 10 regions, 77 units, 239 jobs, 76 meters, 5 machines, 100 quests.
  Versions pinned in `../../package.json:14-21`: three 0.186.1, vite 7.3.6, svelte 5.57.1
  (Context7 queried 2026-12-16: no indexed 0.186.1 snapshot — current three docs served, so
  three API shapes were checked against current docs and the repo pin; repo evidence wins).
  Delta with `ops: []` is valid (`../../src/feed/apply.js:18-33`), so a real `ReplayBuffer`
  can be driven hourly in tests/bench without inventing feed traffic.
- **PLAN**: `daylight.mjs` (imports nothing):
  - Pure core `lightForHour(h)` + `light(t)` where `t` is a replay clock reading (epoch ms |
    Date | ISO string | `{at}` snapshot/delta-like | `{atMs}`), plus `hourOfDay(t)`. All return
    one frozen light object; no module state, no wall clock, no randomness — scrubbing backward
    is the same curve by construction.
  - `createDaylightController({journal, clock, onLight, renderLoop, utcOffsetMinutes})`:
    LIVE follows the journal head (`range().to_at`, else `at(seq).at`), `seek(t)` clamps into
    the journal's seekable range (probed from `seek()` itself, so after eviction it is the
    seek edge, not the folded base) and leaves LIVE, `update()` emits + invalidates exactly
    once per changed light and nothing when the clock is frozen.
  - `createDaylightRig(THREE)` — injected-three applicator (DirectionalLight + HemisphereLight
    + reused sky `Color`), duck-typed through the passed-in THREE like weather/terrain rigs.
  - `bench.mjs`: real `ReplayBuffer` over the real snapshot, 24 hourly empty deltas, scripted
    24 h scrub forward and backward through the controller + rest loop on a manual clock;
    prints frames, ms/light, idle frames; throws if any guard fails.
  - `test/daylight.test.mjs`: one test per DONE WHEN rule plus rig/offset/destroy cases.
- **DONE-10/10**: every DONE WHEN line below is met with its named test passing, the bench
  prints its JSON line with `idle_frames: 0`, the full node suite and `python3 -m pytest -q`
  pass, and nothing outside `FILES` is edited (replay API untouched).

## DECIDED

- DECIDED: `light(t)` takes the replay clock reading (epoch ms, Date, ISO string, or an
  `{at}`/`{atMs}` journal state) — the brief names `seek(t)` as the clock, and replay stream
  time is epoch ms (`replay.js:223`). `lightForHour(h)` is the explicit hour-of-day core for
  tests and hosts that already hold an hour. Why: one unit story, no seq-as-time (seq is the
  ordering truth, `at` the time label — `../replay/README.md:32-33`).
- DECIDED: NaN / ±Infinity / unparseable clock input sanitizes to the epoch (hour 0, midnight
  UTC) light and never throws, overriding the house throw-on-junk-time idiom
  (`replay.js:25-32`) for this piece only — DONE WHEN 4 requires it. Finite times wrap
  periodically (24 h), so "out of range" can only mean the journal window, where the
  controller clamps to the nearest kept bound.
- DECIDED: UTC is the default day phase; `utcOffsetMinutes` (wrapped to a day, garbage → 0)
  is a caller option. No timezone/latitude/longitude exists in the contract
  (`contract.js:33-47`), so the piece invents none (CONTRACT ASK records the feed-row need).
- DECIDED: the controller never owns a timer or loop and never reads wall time; the host calls
  `update()` when the journal moves and owns the wake-up cadence (decision 8: render on
  change, 0 frames at rest, one journal — reconstructed from in-repo precedent, see
  `../scene/README.md` and `../rest/rest.js:1-8`; the wave-2 brief itself is not in this
  checkout).
- DECIDED: a throwing `onLight` callback still invalidates the render loop exactly once
  (try/finally in `emit`): the light has changed and a later `update()` at the same clock
  correctly reports no change, so skipping the invalidation would lose the frame forever.

## API

Module `daylight.mjs` (imports nothing; named exports only).

- `light(t, opts?)` — the light for a replay clock reading: epoch ms | `Date` | ISO string |
  `{at}` (a replayed snapshot/delta state) | `{atMs}`. Junk/NaN/±Infinity sanitize to midnight
  UTC; finite times wrap with a 24 h period. `opts.utcOffsetMinutes` shifts the day phase
  (finite offsets wrap onto a day, garbage → 0). Never throws, never emits NaN.
- `lightForHour(h, opts?)` — the same frozen light from an hour of day (any finite real,
  wrapped; junk → 0). `hourOfDay(t, opts?)` — just the wrapped hour in [0, 24).
- Light object (frozen, with frozen `sunDirection`/`skyTint`): `hour`, `phase`
  (`night|dawn|day|dusk`), `elevationRad` (±60°), `azimuthRad` (compass, 0=N), `sunDirection`
  {x,y,z} unit toward the sun (+x east, +z south), `dayFactor` 0..1, `sunIntensity` 0..3,
  `ambientIntensity` 0.20..0.60, `sunColor`/`skyColor` hex ints, `skyTint` {r,g,b} 0..255,
  `isDay` (elevation > 0). Noon: elevation π/3, intensity 3, sky `0x87bfe8`; midnight:
  elevation −π/3, intensity 0, sky `0x0a0f24`, ambient 0.20; 06:00/18:00 the sun sits due
  east/west on the horizon and ambient peaks at 0.60.
- Constants: `HOUR_MS`, `DAY_MS`, `MAX_ELEVATION_RAD`, `PEAK_SUN_INTENSITY`,
  `TWILIGHT_BAND_RAD`, `SUN_COLOR_LOW`, `SUN_COLOR_HIGH`, frozen `SKY_KEYFRAMES`
  ([{hour,color}…] 0→24, symmetric about noon).
- `createDaylightController({journal?, clock?, onLight?, renderLoop?, utcOffsetMinutes?})` —
  `journal` is a replay-shaped source (`range()`/`at(seq)`/`seq`, e.g. a real `ReplayBuffer`),
  a function returning a reading, or a fixed reading (number/Date/ISO/`{at}`/`{atMs}`);
  `clock` likewise, and used when the journal is absent or unreadable. Methods:
  `update(t?)` (re-read the source — at LIVE the journal head — emit + invalidate once iff the
  light changed; an explicit `t`, including `undefined`, scrubs, clamped into the journal's
  seekable window), `seek(t)` =
  `update(t)`, `goLive()` (follow the head again; leaves LIVE state as the scrubber does),
  `destroy()` (idempotent; later calls are no-ops). Getters `light` (null before the first
  emit), `live`, `destroyed`, `framesRendered`; `stats()` → `{framesRendered, updates, live}`.
  Returns `{light, changed, frames}` (frames 0 or 1). Config errors (non-function `onLight`,
  a `renderLoop` without `invalidate()`) throw `TypeError`; clock input never throws.
- `createDaylightRig(THREE, {distance=100}?)` — injected-three applicator returning frozen
  `{sun, hemisphere, sky, distance, update(lightValue)}`: `update` aims the `DirectionalLight`
  along `sunDirection`, sets intensities/colours (`sun.visible=false` when intensity is 0, so
  a below-horizon sun never shines from underground), and sets the reused `sky` Color for use
  as `scene.background`. A malformed light value throws `TypeError` (programmer error, unlike
  clock input). No renderer is created.

## Bench (measured 2026-12-16, run `node pieces/daylight/bench.mjs` in world_lab/)

```
{"piece":"daylight","story":"real ReplayBuffer over the real snapshot, 24 hourly deltas, scrub 0..24h..0 through the controller + rest loop on a manual clock, then a 60 s idle window","scrub_seeks":49,"frames":49,"scrub_frames":48,"idle_frames":0,"ms":0.005862,"simulated_idle_ms":60000,"snapshot":{"units":77,"jobs":239,"meters":76,"machines":5,"quests":100}}
```

49 scripted seeks (0…24 h forward, 23…0 h back) draw 48 scrub frames plus the initial LIVE
frame = 49 loop frames total; the first seek lands on the LIVE head's own light (offset 0 vs
the offset-24 h head is the same reading mod 24 h) so it correctly draws none. The bench then
returns to LIVE and runs a 60 s idle window at the frozen head: 0 frames. Repeat runs measured
identical frame counts with `ms` per light computation between 0.0035 and 0.0084 (10,000
alternating-hour calls). The bench throws — printing nothing — if loop frames diverge from
controller emits, if invalidations ≠ frames (exactly-once), if idle frames ≠ 0, or if a frame
is still pending after the idle window.

## Tests (`../../test/daylight.test.mjs`, node:test, 11 tests)

1. Deterministic/periodic over 24 h at 12 readings incl. midnight and noon (DONE WHEN 1).
2. Backward scrub = same curve, pure and through a real `ReplayBuffer` + controller, and
   `light(buffer.seek(t))` agrees with `light(t)` (DONE WHEN 2).
3. LIVE frozen head: 0 frames over a scripted 60 s idle window on the rest manual clock; one
   tick → exactly one frame, then silence (DONE WHEN 3).
4. NaN/±Infinity/junk clock input → midnight light, never throws; extreme finite times stay
   finite; controller seeks clamp to the journal window (DONE WHEN 4).
5. Exact anchors (noon/midnight/horizon/symmetry/unit direction, √3 at 08:00).
6. Input forms agree (epoch ms/Date/ISO/`{at}`/`{atMs}`); utc offset shifts and wraps.
7. Controller window clamping, LIVE head following, emit-once semantics, throwing-`onLight`
   invalidation, destroy.
8. Rig on real three 0.186.1 lights with no renderer; junk light/rig refused.
9. Frozen results/constants; module source carries no wall clock, randomness or timers.
10. Post-review hardening: seek clamps to the *seekable* edge after eviction (probed from a
    real `ReplayBuffer.seek`), every promised source form (fixed Date/`{at}` journal, `clock`
    option + fallback, throwing clock, seek-to-head stays LIVE, `seek(undefined)` clamps),
    circular/throwing-getter clock objects, and the horizon epsilon (06:00 is exactly
    intensity 0 / not-day).
11. Fractional seekable window of width between 1 and 2 ms: `journalBounds()` terminates
    at the first seekable edge with no repeated probe (fix row
    t_26121607023259468b).

## CONTRACT ASK

1. **Ticking-LIVE cadence (engine decides):** daylight today follows the journal head, so
   between deltas the sun stands still, and the host calls `update()` when the journal moves.
   A wall-clock-ticking sun would need a decided cadence and a wake owner (host scene, or a
   future rest-loop wake-at) — decision 8 forbids a piece-owned timer, so none is added here.
2. **Sun-input feed row:** the contract carries no latitude/longitude/timezone/sunrise
   (`../../src/feed/contract.js:33-47`). A real ephemeris needs a source+age feed row; until
   then the arc is a documented stylized equinox in UTC + caller offset, never a guessed
   location.
3. **Scene part + lit materials:** promote a `daylight` part in the scene piece and swap at
   least the ground/region materials from unlit `MeshBasicMaterial` to lit ones, or the sun
   intensities move nothing today — only `skyColor` (background/fog) is visible. The rig is
   ready for that port; the pure numbers do not change.
4. **Formalize `Snapshot.seq`** (already filed by feed-client/scene): daylight's primary head
   read is `range().to_at`, so it is not blocked, but the `at(seq)` fallback would be
   canonical too.

## STUDY note (fix row t_26121607023259468b, before first code edit, 2026-12-16)

- **ASKS**: (1) Reproduce with a RED node test in `../../test/daylight.test.mjs` the hang in
  `journalBounds()` (`daylight.mjs:301-336`) for a fractional seekable window of width
  between 1 and 2 ms; (2) fix only that midpoint line; (3) every other test stays green and
  the piece `README.md` says in one line what was fixed. Nothing outside
  `pieces/daylight/` and `../../test/daylight.test.mjs` changes.
- **BEST**: Peer binary searches bisect integer indices, so the midpoint is strictly inside
  (`../replay/replay.js:35-44`: half-open `[lo,hi)` with `a = m + 1`). Daylight bisects
  timestamp values, and `strictClockMs` passes finite numbers through unchanged
  (`daylight.mjs:103`), so fractional endpoints are legal input the old
  `bad + Math.floor((good - bad) / 2)` cannot progress on when `1 < good - bad < 2`
  (floor is 0, `mid == bad`, `bad` is unseekable by invariant, loop repeats forever).
- **DATA**: Callers are only `journalHeadMs()` and `clamped()` inside the controller
  (`daylight.mjs:354,386`); `journalBounds` is unexported. Existing coverage is 10 tests;
  the only seekable-edge case is hourly-integer (test 10, edge `base+4h`), so no fractional
  window is exercised today. Real `ReplayBuffer.range()` returns ISO strings (integer ms),
  but a numeric fractional `range()` is accepted by `strictClockMs`, which is the defect path.
- **PLAN**: Add test 11 with a fake journal (numeric fractional bounds, `seek` throws below
  a threshold) covering widths 1.5 / 1.5 / 2.5 ms with thresholds at `hi`, at `lo+1`, and
  at `hi`; the fake answers a repeated probe as seekable so the old code fails the edge
  assertion instead of hanging the suite (correct code never re-probes a point). Then force
  the midpoint step to at least 1 ms — inside the loop `good - bad > 1`, so `bad+1 < good`
  and both branches strictly shrink the interval; for width ≥ 2 the floor step is already
  ≥ 1, so integer probe sequences are unchanged. Verify RED on the old line, GREEN after,
  full node suite plus `python3 -m pytest -q`.
- **DONE-10/10**: test 11 is RED before the fix (bounded, not a hang) and GREEN after; the
  old-line revert is re-checked RED; `node --test test/daylight.test.mjs`, the full
  `node --test "test/*.test.mjs"` suite and `python3 -m pytest -q` pass; the one-line fix
  is recorded under History; no file outside the brief's `FILES` is edited.

## History

- Fixed `journalBounds()` hanging forever on a fractional seekable window 1-2 ms wide: the
  binary-search step is now at least 1 ms, so the midpoint always advances past `bad`.
- 2026-12-16 v1 (this row): pure `light(t)` + journal controller + injected-three rig.
  three is pinned at 0.186.1 (`../../package.json:16`); Context7 had no indexed 0.186.1
  snapshot on 2026-12-16 (current docs served), so rig API shapes were checked against the
  current docs and verified by driving real three 0.186.1 lights headless in test 8.
