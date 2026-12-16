// Bench for piece picking: one JSON line {"piece": "picking", ...}.
//
// Measures picks per ms for the three.js raycast picker (`pick`) against the fast grid picker
// (`makePicker`) at 77 units (the real snapshot layout) and 1,000 units (synthetic ids on the
// same layout rule). The workload is a fixed seeded click list at each size: half the clicks are
// aimed at random unit centres, half are random screen points. Before any timing, the bench
// verifies both pickers agree on every generated click — a rate measured on a picker that
// answers differently would lie. Each method then runs in batches until it has at least
// MIN_MS of timed work, so the fast picker's tiny per-pick time is measured, not guessed.
//
// Run: node pieces/picking/bench.mjs   (from world_lab/)
import { readFileSync } from 'node:fs';
import { performance } from 'node:perf_hooks';
import * as THREE from 'three';
import { buildInstancedMesh, cameraFor, layoutForUnits, makePicker, pick, screenPointFor } from './picking.js';

const snap = JSON.parse(readFileSync(new URL('../../data/snapshot/world.json', import.meta.url), 'utf8'));

const CLICKS = 400;
const MIN_MS = 250;
const WARMUP_PICKS = 200;

// Deterministic RNG so the bench measures the same clicks on every run.
function mulberry32(seed) {
  let a = seed >>> 0;
  return () => {
    a = (a + 0x6d2b79f5) >>> 0;
    let t = a;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

const round3 = (x) => Math.round(x * 1000) / 1000;

function measure(fn, clicks) {
  // JIT warmup on the same click list (results discarded; the timed loop below re-measures).
  for (let i = 0; i < WARMUP_PICKS; i += 1) fn(clicks[i % clicks.length]);
  let picks = 0;
  let hits = 0;
  const start = performance.now();
  let elapsed = 0;
  while (elapsed < MIN_MS) {
    for (let i = 0; i < 200; i += 1) {
      const id = fn(clicks[i % clicks.length]);
      picks += 1;
      if (id !== null) hits += 1;
    }
    elapsed = performance.now() - start;
  }
  return { picks, hits, ms: elapsed };
}

function benchSize(label, positions, seed) {
  const camera = cameraFor(positions);
  const scene = new THREE.Scene();
  scene.add(buildInstancedMesh(positions));
  const picker = makePicker(positions);

  const rng = mulberry32(seed);
  const clicks = [];
  for (let i = 0; i < CLICKS; i += 1) {
    if (i % 2 === 0) {
      const target = positions[Math.floor(rng() * positions.length)];
      clicks.push(screenPointFor(camera, target));
    } else {
      clicks.push({ x: rng() * 2 - 1, y: rng() * 2 - 1 });
    }
  }

  // Guard: both pickers must agree on every generated click before any rate is printed.
  let guardHits = 0;
  for (const c of clicks) {
    const viaRaycast = pick(scene, camera, c.x, c.y);
    const viaFast = picker.pick(camera, c.x, c.y);
    if (viaRaycast !== viaFast) {
      throw new Error(`bench broken at ${label} units: raycast=${viaRaycast} fast=${viaFast} at ${c.x},${c.y}`);
    }
    if (viaRaycast !== null) guardHits += 1;
  }
  if (guardHits === 0) throw new Error(`bench broken at ${label} units: no click hit a unit`);

  const raycast = measure((c) => pick(scene, camera, c.x, c.y), clicks);
  const fast = measure((c) => picker.pick(camera, c.x, c.y), clicks);
  const raycastPerMs = raycast.picks / raycast.ms;
  const fastPerMs = fast.picks / fast.ms;
  return {
    units: positions.length,
    raycast_picks_per_ms: round3(raycastPerMs),
    fast_picks_per_ms: round3(fastPerMs),
    speedup: round3(fastPerMs / raycastPerMs),
    agree_clicks: CLICKS,
    guard_hits: guardHits,
  };
}

const realPositions = layoutForUnits(snap.units);
const syntheticPositions = layoutForUnits(Array.from({ length: 1000 }, (_, i) => ({ id: `bench_${i}` })));

console.log(JSON.stringify({
  piece: 'picking',
  sizes: {
    77: benchSize(77, realPositions, 77077),
    1000: benchSize(1000, syntheticPositions, 100077),
  },
}));
