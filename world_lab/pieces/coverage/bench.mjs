// Bench for piece coverage: one JSON line {"piece": "coverage", ...}.
//
// Measures the ms to build the full coverage report (the ten owning inventory panels
// r1..r10 joined against expectations derived straight off the snapshot) at the
// SNAPSHOT SIZE (the real world: 77 agents, 239 jobs, 76 meters, 5 machines, 100 open
// rows, cut 2026-12-15), reporting the single gap count alongside. The guard is the
// sibling convention: present readings must equal the mapped records and the gap count
// must equal its disjoint parts, cross-checked against the snapshot before any timing
// is printed — a wrong count would make the rate a lie.
//
// Run: node pieces/coverage/bench.mjs   (from world_lab/)
import { readFileSync } from 'node:fs';
import { performance } from 'node:perf_hooks';
import { COLLECTIONS, REGION_IDS } from '../../src/feed/contract.js';
import { coverageData } from './coverage.mjs';

const snap = JSON.parse(readFileSync(new URL('../../data/snapshot/world.json', import.meta.url), 'utf8'));
const ROUNDS = 200;

const report = coverageData(snap);
const expectedTotal = COLLECTIONS.reduce((n, c) => n + snap[c].length, 0);
const parts = report.totals.readingsMissing + report.totals.readingsExtra + report.unmappedRecords.length;
if (
  report.regions.length !== REGION_IDS.length
  || report.totals.records !== expectedTotal
  || report.totals.readingsPresent !== report.totals.recordsMapped
  || report.gapCount !== parts
  || report.gaps.length !== report.gapCount
) {
  throw new Error(
    `bench broken: records ${report.totals.records} (snapshot ${expectedTotal}), `
    + `present ${report.totals.readingsPresent} (mapped ${report.totals.recordsMapped}), `
    + `gaps ${report.gapCount} (parts ${parts})`,
  );
}

const start = performance.now();
let seen = 0;
for (let i = 0; i < ROUNDS; i += 1) seen += coverageData(snap).totals.readingsPresent;
const elapsedMs = performance.now() - start;
if (seen !== ROUNDS * report.totals.readingsPresent) {
  throw new Error(`bench broken: saw ${seen} readings over ${ROUNDS} rounds`);
}

const round3 = (x) => Math.round(x * 1000) / 1000;
console.log(JSON.stringify({
  piece: 'coverage',
  regions: REGION_IDS.length,
  readings_present: report.totals.readingsPresent,
  readings_expected: report.totals.recordsMapped,
  records: report.totals.records,
  gap_count: report.gapCount,
  unmapped_units: report.totals.unitsUnmapped,
  missing_source_readings: report.totals.missingSourceReadings,
  fires: report.totals.fires,
  hq_open_asks: report.hq.openAsks,
  reps: ROUNDS,
  ms_per_report: round3(elapsedMs / ROUNDS),
}));
