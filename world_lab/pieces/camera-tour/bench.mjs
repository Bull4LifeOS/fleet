// Bench for piece camera-tour: one JSON line {"piece": "camera-tour", ...}.
//
// Measured on the real snapshot (regions from the layout piece):
// 1. stops: a 20-preset tour — two pose variants per snapshot region, built through
//    createPresetForRegion over the real layout rects.
// 2. transitions / frames_total: one full auto-played run (dwell 100 ms per stop,
//    12 frames per leg at a simulated 10 ms per frame) from the first stop to `done`
//    at the last: 19 legs, each exactly the 12-frame budget.
// 3. ms_per_transition: wall-clock time per leg, timed over at least MIN_MS of whole
//    tour runs after a warmup run, using node:perf_hooks.
//
// Guards, all before any number prints (the bench throws `bench broken:` instead):
// every run ends `done` having visited all 20 stops in order, no stop skipped, no leg
// over budget, total frames exactly transitions * transitionFrames, and the final
// camera exactly the last preset's camera. A rate on a broken workload never prints.
//
// Run: node pieces/camera-tour/bench.mjs   (from world_lab/)
import { readFileSync } from 'node:fs';
import { performance } from 'node:perf_hooks';
import { createPresetForRegion } from '../scene-presets/scene-presets.mjs';
import { layout } from '../layout/layout.mjs';
import { createCameraTour } from './camera-tour.mjs';

const snap = JSON.parse(readFileSync(new URL('../../data/snapshot/world.json', import.meta.url), 'utf8'));
const laid = layout(snap);
if (laid.regions.length !== 10) throw new Error(`bench broken: expected 10 regions, got ${laid.regions.length}`);

const STOPS = 20;
const DWELL_MS = 100;
const FRAME_MS = 10;
const TRANSITION_FRAMES = 12;
const MIN_MS = 250;
const round4 = (x) => Math.round(x * 10000) / 10000;
const sameCamera = (a, b) => a.target.x === b.target.x && a.target.y === b.target.y && a.target.z === b.target.z
  && a.azimuth === b.azimuth && a.polar === b.polar && a.radius === b.radius;

// Two variants per real region (different azimuth/polar poses over the same rect).
const presets = laid.regions.flatMap((rect, i) => [0, 1].map((v) => createPresetForRegion(
  `tour-${rect.id.toLowerCase()}-${v === 0 ? 'a' : 'b'}`,
  rect.id,
  laid.regions,
  { azimuth: -0.6 + 0.05 * i + 0.3 * v, polar: 0.5 + 0.07 * i + 0.2 * v },
)));
if (presets.length !== STOPS) throw new Error(`bench broken: built ${presets.length} presets, expected ${STOPS}`);

function runTour() {
  const tour = createCameraTour({
    presets,
    dwellMs: DWELL_MS,
    frameMs: FRAME_MS,
    transitionFrames: TRANSITION_FRAMES,
    frameBudget: TRANSITION_FRAMES,
  });
  let frames = 0;
  let ticks = 0;
  while (tour.state().status !== 'done') {
    if (ticks++ > 100000) throw new Error('bench broken: tour never finished');
    const s = tour.tick(FRAME_MS);
    if (s.framesRendered > TRANSITION_FRAMES) {
      throw new Error(`bench broken: one tick rendered ${s.framesRendered} frames, budget ${TRANSITION_FRAMES}`);
    }
    frames += s.framesRendered;
    if (s.status === 'empty') throw new Error('bench broken: tour reported empty on intact presets');
  }
  const rep = tour.report();
  const expectedNames = presets.map((p) => p.name);
  if (rep.stops !== STOPS) throw new Error(`bench broken: stops ${rep.stops}, expected ${STOPS}`);
  if (rep.skipped.length !== 0) throw new Error(`bench broken: skipped ${rep.skipped.join(',')}`);
  if (JSON.stringify(rep.visited) !== JSON.stringify(expectedNames)) {
    throw new Error('bench broken: visited order differs from the playlist order');
  }
  if (rep.transitions !== STOPS - 1) throw new Error(`bench broken: transitions ${rep.transitions}, expected ${STOPS - 1}`);
  if (rep.maxTransitionFrames > TRANSITION_FRAMES) throw new Error('bench broken: a leg exceeded the frame budget');
  if (frames !== rep.transitions * TRANSITION_FRAMES || rep.frames !== frames) {
    throw new Error(`bench broken: frames ${frames} != transitions * frames-per-leg`);
  }
  if (!sameCamera(tour.state().camera, presets[presets.length - 1].camera)) {
    throw new Error('bench broken: final camera is not exactly the last preset camera');
  }
  return rep;
}

runTour(); // warmup, results discarded
let repetitions = 0;
let last = null;
const t0 = performance.now();
let elapsed = 0;
while (elapsed < MIN_MS) {
  last = runTour();
  repetitions += 1;
  elapsed = performance.now() - t0;
}

console.log(JSON.stringify({
  piece: 'camera-tour',
  stops: last.stops,
  transitions: last.transitions,
  frames_total: last.frames,
  ms_per_transition: round4(elapsed / (repetitions * last.transitions)),
  frame_budget: TRANSITION_FRAMES,
  transition_frames: TRANSITION_FRAMES,
  dwell_ms: DWELL_MS,
  skipped: last.skipped.length,
  regions: laid.regions.length,
  units: snap.units.length,
  repetitions,
}));
