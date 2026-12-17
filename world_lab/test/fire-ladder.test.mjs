// The fire-ladder piece (world_lab/pieces/fire-ladder): open fires bucketed by size class at a
// pinned read time, oldest first per bucket, undated counted separately. Real snapshot at module
// top, the repo's test convention (test/contract.test.mjs).
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { firesFrom } from '../src/feed/contract.js';
import { ladderState, SIZE_CLASSES } from '../pieces/fire-ladder/ladder.mjs';

const snap = JSON.parse(readFileSync(new URL('../data/snapshot/world.json', import.meta.url), 'utf8'));
const T0 = Date.parse('2026-12-15T19:00:00Z');
const iso = (ms) => new Date(ms).toISOString();
const HOUR = 3_600_000;

function small(meters, quests = [], extras = {}) {
  return { schema: 'b4l-world/1', at: iso(T0), units: [], jobs: [], meters, machines: [], quests, ...extras };
}
const meter = (id, region, level) => ({ id, region, level, value: 1, target: 't', why: 'w' });

// Which bucket a named fire sits in, or null when it is undated.
const bucketOf = (report, id) => SIZE_CLASSES.find((k) => report.buckets[k].some((f) => f.id === id)) ?? null;

test('the size classes are the fire-card piece\'s classes, young to old', () => {
  assert.deepEqual(SIZE_CLASSES, ['<1h', '<6h', '<24h', 'older']);
});

test('the ladder holds every open fire and never fewer than the reference rule', () => {
  const state = ladderState();
  const fires = state.update(snap, snap.at);
  const report = state.ladder({ at: iso(Date.parse(snap.at) + 2 * HOUR) });
  assert.equal(report.open, firesFrom(snap).length);
  assert.equal(report.open, report.dated + report.undated.length);
  assert.equal(report.undated.length, 0);
  assert.equal(report.dated, report.open);
  const bucketed = SIZE_CLASSES.flatMap((k) => report.buckets[k].map((f) => f.id)).sort();
  assert.deepEqual(bucketed, firesFrom(snap).map((f) => f.id).sort());
});

test('per-bucket counts sum exactly to the dated open fires', () => {
  const state = ladderState();
  state.update(snap, snap.at);
  const report = state.ladder({ at: iso(Date.parse(snap.at) + 3 * HOUR) });
  const sum = SIZE_CLASSES.reduce((a, k) => a + report.counts[k], 0);
  assert.equal(sum, report.dated);
  assert.equal(sum, report.open);
  assert.equal(report.undated.length, 0);
  for (const k of SIZE_CLASSES) assert.equal(report.counts[k], report.buckets[k].length);
});

test('boundary ages land in the stated bucket on both sides', () => {
  const state = ladderState();
  state.update(small([meter('alpha', 'R1', 'RED')]), iso(T0));
  const at = (ms) => iso(T0 + ms);
  const cases = [
    [0, '<1h'], [HOUR - 1, '<1h'], [HOUR, '<6h'],            // exactly 1h crosses into <6h
    [6 * HOUR - 1, '<6h'], [6 * HOUR, '<24h'],               // exactly 6h crosses into <24h
    [24 * HOUR - 1, '<24h'], [24 * HOUR, 'older'],           // exactly 24h crosses into older
  ];
  for (const [age, expect] of cases) {
    assert.equal(bucketOf(state.ladder({ at: at(age) }), 'meter:alpha'), expect, `age ${age} ms`);
  }
});

test('each bucket is oldest first, ties broken deterministically by id', () => {
  const state = ladderState();
  const a = small([meter('alpha', 'R1', 'RED')]);
  const ab = small([meter('alpha', 'R1', 'RED'), meter('beta', 'R2', 'AMBER')]);
  state.update(a, iso(T0));          // alpha born at T0
  state.update(ab, iso(T0 + 2 * HOUR)); // beta born 2 h later
  const report = state.ladder({ at: iso(T0 + 5 * HOUR) }); // alpha 5 h old, beta 3 h old
  const ids = report.buckets['<6h'].map((f) => f.id);
  assert.deepEqual(ids, ['meter:alpha', 'meter:beta']); // oldest first: alpha before beta
  assert.equal(report.buckets['<6h'][0].age_ms, 5 * HOUR);
  assert.equal(report.buckets['<6h'][1].age_ms, 3 * HOUR);
});

