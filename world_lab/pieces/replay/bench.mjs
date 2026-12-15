import { readFileSync } from 'node:fs';
import { performance } from 'node:perf_hooks';
import { SCHEMA } from '../../src/feed/contract.js';
import { ReplayBuffer } from './replay.js';

// bench: 2000 pushes of small deltas on the real snapshot (maxDeltas 5000), then 200 at() calls at random
// kept seqs. Prints ONE JSON line: {"piece":"replay","deltas":N,"push_ms":..,"at_ms":..}
const snap = JSON.parse(readFileSync(new URL('../../data/snapshot/world.json', import.meta.url), 'utf8'));

// Deterministic pseudo-random picks (a small LCG), so runs are comparable and no seed is needed.
let seed = 261215225846;
const rand = () => {
  seed = (seed * 1103515245 + 12345) & 0x7fffffff;
  return seed / 0x80000000;
};

const unit = snap.units[0];
const startSeq = snap.seq ?? 0;
const buffer = new ReplayBuffer(snap, { maxDeltas: 5000 });

// Small deltas: one record each, all valid against the contract. Level flips RED <-> AMBER so the
// upserted record always validates; alive cycles through the three contract values.
const ALIVE = ['working', 'waiting', 'stopped'];
const LEVELS = ['RED', 'AMBER'];
const PUSHES = 2000;

const pushStart = performance.now();
for (let i = 0; i < PUSHES; i++) {
  const seq = startSeq + i + 1;
  const at = new Date(Date.parse(snap.at) + seq * 1000).toISOString();
  let ops;
  if (i % 3 === 0) {
    ops = [{ op: 'upsert', coll: 'units', id: unit.id, value: { alive: ALIVE[i % ALIVE.length] } }];
  } else if (i % 3 === 1) {
    const m = snap.meters[i % snap.meters.length];
    ops = [{ op: 'upsert', coll: 'meters', id: m.id, value: { level: LEVELS[i % LEVELS.length] } }];
  } else {
    ops = [{ op: 'upsert', coll: 'jobs', id: snap.jobs[i % snap.jobs.length].id, value: { enabled: i % 2 === 0 } }];
  }
  buffer.push({ schema: SCHEMA, at, seq, ops });
}
const pushMs = performance.now() - pushStart;

const atStart = performance.now();
let checksum = 0;
for (let i = 0; i < 200; i++) {
  const seq = startSeq + 1 + Math.floor(rand() * buffer.range().count); // a random kept seq
  const s = buffer.at(seq);
  checksum += s.seq + s.units.length + s.meters.length;
}
const atMs = performance.now() - atStart;

console.log(JSON.stringify({ piece: 'replay', deltas: buffer.range().count, push_ms: Number(pushMs.toFixed(2)), at_ms: Number(atMs.toFixed(2)) }));
void checksum;
