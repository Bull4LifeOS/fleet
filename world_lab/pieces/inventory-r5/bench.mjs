// Bench for piece inventory-r5: one JSON line {"piece": "inventory-r5", ...}.
//
// Measures the ms to build ALL TEN regions' panels at the SNAPSHOT SIZE (the real world: 77 units,
// 239 jobs, 76 meters, 5 machines, 100 quests, cut 2026-12-15), reported as the mean ms per
// all-ten-regions build over REPS repetitions. Guards follow the sibling convention: the R5 reading
// count must equal the count cross-checked straight from the snapshot, and the ten panels' fires
// must partition firesFrom — a wrong count would make the measured rate lie.
//
// Run: node pieces/inventory-r5/bench.mjs   (from world_lab/)
import { readFileSync } from 'node:fs';
import { performance } from 'node:perf_hooks';
import { COLLECTIONS, REGION_IDS, firesFrom } from '../../src/feed/contract.js';
import { panelData, renderText } from './panel.mjs';

const snap = JSON.parse(readFileSync(new URL('../../data/snapshot/world.json', import.meta.url), 'utf8'));
const REPS = 200;

// Guards: measure the real region inventory, not a shrunk one.
const expectedR5 = COLLECTIONS.reduce(
  (a, c) => a + snap[c].filter((r) => r.region === 'R5').length, 0);
const r5 = panelData(snap, 'R5');
if (r5.readings.length !== expectedR5) {
  throw new Error(`bench broken: ${expectedR5} R5 records in the snapshot, the panel read ${r5.readings.length}`);
}
const expectedFires = firesFrom(snap).length;
let partitionedFires = 0;
for (const id of REGION_IDS) partitionedFires += panelData(snap, id).fires.length;
if (partitionedFires !== expectedFires) {
  throw new Error(`bench broken: ${expectedFires} fires in the snapshot, the panels partitioned ${partitionedFires}`);
}

const t0 = performance.now();
let readingsSeen = 0;
for (let rep = 0; rep < REPS; rep += 1) {
  for (const id of REGION_IDS) {
    const panel = panelData(snap, id);
    readingsSeen += panel.readings.length;
    if (id === 'R5') renderText(panel); // the render path is part of what a port pays per panel
  }
}
const totalRecords = COLLECTIONS.reduce((a, c) => a + snap[c].length, 0);
if (readingsSeen !== REPS * totalRecords) {
  throw new Error(`bench broken: ${totalRecords} records in the snapshot, the panels read ${readingsSeen / REPS} per build`);
}
const ms = Math.round(((performance.now() - t0) / REPS) * 1000) / 1000;

console.log(JSON.stringify({
  piece: 'inventory-r5',
  region: 'R5',
  readings: r5.readings.length,
  regions: REGION_IDS.length,
  reps: REPS,
  ms,
  snapshot: {
    units: snap.units.length,
    jobs: snap.jobs.length,
    meters: snap.meters.length,
    machines: snap.machines.length,
    quests: snap.quests.length,
  },
}));