test('equal ages tie-break by id, ascending', () => {
  const state = ladderState();
  state.update(small([
    meter('zeta', 'R1', 'RED'), meter('alpha', 'R1', 'RED'), meter('mid', 'R2', 'AMBER'),
  ]), iso(T0)); // all born at T0, same age
  const report = state.ladder({ at: iso(T0 + 5 * HOUR) });
  assert.deepEqual(report.buckets['<6h'].map((f) => f.id), ['meter:alpha', 'meter:mid', 'meter:zeta']);
});

test('undated fires are counted undated and appear in no bucket', () => {
  const state = ladderState();
  state.update(small([meter('alpha', 'R1', 'RED'), meter('beta', 'R2', 'AMBER')]), iso(T0));
  const report = state.ladder({}); // no pinned read time: never guess an age
  assert.equal(report.open, 2);
  assert.equal(report.dated, 0);
  assert.equal(report.undated.length, 2);
  assert.equal(report.pinned_at, null);
  for (const k of SIZE_CLASSES) {
    assert.equal(report.counts[k], 0);
    assert.deepEqual(report.buckets[k], []);
  }
  for (const f of report.undated) {
    assert.equal(f.age_ms, null);
    assert.equal(f.age_s, null);
  }
});

test('cleared fires never appear', () => {
  const state = ladderState();
  const on = small([meter('alpha', 'R1', 'RED')]);
  const off = small([meter('alpha', 'R1', 'GREEN')]);
  state.update(on, iso(T0));
  assert.equal(state.ladder({ at: iso(T0 + HOUR) }).open, 1);
  state.update(off, iso(T0 + 2 * HOUR)); // alpha goes out
  const report = state.ladder({ at: iso(T0 + 3 * HOUR) });
  assert.equal(report.open, 0);
  assert.equal(report.dated, 0);
  assert.equal(report.undated.length, 0);
  for (const k of SIZE_CLASSES) assert.deepEqual(report.buckets[k], []);
});

test('a fire that goes out and comes back is aged from its rebirth', () => {
  const state = ladderState();
  const on = small([meter('alpha', 'R1', 'RED')]);
  const off = small([meter('alpha', 'R1', 'GREEN')]);
  state.update(on, iso(T0));
  state.update(off, iso(T0 + HOUR));
  state.update(on, iso(T0 + 10 * HOUR)); // reborn: first-seen moves to 10 h
  const report = state.ladder({ at: iso(T0 + 11 * HOUR) });
  assert.equal(report.open, 1);
  assert.equal(report.buckets['<6h'][0].id, 'meter:alpha');
  assert.equal(report.buckets['<6h'][0].age_ms, HOUR); // 1 h since rebirth, not 11 h
});

test('advancing the pinned read time moves a fire between buckets exactly when it crosses', () => {
  const state = ladderState();
  state.update(small([meter('alpha', 'R1', 'RED')]), iso(T0));
  const at = (ms) => iso(T0 + ms);
  const bucket = (ms) => bucketOf(state.ladder({ at: at(ms) }), 'meter:alpha');
  assert.equal(bucket(HOUR - 1), '<1h');
  assert.equal(bucket(HOUR), '<6h');
  assert.equal(bucket(6 * HOUR - 1), '<6h');
  assert.equal(bucket(6 * HOUR), '<24h');
  assert.equal(bucket(24 * HOUR - 1), '<24h');
  assert.equal(bucket(24 * HOUR), 'older');
});

