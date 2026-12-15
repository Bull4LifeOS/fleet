import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { SCHEMA } from '../src/feed/contract.js';
import { applyDelta, DeltaError } from '../src/feed/apply.js';
import { ReplayBuffer } from '../pieces/replay/replay.js';

const snap = JSON.parse(readFileSync(new URL('../data/snapshot/world.json', import.meta.url), 'utf8'));
const snapJSON = JSON.stringify(snap);
const unit = snap.units[0];
const meter = snap.meters[0];
const quest = snap.quests[0];

const atOf = (n) => `2026-12-15T20:00:${String(n).padStart(2, '0')}Z`;

function threeDeltas(startSeq = 0) {
  return [
    { schema: SCHEMA, at: atOf(1), seq: startSeq + 1,
      ops: [{ op: 'upsert', coll: 'units', id: unit.id, value: { alive: unit.alive === 'stopped' ? 'working' : 'stopped' } }] },
    { schema: SCHEMA, at: atOf(2), seq: startSeq + 2,
      ops: [{ op: 'remove', coll: 'quests', id: quest.id }] },
    { schema: SCHEMA, at: atOf(3), seq: startSeq + 3,
      ops: [{ op: 'upsert', coll: 'meters', id: meter.id, value: { level: meter.level === 'GREEN' ? 'RED' : 'GREEN' } }] },
  ];
}

// n small valid deltas starting after startSeq: alternate a unit alive flip and a meter level flip.
function manyDeltas(n, startSeq = 0) {
  const ALIVE = ['working', 'waiting', 'stopped'];
  const LEVELS = ['RED', 'AMBER', 'GREEN'];
  const out = [];
  for (let i = 0; i < n; i++) {
    const seq = startSeq + i + 1;
    const ops = i % 2 === 0
      ? [{ op: 'upsert', coll: 'units', id: unit.id, value: { alive: ALIVE[i % ALIVE.length] } }]
      : [{ op: 'upsert', coll: 'meters', id: meter.id, value: { level: LEVELS[i % LEVELS.length] } }];
    out.push({ schema: SCHEMA, at: `2026-12-15T20:${String(10 + Math.floor(seq / 60)).padStart(2, '0')}:${String(seq % 60).padStart(2, '0')}Z`, seq, ops });
  }
  return out;
}

function stepwise(deltas, from = snap) {
  const states = [from];
  for (const d of deltas) states.push(applyDelta(states[states.length - 1], d));
  return states;
}

test('a fresh buffer answers at(0) with the input snapshot, and push never mutates the input', () => {
  const buffer = new ReplayBuffer(snap);
  assert.equal(buffer.seq, 0);
  assert.equal(buffer.oldestSeq, 0);
  assert.deepEqual(buffer.at(0), snap);
  assert.equal(buffer.range().count, 0);

  // Caller mutation of the input afterwards must not rewrite the buffer.
  const copy = structuredClone(snap);
  const guarded = new ReplayBuffer(copy);
  copy.units[0].alive = 'stopped';
  assert.notEqual(guarded.at(0).units[0].alive, 'stopped');

  // A returned snapshot is the caller's: mutating it must not rewrite the buffer either.
  const shown = buffer.at(0);
  shown.units[0].alive = 'stopped';
  assert.deepEqual(buffer.at(0), snap);

  const [d1] = manyDeltas(1);
  buffer.push(d1);
  assert.equal(JSON.stringify(snap), snapJSON, 'the input snapshot is untouched by pushes');
});

test('constructor refuses a snapshot whose schema is not SCHEMA', () => {
  assert.throws(() => new ReplayBuffer({ ...snap, schema: 'b4l-world/0' }), TypeError);
  assert.throws(() => new ReplayBuffer(null), TypeError);
  assert.throws(() => new ReplayBuffer(snap, { maxDeltas: -1 }), RangeError);
});

test('a base snapshot that carries a seq starts there', () => {
  const carried = { ...structuredClone(snap), seq: 40 };
  const buffer = new ReplayBuffer(carried);
  assert.equal(buffer.seq, 40);
  assert.equal(buffer.oldestSeq, 40);
  assert.deepEqual(buffer.at(40), carried);
  assert.throws(() => buffer.at(39), RangeError);
  const [d] = threeDeltas(40);
  assert.equal(buffer.push(d), 41);
  assert.equal(buffer.seq, 41);
});

