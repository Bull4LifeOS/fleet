import { readFileSync } from 'node:fs';
import * as THREE from 'three';
import { REGION_IDS, COLLECTIONS, firesFrom } from '../../src/feed/contract.js';
import { createRenderLoop, createManualClock } from '../rest/rest.js';
import {
  FRAME_BUDGET,
  createDrilldown,
  createDrilldownDriver,
  detailForRegion,
  applyDrilldownOpacity,
} from './drilldown.mjs';

// Bench: every region of the real snapshot is drilled into and back out through a rest loop on a
// manual clock, drawing real three.js region groups through a stand-in renderer; one enter is
// interrupted halfway and reversed. Throws before printing if any guard fails (counts, budget,
// map restore, idle frames). Prints ONE JSON line:
// {"piece":"drilldown","frame_budget":30,"enter_frames":18,...}
const snap = JSON.parse(readFileSync(new URL('../../data/snapshot/world.json', import.meta.url), 'utf8'));

const clock = createManualClock({ frameMs: 20 });
const drilldown = createDrilldown();
const groups = new Map();
for (const id of REGION_IDS) {
  const g = new THREE.Group();
  g.add(new THREE.Mesh(new THREE.BoxGeometry(1, 1, 1), new THREE.MeshBasicMaterial()));
  groups.set(id, g);
}
const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(50, 1, 0.1, 100);
let renderCalls = 0;
const renderer = { render() { renderCalls += 1; } }; // stand-in renderer: counts its draws

let driver;
const loop = createRenderLoop({
  requestFrame: clock.requestFrame,
  cancelFrame: clock.cancelFrame,
  render: () => driver.frame(),
});
driver = createDrilldownDriver({
  drilldown,
  loop,
  draw: () => { applyDrilldownOpacity(groups, drilldown); renderer.render(scene, camera); },
});
const fires = firesFrom(snap);

// Guard: detail lists equal independent per-region filters before any timing counts.
for (const id of REGION_IDS) {
  const d = detailForRegion(snap, id);
  for (const coll of COLLECTIONS) {
    if (d.counts[coll] !== snap[coll].filter((r) => r.region === id).length) {
      throw new Error(`guard: ${id}.${coll} count ${d.counts[coll]} != snapshot filter`);
    }
  }
  if (d.counts.fires !== fires.filter((f) => f.region === id).length) {
    throw new Error(`guard: ${id}.fires count ${d.counts.fires} != snapshot filter`);
  }
}

let firstRoundTrip = 0;
for (const id of REGION_IDS) {
  driver.enter(id, snap);
  const enterStart = renderCalls;
  clock.runUntilIdle(200);
  const enterFrames = renderCalls - enterStart;
  if (drilldown.mode !== 'detail' || drilldown.detail?.regionId !== id) {
    throw new Error(`guard: ${id} did not settle in detail (mode ${drilldown.mode})`);
  }
  if (enterFrames > FRAME_BUDGET) throw new Error(`guard: ${id} enter took ${enterFrames} frames > budget ${FRAME_BUDGET}`);
  driver.back();
  const exitStart = renderCalls;
  clock.runUntilIdle(200);
  const exitFrames = renderCalls - exitStart;
  if (drilldown.mode !== 'map' || drilldown.detail !== null) {
    throw new Error(`guard: ${id} did not restore the map (mode ${drilldown.mode})`);
  }
  if (exitFrames > FRAME_BUDGET) throw new Error(`guard: ${id} exit took ${exitFrames} frames > budget ${FRAME_BUDGET}`);
  if (firstRoundTrip === 0) firstRoundTrip = enterFrames + exitFrames;
}
if (firstRoundTrip > FRAME_BUDGET) {
  throw new Error(`guard: default round trip ${firstRoundTrip} frames > budget ${FRAME_BUDGET}`);
}

// Interrupt: enter R4, draw 5 frames, reverse back out — the exit leg must stay in budget too.
driver.enter('R4', snap);
for (let i = 0; i < 5; i++) clock.runFrame();
const interruptAt = renderCalls;
driver.back();
clock.runUntilIdle(200);
const interruptedExitFrames = renderCalls - interruptAt;
if (drilldown.mode !== 'map') throw new Error(`guard: interrupted trip did not restore the map (${drilldown.mode})`);
if (interruptedExitFrames > drilldown.exitFrames) {
  throw new Error(`guard: interrupted exit took ${interruptedExitFrames} frames > exitFrames ${drilldown.exitFrames}`);
}

// Rest: 60 simulated seconds with nothing pending draws nothing.
const settledFrames = loop.framesRendered;
let idleFrames = 0;
for (let s = 0; s < 60; s++) {
  clock.advance(1000);
  idleFrames += clock.runFrame();
}
idleFrames += loop.framesRendered - settledFrames;
if (renderCalls !== driver.stats().framesDrawn) {
  throw new Error(`guard: renderer drew ${renderCalls} times, driver counted ${driver.stats().framesDrawn}`);
}
const stats = driver.stats();
if (stats.maxTransitionFrames > FRAME_BUDGET) {
  throw new Error(`guard: max transition ${stats.maxTransitionFrames} frames > budget ${FRAME_BUDGET}`);
}
for (const id of REGION_IDS) {
  const mat = groups.get(id).children[0].material;
  if (mat.opacity !== 1 || groups.get(id).matrixAutoUpdate !== true) {
    throw new Error(`guard: ${id} not restored at the map (opacity ${mat.opacity})`);
  }
}
if (idleFrames !== 0) throw new Error(`guard: ${idleFrames} frames drawn at rest`);

const detailCounts = { units: 0, jobs: 0, meters: 0, machines: 0, quests: 0, fires: 0 };
for (const id of REGION_IDS) {
  const d = detailForRegion(snap, id);
  for (const k of Object.keys(detailCounts)) detailCounts[k] += d.counts[k];
}

console.log(JSON.stringify({
  piece: 'drilldown',
  frame_budget: FRAME_BUDGET,
  enter_frames: drilldown.enterFrames,
  exit_frames: drilldown.exitFrames,
  transitions: stats.transitions.length,
  max_transition_frames: stats.maxTransitionFrames,
  total_transition_frames: stats.transitions.reduce((n, t) => n + t.frames, 0),
  round_trip_frames: firstRoundTrip,
  interrupted_exit_frames: interruptedExitFrames,
  idle_frames: idleFrames,
  simulated_ms: clock.now,
  regions: REGION_IDS.length,
  detail_counts: detailCounts,
  snapshot: {
    units: snap.units.length, jobs: snap.jobs.length, meters: snap.meters.length,
    machines: snap.machines.length, quests: snap.quests.length, fires: fires.length,
  },
}));
loop.destroy();
driver.destroy();
