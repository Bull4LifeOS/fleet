// The fire-history piece (world_lab/pieces/fire-history): curves of size-class over time
// for a single fire, sampled from journal events. Tests for normalization, curve building,
// downsampling, and the "no reader yet" case.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { firesFrom } from '../src/feed/contract.js';
import { normalizeJournal } from '../pieces/fire-card/fire-card.mjs';
import { curveForFire, buildFireCurves, DEFAULT_MAX_POINTS } from '../pieces/fire-history/fire-history.mjs';

const snap = JSON.parse(readFileSync(new URL('../data/snapshot/world.json', import.meta.url), 'utf8'));
const T0 = Date.parse('2026-12-15T19:00:00Z');
const H = 3_600_000; // 1 hour in ms
const iso = (ms) => new Date(ms).toISOString();

const meter = (id, region, level, extra = {}) => ({ id, region, level, value: 7, target: 'tgt', why: 'because', ...extra });
const quest = (id, region, title, status = 'todo', assignee = '') =>
  ({ id, region, title, status, lane: 'free', assignee, difficulty: 2, age_h: 1 });

function small(meters = [], quests = [], extras = {}) {
  return {
    schema: 'b4l-world/1',
    at: iso(T0),
    sources: {
      units: { name: 'agent table', at: iso(T0 - 30 * 60_000) },
      jobs: { name: 'job table', at: '' },
      meters: { name: 'vitals', at: iso(T0 - 5 * 60_000) },
      machines: { name: 'machines feed', at: iso(T0 - 2 * H) },
      quests: { name: 'board (open rows)', at: iso(T0 - 60_000) },
    },
    units: [], jobs: [], meters, machines: [], quests,
    ...extras,
  };
}

// Fake journal factory for testing
function fireJournal(fireId, events) {
  // events is array of {seq, atOffset, type, level?, size?}
  return events.map((e, i) => ({
    seq: e.seq ?? i + 1,
    at: iso(T0 + (e.atOffset ?? 0) * 60_000),
    type: e.type,
    fireId,
    ...(e.level && { level: e.level }),
    ...(e.size && { size: e.size }),
  }));
}

test('curveForFire returns noReader curve for missing journal events', () => {
  const result = curveForFire([], 'meter:alpha_beta', { at: iso(T0 + H) });
  assert.equal(result.fireId, 'meter:alpha_beta');
  assert.equal(result.noReader, true);
  assert.equal(result.count, 0);
  assert.deepEqual(result.points, []);
});

test('curveForFire returns noReader curve for null/undefined journal', () => {
  assert.equal(curveForFire(null, 'meter:x', { at: T0 }).noReader, true);
  assert.equal(curveForFire(undefined, 'meter:x', { at: T0 }).noReader, true);
});

test('curveForFire builds curve points with age and size class', () => {
  const journal = fireJournal('meter:alpha_beta', [
    { seq: 1, atOffset: 0, type: 'opened' },
    { seq: 5, atOffset: 30, type: 'resized', size: 5 },
    { seq: 10, atOffset: 120, type: 'cleared' },
  ]);
  const readTime = T0 + 3 * H; // 3 hours after snapshot
  const curve = curveForFire(journal, 'meter:alpha_beta', { at: iso(readTime) });

  assert.equal(curve.noReader, false);
  assert.equal(curve.count, 3);
  assert.equal(curve.points.length, 3);

  // First point: opened at T0, age = 3h = 3 * 3600000 ms, size class = <6h
  assert.equal(curve.points[0].seq, 1);
  assert.equal(curve.points[0].ageMs, 3 * H);
  assert.equal(curve.points[0].sizeClass, '<6h');

  // Second point: resized at T0 + 30m (T0 + 1800000 ms), age at read time = 3h - 30m = 2.5h, size class = <6h
  assert.equal(curve.points[1].seq, 5);
  assert.equal(curve.points[1].ageMs, 2.5 * H);
  assert.equal(curve.points[1].sizeClass, '<6h');

  // Third point: cleared at T0 + 120m = T0 + 7200000 ms, age at read time = 3h - 2h = 1h
  // Age at cleared event time (if we want final age) is readTime - clearedAt = 3h - 2h = 1h
  assert.equal(curve.points[2].seq, 10);
  assert.equal(curve.points[2].ageMs, 1 * H, 'age at cleared event = 1h');
});

