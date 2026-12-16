// Bench for piece inventory-r3: one JSON line {"piece": "inventory-r3", ...}.
//
// Measures the ms to build all ten regions' panels at the SNAPSHOT SIZE (the real world: 77 agents,
// 239 jobs, 76 meters, 5 machines, 100 open rows, cut 2026-12-15), averaged over repeated all-region
// builds so the number is stable. The guard is the sibling convention: a wrong reading count means
// the measured rate would lie, so the bench refuses to print one.
//
// Run: node pieces/inventory-r3/bench.mjs   (from world_lab/)
import { readFileSync } from 'node:fs';
import { performance } from 'node:perf_hooks';
import { COLLECTIONS, REGION_IDS } from '../../src/feed/contract.js';
import { panelData } from './panel.mjs';

const snap = JSON.parse(readFileSync(new URL('../../data/snapshot/world.json', import.meta.url), 'utf8'));
const ITERATIONS = 2000;

// Guard: every entity of the snapshot is inventoried exactly once across the ten panels,
// and the R3 panel carries exactly the snapshot's R3 entities.
const expectedTotal = COLLECTIONS.reduce((n, coll) => n + snap[coll].length, 0);
const expectedR3 = COLLECTIONS.reduce((n, coll) => n + snap[coll].filter((r) => r.region === 'R3').length, 0);
const guardPanels = REGION_IDS.map((id) => panelData(snap, id));
const guardTotal = guardPanels.reduce((n, p) => n + p.readings.length, 0);
const r3Readings = guardPanels.find((p) => p.region.id === 'R3').readings.length;
if (guardTotal !== expectedTotal || r3Readings !== expectedR3) {
  throw new Error(`bench broken: ${guardTotal}/${expectedTotal} readings across regions, R3 ${r3Readings}/${expectedR3}`);
}

const t0 = performance.now();
let seen = 0;
for (let i = 0; i < ITERATIONS; i += 1) {
  for (const id of REGION_IDS) {
    seen += panelData(snap, id).readings.length;
  }
}
const ms = performance.now() - t0;
if (seen !== ITERATIONS * expectedTotal) throw new Error('bench broken: reading count drifted during timing');

const round3 = (x) => Math.round(x * 1000) / 1000;
console.log(JSON.stringify({
  piece: 'inventory-r3',
  readings: r3Readings,
  regions: REGION_IDS.length,
  iterations: ITERATIONS,
  ms_all_regions: round3(ms / ITERATIONS),
  readings_all_regions: expectedTotal,
  snapshot: {
    units: snap.units.length,
    jobs: snap.jobs.length,
    meters: snap.meters.length,
    machines: snap.machines.length,
    quests: snap.quests.length,
  },
}));
