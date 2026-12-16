# scrubbar: the replay scrub widget on pieces/replay

A plain-DOM scrub bar over the last hour of replay deltas: a track with tick
marks where deltas cluster, drag and keyboard seeking, and a LIVE button that
jumps back to the newest state. It calls `ReplayBuffer.seek(t)` and emits the
resulting snapshot as the view state. The seek math is a pure model with no
DOM, so tests run headless in Node and the widget markup ports to Svelte as a
copy. It draws only on input: no frame loop, no timers.

## STUDY note (FIRST-GO, five parts, written before the first code line of this row)

The kit preamble names a door test for this note; measured in this checkout on
2026-12-16, that door file is absent (only a freshness helper sits beside it), the
same absence sibling pieces record. The note therefore ships in this README and
the operative checks are the row check, the full node suite, the python suite
and `GATES.md`; no claim is made that the named door test passes.

- **ASKS:** Build `world_lab/pieces/scrubbar/` plus `world_lab/test/scrubbar.test.mjs`:
  a DOM widget (no framework) with a track of the last hour, tick marks where
  deltas cluster, drag/keys to seek, a LIVE button; it calls replay's seek and
  emits the view state; it draws only on input. Done when the pure-model tests
  prove seek math, tick clustering and LIVE reset, the bench reports a
  1440-delta seek under 5 ms, and the whole world_lab suite stays green.
  Nothing outside the row's FILES changes.
- **BEST:** Build on the existing pieces, never redo them. `pieces/replay`
  already holds the deltas and answers `seek(t)` as the state after every
  kept delta at or before t, clamped to its kept range
  (`world_lab/pieces/replay/replay.js`); the widget therefore owns only the
  cursor position and must clamp before seeking, because every push moves
  the window edge. The pure-model-plus-injected-view split follows
  `pieces/rest` (injected frame source, fake clock in tests, 0 frames at
  rest) and `pieces/hud` (pure format layer, thin view), adapted here to a
  plain DOM widget with a hand-made fake document in tests instead of jsdom.
  Tick clustering is one-minute buckets merged over adjacent buckets, the
  same bucket idea the replay piece uses for its 5-minute checkpoints.
- **DATA:** Real snapshot `world_lab/data/snapshot/world.json` (schema from
  `src/feed/contract.js`, cut 2026-12-15) supplies the bench base: 1440
  one-record deltas at 2.5 s spacing span exactly the last hour, rotating over
  real records as the replay bench does. The snapshot itself carries no delta
  history (no seq field), so delta times in tests are scripted epoch-ms
  values around the snapshot time, never wall-clock reads. Seek bounds come
  from `ReplayBuffer.range()` when a replay is attached (from_at/to_at) and
  from the supplied delta times otherwise.
- **PLAN:** TDD, one rule at a time, each test watched red first.
  (1) Pure helpers: last-hour window bounds, fraction/time/position math with
  clamping, one-minute-bucket tick clustering. (2) `createScrubModel`: owns
  times, bounds, cursor and live flag; every seek clamps, calls
  `replay.seek` when attached, and emits one view state
  `{live, tMs, fraction, atMs, seq, snapshot}`; `goLive()` resets to the
  newest time; keys cover arrows, Page keys, Home/End and L.
  (3) `createScrubbar`: plain-DOM adapter over the model (track, fill,
  handle, tick marks, time label, LIVE button), pointer drag and keyboard
  input, one render per input, `destroy()` unsubscribes. (4) Bench over the
  real snapshot with 1440 deltas, then README numbers and the commit.
- **DONE-10/10:** (1) seek math tests (fractions, positions, clamping,
  replay floor semantics) pass; (2) clustering tests (dense buckets kept,
  singletons dropped, adjacent buckets merged) pass; (3) LIVE reset and
  keyboard/drag widget tests pass against a fake document, with a source
  scan proving no frame loop or timer is scheduled; (4) bench prints one
  JSON line with the 1440-delta worst seek under 5 ms; (5) the full
  world_lab suite passes (`npm ci --ignore-scripts`, then
  `node --test "test/*.test.mjs"`) and no file outside FILES is touched.

## API

```js
import {
  SCRUB_WINDOW_MS, windowBounds, fractionToTime, timeToFraction,
  clusterTicks, createScrubModel, createScrubbar,
} from './scrubbar.js';
```

Pure model (no DOM, no timers, no imports beyond nothing at all):

- `SCRUB_WINDOW_MS` — the track length, one hour of stream time (3600000 ms).
- `windowBounds(times, windowMs = SCRUB_WINDOW_MS)` — `{minMs, maxMs}` for the
  last-hour window ending at the newest delta time; an Infinity window spans
  from the first kept time. Times must be epoch ms, Dates or ISO strings,
  non-decreasing, else `TypeError`/`RangeError`. Empty input reports the zero span.
- `fractionToTime(fraction, minMs, maxMs)` / `timeToFraction(tMs, minMs, maxMs)` —
  track position conversions, both clamped to [0, 1]; a degenerate span maps to
  its single time / fraction 0.
- `clusterTicks(times, {minMs, maxMs, bucketMs = 60000, minCount = 2})` — tick marks
  where deltas cluster: one-minute buckets (from the left edge) holding at least
  minCount deltas, adjacent dense buckets merged into one tick, singletons
  dropped. Each tick is `{startMs, endMs, count, peakCount, centerMs, fraction}`.
  Bounds default to the last-hour window over the times.