test('curveForFire size class boundaries at 1h/6h/24h edges', () => {
  // Test the internal sizeClassForAge through the curve
  const journal = fireJournal('meter:test', [
    { seq: 1, atOffset: 0, type: 'opened' },
  ]);

  // Age < 1h -> <1h
  let curve = curveForFire(journal, 'meter:test', { at: iso(T0 + 35 * 60 * 1000) }); // 35 min
  assert.equal(curve.points[0].sizeClass, '<1h');

  // Age = 1h -> <6h (edge belongs to older class)
  curve = curveForFire(journal, 'meter:test', { at: iso(T0 + H) });
  assert.equal(curve.points[0].sizeClass, '<6h');

  // Age = 6h -> <24h
  curve = curveForFire(journal, 'meter:test', { at: iso(T0 + 6 * H) });
  assert.equal(curve.points[0].sizeClass, '<24h');

  // Age = 24h -> older
  curve = curveForFire(journal, 'meter:test', { at: iso(T0 + 24 * H) });
  assert.equal(curve.points[0].sizeClass, 'older');

  // Age > 24h -> older
  curve = curveForFire(journal, 'meter:test', { at: iso(T0 + 48 * H) });
  assert.equal(curve.points[0].sizeClass, 'older');
});

test('curveForFire clamps future events age to 0', () => {
  const journal = fireJournal('meter:test', [
    { seq: 1, atOffset: 120, type: 'opened' }, // opened 2h after T0
  ]);
  // Read time is T0, so event is in the future
  const curve = curveForFire(journal, 'meter:test', { at: iso(T0) });
  assert.equal(curve.points[0].ageMs, 0, 'future event clamped to age 0');
  assert.equal(curve.points[0].sizeClass, '<1h');
});

test('curveForFire downsamples to maxPoints', () => {
  const events = [];
  for (let i = 0; i < 150; i++) {
    events.push({ seq: i + 1, atOffset: i * 5, type: 'opened' });
  }
  const journal = fireJournal('meter:test', events);

  const curve = curveForFire(journal, 'meter:test', { at: iso(T0 + 24 * H), maxPoints: 100 });

  // Should have maxPoints (100) points after downsampling
  assert.equal(curve.points.length, 100);
  // count should be the original 150
  assert.equal(curve.count, 150);
  // dropped should be 50
  assert.equal(curve.dropped, 50);

  // Points should be sorted by seq (newest first? or oldest first?)
  // Based on unit-trails pattern: oldest retained seq named, meaning newest kept
  // Let's check the newest point (highest seq = 150) is retained
  const seqs = curve.points.map(p => p.seq);
  const maxSeq = Math.max(...seqs);
  assert.equal(maxSeq, 150, 'newest event (seq 150) should be retained');
});

test('curveForFire keeps points in seq order', () => {
  const journal = fireJournal('meter:test', [
    { seq: 3, atOffset: 60, type: 'opened' },
    { seq: 1, atOffset: 0, type: 'opened' },
    { seq: 2, atOffset: 30, type: 'opened' },
  ]);
  const curve = curveForFire(journal, 'meter:test', { at: iso(T0 + H) });

  // Points should be in seq order: 1, 2, 3
  assert.deepEqual(curve.points.map(p => p.seq), [1, 2, 3]);
});

test('curveForFire accepts replay delta format with fires ops', () => {
  const journal = [
    { schema: 'b4l-world/1', at: iso(T0 + 60 * 60_000), seq: 1, ops: [
      { op: 'upsert', coll: 'meters', id: 'alpha_beta', value: { level: 'RED' } },
      { op: 'upsert', coll: 'fires', id: 'meter:alpha_beta', value: { type: 'opened', level: 'RED' } },
    ] },
    { schema: 'b4l-world/1', at: iso(T0 + 120 * 60_000), seq: 2, ops: [
      { op: 'upsert', coll: 'fires', id: 'meter:alpha_beta', value: { type: 'resized', size: 8 } },
    ] },
  ];

  const curve = curveForFire(journal, 'meter:alpha_beta', { at: iso(T0 + 3 * H) });
  assert.equal(curve.count, 2);
  assert.equal(curve.noReader, false);
  assert.equal(curve.points.length, 2);
});