test('after 3 pushes, at(1..3) equal the stepwise applyDelta states', () => {
  const deltas = threeDeltas();
  const expected = stepwise(deltas);
  const buffer = new ReplayBuffer(snap);
  for (const d of deltas) assert.equal(buffer.push(d), d.seq);
  assert.deepEqual(buffer.at(0), expected[0]);
  assert.deepEqual(buffer.at(1), expected[1]);
  assert.deepEqual(buffer.at(2), expected[2]);
  assert.deepEqual(buffer.at(3), expected[3], 'at(3) is the newest state');
  assert.equal(buffer.at(3).units.find((u) => u.id === unit.id).alive, expected[3].units.find((u) => u.id === unit.id).alive);
  assert.equal(buffer.at(2).quests.some((q) => q.id === quest.id), false);
  assert.notEqual(buffer.at(3).meters.find((m) => m.id === meter.id).level, meter.level);
});

test('an out-of-order or invalid delta throws and changes nothing', () => {
  const buffer = new ReplayBuffer(snap);
  const [d1] = threeDeltas();
  buffer.push(d1);
  const newest = buffer.at(buffer.seq);

  const gap = { schema: SCHEMA, at: atOf(9), seq: 3, ops: [{ op: 'upsert', coll: 'units', id: unit.id, value: { alive: 'working' } }] };
  assert.throws(() => buffer.push(gap), DeltaError);
  assert.equal(buffer.seq, 1);
  assert.deepEqual(buffer.at(buffer.seq), newest);
  assert.deepEqual(buffer.range(), { from_at: snap.at, to_at: d1.at, count: 1 });

  const invalid = { schema: SCHEMA, at: atOf(10), seq: 2, ops: [{ op: 'upsert', coll: 'meters', id: 'new_meter', value: { region: 'R1', level: 'PURPLE' } }] };
  assert.throws(() => buffer.push(invalid), DeltaError);
  assert.equal(buffer.seq, 1);
  assert.deepEqual(buffer.at(buffer.seq), newest);
  assert.equal(buffer.range().count, 1);
});

test('with maxDeltas = 5 and 12 pushes the buffer re-bases: oldestSeq 7, at(7) answers, at(6) throws', () => {
  const deltas = manyDeltas(12);
  const expected = stepwise(deltas);
  const buffer = new ReplayBuffer(snap, { maxDeltas: 5 });
  for (const d of deltas) buffer.push(d);
  assert.equal(buffer.seq, 12);
  assert.equal(buffer.oldestSeq, 7);
  assert.equal(buffer.range().count, 5);
  assert.deepEqual(buffer.at(7), expected[7], 'the folded base still answers at(oldestSeq)');
  assert.deepEqual(buffer.at(12), expected[12]);
  assert.throws(() => buffer.at(6), RangeError);
  assert.throws(() => buffer.at(0), RangeError);
});

test('at() of a future seq throws RangeError', () => {
  const buffer = new ReplayBuffer(snap);
  buffer.push(threeDeltas()[0]);
  assert.throws(() => buffer.at(buffer.seq + 1), RangeError);
  assert.throws(() => buffer.at(999), RangeError);
  assert.throws(() => buffer.at(-1), RangeError);
  assert.throws(() => buffer.at(1.5), RangeError);
});

test('range() reports from_at/to_at/count after pushes and after trimming', () => {
  const deltas = threeDeltas();
  const buffer = new ReplayBuffer(snap);
  assert.deepEqual(buffer.range(), { from_at: snap.at, to_at: snap.at, count: 0 });
  for (const d of deltas) buffer.push(d);
  assert.deepEqual(buffer.range(), { from_at: snap.at, to_at: deltas[2].at, count: 3 });

  const many = manyDeltas(12);
  const trimmed = new ReplayBuffer(snap, { maxDeltas: 5 });
  for (const d of many) trimmed.push(d);
  assert.deepEqual(trimmed.range(), { from_at: many[6].at, to_at: many[11].at, count: 5 });
});
