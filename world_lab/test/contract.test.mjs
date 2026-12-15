import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { REGION_IDS, firesFrom, validateSnapshot, validateRecord } from '../src/feed/contract.js';

const snap = JSON.parse(readFileSync(new URL('../data/snapshot/world.json', import.meta.url), 'utf8'));

test('the committed snapshot keeps the contract', () => {
  assert.deepEqual(validateSnapshot(snap), []);
});

test('the snapshot is the real world, not a toy (77 agents, 200+ jobs, 70+ meters when it was cut)', () => {
  assert.ok(snap.units.length >= 50, `units ${snap.units.length}`);
  assert.ok(snap.jobs.length >= 200, `jobs ${snap.jobs.length}`);
  assert.ok(snap.meters.length >= 70, `meters ${snap.meters.length}`);
  for (const id of REGION_IDS) {
    const n = ['units', 'jobs', 'meters', 'quests'].reduce((a, k) => a + snap[k].filter((x) => x.region === id).length, 0);
    assert.ok(n > 0, `region ${id} is empty`);
  }
});

test('a broken record is named, field by field', () => {
  const errs = validateRecord('units', { id: 'x', region: 'R99', kind: 'boss', alive: 'maybe' });
  assert.ok(errs.some((e) => e.includes('kind')) && errs.some((e) => e.includes('alive')) && errs.some((e) => e.includes('R99')));
});

test('fires: every RED meter is a fire, a GREEN one never', () => {
  const fires = firesFrom(snap);
  const reds = snap.meters.filter((m) => m.level === 'RED').map((m) => `meter:${m.id}`);
  for (const r of reds) assert.ok(fires.some((f) => f.id === r), r);
  assert.ok(!fires.some((f) => f.source === 'meter' && snap.meters.find((m) => m.id === f.ref).level === 'GREEN'));
});