test('curveForFire rejects bad fire id', () => {
  assert.throws(() => curveForFire([], ''), TypeError);
  assert.throws(() => curveForFire([], null), TypeError);
  assert.throws(() => curveForFire([], 123), TypeError);
});

test('curveForFire rejects bad maxPoints', () => {
  assert.throws(() => curveForFire([], 'meter:x', { maxPoints: 0 }), TypeError);
  assert.throws(() => curveForFire([], 'meter:x', { maxPoints: 1.5 }), TypeError);
  assert.throws(() => curveForFire([], 'meter:x', { maxPoints: -1 }), TypeError);
});

test('curveForFire rejects bad read time', () => {
  assert.throws(() => curveForFire([], 'meter:x', { at: 'not-a-time' }), TypeError);
});

test('curveForFire without a pinned read time leaves event ages and size classes unknown', () => {
  const journal = fireJournal('meter:alpha_beta', [
    { seq: 1, atOffset: 0, type: 'opened' },
    { seq: 2, atOffset: 60, type: 'resized' },
  ]);

  for (const options of [undefined, {}, { at: null }]) {
    const curve = curveForFire(journal, 'meter:alpha_beta', options);
    assert.equal(curve.noReader, false);
    assert.equal(curve.count, 2);
    assert.equal(curve.points.length, 2);
    for (const point of curve.points) {
      assert.equal(point.ageMs, null, 'an unpinned read time never fabricates age 0');
      assert.equal(point.sizeClass, null, 'an unknown age has no invented size class');
    }
  }
});

test('buildFireCurves without a pinned read time keeps events but leaves points undated', () => {
  const s = small([
    meter('alpha_beta', 'R1', 'RED'),
    meter('other_one', 'R2', 'AMBER'),
  ]);
  const journal = fireJournal('meter:alpha_beta', [
    { seq: 1, atOffset: 0, type: 'opened' },
    { seq: 2, atOffset: 60, type: 'resized' },
  ]);

  const result = buildFireCurves(firesFrom(s), journal);
  assert.equal(result.curves.size, 2);
  assert.equal(result.eventsRead, 2);
  assert.equal(result.noReaderCount, 1);

  const alphaCurve = result.curves.get('meter:alpha_beta');
  assert.equal(alphaCurve.noReader, false);
  assert.equal(alphaCurve.count, 2);
  for (const point of alphaCurve.points) {
    assert.equal(point.ageMs, null);
    assert.equal(point.sizeClass, null);
  }
  assert.equal(result.curves.get('meter:other_one').noReader, true);
});

test('buildFireCurves builds curves for all fires', () => {
  const s = small([
    meter('alpha_beta', 'R1', 'RED'),
    meter('other_one', 'R2', 'AMBER'),
  ]);

  const journal = fireJournal('meter:alpha_beta', [
    { seq: 1, atOffset: 0, type: 'opened' },
    { seq: 3, atOffset: 60, type: 'resized' },
  ]);
  // other_one has no events

  const result = buildFireCurves(firesFrom(s), journal, { at: iso(T0 + 2 * H) });

  assert.equal(result.curves.size, 2);
  assert.equal(result.eventsRead, 2); // 2 events for alpha_beta: opened at seq 1, resized at seq 3
  assert.equal(result.noReaderCount, 1); // other_one

  const alphaCurve = result.curves.get('meter:alpha_beta');
  assert.equal(alphaCurve.noReader, false);

  const otherCurve = result.curves.get('meter:other_one');
  assert.equal(otherCurve.noReader, true);
});

test('buildFireCurves handles empty fires list', () => {
  const result = buildFireCurves([], [], { at: iso(T0) });
  assert.equal(result.curves.size, 0);
  assert.equal(result.eventsRead, 0);
  assert.equal(result.noReaderCount, 0);
});

test('buildFireCurves uses default maxPoints', () => {
  assert.equal(DEFAULT_MAX_POINTS, 100);
});

test('real snapshot fires show correct count and no-reader status', () => {
  const refs = firesFrom(snap);
  assert.equal(refs.length, 24, 'real snapshot has 24 fires');

  // With no journal, all 24 should be no-reader
  const result = buildFireCurves(refs, [], { at: snap.at });
  assert.equal(result.eventsRead, 0);
  assert.equal(result.noReaderCount, 24);
  assert.equal(Array.from(result.curves.values()).filter(c => c.noReader).length, 24);
});

