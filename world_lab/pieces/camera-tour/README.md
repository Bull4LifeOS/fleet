# piece: camera-tour — an ordered playlist tour over saved scene presets

## Review (row t_261216165046bd5e04, PHONE-REVIEW — not a defect)

Not a defect: a `startName` absent from a non-empty playlist is refused at construction with `RangeError` naming `startName` before placement, so the wrapped scan always receives a numeric `startIndex` and never computes `NaN`.

## Fix (row t_261216100226197fbb, PHONE-REVIEW)

Fixed: construction placement wrapped round the playlist — the initial scan starts at `startName`, continues past the end and back to the stop before it, so a deleted stop named by `startName` no longer reports the whole tour `empty` with surviving earlier stops recorded as skipped: placement lands on the first surviving stop, and only an all-deleted playlist reports `empty`.

## STUDY note (FIRST-GO, five parts)

Written before the first code line of this row (2026-12-16). The kit preamble names
`tools/test_study_door.py` as this note's check; measured in this checkout it is absent (per the
scene-presets piece's precedent, `pieces/scene-presets/README.md:3-9`), so the note ships inside this
README and the operative checks are the row CHECK, the full `node --test` suite,
`python3 -m pytest -q`, and the gates in `GATES.md`. No web research: this piece is internal
composition over two landed sibling pieces and the pinned snapshot, so library usage means the
landed code below, read 2026-12-16; anything outside its freshness window would be listed as
History — there is none to cite.

- **ASKS:** G-40: an ordered playlist ("tour") over the landed scene-presets piece's presets:
  step next/prev with the camera piece's transition rules, pause/resume, and a stated per-stop
  dwell; a preset deleted mid-tour is skipped-and-named, never crashed on. Pure state machine over
  (tour, index, clock) — node-tested with a fake clock, no renderer. Ship the pure module,
  `bench.mjs` (one JSON line over a 20-preset tour), this README, `GATES.md`, and
  `world_lab/test/camera-tour.test.mjs`. Import siblings, never edit them; keep every other piece,
  `src/feed/` and `data/` untouched.
