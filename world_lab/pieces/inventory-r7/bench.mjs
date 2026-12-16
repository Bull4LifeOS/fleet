// Bench for piece inventory-r7: one JSON line {"piece": "inventory-r7", ...}.
//
// Measures the ms to build all ten regions' panels at the SNAPSHOT SIZE (the real world: 77 agents,
// 239 jobs, 76 meters, 5 machines, 100 open rows, cut 2026-12-15) against the live snapshot. One build
// is panelData(snapshot, regionId) for every region in REGION_IDS, so the number is the cost of the
// whole inventory, not just R7. The guards follow the sibling convention: a wrong reading count means
// the measured rate would lie, so the bench throws instead of printing it.
//
// Run: node pieces/inventory-r7/bench.mjs   (from world_lab/)
import { readFileSync } from 'node:fs';
import { performance } from 'node:perf_hooks';
import { REGION_IDS, COLLECTIONS } from '../../src/feed/contract.js';
import { panelData, renderText } from './inventory.mjs';

const snap = JSON.parse(readFileSync(new URL('../../data/snapshot/world.json', import.meta.url), 'utf8'));

// Guards: R7 carries exactly its snapshot entities, all ten regions partition the snapshot, and the
// rendered R7 text has one line per reading. Counts are derived from the snapshot, never hard-coded.
const r7 = panelData(snap, 'R7');
const expectedR7 = COLLECTIONS.reduce((n, coll) => n + snap[coll].filter((r) => r.region === 'R7').length, 0);
if (r7.readings.length !== expectedR7) {
  throw new Error(`bench broken: R7 panel has ${r7.readings.length} readings, the snapshot holds ${expectedR7} R7 entities`);
}
const entities = COLLECTIONS.reduce((n, coll) => n + snap[coll].length, 0);
let partitioned = 0;
for (const id of REGION_IDS) partitioned += panelData(snap, id).readings.length;
if (partitioned !== entities) {
  throw new Error(`bench broken: ten regions hold ${partitioned} readings, the snapshot holds ${entities} entities`);
}
const lines = renderText(r7).split('\n').length;
if (lines !== r7.readings.length) {
  throw new Error(`bench broken: renderText gave ${lines} lines for ${r7.readings.length} readings`);
}

const BUILDS = 1000; // all-ten builds; each build is ten panelData calls
const start = performance.now();
for (let i = 0; i < BUILDS; i += 1) {
  for (const id of REGION_IDS) panelData(snap, id);
}
const elapsedMs = performance.now() - start;

const round3 = (x) => Math.round(x * 1000) / 1000;
console.log(JSON.stringify({
  piece: 'inventory-r7',
  region: 'R7',
  readings: r7.readings.length,
  readings_all_regions: partitioned,
  fires: r7.fires.length,
  regions: REGION_IDS.length,
  builds: BUILDS,
  ms: round3(elapsedMs / BUILDS),
  ms_all_regions: round3(elapsedMs / BUILDS),
  snapshot: {
    units: snap.units.length,
    jobs: snap.jobs.length,
    meters: snap.meters.length,
    machines: snap.machines.length,
    quests: snap.quests.length,
  },
}));