- `createScrubModel({times, replay, windowMs, onView, stepMs = 5000, pageMs = 60000})` —
  the cursor. Bounds come from the attached replay store's `range()` intersected
  with the track window when there is one (so a seek never leaves the kept
  range, whose edge is `from_at` to `to_at` minus the window), else from the
  delta times. Methods: `seekTime(t)`, `seekFraction(f)`, `seekPosition(clientX,
  left, width)`, `goLive()`, `nudge(stepMs)`, `handleKey(key)`, `setTimes(times)`,
  `ticks(opts)`, `state()`, `bounds()`. Every seek clamps, makes the cursor live
  exactly when it lands on the newest time, calls `replay.seek` when attached
  (re-clamping once if the store's window slid), and emits one view
  `{live, tMs, fraction, atMs, seq, snapshot}` through `onView` and as its return
  value, where `atMs`/`seq` come from the returned snapshot (the replay floor
  semantics: between two deltas the earlier state is shown). Keys: arrows step
  by stepMs, Page keys by pageMs, Home to the left edge, End and L live,
  anything else returns null and emits nothing. `setTimes` re-derives bounds,
  clamps the cursor into the slid window, and keeps a live cursor at the newest
  time; it emits nothing by itself. Seeking with no times and no replay throws
  `RangeError`.

DOM widget (plain DOM, injected document):

- `createScrubbar({document, times, replay, windowMs, onView, stepMs, pageMs})` —
  builds `root.element` (class `scrubbar`) holding the track
  (`scrubbar-track`, role slider), tick marks, fill and handle inside it, a
  `scrubbar-time` label, and a `scrubbar-live` button reading LIVE. It throws
  `TypeError` without a document factory with `createElement`. Pointer drag on
  the track (down/move, up or cancel ends it), keyboard on the track, and the
  LIVE button drive the model; each input renders once. Returns `{element,
  root, track, liveButton, model, seekTime, seekFraction, goLive, refresh,
  render, destroy, stats}`. `refresh(times)` feeds new delta times in, rebuilds
  the tick marks and renders once. `stats()` reports `{draws, ticks}`.
  `destroy()` unsubscribes every listener and detaches the root; later input is
  a no-op and destroying twice is safe.
- **Draws only on input.** No frame loop and no timers are scheduled anywhere
  in the piece: the only draws are the initial render, one render per pointer,
  key or LIVE input, and explicit seek/refresh calls by the owner. A test
  scans the source for scheduling calls to pin this, and the widget tests
  count draws across inputs (including moves with no drag in progress).

What it builds on: `pieces/replay` (the delta store whose `seek(t)` and
`range()` this calls; the piece imports nothing from it — the store is injected,
so the Suite port is a copy of `scrubbar.js` plus the same wiring), the
`src/feed` delta/snapshot boundary it consumes through replay snapshots, and
the pure-model-plus-thin-view split of `pieces/rest` and `pieces/hud`. The
bench and tests wire a real `ReplayBuffer` in, the same way test harnesses in
sibling pieces wire real pieces together.

## Bench (measured 2026-12-16, from world_lab/ with `node pieces/scrubbar/bench.mjs`)

1440 one-record deltas at 2.5 s spacing on the real snapshot span exactly the
last hour, rotating over every real record. Model seeks (clamp, replay seek,
view emit) at the worst-case targets — the seq just before each 5-minute
checkpoint, plus the newest — are timed as the median of five runs per target,
so one contended scheduling hiccup cannot pose as the seek cost; the bench
throws rather than print a rate if the held count or any returned seq is wrong.

```
{"piece":"scrubbar","deltas":1440,"held":1440,"ticks":1,"seek_worst_ms":1.11,"seek_avg_ms":0.9,"window_ms":3600000}
```

Three runs on Node v22.23.5 measured worst medians of 1.11 ms, 1.22 ms and
1.10 ms (averages near 0.9 ms), all under the 5 ms bar. The single tick is
correct for this workload: deltas arrive every 2.5 s, so every one-minute
bucket is dense and the adjacent buckets merge into one tick spanning the
hour. The seek cost inside the rate is replay's bounded rebuild (at most one
checkpoint interval of deltas plus one snapshot clone) plus the model's
clamp/emit, not a scan of the hour.

## Tests

`world_lab/test/scrubbar.test.mjs` (node:test, no DOM library): window bounds
and fraction math with clamping; tick clustering (dense buckets kept,
singletons dropped, adjacent buckets merged, bad input refused); model seek
math including position mapping; seek flooring through a real `ReplayBuffer`
over the real snapshot (a time between deltas shows the earlier seq); LIVE
reset by button, key and end-seek; keyboard steps and unhandled keys emitting
nothing; window sliding under `setTimes` and under a slid replay range;
replay-range bound intersection;
the widget against a hand-made fake document (track, ticks, label, LIVE,
drag start/move/up, keys, destroy) with draw counts proving draws happen only
on input; and a source scan proving no frame loop or timer is scheduled.

## CONTRACT ASK

None. The widget needs no feed change: it consumes the existing snapshot and
delta boundary through `ReplayBuffer.seek` and `range()`, and the piece takes
the store by injection.

## History

- 2026-12-16 (review fix t_26121607023628684d): `checkTimes` now densifies with `Array.from` instead of `times.map`, so sparse-array holes reach `parseTime` and reject as unreadable times instead of yielding `{minMs: NaN, maxMs: undefined}` bounds.
