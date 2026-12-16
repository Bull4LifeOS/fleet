// Bench for piece weather: one JSON line {"piece": "weather", ...}.
//
// Measures overlay update ms (mean over UPDATES updates of the real snapshot's 5 machines over the
// real layout R7 rect, each update cycling every reporting machine's cpu so all of them change),
// plus the rest proof through pieces/rest on a manual clock: after the pending frame settles, a
// scripted idle minute renders 0 frames. Guards throw rather than print a lying rate.
//
// Run: node pieces/weather/bench.mjs   (from world_lab/)
import { performance } from 'node:perf_hooks';
import { readFileSync } from 'node:fs';
import * as THREE from 'three';
import { layout } from '../layout/layout.mjs';
import { createRenderLoop, createManualClock } from '../rest/rest.js';
import { PUFFS_PER_MACHINE, createWeatherOverlay } from './weather.mjs';

const snap = JSON.parse(readFileSync(new URL('../../data/snapshot/world.json', import.meta.url), 'utf8'));
const CANVAS = { width: 1600, height: 1200, seed: 7 };
const rect = layout(snap, CANVAS).regions.find((r) => r.id === 'R7');
if (!rect) throw new Error('bench guard: layout produced no R7 rect');

const clock = createManualClock();
let renders = 0;
const loop = createRenderLoop({
  render: () => { renders += 1; },
  requestFrame: clock.requestFrame,
  cancelFrame: clock.cancelFrame,
});

const constructStart = performance.now();
const overlay = createWeatherOverlay(THREE, snap, { rect, canvas: CANVAS, renderLoop: loop });
const constructionMs = performance.now() - constructStart;
if (overlay.machineCount !== snap.machines.length || overlay.mesh.count !== snap.machines.length * PUFFS_PER_MACHINE) {
  throw new Error(`bench guard: expected ${snap.machines.length} machines, overlay holds ${overlay.machineCount}`);
}
if (overlay.weather().no_reading_machines.join(',') !== 'runners_5') {
  throw new Error(`bench guard: expected runners_5 no-reading, got ${overlay.weather().no_reading_machines}`);
}

const UPDATES = 2000;
let updateMs = 0;
for (let r = 0; r < UPDATES; r += 1) {
  overlay.mesh.instanceMatrix.clearUpdateRanges();
  if (overlay.mesh.instanceColor) overlay.mesh.instanceColor.clearUpdateRanges();
  overlay.markerMesh.instanceMatrix.clearUpdateRanges();
  const variant = {
    ...snap,
    machines: snap.machines.map((m) => (m.cpu_pct === null ? m : { ...m, cpu_pct: ((r + 1) * 7 + m.cpu_pct) % 100 })),
  };
  const start = performance.now();
  const changed = overlay.update(variant);
  updateMs += performance.now() - start;
  if (changed.length !== 4) {
    throw new Error(`bench guard: expected 4 changed machines, update ${r} changed ${changed.length}`);
  }
}

// Rest proof: the invalidations above coalesced into one pending frame; settle it, then a scripted
// idle minute must render nothing at all.
clock.runUntilIdle();
const restFrames = renders;
let idleFrames = 0;
for (let i = 0; i < 60; i += 1) {
  clock.advance(1000);
  idleFrames += clock.runFrame();
}
if (idleFrames !== 0) throw new Error(`bench guard: idle minute rendered ${idleFrames} frames, expected 0`);
const simulatedMs = 60 * 1000; // the idle stretch itself (the one settled frame ran on the clock too)
overlay.destroy();
loop.destroy();

const round = (x, digits) => Number(x.toFixed(digits));
console.log(JSON.stringify({
  piece: 'weather',
  region: 'R7',
  machines: snap.machines.length,
  puffs_per_machine: PUFFS_PER_MACHINE,
  puff_instances: snap.machines.length * PUFFS_PER_MACHINE,
  updates: UPDATES,
  changed_per_update: 4,
  ms: round(updateMs / UPDATES, 4),
  construction_ms: round(constructionMs, 2),
  rest_frames: restFrames,
  idle_frames: idleFrames,
  simulated_ms: simulatedMs,
  snapshot: {
    units: snap.units.length,
    jobs: snap.jobs.length,
    meters: snap.meters.length,
    machines: snap.machines.length,
    quests: snap.quests.length,
  },
}));
