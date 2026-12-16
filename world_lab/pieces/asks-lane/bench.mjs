// Bench for piece asks-lane: one JSON line {"piece": "asks-lane", ...}.
//
// Measures the ms to build the lane at the SNAPSHOT SIZE (the real world cut 2026-12-15:
// 100 open quests in snapshot.quests, each read through the lane's tolerant quest reader at
// the snapshot's own pinned read time `at`). Guards throw before printing anything: a lane
// whose open count shrinks below the snapshot's open quests, or a preview over the 80-char
// cap, would make the measured line a lie.
//
// Run: node pieces/asks-lane/bench.mjs   (from world_lab/)
import { readFileSync } from 'node:fs';
import { performance } from 'node:perf_hooks';
import { MAX_TEXT_CHARS, buildAsksLane } from './asks-lane.mjs';

const snap = JSON.parse(readFileSync(new URL('../../data/snapshot/world.json', import.meta.url), 'utf8'));

// Independent oracle: open rows are the quests the cut carries (todo/claimed/blocked only).
const OPEN_STATUSES = new Set(['todo', 'claimed', 'blocked']);
const oracleOpen = snap.quests.filter((q) => OPEN_STATUSES.has(q.status)).length;

const first = buildAsksLane(snap, { now: snap.at });
if (first.summary.asks_in !== snap.quests.length || first.summary.open_count !== oracleOpen) {
  throw new Error(`bench broken: lane read ${first.summary.open_count} open of ${oracleOpen} oracle asks`);
}
if (first.lane.some((e) => e.preview.length > MAX_TEXT_CHARS)) {
  throw new Error('bench broken: a lane preview exceeds the 80-char cap');
}

const ITERATIONS = 200;
const start = performance.now();
let last = null;
for (let i = 0; i < ITERATIONS; i += 1) {
  last = buildAsksLane(snap, { now: snap.at });
}
const ms = (performance.now() - start) / ITERATIONS;

const round3 = (x) => Math.round(x * 1000) / 1000;
console.log(JSON.stringify({
  piece: 'asks-lane',
  asks_in: last.summary.asks_in,
  open_count: last.summary.open_count,
  undated_count: last.summary.undated_count,
  ms: round3(ms),
  ms_per_build: round3(ms),
  iterations: ITERATIONS,
  oldest_age_s: last.summary.oldest_age_s,
  oldest_age_label: last.summary.oldest_age_label,
  oldest_id: last.summary.oldest_id,
  answered_today_count: last.summary.answered_today_count,
  snapshot: {
    units: snap.units.length,
    jobs: snap.jobs.length,
    meters: snap.meters.length,
    machines: snap.machines.length,
    quests: snap.quests.length,
  },
}));
