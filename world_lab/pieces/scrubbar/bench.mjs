import { readFileSync } from 'node:fs';
import { performance } from 'node:perf_hooks';
import { SCHEMA } from '../../src/feed/contract.js';
import { ReplayBuffer } from '../replay/replay.js';
import { SCRUB_WINDOW_MS, createScrubModel } from './scrubbar.js';

// bench: 1440 one-record deltas at 2.5 s spacing on the real snapshot span exactly the last hour
// (the scrub track window), rotating over every real record as in the replay bench. Then model
// seeks (clamp + replay seek + view emit) at every worst-case target, the seq just before each
// 5-minute checkpoint: the longest replay a seek can need. Each target is timed over five runs
// and its median taken, so one contended scheduling hiccup cannot pose as the seek cost; the
// printed seek_worst_ms is the worst of those medians. Prints ONE JSON line:
// {"piece":"scrubbar","deltas":N,"held":N,"ticks":N,"seek_worst_ms":..,"seek_avg_ms":..,"window_ms":N}
const snap = JSON.parse(readFileSync(new URL('../../data/snapshot/world.json', import.meta.url), 'utf8'));
const baseMs = Date.parse(snap.at);
const DELTAS = 1440;
const STEP_MS = 2500; // 1440 * 2.5 s = the last hour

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

const buffer = new ReplayBuffer(snap);
const times = [];
for (let seq = 1; seq <= DELTAS; seq++) {
  const p = pools[(seq - 1) % pools.length];
  const atMs = baseMs + seq * STEP_MS;
  buffer.push({
    schema: SCHEMA, at: new Date(atMs).toISOString(), seq,
    ops: [{ op: 'upsert', coll: p.coll, id: p.id, value: p.value() }],
  });
  times.push(atMs);
}

const st = buffer.stats();
// Guard: the held count must be exactly the pushed hour or the numbers below would lie.
if (st.count !== DELTAS || buffer.seq !== DELTAS) {
  throw new Error(`bench guard: unexpected held state ${JSON.stringify(st)}`);
}

const model = createScrubModel({ replay: buffer, times });
const tickCount = model.ticks().length;
if (tickCount === 0) throw new Error('bench guard: no cluster ticks over a full hour of deltas');

// Worst-case seeks: the seq just before each checkpoint replays the full 5-minute interval.
const targets = [];
for (let seq = 119; seq < DELTAS; seq += 120) targets.push(seq);
targets.push(DELTAS);
model.seekTime(baseMs + STEP_MS); // warm-up, untimed
let worstMs = 0;
let totalMs = 0;
for (const seq of targets) {
  const samples = [];
  for (let rep = 0; rep < 5; rep++) {
    const t0 = performance.now();
    const view = model.seekTime(baseMs + seq * STEP_MS);
    samples.push(performance.now() - t0);
    if (view.seq !== seq) throw new Error(`bench guard: seek at seq ${seq} returned seq ${view.seq}`);
  }
  samples.sort((a, b) => a - b);
  const medianMs = samples[2];
  worstMs = Math.max(worstMs, medianMs);
  totalMs += medianMs;
}

console.log(JSON.stringify({
  piece: 'scrubbar',
  deltas: DELTAS,
  held: st.count,
  ticks: tickCount,
  seek_worst_ms: Number(worstMs.toFixed(2)),
  seek_avg_ms: Number((totalMs / targets.length).toFixed(2)),
  window_ms: SCRUB_WINDOW_MS,
}));
