import { readFileSync } from 'node:fs';
import { performance } from 'node:perf_hooks';
import { SCHEMA } from '../../src/feed/contract.js';
import { buildIndex } from './snapshot-index.mjs';

// bench: plant 10,000 one-record deltas rotating over every real record (the journal-export
// bench's planting shape), then time buildIndex alone. Prints ONE JSON line:
// {"piece":"snapshot-index","planted":10000,"lines_read":10000,"reads_indexed":10000,
//  "invalid_lines":0,"index_10000_ms":..}
const snap = JSON.parse(readFileSync(new URL('../../data/snapshot/world.json', import.meta.url), 'utf8'));
const baseMs = Date.parse(snap.at);

let seed = 261216100208;
const rand = () => {
  seed = (seed * 1103515245 + 12345) & 0x7fffffff;
  return seed / 0x80000000;
};

const pools = [
  ...snap.units.map((u) => ({ coll: 'units', id: u.id })),
  ...snap.meters.map((m) => ({ coll: 'meters', id: m.id })),
  ...snap.jobs.map((j) => ({ coll: 'jobs', id: j.id })),
  ...snap.quests.map((q) => ({ coll: 'quests', id: q.id })),
  ...snap.machines.map((m) => ({ coll: 'machines', id: m.id })),
];

const PLANTED = 10000;
const deltas = [];
for (let seq = 1; seq <= PLANTED; seq++) {
  const p = pools[(seq - 1) % pools.length];
  deltas.push({
    schema: SCHEMA,
    at: new Date(baseMs + seq * 1000).toISOString(),
    seq,
    ops: [{ op: 'upsert', coll: p.coll, id: p.id, value: {} }],
  });
}

buildIndex(deltas); // warm-up, untimed
const t0 = performance.now();
const index = buildIndex(deltas);
const indexMs = performance.now() - t0;

// Guards: the printed numbers must be exact or the bench refuses to print them.
if (index.reads.length !== PLANTED) throw new Error(`bench guard: ${index.reads.length} reads indexed, expected ${PLANTED}`);
if (index.linesRead !== PLANTED) throw new Error(`bench guard: lines_read ${index.linesRead}, expected ${PLANTED}`);
if (index.invalid !== 0) throw new Error(`bench guard: invalid_lines ${index.invalid}, expected 0`);
if (index.from_seq !== 1 || index.to_seq !== PLANTED) {
  throw new Error(`bench guard: from_seq ${index.from_seq} to_seq ${index.to_seq}, expected 1/${PLANTED}`);
}
const digest = /^seq \d+ @ \d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}\.\d{3}Z \| (upsert|remove|mixed|empty) \| units \d+, quests \d+, fires \d+$/;
for (const e of index.reads) {
  if (!digest.test(e.digest)) throw new Error(`bench guard: bad digest ${e.digest}`);
  if (e.seqRange[0] !== e.seq || e.seqRange[1] !== e.seq) throw new Error('bench guard: seqRange not [seq,seq]');
  if (e.timeRange[0] !== e.atMs || e.timeRange[1] !== e.atMs) throw new Error('bench guard: timeRange not [atMs,atMs]');
}

console.log(JSON.stringify({
  piece: 'snapshot-index',
  planted: PLANTED,
  lines_read: index.linesRead,
  reads_indexed: index.reads.length,
  invalid_lines: index.invalid,
  index_10000_ms: Number(indexMs.toFixed(2)),
}));
