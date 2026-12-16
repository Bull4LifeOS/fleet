// bench.mjs: build all ten regions' inventory panels from the real snapshot, REPS times.
// Prints ONE JSON line: {"piece":"inventory-r8","readings":N,"regions":10,"reps":R,"ms":M}
// where readings is the R8 count and ms is the mean time to build all ten regions' panels
// once. Run: node pieces/inventory-r8/bench.mjs   (from world_lab/)
import { readFileSync } from 'node:fs';
import { performance } from 'node:perf_hooks';
import { COLLECTIONS, REGION_IDS } from '../../src/feed/contract.js';
import { panelData } from './panel.js';

const snap = JSON.parse(readFileSync(new URL('../../data/snapshot/world.json', import.meta.url), 'utf8'));
const REPS = 200;

// Guard before timing (and as the warm-up pass): the panels' reading counts must equal
// the snapshot's own per-region record counts, or no rate is printed at all.
const expectedR8 = COLLECTIONS.reduce(
  (n, coll) => n + snap[coll].filter((r) => r.region === 'R8').length, 0,
);
const expectedTotal = COLLECTIONS.reduce((n, coll) => n + snap[coll].length, 0);
const r8Readings = panelData(snap, 'R8').readings.length;
if (r8Readings !== expectedR8) {
  throw new Error(`inventory-r8 bench: R8 readings ${r8Readings} != snapshot R8 records ${expectedR8}`);
}
let total = 0;
for (const regionId of REGION_IDS) total += panelData(snap, regionId).readings.length;
if (total !== expectedTotal) {
  throw new Error(`inventory-r8 bench: all-region readings ${total} != snapshot records ${expectedTotal}`);
}

const t0 = performance.now();
for (let r = 0; r < REPS; r += 1) {
  for (const regionId of REGION_IDS) panelData(snap, regionId);
}
const ms = Math.round(((performance.now() - t0) / REPS) * 1000) / 1000;
console.log(JSON.stringify({ piece: 'inventory-r8', readings: r8Readings, regions: REGION_IDS.length, reps: REPS, ms }));
