// Bench for piece inventory-r6: one JSON line {"piece": "inventory-r6", ...}.
//
// Measures the ms to build all ten regions' panels (panelData per region in contract order) on the
// real snapshot, averaged over repeated rounds, and reports this region's (R6) reading count. The
// guard is the sibling convention: the bench refuses to print a rate measured on a wrong panel —
// R6 readings must equal the snapshot's own R6 entity count and the ten panels must partition
// every entity of the snapshot exactly once.
//
// Run: node pieces/inventory-r6/bench.mjs   (from world_lab/)
import { readFileSync } from 'node:fs';
import { performance } from 'node:perf_hooks';
import { COLLECTIONS, REGIONS } from '../../src/feed/contract.js';
import { panelData } from './panel.mjs';

const snap = JSON.parse(readFileSync(new URL('../../data/snapshot/world.json', import.meta.url), 'utf8'));

const ROUNDS = 200;

const r6Entities = COLLECTIONS.reduce(
  (n, coll) => n + snap[coll].filter((rec) => rec.region === 'R6').length,
  0,
);
const totalEntities = COLLECTIONS.reduce((n, coll) => n + snap[coll].length, 0);

const panels = REGIONS.map((r) => panelData(snap, r.id));
const r6 = panels.find((p) => p.region === 'R6');
const allReadings = panels.reduce((n, p) => n + p.readings.length, 0);
if (r6.readings.length !== r6Entities || allReadings !== totalEntities) {
  throw new Error(
    `bench broken: R6 readings ${r6.readings.length} (snapshot R6 entities ${r6Entities}), ` +
    `ten-region readings ${allReadings} (snapshot entities ${totalEntities})`,
  );
}

const start = performance.now();
for (let i = 0; i < ROUNDS; i += 1) {
  for (const r of REGIONS) panelData(snap, r.id);
}
const elapsedMs = performance.now() - start;

const round3 = (x) => Math.round(x * 1000) / 1000;
console.log(JSON.stringify({
  piece: 'inventory-r6',
  region: 'R6',
  readings: r6.readings.length,
  fires: r6.fires.length,
  moves: r6.moves.length,
  regions: REGIONS.length,
  readings_all_regions: allReadings,
  rounds: ROUNDS,
  ms_all_ten_regions: round3(elapsedMs / ROUNDS),
}));