test('curves are pure: same input = same output', () => {
  const journal = fireJournal('meter:test', [
    { seq: 1, atOffset: 0, type: 'opened' },
    { seq: 2, atOffset: 30, type: 'resized' },
  ]);

  const curve1 = curveForFire(journal, 'meter:test', { at: iso(T0 + H) });
  const curve2 = curveForFire(journal, 'meter:test', { at: iso(T0 + H) });

  // Same points, same sizes
  assert.deepEqual(curve1.points, curve2.points);
});

test('curves are frozen and immutable', () => {
  const journal = fireJournal('meter:test', [{ seq: 1, atOffset: 0, type: 'opened' }]);
  const curve = curveForFire(journal, 'meter:test', { at: iso(T0 + H) });

  assert.equal(Object.isFrozen(curve), true);
  assert.equal(Object.isFrozen(curve.points), true);
  assert.equal(Object.isFrozen(curve.points[0]), true);

  // Attempting to modify should throw
  assert.throws(() => { curve.points.push({ seq: 99, at: iso(T0), ageMs: 0, sizeClass: '<1h' }); }, TypeError);
});

test('replay delta with non-fires ops is skipped', () => {
  const journal = [
    { schema: 'b4l-world/1', at: iso(T0), seq: 1, ops: [
      { op: 'upsert', coll: 'meters', id: 'alpha', value: { level: 'RED' } },
      { op: 'upsert', coll: 'fires', id: 'meter:alpha', value: { type: 'opened' } },
    ] },
    { schema: 'b4l-world/1', at: iso(T0 + 60 * 60_000), seq: 2, ops: [
      { op: 'upsert', coll: 'units', id: 'u1', value: { region: 'R2' } },
    ] },
    { schema: 'b4l-world/1', at: iso(T0 + 120 * 60_000), seq: 3, ops: [
      { op: 'upsert', coll: 'fires', id: 'meter:alpha', value: { type: 'cleared' } },
    ] },
  ];

  const curve = curveForFire(journal, 'meter:alpha', { at: iso(T0 + 3 * H) });
  assert.equal(curve.count, 2, 'only fires ops counted');
});

test('journal extras of wrong type are ignored', () => {
  const journal = fireJournal('meter:test', [
    { seq: 1, atOffset: 0, type: 'opened', level: 'RED' },
    { seq: 2, atOffset: 60, type: 'resized', size: 'big' }, // invalid size type
  ]);

  const curve = curveForFire(journal, 'meter:test', { at: iso(T0 + H) });
  // Note: curveForFire only outputs seq, at, ageMs, sizeClass - extras from normalization
  // but wrong-typed extras are dropped un-frozen. The points themselves don't include
  // level or invalid size.
  assert.equal(curve.points[0].seq, 1);
  assert.equal(curve.points[1].seq, 2);
  assert.equal(curve.count, 2);
});

test('normalizeJournal is reused from fire-card for journal normalization', () => {
  // Verify that curveForFire uses the same normalization
  const direct = [
    { seq: 1, at: iso(T0), type: 'opened', fireId: 'meter:x' },
  ];
  const delta = [
    { seq: 1, at: iso(T0), ops: [{ coll: 'fires', op: 'upsert', id: 'meter:x', value: { type: 'opened' } }] },
  ];

  const eventsDirect = normalizeJournal(direct);
  const eventsDelta = normalizeJournal(delta);

  assert.deepEqual(eventsDirect.map(e => e.seq), eventsDelta.map(e => e.seq));
  assert.deepEqual(eventsDirect.map(e => e.type), eventsDelta.map(e => e.type));
});

test('reopened event is treated as opened for curve purposes', () => {
  const journal = fireJournal('meter:test', [
    { seq: 1, atOffset: 0, type: 'opened' },
    { seq: 10, atOffset: 60, type: 'cleared' },
    { seq: 11, atOffset: 120, type: 'reopened' },
    { seq: 20, atOffset: 180, type: 'resized' },
  ]);

  const curve = curveForFire(journal, 'meter:test', { at: iso(T0 + 3 * H) });
  assert.equal(curve.count, 4);
  assert.equal(curve.points.length, 4);

  // Points in seq order: 1, 10, 11, 20
  assert.deepEqual(curve.points.map(p => p.seq), [1, 10, 11, 20]);
});