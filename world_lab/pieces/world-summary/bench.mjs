// Bench for piece world-summary: one JSON line {"piece": "world-summary", ...}.
//
// Measures the ms to build the summary from the real snapshot (77 units,
// 239 jobs, 76 meters, 5 machines, 100 open quests, cut 2026-12-15) at the
// pinned read time snapshot.at. The guard is the sibling convention: the
// line's seat and fire counts are recounted independently before timing, so
// a wrong count cannot produce a lying rate.
//
// Run: node pieces/world-summary/bench.mjs   (from world_lab/)
import { readFileSync } from 'node:fs';
import { performance } from 'node:perf_hooks';
import { firesFrom } from '../../src/feed/contract.js';
import { SEAT_KINDS, summaryData } from './world-summary.mjs';

const snap = JSON.parse(readFileSync(new URL('../../data/snapshot/world.json', import.meta.url), 'utf8'));

// Guard: the summary must agree with independent recounts, before any timing.
const expectedWorking = snap.units.filter((u) => SEAT_KINDS.includes(u.kind) && u.alive === 'working').length;
const expectedFires = firesFrom(snap).length;
const report = summaryData(snap);
if (report.seats.working !== expectedWorking || report.fires.open !== expectedFires || report.gapCount !== 0) {
  throw new Error(`bench broken: summary seats/fires/gaps ${report.seats.working}/${report.fires.open}/${report.gapCount} != recount ${expectedWorking}/${expectedFires}/0`);
}

const REPS = 1000;
const start = performance.now();
for (let i = 0; i < REPS; i += 1) summaryData(snap);
const msPerBuild = (performance.now() - start) / REPS;

const round3 = (x) => Math.round(x * 1000) / 1000;
console.log(JSON.stringify({
  piece: 'world-summary',
  line: report.line,
  gaps: report.gapCount,
  gap_count: report.gapCount,
  ms: round3(msPerBuild),
  ms_per_build: round3(msPerBuild),
  reps: REPS,
}));
