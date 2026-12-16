import { readFileSync } from 'node:fs';
import { performance } from 'node:perf_hooks';
import * as THREE from 'three';
import { layout } from '../layout/layout.mjs';
import { createRenderLoop, createManualClock } from '../rest/rest.js';
import { boundsOf, makeProjection, worldToMinimap, frameFromOrtho } from './minimap.mjs';
import { createMinimapView } from './view.mjs';

// bench: the real snapshot units laid out by the layout piece give the world
// bounds; a counting fake renderer stands in for the minimap WebGL renderer
// (frame counts do not depend on pixels). Scripted 60 s on the rest manual
// clock (20 ms frames): 20 s idle before the first draw is even requested,
// one initial render, 10 s idle, one coalesced change burst (scene version,
// camera frame, scene version again before the frame fires), repeated
// identical version/frame (no render), a click whose focus moves the main
// camera frame (one render), then idle out to exactly 60 s.
// Prints ONE JSON line: {"piece":"minimap","idle_frames":0,...}
const snap = JSON.parse(readFileSync(new URL('../../data/snapshot/world.json', import.meta.url), 'utf8'));
const laid = layout(snap, { width: 1200, height: 800, seed: 0 });
const points = laid.units.map((u) => ({ x: u.x, z: u.y }));
if (points.length !== snap.units.length) {
  throw new Error(`bench workload drift: ${points.length} layout units vs ${snap.units.length} snapshot units`);
}
const bounds = boundsOf(points);
const size = { width: 240, height: 160 };
const projection = makeProjection(bounds, size, { padding: 8 });

// Pure projection throughput over the real units.
const REPS = 2000;
const t0 = performance.now();
let checksum = 0;
for (let r = 0; r < REPS; r += 1) {
  for (const pt of points) checksum += worldToMinimap(projection, pt).px;
}
const projMs = performance.now() - t0;
if (!Number.isFinite(checksum)) throw new Error('projection checksum went non-finite');
const projMsPer1000 = Number((projMs / ((REPS * points.length) / 1000)).toFixed(3));

// Render-on-change scenario through a real rest loop.
const clock = createManualClock({ frameMs: 20 });
let rendererPasses = 0;
const renderer = {
  autoClear: true,
  render() { rendererPasses += 1; },
};
const scene = new THREE.Scene();
let view;
const loop = createRenderLoop({
  requestFrame: clock.requestFrame,
  cancelFrame: clock.cancelFrame,
  render: () => { view.flush(); },
});
view = createMinimapView(THREE, { scene, renderer, bounds, size, padding: 8, loop });

let idleFrames = 0;
function idleStretch(ms, label) {
  const before = loop.framesRendered;
  clock.advance(ms);
  if (clock.runFrame() !== 0) throw new Error(`${label}: a frame was scheduled during idle time`);
  idleFrames += loop.framesRendered - before;
}

idleStretch(20000, 'before first draw');
if (view.renders !== 0) throw new Error(`idle before first draw rendered ${view.renders} times`);

view.invalidate(); // host wiring asks for the first draw
clock.runUntilIdle();
if (view.renders !== 1 || rendererPasses !== 1) {
  throw new Error(`initial draw: renders=${view.renders} passes=${rendererPasses}, expected 1/1`);
}

idleStretch(10000, 'after initial draw');

const cx = (bounds.minX + bounds.maxX) / 2;
const cz = (bounds.minZ + bounds.maxZ) / 2;
const frame0 = frameFromOrtho({ target: { x: cx, z: cz }, left: -300, right: 300, top: 200, bottom: -200 });
const v1 = { seq: 1 };
const v2 = { seq: 2 };
view.setSceneVersion(v1);
view.setCameraFrame(frame0);
view.setSceneVersion(v2); // three changes, one pending loop frame
clock.runUntilIdle();
if (view.renders !== 2 || rendererPasses !== 3) {
  throw new Error(`coalesced burst: renders=${view.renders} passes=${rendererPasses}, expected 2/3`);
}

if (view.setSceneVersion(v2) !== false) throw new Error('identical scene version reported a change');
if (view.setCameraFrame({ ...frame0 }) !== false) throw new Error('identical camera frame reported a change');
idleStretch(5000, 'after identical repeats');

const focus = view.focusAt(size.width / 2, size.height / 2);
if (!(focus.x >= bounds.minX && focus.x <= bounds.maxX && focus.z >= bounds.minZ && focus.z <= bounds.maxZ)) {
  throw new Error(`centre click focus ${focus.x},${focus.z} escaped the bounds`);
}
const frame1 = frameFromOrtho({
  target: { x: focus.x, z: focus.z }, left: -300, right: 300, top: 200, bottom: -200, zoom: 2,
});
view.setCameraFrame(frame1); // the host moved its camera to the focus target
clock.runUntilIdle();
if (view.renders !== 3 || rendererPasses !== 5) {
  throw new Error(`focus frame move: renders=${view.renders} passes=${rendererPasses}, expected 3/5`);
}

idleStretch(60000 - clock.now, 'to exactly 60 s');
if (clock.now !== 60000) throw new Error(`scenario clock ended at ${clock.now} ms, expected 60000`);
if (idleFrames !== 0 || view.renders !== 3) {
  throw new Error(`idle frames=${idleFrames} renders=${view.renders}, expected 0/3`);
}
const stats = view.stats();

console.log(JSON.stringify({
  piece: 'minimap',
  idle_frames: idleFrames,
  frames_rendered: loop.framesRendered,
  renders: view.renders,
  renderer_passes: rendererPasses,
  simulated_ms: clock.now,
  scene_changes: stats.sceneChanges,
  frame_changes: stats.frameChanges,
  units: points.length,
  projection_ms_per_1000_points: projMsPer1000,
  focus: { x: Number(focus.x.toFixed(3)), z: Number(focus.z.toFixed(3)) },
}));
loop.destroy();
