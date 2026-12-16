// Bench for piece inventory-r10: one JSON line {"piece": "inventory-r10", ...}.
//
// Measures the ms to build all ten regions' panels at the SNAPSHOT SIZE (the real world: 77 agents,
// 239 jobs, 76 meters, 5 machines, 100 open rows, cut 2026-12-15), reporting the R10 readings count
// alongside. Each round builds one panel per region in contract order; the printed ms is per round
// (all ten panels) and per panel. The guard is the sibling convention: the R10 count is cross-checked
// against a direct filter of the snapshot, and the ten panels must partition the snapshot, before any
// timing is printed — a wrong count would make the rate a lie.
//
// Run: node pieces/inventory-r10/bench.mjs   (from world_lab/)
import { readFileSync } from 'node:fs';
import { performance } from 'node:perf_hooks';
import { COLLECTIONS, REGION_IDS } from '../../src/feed/contract.js';
import { panelData } from './inventory-r10.mjs';

const snap = JSON.parse(readFileSync(new URL('../../data/snapshot/world.json', import.meta.url), 'utf8'));
const ROUNDS = 200;

// Guard: the bench must measure the real reading sets, not shrunk ones.
const expectedR10 = {};
for (const coll of COLLECTIONS) expectedR10[coll] = (snap[coll] ?? []).filter((r) => r.region === 'R10').length;
const r10 = panelData(snap, 'R10');
const expectedTotal = COLLECTIONS.reduce((a, c) => a + snap[c].length, 0);
const partitioned = REGION_IDS.reduce((a, id) => a + panelData(snap, id).readings.length, 0);
if (r10.readings.length !== COLLECTIONS.reduce((a, c) => a + expectedR10[c], 0) || partitioned !== expectedTotal) {
  throw new Error(
    `bench broken: R10 readings ${r10.readings.length}, ten-panel total ${partitioned}, snapshot entities ${expectedTotal}`,
  );
}

const start = performance.now();
let seen = 0;
for (let i = 0; i < ROUNDS; i += 1) {
  for (const id of REGION_IDS) seen += panelData(snap, id).readings.length;
}
const elapsedMs = performance.now() - start;
if (seen !== ROUNDS * expectedTotal) throw new Error(`bench broken: saw ${seen} readings over ${ROUNDS} rounds`);

const round3 = (x) => Math.round(x * 1000) / 1000;
console.log(JSON.stringify({
  piece: 'inventory-r10',
  region: 'R10',
  readings: r10.readings.length,
  counts: expectedR10,
  fires: r10.fires.length,
  moves: r10.moves.length,
  regions: REGION_IDS.length,
  rounds: ROUNDS,
  ms_all_ten_regions: round3(elapsedMs / ROUNDS),
  ms_per_panel: round3(elapsedMs / (ROUNDS * REGION_IDS.length)),
  snapshot: {
    units: snap.units.length,
    jobs: snap.jobs.length,
    meters: snap.meters.length,
    machines: snap.machines.length,
    quests: snap.quests.length,
  },
}));
