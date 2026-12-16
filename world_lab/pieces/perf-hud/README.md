# perf-hud: frames, frame time and CPU% with source and age (G-17)

The perf HUD for the world: how many frames were actually rendered (rendered-at-rest = 0 is
its own proof), the mean frame time, and CPU% per piece/scene label — every number carrying
the source (the counter that produced it) and its age, computed from a bounded ring of
frame/CPU samples fed by the scene. It builds on the landed rest piece
(`world_lab/pieces/rest/rest.js`, never edited here): the HUD owns no timer and no frame
scheduler of its own, so its updates ride sample events only and it adds 0 renders at rest.
A metric with no contributing sample reads 'no reader yet' and is counted, never faked
with a 0 that looks measured.

## STUDY note (FIRST-GO, five parts, written before the first code line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured in this
checkout on 2026-12-16: `tools/` holds only `study_freshness_check.py`, so that door file is
absent — the same absence sibling rows record (`world_lab/pieces/rest/README.md`, STUDY note).
Per that precedent the note ships inside this deliverable and the operative checks are the
row CHECK, the full `node --test` suite, `python3 -m pytest -q` and the gates in `GATES.md`;
no claim is made that the named door test passes.

- **ASKS:** Build the perf HUD piece (G-17) in `world_lab/pieces/perf-hud/`: frames rendered
  (rendered-at-rest = 0 as its own proof), frame time, and CPU% per piece/scene, each number
  with its source and age, computed from a ring of frame/CPU samples fed by the scene on the
  landed rest piece's render-on-change discipline (the HUD itself adds 0 frames at rest — it
  updates on sample events only). A missing counter reads 'no reader yet' and is counted,
  never faked with a 0 that looks measured. Node-testable with fake clocks/counters, no GPU.
  Tests for every DONE-WHEN rule, a bench printing one JSON line (samples in, frames counted,
  no-reader-yet count, ms per 1,000 samples folded), and this README. No edit outside the
  row's FILES; `world_lab/src/feed/` and `world_lab/data/` are engine's — a contract need
  goes under CONTRACT ASK below.
- **BEST:** No perf HUD, frame-time ring or live CPU% computation exists to extend (measured
  2026-12-16 by reader probes plus a direct grep: zero hits for a ring buffer / fps meter /
  `process.cpuUsage` in `world_lab/`; `cpu_pct` appears only as feed-reported machine
  telemetry in `world_lab/src/feed/contract.js` and `world_lab/pieces/hud/format.js`) — but
  every surrounding concern is already landed and is reused, not redone: frame counting and
  the fake clock come from the rest piece (`createRenderLoop` counts only successful draws,
  `world_lab/pieces/rest/rest.js:130-138`; `createManualClock` at
  `world_lab/pieces/rest/rest.js:222-266`), source+age labelling follows the hud text layer
  (`ageLabel`/`sourceOf`/`srcTail`, `world_lab/pieces/hud/format.js:15-34,83-116`), and the
  honest-absent state follows the weather piece (`NO_READING` / 'no reading', never a fake
  0, `world_lab/pieces/weather/weather.mjs:18,105-110`). Two rest facts shape the design:
  `dt` is 0 on the first frame of a run and after idle/hidden (`rest.js:125`), so a frame
  time must be the unclamped `now` delta inside a run and must skip the run-start frame —
  averaging raw `dt` would ingest false zeros and the 100 ms clamp. No new package: the
  piece needs none of `world_lab/package.json`'s pinned versions (three 0.186.1, svelte
  5.57.1, vite 7.3.6) because it is node-testable with fake clocks/counters and no GPU, so
  a Suite port is a copy of one dependency-free module.
- **DATA:** The real snapshot (`world_lab/data/snapshot/world.json`, schema `b4l-world/1`,
  cut 2026-12-15) counts 77 units, 239 jobs, 76 meters, 5 machines, 100 open quests, 10
  regions — but a frame counter does not depend on payload size, so the bench scenario is
  scripted on the rest manual clock like the rest/scene/minimap benches, with CPU samples
  from a scripted reader labelled as such (never presented as a measured machine CPU%).
  Sources dated: rest piece README/GATES (landed, measured 2026-12-16: 27 frames in the
  scripted 60 s scenario, 0 idle); hud piece measured 2026-12-16 (0.34–0.44 ms server
  render per region). One gap is structural, not a freshness problem: the contract has no
  home for live fps/frame-ms/client-CPU (`Meter` carries no source/at/age fields,
  `world_lab/src/feed/contract.js:37,42-44`), so the HUD labels its own local counters —
  filed under CONTRACT ASK below, not invented into the feed.
