import { readFileSync } from 'node:fs';
import { performance } from 'node:perf_hooks';
import { SCHEMA } from '../../src/feed/contract.js';
import { exportJournal, importJournal, parseJournal, validateDelta } from './journal-export.mjs';

// bench: plant 10,000 one-record deltas rotating over every real record (the replay bench's
// planting shape), then time exportJournal alone. Prints ONE JSON line:
// {"piece":"journal-export","planted":10000,"lines_exported":10000,"invalid_skipped":0,
//  "export_10000_ms":..,"bytes":..}
const snap = JSON.parse(readFileSync(new URL('../../data/snapshot/world.json', import.meta.url), 'utf8'));
const baseMs = Date.parse(snap.at);

// Deterministic pseudo-random picks (a small LCG, same shape as the replay bench).
let seed = 261216044746;
const rand = () => {
  seed = (seed * 1103515245 + 12345) & 0x7fffffff;
  return seed / 0x80000000;
};

const pools = [
  ...snap.units.map((u) => ({ coll: 'units', id: u.id, value: () => ({ alive: ['working', 'waiting', 'stopped'][Math.floor(rand() * 3)] }) })),
  ...snap.meters.map((m) => ({ coll: 'meters', id: m.id, value: () => ({ level: ['RED', 'AMBER', 'GREEN'][Math.floor(rand() * 3)] }) })),
  ...snap.jobs.map((j) => ({ coll: 'jobs', id: j.id, value: () => ({ enabled: rand() < 0.5 }) })),
  ...snap.quests.map((q) => ({ coll: 'quests', id: q.id, value: () => ({ age_h: Math.floor(rand() * 100) }) })),
  ...snap.machines.map((m) => ({ coll: 'machines', id: m.id, value: () => ({ cpu_pct: Math.floor(rand() * 100) }) })),
];

const PLANTED = 10000;
const deltas = [];
for (let seq = 1; seq <= PLANTED; seq++) {
  const p = pools[(seq - 1) % pools.length];
  deltas.push({
    schema: SCHEMA, at: new Date(baseMs + seq * 1000).toISOString(), seq,
    ops: [{ op: 'upsert', coll: p.coll, id: p.id, value: p.value() }],
  });
}

exportJournal(deltas); // warm-up, untimed
const t0 = performance.now();
const out = exportJournal(deltas);
const exportMs = performance.now() - t0;

// Guards: the printed numbers must be exact or the bench refuses to print them.
if (out.exported !== PLANTED || out.invalid_skipped !== 0) {
  throw new Error(`bench guard: exported ${out.exported} invalid ${out.invalid_skipped}, expected ${PLANTED}/0`);
}
const lines = out.text.split('\n').filter(Boolean);
if (lines.length !== PLANTED) throw new Error(`bench guard: ${lines.length} lines, expected ${PLANTED}`);
for (const line of lines) {
  const errs = validateDelta(JSON.parse(line));
  if (errs.length > 0) throw new Error(`bench guard: exported line failed its contract check (${errs.join('; ')})`);
}
if (parseJournal(out.text).deltas.length !== PLANTED) {
  throw new Error('bench guard: re-parse of the export lost deltas');
}
const reimported = importJournal(out.text, snap);
if (reimported.replay.seq !== PLANTED) {
  throw new Error(`bench guard: re-import reached seq ${reimported.replay.seq}, expected ${PLANTED}`);
}

console.log(JSON.stringify({
  piece: 'journal-export',
  planted: PLANTED,
  lines_exported: out.exported,
  invalid_skipped: out.invalid_skipped,
  export_10000_ms: Number(exportMs.toFixed(2)),
  bytes: out.bytes,
}));
