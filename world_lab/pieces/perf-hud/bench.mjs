import { performance } from 'node:perf_hooks';
import { createPerfHud } from './perf-hud.mjs';
import { createRenderLoop, createManualClock } from '../rest/rest.js';

// bench: a scripted 60 s scenario on the rest manual clock (20 ms frames) plus a fold loop.
// Frame counts do not depend on payload, so the scenario is scripted rather than read off
// the snapshot: an empty-ring read first (the no-reader-yet proof), 20 s idle, a 25-frame
// animation, 9.5 s idle, one static redraw, then idle out to exactly 60 s. The wrapped
// scene render also pushes a scripted CPU sample per frame from a bench reader (values
// 30 + (frame % 5) * 4 — labelled scripted, never presented as a measured machine CPU%).
// The fold then pushes FOLD scripted samples through the same hud and times it.
// Prints ONE JSON line: {"piece":"perf-hud","samples_in":N,"frames_counted":N,
// "no_reader_yet_count":N,"ms_per_1000_samples_folded":X,...}
// Run from world_lab/: node pieces/perf-hud/bench.mjs
const hud = createPerfHud();
const clock = createManualClock({ frameMs: 20 });

const empty = hud.read(0); // ring empty: both ring metrics must read 'no reader yet'
if (empty.frameMs.value !== null || empty.cpuPct.value !== null) {
  throw new Error('empty ring faked a measured frame time or cpu_pct');
}

let mode = 'static';
let animFrame = 0;
let draws = 0;
const loop = createRenderLoop({
  requestFrame: clock.requestFrame,
  cancelFrame: clock.cancelFrame,
  render: hud.wrapRender((info) => {
    draws += 1;
    hud.push({ atMs: info.now, cpuPct: 30 + (info.frame % 5) * 4, source: 'bench-cpu-reader' });
    if (mode !== 'anim') return undefined;
    animFrame += 1;
    return animFrame < 25; // true = still animating; the 25th frame settles the loop
  }),
});

clock.advance(20000); // 20 s idle: nothing invalidated, nothing scheduled
clock.runFrame();
const framesAfterIdle1 = hud.stats().framesRendered;

mode = 'anim'; animFrame = 0;
loop.invalidate(); // delta 1: the 25-frame animation
clock.runUntilIdle();
mode = 'static';

clock.advance(9500); // idle again, up to t=30 s
clock.runFrame();
const framesAfterIdle2 = hud.stats().framesRendered;

loop.invalidate(); // delta 2: one static frame
clock.runUntilIdle();
const framesAfterStatic = hud.stats().framesRendered;

clock.advance(60000 - clock.now); // idle out to exactly 60 s
clock.runFrame(); // nothing is scheduled: the hud added no frames of its own at rest
if (clock.now !== 60000) throw new Error(`scenario clock ended at ${clock.now} ms, expected 60000`);
const idleFrames = framesAfterIdle1 + (framesAfterIdle2 - framesAfterIdle1 - 25) + (hud.stats().framesRendered - framesAfterStatic);
const scripted = hud.read(clock.now);
if (scripted.frames.value !== 26 || loop.framesRendered !== 26 || draws !== 26) {
  throw new Error(`scripted renders miscounted: hud=${scripted.frames.value} loop=${loop.framesRendered} draws=${draws}, expected 26`);
}
if (scripted.frameMs.value !== 20) throw new Error(`scripted frame time ${scripted.frameMs.value}, expected 20 (24 run-internal deltas)`);
if (Math.abs(scripted.cpuPct.value - 980 / 26) > 1e-9) {
  throw new Error(`scripted cpu mean ${scripted.cpuPct.value}, expected ${980 / 26}`);
}

// Fold: warm up untimed, then time FOLD pushes through the same hud (ring evicts as it goes).
const FOLD = 20000;
for (let i = 0; i < 200; i++) hud.push({ atMs: 60000 + i, frameMs: 16, cpuPct: 50, source: 'bench-fold' });
const t0 = performance.now();
for (let i = 0; i < FOLD; i++) {
  hud.push({ atMs: 60000 + i, frameMs: 8 + (i % 17), cpuPct: i % 100, source: 'bench-fold' });
}
const foldMs = performance.now() - t0;

const stats = hud.stats();
const final = hud.read(60000 + FOLD - 1);
const expectedSamples = 52 + 200 + FOLD; // 26 renders + 26 scripted cpu pushes + warmup + fold
if (stats.samplesIn !== expectedSamples) throw new Error(`samples in ${stats.samplesIn}, expected ${expectedSamples}`);
if (stats.framesRendered !== 26) throw new Error(`frames counted ${stats.framesRendered}, expected 26`);
if (stats.noReaderYetReads !== 2) throw new Error(`no-reader-yet count ${stats.noReaderYetReads}, expected 2`);
if (idleFrames !== 0) throw new Error(`idle frames ${idleFrames}, expected 0`);
if (stats.ringSize !== 240 || stats.evicted !== expectedSamples - 240) {
  throw new Error(`ring/eviction drift: ring=${stats.ringSize} evicted=${stats.evicted}`);
}
if (final.frameMs.value === null || final.cpuPct.value === null) throw new Error('final read lost its folded samples');

const round3 = (v) => Number(v.toFixed(3));
console.log(JSON.stringify({
  piece: 'perf-hud',
  samples_in: stats.samplesIn,
  frames_counted: stats.framesRendered,
  no_reader_yet_count: stats.noReaderYetReads,
  ms_per_1000_samples_folded: round3((foldMs * 1000) / FOLD),
  simulated_ms: clock.now,
  idle_frames: idleFrames,
  ring_size: stats.ringSize,
  evicted: stats.evicted,
  scripted_mean_frame_ms: scripted.frameMs.value,
  scripted_mean_cpu_pct: round3(scripted.cpuPct.value),
  mean_frame_ms: round3(final.frameMs.value),
  mean_cpu_pct: round3(final.cpuPct.value),
}));
loop.destroy();
hud.destroy();