test('each entry carries id, region, level and its age at the pinned read time', () => {
  const state = ladderState();
  state.update(small([meter('alpha', 'R1', 'RED')]), iso(T0));
  const report = state.ladder({ at: iso(T0 + 2 * HOUR) });
  const f = report.buckets['<6h'][0];
  assert.equal(f.id, 'meter:alpha');
  assert.equal(f.region, 'R1');
  assert.equal(f.level, 'RED');
  assert.equal(f.age_ms, 2 * HOUR);
  assert.equal(f.age_s, 7200);
});

test('the real snapshot ladders at its size', () => {
  const state = ladderState();
  const fires = state.update(snap, snap.at);
  const report = state.ladder({ at: iso(Date.parse(snap.at) + 2 * HOUR) });
  assert.equal(report.open, firesFrom(snap).length);
  assert.equal(report.open, 24);
  assert.equal(report.dated, 24);
  assert.equal(report.undated.length, 0);
  assert.equal(report.counts['<6h'], 24); // every fire born at the cut, aged 2 h at the read
  for (const k of ['<1h', '<24h', 'older']) assert.equal(report.counts[k], 0);
  for (const f of report.buckets['<6h']) {
    assert.equal(f.age_ms, 2 * HOUR);
    assert.equal(f.age_s, 7200);
  }
});

test('the ladder is deterministic across reads', () => {
  const state = ladderState();
  state.update(snap, snap.at);
  const readAt = iso(Date.parse(snap.at) + 2 * HOUR);
  const a = state.ladder({ at: readAt });
  const b = state.ladder({ at: readAt });
  assert.deepEqual(a, b);
  assert.equal(a.pinned_at, readAt);
});

// A pinned read time a Date cannot hold: `Number.isFinite` alone lets a finite epoch-ms number
// outside the Date range (±8,640,000,000,000,000 ms) through, and `new Date(readMs).toISOString()`
// throws RangeError "Invalid time value". The piece's contract is the opposite: an unreadable time
// pins nothing, so every fire stays undated and pinned_at is null (never a guessed age).
test('a pinned read time outside the Date range reads as no pinned time, never a RangeError', () => {
  const state = ladderState();
  state.update(small([meter('alpha', 'R1', 'RED'), meter('beta', 'R2', 'AMBER')]), iso(T0));
  for (const at of [1e300, 9e15, -1e300, -9e15]) {
    const report = state.ladder({ at }); // must not throw
    assert.equal(report.pinned_at, null, `pinned_at for ${at}`);
    assert.equal(report.open, 2);
    assert.equal(report.dated, 0);
    assert.equal(report.undated.length, 2);
    for (const k of SIZE_CLASSES) {
      assert.equal(report.counts[k], 0);
      assert.deepEqual(report.buckets[k], []);
    }
    for (const f of report.undated) {
      assert.equal(f.age_ms, null);
      assert.equal(f.age_s, null);
    }
  }
});

test('an out-of-range read time reads the same through the readAt and now aliases', () => {
  const state = ladderState();
  state.update(small([meter('alpha', 'R1', 'RED')]), iso(T0));
  for (const key of ['readAt', 'now']) {
    const report = state.ladder({ [key]: 1e300 }); // must not throw
    assert.equal(report.pinned_at, null, key);
    assert.equal(report.open, 1);
    assert.equal(report.dated, 0);
    assert.equal(report.undated.length, 1);
    assert.equal(report.undated[0].age_ms, null);
  }
});

test('a read time at the edge of the Date range still pins and buckets', () => {
  const state = ladderState();
  state.update(small([meter('alpha', 'R1', 'RED')]), iso(T0));
  const newest = state.ladder({ at: 8_640_000_000_000_000 });
  assert.equal(newest.pinned_at, '+275760-09-13T00:00:00.000Z');
  assert.equal(newest.dated, 1);
  assert.equal(newest.buckets.older.length, 1);
  const oldest = state.ladder({ at: -8_640_000_000_000_000 });
  assert.equal(oldest.pinned_at, '-271821-04-20T00:00:00.000Z');
  assert.equal(oldest.dated, 1);
});
