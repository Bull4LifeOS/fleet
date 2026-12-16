// firefx bench: frames over a simulated 60 s, steady fires versus a growing fire.
// Run: node pieces/firefx/bench.mjs (from world_lab/)
//
// No real waiting and no frame loop: the layer is stepped on a simulated clock (50 ms ticks) and a
// "frame" is one step that returns true (it wrote poses inside a settle window). Guards throw before
// printing if a scenario's frame count is not exactly the settle arithmetic, so a wrong number can
// never print. The real snapshot's fire count is derived through pieces/fires and guarded too.
import { readFileSync } from 'node:fs';
import { performance } from 'node:perf_hooks';
import * as THREE from 'three';
import { createFireFxLayer } from './firefx.mjs';
import { fireState } from '../fires/fires.mjs';

const SETTLE_MS = 8000;
const FRAME_MS = 50;
const SIMULATED_MS = 60000;

const snapshot = JSON.parse(readFileSync(new URL('../../data/snapshot/world.json', import.meta.url), 'utf8'));
const derivedFires = fireState().update(snapshot);
const snapshotFires = derivedFires.length;
const byKind = {};
for (const f of derivedFires) {
  const kind = f.id.split(':')[0];
  byKind[kind] = (byKind[kind] ?? 0) + 1;
}
if (snapshotFires !== 24 || byKind.meter !== 18 || byKind.unit !== 4 || byKind.machine !== 2 || (byKind.quest ?? 0) !== 0) {
  throw new Error(`bench: expected 24 fires (18 meter, 4 unit, 2 machine, 0 quest), derived ${snapshotFires} ${JSON.stringify(byKind)}`);
}

function steadyFires() {
  return Array.from({ length: 10 }, (_, i) => ({
    id: `meter:steady_${i}`,
    region: `R${(i % 10) + 1}`,
    level: i % 4 === 0 ? 'RED' : 'AMBER',
    age_s: 0,
    size: i % 4 === 0 ? 4 : 1,
    owner: 'R1',
  }));
}

const started = performance.now();

// Scenario 1: 10 steady fires, re-synced identically every simulated second for 60 s.
const steady = createFireFxLayer(THREE, steadyFires(), { settleMs: SETTLE_MS, nowMs: 0 });
if (steady.count !== 10 || steady.smokeMesh.count !== 10) {
  throw new Error(`bench: steady layer holds ${steady.count} fires, expected 10`);
}
let steadyFrames = 0;
let steadyFramesAfterSettle = 0;
let steadySyncs = 0;
for (let t = 0; t < SIMULATED_MS; t += FRAME_MS) {
  if (t % 1000 === 0) {
    steady.sync(steadyFires(), t);
    steadySyncs++;
  }
  if (steady.step(t)) {
    steadyFrames++;
    if (t >= SETTLE_MS) steadyFramesAfterSettle++;
  }
}
const framesPerWindow = SETTLE_MS / FRAME_MS;
if (steadyFrames !== framesPerWindow || steadyFramesAfterSettle !== 0) {
  throw new Error(
    `bench: steady frames ${steadyFrames} (after settle ${steadyFramesAfterSettle}), expected ${framesPerWindow} (0)`,
  );
}

// Scenario 2: 1 fire that grows at 10 s, 20 s, 30 s, 40 s and 50 s (size 1..6), re-arming each time.
function growingFire(size) {
  return [{ id: 'meter:growing', region: 'R4', level: 'AMBER', age_s: (size - 1) * 3600, size, owner: 'R4' }];
}
const growing = createFireFxLayer(THREE, growingFire(1), { settleMs: SETTLE_MS, nowMs: 0 });
let growingFrames = 0;
let growingRearms = 0;
for (let t = 0; t < SIMULATED_MS; t += FRAME_MS) {
  if (t % 10000 === 0) {
    growing.sync(growingFire(1 + t / 10000), t);
    growingRearms++;
  }
  if (growing.step(t)) growingFrames++;
}
const expectedGrowingFrames = 6 * framesPerWindow;
if (growingRearms !== 6 || growingFrames !== expectedGrowingFrames) {
  throw new Error(
    `bench: growing frames ${growingFrames} over ${growingRearms} arms, expected ${expectedGrowingFrames} over 6`,
  );
}
if (growing.count !== 1 || growing.mesh.count !== 1) {
  throw new Error(`bench: growing layer holds ${growing.count} fires, expected 1`);
}

const ms = Number((performance.now() - started).toFixed(3));
console.log(JSON.stringify({
  piece: 'firefx',
  settle_ms: SETTLE_MS,
  frame_ms: FRAME_MS,
  simulated_ms: SIMULATED_MS,
  steady_fires: 10,
  steady_frames: steadyFrames,
  steady_frames_after_settle: steadyFramesAfterSettle,
  steady_syncs: steadySyncs,
  growing_fires: 1,
  growing_frames: growingFrames,
  growing_rearms: growingRearms,
  snapshot_fires: snapshotFires,
  instances_peak: 10,
  ms,
}));
