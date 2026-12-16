// Bench for piece inventory-r4: one JSON line
// {"piece":"inventory-r4","region":"R4","readings":N,"regions":10,"reps":M,"ms":...,"ms_per_ten_panels":...}.
//
// Measures the ms to build ALL TEN regions' panels on the real snapshot
// (77 units, 239 jobs, 76 meters, 5 machines, 100 quests, cut 2026-12-15),
// repeated REPS times after a warmup round. `readings` is this piece's region
// (R4) count. The guard is the sibling convention: a wrong count means the
// measured rate would lie, so the bench refuses to print one.
//
// Run: node pieces/inventory-r4/bench.mjs   (from world_lab/)
import { readFileSync } from 'node:fs';
import { performance } from 'node:perf_hooks';
import { COLLECTIONS, REGION_IDS } from '../../src/feed/contract.js';
import { panelData } from './panel.mjs';

const snap = JSON.parse(readFileSync(new URL('../../data/snapshot/world.json', import.meta.url), 'utf8'));
const REPS = 200;

// Guard: the bench must measure the real panels, not shrunk ones.
const expected = (rid) => COLLECTIONS.reduce(
  (n, c) => n + snap[c].filter((r) => r.region === rid).length, 0);
const r4 = panelData(snap, 'R4');
if (r4.readings.length !== expected('R4') || r4.readings.length === 0) {
  throw new Error(`bench broken: R4 panel found ${r4.readings.length} readings, the snapshot holds ${expected('R4')}`);
}
for (const rid of REGION_IDS) {
  const n = panelData(snap, rid).readings.length;
  if (n !== expected(rid)) {
    throw new Error(`bench broken: the ${rid} panel found ${n} readings, the snapshot holds ${expected(rid)}`);
  }
}

const buildAll = () => { for (const rid of REGION_IDS) panelData(snap, rid); };
for (let i = 0; i < 5; i += 1) buildAll(); // warmup, untimed
const t0 = performance.now();
for (let i = 0; i < REPS; i += 1) buildAll();
const ms = Math.round(performance.now() - t0);
const round3 = (x) => Math.round(x * 1000) / 1000;
console.log(JSON.stringify({
  piece: 'inventory-r4',
  region: r4.region.id,
  readings: r4.readings.length,
  regions: REGION_IDS.length,
  reps: REPS,
  ms,
  ms_per_ten_panels: round3(ms / REPS),
}));
