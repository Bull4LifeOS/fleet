import { readFileSync } from 'node:fs';
import { performance } from 'node:perf_hooks';
import { SCHEMA } from '../../src/feed/contract.js';
import { ReplayBuffer } from './replay.js';

// bench: 25 h of one-record deltas at 1 delta/s on the real snapshot (default ReplayBuffer: 24 h window,
// snapshot every 5 minutes), rotating over every real record so checkpoints retain worst-case churn.
// Then seek(t) at every worst-case target (one seq before a checkpoint: the longest replay a seek can
// need) and at the window edge. Prints ONE JSON line:
// {"piece":"replay","deltas":N,"held":N,"checkpoints":N,"push_ms":..,"seek_worst_ms":..,"mb_held":..,"delta_mb":..,"budget_mb":64}
// mb_held is the heapUsed growth over the run (uncollected garbage included, so it overstates what the
// buffer holds); delta_mb is the counted stored-text size from stats(). The stated budget is 64 MB.
const snap = JSON.parse(readFileSync(new URL('../../data/snapshot/world.json', import.meta.url), 'utf8'));
const baseMs = Date.parse(snap.at);
const BUDGET_MB = 64;

// Deterministic pseudo-random picks (a small LCG), so runs are comparable and no seed is needed.
let seed = 261215234738;
const rand = () => {
  seed = (seed * 1103515245 + 12345) & 0x7fffffff;
  return seed / 0x80000000;
};

// One-record valid upserts rotating over all 497 real records.
const pools = [
  ...snap.units.map((u) => ({ coll: 'units', id: u.id, value: () => ({ alive: ['working', 'waiting', 'stopped'][Math.floor(rand() * 3)] }) })),
  ...snap.meters.map((m) => ({ coll: 'meters', id: m.id, value: () => ({ level: ['RED', 'AMBER', 'GREEN'][Math.floor(rand() * 3)] }) })),
  ...snap.jobs.map((j) => ({ coll: 'jobs', id: j.id, value: () => ({ enabled: rand() < 0.5 }) })),
  ...snap.quests.map((q) => ({ coll: 'quests', id: q.id, value: () => ({ age_h: Math.floor(rand() * 100) }) })),
  ...snap.machines.map((m) => ({ coll: 'machines', id: m.id, value: () => ({ cpu_pct: Math.floor(rand() * 100) }) })),
];

const PUSHES = 90000; // 25 h at 1 delta/s: after the run a 24 h window is still held (plus the edge delta)
const heap0 = process.memoryUsage().heapUsed;
const buffer = new ReplayBuffer(snap);

const pushStart = performance.now();
for (let seq = 1; seq <= PUSHES; seq++) {
  const p = pools[(seq - 1) % pools.length];
  buffer.push({
    schema: SCHEMA, at: new Date(baseMs + seq * 1000).toISOString(), seq,
    ops: [{ op: 'upsert', coll: p.coll, id: p.id, value: p.value() }],
  });
}
const pushMs = performance.now() - pushStart;
const mbHeld = (process.memoryUsage().heapUsed - heap0) / 1048576;

const st = buffer.stats();
// Guards: the held counts must be exactly the 24 h window or the numbers below would lie.
if (st.count !== 86401 || st.checkpoints !== 289 || buffer.seek(baseMs + 3600_000).seq !== 3600) {
  throw new Error(`bench guard: unexpected held state ${JSON.stringify(st)}`);
}

// Worst-case seeks: the seq just before each kept checkpoint replays the full 5-minute interval.
const targets = [3600, 90000];
for (let c = 3900; c <= PUSHES; c += 300) targets.push(c - 1);
buffer.seek(baseMs + 3899_000); // warm-up, untimed
let seekWorstMs = 0;
for (const seq of targets) {
  const t0 = performance.now();
  const got = buffer.seek(baseMs + seq * 1000);
  seekWorstMs = Math.max(seekWorstMs, performance.now() - t0);
  if (got.seq !== seq) throw new Error(`bench guard: seek at seq ${seq} returned seq ${got.seq}`);
}

console.log(JSON.stringify({
  piece: 'replay',
  deltas: PUSHES,
  held: st.count,
  checkpoints: st.checkpoints,
  push_ms: Number(pushMs.toFixed(2)),
  seek_worst_ms: Number(seekWorstMs.toFixed(2)),
  mb_held: Number(mbHeld.toFixed(2)),
  delta_mb: Number((st.delta_bytes / 1048576).toFixed(2)),
  budget_mb: BUDGET_MB,
}));
