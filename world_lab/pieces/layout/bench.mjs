// Bench for piece layout: one JSON line {"piece": "layout", ...}.
//
// Measures layout ms (mean over ITERATIONS layouts, so a shared runner's noise is averaged out)
// for the real snapshot (77 units, 239 jobs, 76 meters, 100 quests, cut 2026-12-15) and for a
// deterministic 500-unit synthetic copy (the snapshot's units replicated cyclically with renamed
// ids, so the region mix is the snapshot's own), both at seed 7. The guard is the sibling
// convention: a wrong unit count means the measured rate would lie.
//
// Run: node pieces/layout/bench.mjs   (from world_lab/)
import { readFileSync } from 'node:fs';
import { performance } from 'node:perf_hooks';
import { layout } from './layout.mjs';

const snap = JSON.parse(readFileSync(new URL('../../data/snapshot/world.json', import.meta.url), 'utf8'));

const units = [];
for (let i = 0; i < 500; i += 1) {
  const src = snap.units[i % snap.units.length];
  units.push({ ...src, id: `${src.id}#${Math.floor(i / snap.units.length)}` });
}
const synthetic = { ...snap, units };

const CANVAS = { width: 1600, height: 1200, seed: 7 };
const round3 = (x) => Math.round(x * 1000) / 1000;

const ITERATIONS = 100;
const real = layout(snap, CANVAS);
if (real.units.length !== snap.units.length || real.regions.length !== snap.regions.length) {
  throw new Error(`bench broken: snapshot has ${snap.units.length} units, layout placed ${real.units.length}`);
}
const t0 = performance.now();
for (let i = 0; i < ITERATIONS; i += 1) layout(snap, CANVAS);
const ms = (performance.now() - t0) / ITERATIONS;

const big = layout(synthetic, CANVAS);
if (big.units.length !== synthetic.units.length) {
  throw new Error(`bench broken: synthetic has ${synthetic.units.length} units, layout placed ${big.units.length}`);
}
const t1 = performance.now();
for (let i = 0; i < ITERATIONS; i += 1) layout(synthetic, CANVAS);
const syntheticMs = (performance.now() - t1) / ITERATIONS;

console.log(JSON.stringify({
  piece: 'layout',
  canvas: [CANVAS.width, CANVAS.height],
  seed: CANVAS.seed,
  units: snap.units.length,
  iterations: ITERATIONS,
  ms: round3(ms),
  synthetic_units: synthetic.units.length,
  synthetic_ms: round3(syntheticMs),
  snapshot: {
    units: snap.units.length,
    jobs: snap.jobs.length,
    meters: snap.meters.length,
    machines: snap.machines.length,
    quests: snap.quests.length,
  },
}));
