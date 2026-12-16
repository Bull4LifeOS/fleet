// Bench: a scripted 24 h scrub forward and back through a real ReplayBuffer over the real
// snapshot, plus a 60 s idle window, on the rest piece's manual clock (no GPU, no timers).
// Run in world_lab/: node pieces/daylight/bench.mjs
// Prints one JSON line. Guards throw instead of printing a lying rate: the loop must draw
// exactly the frames the controller emitted, and the idle window must draw none.
import { readFileSync } from 'node:fs';
import { SCHEMA } from '../../src/feed/contract.js';
import { ReplayBuffer } from '../replay/replay.js';
import { createRenderLoop, createManualClock } from '../rest/rest.js';
import { DAY_MS, HOUR_MS, light, createDaylightController } from './daylight.mjs';

const snap = JSON.parse(readFileSync(new URL('../../data/snapshot/world.json', import.meta.url), 'utf8'));
const round6 = (v) => Math.round(v * 1000000) / 1000000;

// Real journal: the snapshot plus 24 empty hourly deltas (empty ops advance only the clock),
// kept under a 48 h window so the whole scripted day stays seekable.
const buffer = new ReplayBuffer(structuredClone(snap), { windowMs: 2 * DAY_MS });
const baseMs = Date.parse(snap.at);
for (let i = 1; i <= 24; i++) {
  buffer.push({ schema: SCHEMA, seq: i, at: new Date(baseMs + i * HOUR_MS).toISOString(), ops: [] });
}
if (buffer.seq !== 24) throw new Error(`guard: expected 24 kept deltas, journal seq is ${buffer.seq}`);

// Controller + rest loop on a manual clock: the loop draws whatever the controller emitted.
const clock = createManualClock({ frameMs: 20 });
const drawn = [];
const loop = createRenderLoop({
  requestFrame: clock.requestFrame,
  cancelFrame: clock.cancelFrame,
  render: () => { drawn.push(ctl.light.hour); },
});
const ctl = createDaylightController({ journal: buffer, renderLoop: loop });
ctl.goLive();
clock.runUntilIdle();
const initialFrames = loop.framesRendered;
if (initialFrames !== 1) throw new Error(`guard: LIVE head light drew ${initialFrames} frames, expected 1`);

// Scripted 24 h scrub: forward 0..24 h then back 23..0 h, draining the loop after each seek.
let scrubSeeks = 0;
let scrubFrames = 0;
for (const off of [...Array(25).keys(), ...Array(24).keys().map((i) => 23 - i)]) {
  scrubSeeks += 1;
  scrubFrames += ctl.seek(baseMs + off * HOUR_MS).frames;
  clock.runUntilIdle();
}
if (loop.framesRendered !== initialFrames + scrubFrames) {
  throw new Error(`guard: loop drew ${loop.framesRendered} frames but the controller emitted ${initialFrames + scrubFrames}`);
}
if (drawn.length !== loop.framesRendered) throw new Error('guard: drawn hours do not match loop frames');
// Exactly-once: the rest loop counts every invalidate(); a double-invalidate would coalesce
// into one frame and hide above, so pin the count itself (render never invalidates here).
if (loop.stats().invalidations !== loop.framesRendered) {
  throw new Error(`guard: ${loop.stats().invalidations} invalidations for ${loop.framesRendered} frames, expected exactly one each`);
}

// Back at LIVE (the head light equals the offset-0 light mod 24 h, so goLive emits nothing),
// then the 60 s idle window polls update() at the frozen LIVE head.
ctl.goLive();
clock.runUntilIdle();
if (loop.framesRendered !== initialFrames + scrubFrames) throw new Error('guard: goLive after the scrub drew a frame');

// 60 s idle window: fake time advances 1 s at a time, the host polls update(), nothing moves.
let idleFrames = 0;
for (let s = 0; s < 60; s++) {
  clock.advance(1000);
  ctl.update();
  idleFrames += clock.runFrame();
}
if (idleFrames !== 0) throw new Error(`guard: idle window drew ${idleFrames} frames, expected 0`);
if (loop.pending) throw new Error('guard: a frame is still pending after the idle window');

// ms per light computation over alternating hours (the scrub's working set). The sink keeps
// the JIT from discarding the calls; ms may round to 0 on very fast hardware but never NaN.
const N = 10000;
let sink = 0;
const t0 = performance.now();
for (let i = 0; i < N; i++) sink += light(baseMs + (i % 24) * HOUR_MS).hour;
const ms = round6((performance.now() - t0) / N);
if (!Number.isFinite(ms) || !Number.isFinite(sink)) throw new Error(`guard: implausible ms per light (${ms})`);

console.log(JSON.stringify({
  piece: 'daylight',
  story: 'real ReplayBuffer over the real snapshot, 24 hourly deltas, scrub 0..24h..0 through the controller + rest loop on a manual clock, then a 60 s idle window',
  scrub_seeks: scrubSeeks,
  frames: loop.framesRendered,
  scrub_frames: scrubFrames,
  idle_frames: idleFrames,
  ms,
  simulated_idle_ms: 60000,
  snapshot: {
    units: snap.units.length,
    jobs: snap.jobs.length,
    meters: snap.meters.length,
    machines: snap.machines.length,
    quests: snap.quests.length,
  },
}));
ctl.destroy();
loop.destroy();