- **PLAN:** TDD, one rule at a time, each test watched red first. (1) `createPerfHud` with a
  bounded sample ring (circular, oldest evicted and counted): `push({atMs, frameMs, cpuPct,
  label, source})` records a scene-fed sample, missing metrics recorded as null — never 0.
  (2) `onRender(info, {label, source})` for rest-loop frames: counts only renders the caller
  reports (and `wrapRender` only after the wrapped render returns without throwing, matching
  rest's successful-draws-only counting); frame time = unclamped `now` delta inside a run,
  run-start frames (`dt` 0) counted but contributing no frame time. (3) `read(nowMs, label)`
  returns per-metric readings — value, source, atMs, ageMs, stale flag (age strictly greater
  than the stated `staleAfterMs`, default 2000), and the window the value was computed over
  (ring capacity, contributing samples, span); a frame-time/CPU% reading with no
  contributing sample in the ring is 'no reader yet' and increments the counted total.
  (4) `subscribe` listeners fire synchronously on sample events only — with a manual clock
  advancing 60 s and no samples, zero updates and zero renders (fake-timer proof), including
  through a real rest loop driven by `wrapRender`. (5) bench + README measured numbers,
  then the commit.
- **DONE-10/10:** (1) frames-rendered counts only actual renders, exact on a scripted
  scenario, idle window = 0 — test + gate G1; (2) frame-time and CPU% are ring means with
  stated windows, empty ring reads 'no reader yet' counted — tests + G2; (3) every number
  carries source + age, stale readings marked stale, never live — test + G3; (4) HUD adds
  0 renders of its own at rest, sample-event updates only, fake-timer tested — test + G4;
  (5) `node pieces/perf-hud/bench.mjs` prints one JSON line with samples in, frames counted,
  no-reader-yet count and ms per 1,000 samples folded — gate G5; (6) full `node --test`
  suite and `python3 -m pytest -q` pass, no edit outside FILES — gates G6–G8.

## API

```js
import { createPerfHud, NO_READER_YET } from './perf-hud.mjs';
import { createRenderLoop, browserEnv } from '../rest/rest.js';

const hud = createPerfHud({
  ringCapacity = 240,      // samples retained; older evicted and counted
  staleAfterMs = 2000,     // age strictly greater than this reads stale
  defaultLabel = 'scene',  // label when a sample/render/read gives none
  now,                     // optional () => ms clock for read()/lines() with no argument
});

hud.push({ atMs, frameMs?, cpuPct?, label?, source? });  // one scene-fed sample -> true (false after destroy)
hud.onRender(info, { label?, source? });                 // one actual rest-loop render {now, dt, frame}
const render = hud.wrapRender(sceneRender, { label?, source? }); // counts only after sceneRender returns
hud.read(nowMs?, label?);   // {label, atMs, staleAfterMs, frames, frameMs, cpuPct, ringSamples}
hud.lines(nowMs?, label?);  // one text line per metric per label, hud style (see below)
hud.subscribe(fn);          // sample-event listener -> unsubscribe; the only update path
hud.stats();                // {samplesIn, framesRendered, framesByLabel, sampleEvents, evicted, noReaderYetReads, ringSize, listeners}
hud.framesRendered; hud.destroyed; hud.ringCapacity; hud.staleAfterMs; hud.defaultLabel;
hud.destroy();  // idempotent; later valid writes record nothing (invalid input still throws)
```

Wired into a scene on the rest loop, the wrap is the whole integration — the scene draws,
the hud counts only draws that returned without throwing (the same rule rest counts by):

```js
const loop = createRenderLoop({
  ...browserEnv({ element: canvas }),
  render: hud.wrapRender((info) => { drawScene(info); /* return true while animating */ }),
});
```

- **Frames counted are renders that happened.** `onRender`/`wrapRender` count a frame only
  when the scene reports one (for `wrapRender`, only after the wrapped render returns without
  throwing; a throwing draw propagates and is not counted, matching
  `loop.framesRendered`). The frames reading is a lifetime counter per label — eviction never
  reduces it — so frames-at-rest is provable as a delta over any idle window (bench: 0).
- **Frame time is an unclamped `now` delta inside a run.** Rest reports `dt` 0 on a run's
  first frame and after idle/hidden, clamped to `maxDeltaMs`; the hud uses `dt` only as the
  run-boundary signal: run-start frames are counted but contribute no frame time, and inside a
  run the sample is the true `now` delta (a 250 ms hitch stays 250 ms, not the clamped 100).
  A backwards clock sample contributes no frame time. Manual `onRender` calls without `dt`
  use plain `now` deltas between successive renders of the same label.
- **Windows are stated on every ring reading.** `frameMs`/`cpuPct` readings carry
  `window: {kind:'ring', capacity, samples, spanMs}` — the mean over the contributing samples
  in the ring right now (ring holds the last `ringCapacity` samples across all labels; a
  per-label reading filters within it). `samples` is the contributing count and `spanMs` the
  first-to-last contributing timestamps in ring (arrival) order, clamped at 0 — samples are
  expected in non-decreasing `atMs` order from the scene's clock, and the source/age anchor
  is likewise the last contributing sample in arrival order. The frames reading carries
  `window: {kind:'lifetime', samples}` instead, because it is not a ring mean.
- **Missing reads 'no reader yet', counted — never a fake 0.** A sample records a missing
  metric as null (contributes nothing). Reading a ring metric with zero contributing samples
  returns `value: null, noReaderYet: true` (the exported `NO_READER_YET` label) and increments
  `stats().noReaderYetReads` once per such metric per read; `lines()` reads through the same
  path, so it counts identically. A measured 0 (a reported `cpuPct: 0`) is a real reading and
  does not count. The frames counter is measured at 0 when no render happened, so it never
  carries the no-reader label.
- **Every number carries source and age; stale is never live.** Each reading has `source`
  (the last contributing sample's source; expected-source defaults when none yet: frame time
  `'rest-loop'`, cpu `'scene'`, frames `'perf-hud'` until the first render), `atMs`, `ageMs`
  (clamped at 0 for clock skew) and `stale` — true only when age is strictly greater than the
  stated `staleAfterMs` (default 2000 ms; age exactly equal is not stale). Text lines follow
  the hud layer's shape: `scene frame_ms 20 [src rest-loop, now old, window 24/240 samples]`,
  with a trailing `[stale]` marker once stale. `push` samples default to source `'scene'`,
  `onRender`/`wrapRender` to `'rest-loop'`; hosts name their own reader per sample.
- **CPU% is per label and unclamped above.** A label is a piece/scene (`'scene'`, `'units'`,
  …); cpu and frame readings never mix labels. `cpuPct` accepts any non-negative finite value
  (a multicore process can exceed 100); no cap is invented here. The piece computes nothing
  about the host CPU itself — the scene/host feeds samples (`push`), so the number's source
  is always the reader that actually reported it.
- **Updates ride sample events only.** `subscribe` listeners fire synchronously inside each
  accepted `push`/`onRender` with `{kind, atMs, label, ringSize, framesRendered}` — there is
  no timer and no scheduler in the piece, so at rest nothing fires and nothing renders
  (fake-timer tested over 60 s through a real rest loop). A throwing listener propagates to
  the sample's caller after the sample is recorded and skips the remaining listeners for
  that event. `destroy()` drops subscribers, makes later valid writes return false and record
  nothing (invalid input still throws its validation error first), and leaves readings
  answering from the retained ring; a wrapped render after destroy still draws — the dead
  hud just stops counting it.

## Bench (measured 2026-12-16, this runner, Node v22.23.5)

`bench.mjs` (run as `node pieces/perf-hud/bench.mjs` from `world_lab/`) drives the rest loop
on the manual clock in simulated time — frame counts do not depend on payload, so the
scenario is scripted like the rest/scene benches: an empty-ring read, 20 s idle, a 25-frame
animation, 9.5 s idle, one static redraw, idle out to exactly 60 s; the wrapped render also
pushes a scripted CPU sample per frame (`30 + (frame % 5) * 4` from a bench reader, labelled
as scripted, never a measured machine CPU%). It then folds 20,000 scripted samples through
the same hud (after 200 untimed warmup pushes) and times the fold. Three runs on 2026-12-16:

```
{"piece":"perf-hud","samples_in":20252,"frames_counted":26,"no_reader_yet_count":2,"ms_per_1000_samples_folded":1.151,"simulated_ms":60000,"idle_frames":0,"ring_size":240,"evicted":20012,"scripted_mean_frame_ms":20,"scripted_mean_cpu_pct":37.692,"mean_frame_ms":15.988,"mean_cpu_pct":54.5}
{"piece":"perf-hud","samples_in":20252,"frames_counted":26,"no_reader_yet_count":2,"ms_per_1000_samples_folded":1.537,"simulated_ms":60000,"idle_frames":0,"ring_size":240,"evicted":20012,"scripted_mean_frame_ms":20,"scripted_mean_cpu_pct":37.692,"mean_frame_ms":15.988,"mean_cpu_pct":54.5}
{"piece":"perf-hud","samples_in":20252,"frames_counted":26,"no_reader_yet_count":2,"ms_per_1000_samples_folded":2.041,"simulated_ms":60000,"idle_frames":0,"ring_size":240,"evicted":20012,"scripted_mean_frame_ms":20,"scripted_mean_cpu_pct":37.692,"mean_frame_ms":15.988,"mean_cpu_pct":54.5}
```

The counts are exact and identical run to run (20252 samples in = 26 renders + 26 scripted
CPU pushes + 200 warmup + 20,000 fold; 26 frames counted; the initial empty read counted
exactly 2 no-reader reads; 0 idle frames across the 60 s scenario including the post-settle
idle stretch). The scripted means are exact by construction (frame time 20 ms from the
run-internal 20 ms deltas; CPU mean 980/26 = 37.692). The fold timing varies with load:
1.15–2.04 ms per 1,000 samples folded in the three quoted runs (repeat runs under load on
this runner reached ~3.1 ms) — re-run it to get your own numbers.
This is CPU-side ring/sample cost in Node, never a GPU or browser frame rate: no renderer
runs here, and the CPU samples are a scripted bench reader, not host telemetry.

## Tests

`world_lab/test/perf-hud.test.mjs` (node:test, fake rAF via the rest manual clock, no GPU,
no network): scripted renders counted exactly with a 0-frame idle window, and a throwing
render not counted; frame-time/CPU% ring means with stated windows, ring eviction counted,
and per-label separation; empty-ring and missing-metric reads as 'no reader yet', counted per
read metric, with a measured 0 distinguished from an absence; source + age on every reading,
the stale boundary (age equal to the stated threshold live, one ms past stale), future-sample
age clamping, and stale marking in text lines; the 0-renders-at-rest proof over 60 s of fake
time through a real rest loop (subscribers never called until a real render rides its sample
event), plus synchronous sample-event notification and unsubscribe; run-start/idle-gap and
unclamped-delta frame times, manual-onRender deltas and a backwards clock; capacity-1 ring
and cpu_pct above 100 unclamped; text lines carrying source/age and never a fake 0;
injected-`now()` reads; constructor/sample refusals; destroy semantics (recording stops,
readings still answer, a wrapped render still draws); and the throwing-listener contract.

Run: `cd world_lab && node --test "test/*.test.mjs"` (see GATES.md for the per-rule gates).

## CONTRACT ASK

None blocks this piece — it works on local counters fed by the scene. Two asks for engine,
in the hud piece's naming-note spirit:

1. **A feed home (or a confirmed local-only label) for live client perf.** The contract has
   no field for live frame time or client CPU% (`Meter` carries no source/at/age,
   `world_lab/src/feed/contract.js`), and a Suite port needs a real CPU reader in the host
   (the browser/Tauri process has no in-page `process.cpuUsage`). Ask: does a perf sample
   become a feed row with its own `{label, cpuPct, atMs, source}` shape, or is the local
   counter this piece reports the intended end state? Until decided, the hud labels every
   number with the reader that fed it and invents no feed field.
2. **Whether perf staleness is a fire.** The contract states a stale source is a fire
   (`world_lab/src/feed/contract.js`), but `firesFrom` implements no stale kind — the fires
   piece already filed that gap. Ask: should a stale perf reading (past a stated age) become
   a fire kind, and at what threshold? This piece uses its own stated `staleAfterMs`
   (default 2000 ms) and marks readings stale in its own lines until engine decides.
