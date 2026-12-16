// Bench for piece terrain: one JSON line {"piece":"terrain", ...}.
//
// Measures, on the real snapshot at a 1600x1200 canvas (seed 7): the pure buildTerrain time and
// the three.js layer construction time (each the mean over ITERATIONS fresh builds, so a shared
// runner's noise is averaged out), the structural draw-call count (renderable objects in a
// Scene — one InstancedMesh + one merged road mesh + one border LineSegments = 3 at most, the
// house's structural counting since no renderer runs headless), and the triangle count. Guards
// throw instead of printing a lying rate: hex/road counts must match the built data, two builds
// must be identical, and the draw-call count must land in the brief's 1-3 target.
//
// At-rest proof: a counting requestAnimationFrame is installed while the layers are built; the
// piece owns no loop and needs no renderer, so the count must stay 0 (frames_scheduled). The
// host scene redraws this static layer only when pieces/rest is invalidated by a change.
//
// Run: node pieces/terrain/bench.mjs   (from world_lab/)
import { readFileSync } from 'node:fs';
import { performance } from 'node:perf_hooks';
import * as THREE from 'three';
import { buildTerrain, createTerrainLayer } from './terrain.mjs';

const snap = JSON.parse(readFileSync(new URL('../../data/snapshot/world.json', import.meta.url), 'utf8'));
const CANVAS = { width: 1600, height: 1200, seed: 7 };
const ITERATIONS = 20;
const round3 = (x) => Math.round(x * 1000) / 1000;

const terrain = buildTerrain(snap, CANVAS);
const again = buildTerrain(snap, CANVAS);
if (JSON.stringify(again) !== JSON.stringify(terrain)) {
  throw new Error('bench guard: two builds of the same snapshot differ (not deterministic)');
}
if (terrain.regions.length !== snap.regions.length) {
  throw new Error(`bench guard: expected ${snap.regions.length} regions, got ${terrain.regions.length}`);
}
const hexSum = terrain.regions.reduce((sum, r) => sum + r.hexes, 0);
if (hexSum !== terrain.hexes.length) {
  throw new Error(`bench guard: region hex counts sum to ${hexSum}, hex list holds ${terrain.hexes.length}`);
}

let framesScheduled = 0;
const originalRaf = globalThis.requestAnimationFrame;
globalThis.requestAnimationFrame = () => { framesScheduled += 1; return framesScheduled; };

let buildMs = 0;
let layerMs = 0;
try {
  for (let i = 0; i < ITERATIONS; i += 1) {
    let start = performance.now();
    const fresh = buildTerrain(snap, CANVAS);
    buildMs += performance.now() - start;
    start = performance.now();
    const built = createTerrainLayer(THREE, fresh);
    layerMs += performance.now() - start;
    built.dispose();
  }
  // give anything asynchronously scheduled a macrotask to reveal itself to the counter
  await new Promise((resolve) => { setTimeout(resolve, 0); });
} finally {
  if (originalRaf === undefined) delete globalThis.requestAnimationFrame;
  else globalThis.requestAnimationFrame = originalRaf;
}
if (framesScheduled !== 0) {
  throw new Error(`bench guard: building scheduled ${framesScheduled} frames (the piece must draw nothing at rest)`);
}

// Structural draw calls + triangles from a real Scene holding the (last measured) layer's data
// rebuilt untimed: renderables = Mesh/Line objects; tris from geometry counts x instance count.
const counted = createTerrainLayer(THREE, terrain);
const scene = new THREE.Scene();
scene.add(...counted.objects);
let renderables = 0;
scene.traverse((obj) => { if (obj.isMesh || obj.isLine) renderables += 1; });
if (renderables !== counted.drawCalls || renderables < 1 || renderables > 3) {
  throw new Error(`bench guard: scene holds ${renderables} renderables, layer claims ${counted.drawCalls} (target 1-3)`);
}
const hexTrisPerInstance = (counted.mesh.geometry.index
  ? counted.mesh.geometry.index.count / 3
  : counted.mesh.geometry.getAttribute('position').count / 3);
const tris = counted.mesh.count * hexTrisPerInstance
  + (counted.roads ? counted.roads.geometry.getAttribute('position').count / 3 : 0);
if (counted.count !== terrain.hexes.length) {
  throw new Error(`bench guard: layer holds ${counted.count} hexes, terrain has ${terrain.hexes.length}`);
}
const roadVertices = counted.roads ? counted.roads.geometry.getAttribute('position').count : 0;
if (roadVertices !== terrain.roads.length * 6 && terrain.roads.length > 0) {
  throw new Error(`bench guard: road geometry holds ${roadVertices} vertices for ${terrain.roads.length} roads`);
}
counted.dispose();

console.log(JSON.stringify({
  piece: 'terrain',
  canvas: [CANVAS.width, CANVAS.height],
  seed: CANVAS.seed,
  regions: terrain.regions.length,
  hexes: terrain.hexes.length,
  roads: terrain.roads.length,
  borders: terrain.borders.length,
  draw_calls: renderables,
  tris,
  iterations: ITERATIONS,
  build_ms: round3(buildMs / ITERATIONS),
  layer_ms: round3(layerMs / ITERATIONS),
  construction_ms: round3((buildMs + layerMs) / ITERATIONS),
  frames_scheduled: framesScheduled,
  snapshot: {
    units: snap.units.length,
    jobs: snap.jobs.length,
    meters: snap.meters.length,
    machines: snap.machines.length,
    quests: snap.quests.length,
  },
}));
