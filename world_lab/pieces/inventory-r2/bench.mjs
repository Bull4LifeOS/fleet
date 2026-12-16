// Bench for piece inventory-r2: one JSON line {"piece": "inventory-r2", ...}.
//
// Measures the ms to build ALL TEN regions' panels on the real snapshot (the panel rebuild case: one
// snapshot in, ten region panels out), at the SNAPSHOT SIZE (77 agents, 239 jobs, 76 meters, 5 machines,
// 100 open rows, cut 2026-12-15). The guard refuses to print a rate for a miscounted world: the ten
// panels together must carry exactly one reading per entity in the snapshot. Setup (snapshot load) is
// outside the timer; only the panel builds are timed.
//
// Run: node pieces/inventory-r2/bench.mjs   (from world_lab/)
import { readFileSync } from 'node:fs';
import { performance } from 'node:perf_hooks';
import { COLLECTIONS, REGION_IDS } from '../../src/feed/contract.js';
import { panelData } from './panel.js';

const snap = JSON.parse(readFileSync(new URL('../../data/snapshot/world.json', import.meta.url), 'utf8'));

const REPS = 2000; // full ten-region builds per timing run
const round3 = (x) => Math.round(x * 1000) / 1000;

// Guard: R2's panel and the ten-region total must match the snapshot's own counts.
const totalEntities = COLLECTIONS.reduce((n, coll) => n + snap[coll].length, 0);
const r2 = panelData(snap, 'R2');
const r2Expected = COLLECTIONS.reduce((n, coll) => n + snap[coll].filter((r) => r.region === 'R2').length, 0);
if (r2.readings.length !== r2Expected) {
  throw new Error(`bench broken: R2 panel has ${r2.readings.length} readings, the snapshot has ${r2Expected} R2 entities`);
}
let guardedTotal = 0;
for (const regionId of REGION_IDS) guardedTotal += panelData(snap, regionId).readings.length;
if (guardedTotal !== totalEntities) {
  throw new Error(`bench broken: ten panels carry ${guardedTotal} readings, the snapshot has ${totalEntities} entities`);
}

const start = performance.now();
for (let i = 0; i < REPS; i += 1) {
  for (const regionId of REGION_IDS) panelData(snap, regionId);
}
const elapsedMs = performance.now() - start;

console.log(JSON.stringify({
  piece: 'inventory-r2',
  readings: r2.readings.length,
  regions: REGION_IDS.length,
  reps: REPS,
  ms_build_all_10: round3(elapsedMs / REPS),
  ms_per_panel: round3(elapsedMs / REPS / REGION_IDS.length),
  snapshot: {
    units: snap.units.length,
    jobs: snap.jobs.length,
    meters: snap.meters.length,
    machines: snap.machines.length,
    quests: snap.quests.length,
  },
}));
