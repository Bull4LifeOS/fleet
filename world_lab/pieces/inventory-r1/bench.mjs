// Bench for piece inventory-r1: one JSON line {"piece": "inventory-r1", ...}.
//
// Measures the ms to build all ten regions' panels at the SNAPSHOT SIZE (the real world: 77 units,
// 239 jobs, 76 meters, 5 machines, 100 quests, cut 2026-12-15) — panelData once per contract region,
// repeated REPS times, reported as the mean ms per build-all-ten. The guard is the sibling convention:
// the R1 count and the all-region total are re-derived from the snapshot's own region fields, and a
// mismatch refuses to print a rate for a wrong workload.
//
// Run: node pieces/inventory-r1/bench.mjs   (from world_lab/)
import { readFileSync } from 'node:fs';
import { performance } from 'node:perf_hooks';
import { COLLECTIONS, REGION_IDS } from '../../src/feed/contract.js';
import { panelData, renderText } from './panel.js';

const snap = JSON.parse(readFileSync(new URL('../../data/snapshot/world.json', import.meta.url), 'utf8'));
const REPS = 200;

// Guards: the bench must measure the real inventory, not a shrunk one.
const independentCount = (regionId) =>
  COLLECTIONS.reduce((a, c) => a + snap[c].filter((r) => r.region === regionId).length, 0);
const r1Panel = panelData(snap, 'R1');
if (r1Panel.readings.length !== independentCount('R1')) {
  throw new Error(`bench broken: panelData found ${r1Panel.readings.length} R1 readings, the snapshot holds ${independentCount('R1')}`);
}
if (renderText(r1Panel).split('\n').length !== r1Panel.readings.length) {
  throw new Error('bench broken: renderText does not emit one line per R1 reading');
}
const totalEntities = COLLECTIONS.reduce((a, c) => a + snap[c].length, 0);
let totalReadings = 0;
for (const regionId of REGION_IDS) totalReadings += panelData(snap, regionId).readings.length;
if (totalReadings !== totalEntities) {
  throw new Error(`bench broken: ten panels hold ${totalReadings} readings, the snapshot holds ${totalEntities} entities`);
}

const t0 = performance.now();
for (let rep = 0; rep < REPS; rep += 1) {
  for (const regionId of REGION_IDS) panelData(snap, regionId);
}
const ms = performance.now() - t0;

const round3 = (x) => Math.round(x * 1000) / 1000;
console.log(JSON.stringify({
  piece: 'inventory-r1',
  region: 'R1',
  readings: r1Panel.readings.length,
  fires: r1Panel.fires.length,
  regions: REGION_IDS.length,
  reps: REPS,
  ms_build_all_ten_regions: round3(ms / REPS),
  readings_all_regions: totalReadings,
}));