- **BEST:** Reuse the landed grammars instead of inventing new ones (probed 2026-12-16; `tour`
  appears nowhere in `world_lab/` outside route-planner's "detour" — greenfield): preset shape and
  `name` key, strict validation and `createPresetStore` `get`/`delete` from scene-presets
  (`pieces/scene-presets/scene-presets.mjs:248,276,649-684`); transitions via the camera piece's
  `planFocus(from, preset.camera, {steps, limits})` — endpoint-exact, azimuth shortest-arc, radius
  log-space (`pieces/camera/camera.mjs:508-545`), whose 30-step default (~0.5 s at 60 fps,
  `camera.mjs:36`) becomes this piece's stated frame budget. The camera controller is deliberately
  not driven: it has no queue and `applyPreset` forces `steps:1` (instant), so a tour chains
  `planFocus` legs itself and may animate layers-by-proxy later. Fake-clock idiom from the rest
  piece (`pieces/rest/rest.js:222-268`, used in `test/camera.test.mjs:427-477`): time enters only
  as tick deltas, paused ticks render 0 frames, resume discards the paused stretch (the rest
  loop's `dt=0` reset, `rest.js:144`, achieved here by construction). Store-order warning honoured:
  `store.list()` is name-sorted (`scene-presets.mjs:687-689`), so tour order is the caller's
  explicit playlist order, never the store's.
- **DATA:** Real snapshot `data/snapshot/world.json` (schema `b4l-world/1`, cut 2026-12-15,
  probed 2026-12-16): 10 regions R1-R10, 77 agents, 239 jobs, 76 meters, 5 machines, 100 open
  rows. The contract carries region ids only — no camera/preset/tour fields
  (`src/feed/contract.js:10-119`), so presets arrive as scene-presets data (per-seat view state,
  not feed truth) and the bench builds its 20 presets from the real snapshot's layout rects
  through `createPresetForRegion`. Node >= 22, ESM (`"type":"module"`), three 0.186.1 pinned in
  `world_lab/package.json:5,18` — this piece imports no three and no DOM.
- **PLAN:** TDD, one rule at a time, red first. (1) This note and `GATES.md`, then
  `test/camera-tour.test.mjs`: next/prev walk the playlist order exactly; stop-at-ends by default
  and wrap when `wrap:true`, both tested at both ends; `goto(name)` lands exactly on the named
  preset's camera state after its budgeted transition; every leg renders <= frameBudget frames
  (fake-clock tick frames counted per leg) and 0 frames while paused; a preset deleted from the
  backing store mid-tour is skipped and named in `report()`, an all-deleted tour reports `empty`
  and never throws; pause freezes the dwell countdown (no auto-advance while paused, resume
  continues the remainder, paused time discarded); invalid configuration refused with the field
  named and state untouched. (2) `camera-tour.mjs`: `createCameraTour` pure state machine —
  entries normalised to ordered `{name, dwellMs}`, presets resolved live on every attempt (store
  `get`, a `resolvePreset` function, or the construction array), `planFocus` legs chained on
  completion, `tick(ms)`/`pause()`/`resume()`/`next()`/`prev()`/`goto(name)`/`state()`/`report()`.
  (3) `bench.mjs` with guards before any number prints: 20 presets from the real snapshot, a full
  auto-played tour, per-leg budget asserted, then wall-clock ms per transition. (4) Measured
  numbers here, gates filled, commit.
- **DONE-10/10:** next/prev walk the order exactly, stop-or-wrap per the stated rule tested at
  both ends — test + G1. `goto` lands exactly on the named preset's camera state — test + G2.
  Every transition respects the stated frame budget and renders 0 frames while paused — test + G3.
  A mid-tour deletion is skipped and named in the report; all-deleted reports empty, never
  throws — test + G4. Pause freezes dwell; resume continues the remainder — test + G5. Bench
  prints one JSON line with stops, transitions, frames total, ms per transition over a 20-preset
  tour — test + G6. The whole `node --test "test/*.test.mjs"` suite and `python3 -m pytest -q`
  pass with no edit outside FILES — gates G7/G8/G9/G10.

DECIDED: tour ends **stop, not wrap, by default** (`wrap:false`) — a finite playlist played
through ends `done` at its last stop; `wrap:true` loops and counts wraps. Manual next/prev at an
end follow the same rule and are no-ops (state unchanged) when stopping. DECIDED: the frame budget
is **per transition** — `frameBudget` default 30 (the camera piece's `DEFAULT_FOCUS_STEPS`), a
leg renders exactly `transitionFrames` frames (default = the budget) and a leg configured above
the budget is refused at construction naming `frameBudget`; the budget never caps a whole tour.
DECIDED: dwell is per stop — `dwellMs` default 2000 ms, overridable per entry
(`{name, dwellMs}` / `{preset, dwellMs}`) because preset data refuses unknown keys, so dwell
cannot live on the preset itself. DECIDED: manual navigation mid-transition cancels the leg and
replans from the current interpolated pose (the camera piece's interrupt semantics); a cancelled
leg does not count as a transition. DECIDED: a preset is **deleted** when the live resolver
returns `undefined`/`null` for its name (or `removePreset(name)` marked it); discovery names it
in `report().skipped` exactly when a walk attempts it, and the walk continues to the next
surviving stop. An invalid preset from a resolver is not a deletion — it throws naming the field,
state untouched. DECIDED: `goto` to a name not in the playlist is a `RangeError` naming it (state
untouched); `goto` to a deleted playlist preset records it skipped and stays on the current stop.
DECIDED: duplicate names in one tour are refused at construction — a playlist entry is identified
by name (`goto`, visited, skipped), so a repeat would make those reports ambiguous. DECIDED:
`store` and `resolvePreset` are mutually exclusive (two live sources for one name would make
"deleted" ambiguous); the construction array is the fallback resolver.

## API

`world_lab/pieces/camera-tour/camera-tour.mjs` is a pure state machine: it imports the camera
piece's `planFocus` legs and the scene-presets piece's `parsePreset` validation, owns no clock,
timer, renderer or DOM, and never mutates a preset it is handed. Time enters only as `tick(ms)`
deltas from the host (a fake clock in tests, a render-loop frame delta in the Suite).

- `createCameraTour(options)` -> a frozen tour handle `{tick, pause, resume, next, prev, goto,
  removePreset, state, report}`. Options (unknown keys refused naming `options.<key>`):
  - `presets` (required) — the ordered playlist. Entries are preset name strings, full preset
    objects (scene-presets shape, validated by `parsePreset` and copied), or wrappers
    `{name, dwellMs}` / `{preset, dwellMs}`. Duplicate names are refused. Playlist order is the
    tour order — a store's name-sorted `list()` is never used as order.
  - `dwellMs` — default per-stop dwell (`DEFAULT_DWELL_MS = 2000`); a wrapper's own `dwellMs`
    overrides it for that stop. Dwell lives on the wrapper because preset data refuses unknown
    keys.
  - `frameBudget` — stated per-transition frame budget (`DEFAULT_FRAME_BUDGET = 30`, the camera
    piece's `DEFAULT_FOCUS_STEPS`); `transitionFrames` — frames per leg (default = the budget,
    an integer `1..frameBudget`, refused above it naming `transitionFrames`).
  - `frameMs` — simulated ms per transition frame (default `1000/60`); `wrap` — loop at the
    ends instead of stopping (default `false`); `autoplay` — start playing at the first stop
    (default `true`; `false` starts paused); `limits` — camera limits forwarded to preset
    validation and `planFocus`; `startName` — playlist name to start on (refused if absent);
   when the named stop is deleted, the initial placement wraps round the playlist to the
    first surviving stop.
  - Live preset source, exactly one: `store` (a scene-presets store, read through its `get`) or
    `resolvePreset(name)` returning a preset object or `undefined`/`null` for deleted. Passing
    both is refused. With neither, preset objects handed in at construction are the source
    (copied); bare name strings then resolve to nothing and the tour reports `empty`.
- `tick(ms)` -> snapshot (below) plus `framesRendered` (frames rendered by this tick) and
  `changed`. `ms` must be a non-negative finite number (`RangeError` naming `ms` otherwise).
  Dwell countdown and transition frames consume the ms in order — leftover ms after a leg lands
  flows into the next dwell in the same tick, and a sub-frame remainder carries within the leg.
  While paused (or `done`/`empty`) a tick renders 0 frames, changes nothing and discards its
  ms: `resume()` continues the exact remainder. Automatic advance happens only here: when a
  dwell expires the tour heads for the next surviving stop.
- `next()` / `prev()` -> snapshot. Walk one stop in playlist order from the current stop (the
  destination while a leg is flying), skipping deleted presets. At an end: `wrap:true` wraps
  (counted in `report().wraps`), otherwise a no-op with the dwell untouched. Mid-leg navigation
  cancels the leg and replans from the current interpolated pose — the camera piece's interrupt
  semantics; the cancelled leg renders no further frames and does not count as a transition.
  Navigation while paused re-aims the leg but renders nothing until `resume()`.
- `goto(name)` -> snapshot. Begins a budgeted leg from the current pose to the named playlist
  preset; on landing, the camera is exactly that preset's camera (`planFocus` endpoint). A name
  outside the playlist throws `RangeError` naming it with state untouched; a deleted playlist
  preset is recorded in `skipped` and the tour stays (an in-flight leg keeps flying). Going to
  the stop already dwelt on (or already flying to) is a no-op.
- `pause()` / `resume()` -> snapshot. Idempotent. Pause freezes the dwell countdown and any
  leg mid-flight (`framesIntoTransition` preserved); resume continues both.
- `removePreset(name)` -> `true` iff newly marked. Marks the preset deleted as if removed
  from its store; the next walk that attempts it skips and names it. A leg already flying to
  it still lands on its snapshot (deletion takes effect at the next attempt). Unknown names
  throw `RangeError` naming them.
- `state()` -> a frozen snapshot `{status, paused, wrap, index, name, originIndex, originName,
  camera, dwellRemainingMs, framesIntoTransition, transitionSteps, stops, visited, skipped,
  transitions, frames, wraps, framesRendered: 0, changed: false}`. `status` is `'dwell'`,
  `'transition'`, `'done'` or `'empty'`; `name`/`index` are the stop dwelt on or headed to
  (`originName`/`originIndex` the leg's start, during a transition only); `camera` is the
  current frozen camera-piece state. Snapshots are fresh frozen copies — input presets are
  never aliased or mutated.
- `report()` -> a frozen tour report `{status, paused, empty, done, wrap, stops, playlist,
  current, index, visited, skipped, transitions, frames, wraps, maxTransitionFrames,
  dwellRemainingMs, frameBudget, transitionFrames, frameMs, dwellMs}`. `visited` lists every
  landed stop in landing order; `skipped` names every deleted preset a walk attempted, in
  encounter order. When no playlist preset survives, the status is `empty`, `current` is
  `null`, every playlist name is named in `skipped`, and the camera rests at the last landed
  pose (the default pose if none ever landed); `tick`/`next`/`prev` are then harmless no-ops
  that never throw.

Legs are camera-piece `planFocus` plans from the current pose to the preset's camera with
`steps = transitionFrames`: `at(0)` is the current pose and the final frame is exactly the
preset pose (azimuth shortest-arc, radius log-space, per the camera piece). A leg whose goal
already equals the current pose completes instantly — 0 frames, still counted as a transition
and a visit — per the camera piece's "skip focusing when already there". A preset that fails
`parsePreset` validation is not a deletion: resolving it throws naming the field (e.g.
`camera.polar`) with tour state untouched.

## Bench (measured 2026-12-16, run in world_lab/ with `node pieces/camera-tour/bench.mjs`)

```
{"piece":"camera-tour","stops":20,"transitions":19,"frames_total":228,"ms_per_transition":0.0317,"frame_budget":12,"transition_frames":12,"dwell_ms":100,"skipped":0,"regions":10,"units":77,"repetitions":415}
```

A 20-preset tour (two pose variants per real snapshot region, built through
`createPresetForRegion` over the real layout rects) auto-played with a 100 ms dwell per stop and
a 12-frame leg budget at a simulated 10 ms per frame: 19 transitions, 228 frames total (exactly
19 x 12), 0 skipped. The bench throws `bench broken:` rather than print if any run ends other
than `done`, visits out of order, skips a stop, exceeds the budget on any leg, or lands anywhere
but exactly on the last preset's camera. `repetitions` and `ms_per_transition` move with machine
load (415 whole-tour runs timed to clear 250 ms); milliseconds per transition are on the order
of a few hundredths.

## Tests

`world_lab/test/camera-tour.test.mjs` covers: construction landing instantly on the first
preset with frozen, non-aliased snapshots; next/prev walking the order exactly with the stop
rule at both ends by default and the wrap rule at both ends with `wrap:true`; `goto` landing
exactly on the named preset's camera (and instantly with 0 frames when already at that pose);
mid-transition replans from the interpolated pose with cancelled legs uncounted; the frame
budget per leg (fake-clock frames counted tick by tick, a full-budget 30-frame leg, an
over-budget leg refused) and 0 frames rendered while paused, dwelling or done; pause freezing
both the dwell countdown (no auto-advance, resume runs the remainder, paused time discarded)
and an in-flight leg, plus manual navigation while paused rendering nothing; auto-advance on
dwell expiry through to `done`, per-stop dwell overrides, and reviving a finished tour with
`prev`; a preset deleted from a real preset store mid-tour skipped and named in the report,
`removePreset` marking (including a leg already flying to the deleted preset landing, then
skipping it on the way back), `goto` to a deleted preset staying put while naming the skip,
and an all-deleted tour reporting `empty` — at construction and mid-tour — without ever
throwing; construction placement wrapping from a deleted `startName` to the first surviving
stop (at the playlist end and mid-playlist), an all-deleted playlist with a valid `startName`
still reporting `empty` with every name skipped, and a live `startName` landing exactly on the
named stop; invalid configuration plants (missing/non-array presets, duplicates, negative dwell,
zero `frameMs`, zero/fractional budgets, non-boolean `wrap`, `store`+`resolvePreset` together,
unknown option/wrapper keys, bad `startName`, an invalid preset object, bad `tick(ms)`) each
refused with the field named, and an invalid resolver preset throwing `camera.polar` rather
than silently skipping; fake manual-clock deltas (the rest piece's `createManualClock`) driving
the tour frame by frame to `done` and rest; and a tour over the real snapshot's ten region
presets landing exactly on each region pose.

## CONTRACT ASK

None for this piece's own work: region ids come from the contract
(`src/feed/contract.js:13-25`) and no feed field carries camera, preset or tour state — presets
are per-seat view bookmarks (see the scene-presets piece's CONTRACT ASK, which this piece
inherits), and a tour is local playback state over them. If the Suite ever wants tours as feed
truth (shared/admin-mirrored playback), that is a feed addition engine should decide
explicitly.
