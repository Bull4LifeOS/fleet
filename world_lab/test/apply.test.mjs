import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { SCHEMA } from '../src/feed/contract.js';
import { applyDelta, DeltaError } from '../src/feed/apply.js';

const snap = JSON.parse(readFileSync(new URL('../data/snapshot/world.json', import.meta.url), 'utf8'));
const unit = snap.units[0];

test('an upsert changes one record and leaves the input snapshot as it was', () => {
  const next = applyDelta(snap, { schema: SCHEMA, at: '2026-12-15T20:00:00Z', seq: 1,
    ops: [{ op: 'upsert', coll: 'units', id: unit.id, value: { alive: 'stopped' } }] });
  assert.equal(next.units.find((u) => u.id === unit.id).alive, 'stopped');
  assert.equal(snap.units[0].alive, unit.alive);
  assert.equal(next.jobs, snap.jobs, 'an untouched collection is shared, not copied');
});

test('a remove drops the record; an out-of-order delta is refused', () => {
  const next = applyDelta(snap, { schema: SCHEMA, at: 'x', seq: 1, ops: [{ op: 'remove', coll: 'units', id: unit.id }] });
  assert.equal(next.units.length, snap.units.length - 1);
  assert.throws(() => applyDelta(next, { schema: SCHEMA, at: 'x', seq: 3, ops: [] }), DeltaError);
});

test('an upsert that breaks the contract is refused whole', () => {
  assert.throws(() => applyDelta(snap, { schema: SCHEMA, at: 'x', seq: 1,
    ops: [{ op: 'upsert', coll: 'meters', id: 'new_meter', value: { region: 'R1', level: 'PURPLE' } }] }), DeltaError);
});
