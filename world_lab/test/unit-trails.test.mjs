import { test } from 'node:test';
import assert from 'node:assert/strict';
import { spawnSync } from 'node:child_process';
import { copyFileSync, mkdirSync, mkdtempSync, readFileSync, rmSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { SCHEMA, REGIONS } from '../src/feed/contract.js';
import {
  createUnitTrails,
  buildTrails,
  agedPoints,
  opacityAt,
  DEFAULT_MAX_POINTS,
  DEFAULT_FADE_MS,
} from '../pieces/unit-trails/unit-trails.mjs';

const T0 = '2026-12-15T20:00:00Z';
const T0_MS = Date.parse(T0);
const at = (sec) => new Date(T0_MS + sec * 1000).toISOString();

function unit(id, region, extra = {}) {
  return {
    id, region, kind: 'free_seat', harness: 'harness', machine: 'machine', model: 'model',
    rating: null, alive: 'working', full_power: false, why: '', held: '', row_now: '',
    score: null, fail_rate: null, done_7d: null, subagents: false, stealth: false, free: true,
    ...extra,
  };
}

function fakeSnapshot() {
  return {
    schema: SCHEMA,
    at: T0,
    sources: { units: { name: 'test', at: T0 } },
    regions: REGIONS,
    units: [unit('u1', 'R1'), unit('u2', 'R2'), unit('u3', 'R3')],
    jobs: [], meters: [], machines: [], quests: [],
  };
}

const move = (id, region) => ({ op: 'upsert', coll: 'units', id, value: { region } });
const delta = (seq, sec, ops) => ({ schema: SCHEMA, at: at(sec), seq, ops });

// Fake journal fixture: u1 moves twice, u2 once, u3 never; seq order is global.
function fakeJournal() {
  return [
    delta(1, 60, [move('u1', 'R4')]),
    delta(2, 120, [move('u2', 'R5')]),
    delta(3, 180, [move('u1', 'R6')]),
  ];
}

test('trails are region-change events in seq order ending at current region, with no leak across units', () => {
  const trails = buildTrails(fakeSnapshot(), fakeJournal());
  assert.deepEqual(trails.trail('u1'), [
    { region: 'R1', seq: 0, atMs: T0_MS },
    { region: 'R4', seq: 1, atMs: T0_MS + 60_000 },
    { region: 'R6', seq: 3, atMs: T0_MS + 180_000 },
  ]);
  assert.deepEqual(trails.trail('u2'), [
    { region: 'R2', seq: 0, atMs: T0_MS },
    { region: 'R5', seq: 2, atMs: T0_MS + 120_000 },
  ]);
  assert.deepEqual(trails.trail('u3'), []);
  assert.equal(trails.trail('u1').at(-1).region, trails.currentRegion('u1'));
  assert.equal(trails.currentRegion('u1'), 'R6');
  assert.equal(trails.currentRegion('u2'), 'R5');
  assert.equal(trails.currentRegion('u3'), 'R3');
  assert.deepEqual(trails.ids(), ['u1', 'u2', 'u3']);
});

test('cap drops oldest points and counts them per unit and in stats', () => {
  assert.equal(DEFAULT_MAX_POINTS, 16);
  const trails = createUnitTrails(fakeSnapshot(), { maxPoints: 3 });
  trails.applyJournal([
    delta(1, 10, [move('u1', 'R4')]),
    delta(2, 20, [move('u1', 'R5')]),
    delta(3, 30, [move('u1', 'R6')]),
    delta(4, 40, [move('u1', 'R7')]),
  ]);
  // Raw path R1,R4,R5,R6,R7 (5 points) capped to the newest 3; 2 dropped and counted.
  assert.deepEqual(trails.trail('u1').map((p) => p.region), ['R5', 'R6', 'R7']);
  assert.equal(trails.trail('u1').length, 3);
  assert.equal(trails.trailInfo('u1').dropped, 2);
  assert.equal(trails.stats().dropped, 2);
  assert.equal(trails.stats().points, 3);
  assert.equal(trails.trail('u1').at(-1).region, 'R7');
});

test('aging is a pure function of event age at a pinned read time', () => {
  const trails = buildTrails(fakeSnapshot(), fakeJournal());
  const point = { region: 'R4', seq: 1, atMs: T0_MS + 60_000 };
  assert.equal(opacityAt(point, T0_MS + 60_000, 120_000), 1);
  assert.equal(opacityAt(point, T0_MS + 120_000, 120_000), 0.5);
  assert.equal(opacityAt(point, T0_MS + 180_000, 120_000), 0);
  assert.equal(opacityAt(point, T0_MS + 999_000, 120_000), 0);
  // A read time before the event clamps age to 0 (opacity 1), never negative.
  assert.equal(opacityAt(point, T0_MS, 120_000), 1);
  // Default fade window applies when none is given.
  assert.equal(opacityAt(point, point.atMs + DEFAULT_FADE_MS / 2), 0.5);

  const storedBefore = trails.trail('u1');
  const aged = trails.trailAt('u1', T0_MS + 180_000, 120_000);
  assert.deepEqual(aged, [
    { region: 'R1', seq: 0, atMs: T0_MS, ageMs: 180_000, opacity: 0 },
    { region: 'R4', seq: 1, atMs: T0_MS + 60_000, ageMs: 120_000, opacity: 0 },
    { region: 'R6', seq: 3, atMs: T0_MS + 180_000, ageMs: 0, opacity: 1 },
  ]);
  // Pure read: same pinned time gives equal values, stored trail untouched (same reference).
  assert.deepEqual(trails.trailAt('u1', T0_MS + 180_000, 120_000), aged);
  assert.equal(trails.trail('u1'), storedBefore);
  assert.deepEqual(trails.trail('u1')[0], { region: 'R1', seq: 0, atMs: T0_MS });
  // agedPoints is the same pure transform over a bare point list.
  assert.deepEqual(agedPoints(storedBefore, T0_MS + 60_000, 60_000).map((p) => [p.ageMs, p.opacity]), [
    [60_000, 0], [0, 1], [0, 1],
  ]);
});

test('a unit with no history yields an empty trail and increments the no-history count', () => {
  const trails = createUnitTrails(fakeSnapshot());
  assert.deepEqual(trails.trail('u3'), []);
  assert.equal(Object.isFrozen(trails.trail('u3')), true);
  assert.deepEqual(trails.stats(), {
    seq: 0, deltas: 0, units: 3, units_trailed: 0, no_history: 3, points: 0, dropped: 0,
  });
  assert.deepEqual(trails.trailInfo('u3'), {
    id: 'u3', currentRegion: 'R3', points: 0, dropped: 0, hasHistory: false,
  });
  trails.applyDelta(delta(1, 60, [move('u1', 'R4')]));
  assert.equal(trails.stats().units_trailed, 1);
  assert.equal(trails.stats().no_history, 2);
  assert.deepEqual(trails.trail('u3'), []);
  // Unknown ids read empty too, but are not registered units and never counted.
  assert.deepEqual(trails.trail('ghost'), []);
  assert.equal(trails.currentRegion('ghost'), undefined);
  assert.equal(trails.trailInfo('ghost').hasHistory, false);
  assert.equal(trails.stats().no_history, 2);
});

test('applying one delta extends only that unit', () => {
  const trails = createUnitTrails(fakeSnapshot());
  trails.applyJournal(fakeJournal());
  const before = new Map(trails.ids().map((id) => [id, trails.trail(id)]));
  const result = trails.applyDelta(delta(4, 240, [move('u2', 'R9')]));
  assert.deepEqual(result, { seq: 4, changed: ['u2'] });
  assert.notEqual(trails.trail('u2'), before.get('u2'));
  assert.equal(trails.trail('u1'), before.get('u1'));
  assert.equal(trails.trail('u3'), before.get('u3'));
  assert.deepEqual(trails.trail('u2').map((p) => p.region), ['R2', 'R5', 'R9']);
  assert.equal(trails.trailInfo('u2').currentRegion, 'R9');
});

test('a no-change delta changes no trail', () => {
  const trails = buildTrails(fakeSnapshot(), fakeJournal());
  const before = new Map(trails.ids().map((id) => [id, trails.trail(id)]));
  // Same-region upsert for u1 plus a foreign-collection op: seq advances, trails do not.
  const result = trails.applyDelta(delta(4, 240, [
    move('u1', 'R6'),
    { op: 'upsert', coll: 'jobs', id: 'job1', value: { region: 'R1', owner: 'u1', every_s: 60, enabled: true } },
  ]));
  assert.deepEqual(result, { seq: 4, changed: [] });
  for (const id of trails.ids()) assert.equal(trails.trail(id), before.get(id));
  assert.equal(trails.stats().seq, 4);
  assert.equal(trails.stats().deltas, 4);
  assert.equal(trails.stats().points, 5);
});

test('buildTrails replays a journal to the same trails as applying it stepwise', () => {
  const stepwise = createUnitTrails(fakeSnapshot());
  for (const d of fakeJournal()) stepwise.applyDelta(d);
  const built = buildTrails(fakeSnapshot(), fakeJournal());
  for (const id of stepwise.ids()) assert.deepEqual(built.trail(id), stepwise.trail(id));
  assert.deepEqual(built.stats(), stepwise.stats());
});

test('sequential ops on the same unit in one delta append each region change', () => {
  const trails = createUnitTrails(fakeSnapshot());
  const result = trails.applyDelta(delta(1, 60, [move('u1', 'R4'), move('u1', 'R2'), move('u1', 'R2')]));
  assert.deepEqual(result.changed, ['u1']);
  assert.deepEqual(trails.trail('u1'), [
    { region: 'R1', seq: 0, atMs: T0_MS },
    { region: 'R4', seq: 1, atMs: T0_MS + 60_000 },
    { region: 'R2', seq: 1, atMs: T0_MS + 60_000 },
  ]);
});

test('an insert registers with an empty trail; its first later move prepends the insert point', () => {
  const trails = createUnitTrails(fakeSnapshot());
  const inserted = trails.applyDelta(delta(1, 60, [
    { op: 'upsert', coll: 'units', id: 'u9', value: unit('u9', 'R8') },
  ]));
  assert.deepEqual(inserted.changed, []);
  assert.deepEqual(trails.trail('u9'), []);
  assert.equal(trails.currentRegion('u9'), 'R8');
  assert.equal(trails.stats().units, 4);
  assert.equal(trails.stats().no_history, 4);
  trails.applyDelta(delta(2, 120, [move('u9', 'R10')]));
  assert.deepEqual(trails.trail('u9'), [
    { region: 'R8', seq: 1, atMs: T0_MS + 60_000 },
    { region: 'R10', seq: 2, atMs: T0_MS + 120_000 },
  ]);
  assert.deepEqual(trails.ids(), ['u1', 'u2', 'u3', 'u9']);
});

test('a same-region sighting re-stamps the origin of the first later move', () => {
  const trails = createUnitTrails(fakeSnapshot());
  trails.applyDelta(delta(1, 60, [move('u3', 'R3')])); // seen again in R3 at seq 1
  trails.applyDelta(delta(2, 120, [move('u3', 'R7')]));
  assert.deepEqual(trails.trail('u3'), [
    { region: 'R3', seq: 1, atMs: T0_MS + 60_000 },
    { region: 'R7', seq: 2, atMs: T0_MS + 120_000 },
  ]);
});

test('remove deregisters the unit and clears its trail from the counts', () => {
  const trails = buildTrails(fakeSnapshot(), fakeJournal());
  const result = trails.applyDelta(delta(4, 240, [
    { op: 'remove', coll: 'units', id: 'u2' },
  ]));
  assert.deepEqual(result.changed, ['u2']);
  assert.deepEqual(trails.trail('u2'), []);
  assert.equal(trails.currentRegion('u2'), undefined);
  assert.deepEqual(trails.ids(), ['u1', 'u3']);
  assert.deepEqual(trails.stats(), {
    seq: 4, deltas: 4, units: 2, units_trailed: 1, no_history: 1, points: 3, dropped: 0,
  });
});

test('a refused delta (seq gap or unknown region) changes nothing', () => {
  const trails = buildTrails(fakeSnapshot(), fakeJournal());
  const before = new Map(trails.ids().map((id) => [id, trails.trail(id)]));
  const statsBefore = trails.stats();
  assert.throws(() => trails.applyDelta(delta(9, 240, [move('u1', 'R10')])), /ask for a fresh snapshot/);
  assert.throws(() => trails.applyDelta(delta(4, 240, [move('u1', 'R99')])), /unknown region|bad region/);
  assert.equal(trails.stats().seq, statsBefore.seq);
  assert.deepEqual(trails.stats(), statsBefore);
  for (const id of trails.ids()) assert.equal(trails.trail(id), before.get(id));
  assert.equal(trails.currentRegion('u1'), 'R6');
});

test('a delta whose time goes backwards is refused atomically', () => {
  const trails = buildTrails(fakeSnapshot(), fakeJournal());
  const before = trails.trail('u1');
  assert.throws(() => trails.applyDelta(delta(4, 30, [move('u1', 'R10')])), RangeError);
  assert.equal(trails.trail('u1'), before);
  assert.equal(trails.stats().seq, 3);
  assert.equal(trails.currentRegion('u1'), 'R6');
});

test('applyJournal is per-delta atomic: a refused step leaves earlier steps applied', () => {
  const trails = createUnitTrails(fakeSnapshot());
  assert.throws(() => trails.applyJournal([
    delta(1, 60, [move('u1', 'R4')]),
    delta(7, 120, [move('u1', 'R5')]),
  ]));
  assert.equal(trails.stats().seq, 1);
  assert.deepEqual(trails.trail('u1').map((p) => p.region), ['R1', 'R4']);
});

test('bad options, bad snapshots and bad read times are refused', () => {
  assert.throws(() => createUnitTrails(fakeSnapshot(), { maxPoints: 0 }), TypeError);
  assert.throws(() => createUnitTrails(fakeSnapshot(), { maxPoints: 1.5 }), TypeError);
  assert.throws(() => createUnitTrails(fakeSnapshot(), { fadeMs: 0 }), TypeError);
  assert.throws(() => createUnitTrails(fakeSnapshot(), { fadeMs: -5 }), TypeError);
  assert.throws(() => createUnitTrails(null), TypeError);
  assert.throws(() => createUnitTrails({ ...fakeSnapshot(), units: [unit('u1', 'R1'), unit('u1', 'R2')] }), /duplicate/);
  assert.throws(() => createUnitTrails({ ...fakeSnapshot(), units: [unit('u1', 'RX')] }), /unknown region/);
  assert.throws(() => createUnitTrails({ ...fakeSnapshot(), at: 'not-a-time' }), TypeError);
  assert.throws(() => createUnitTrails({ ...fakeSnapshot(), seq: -1 }), TypeError);
  assert.throws(() => createUnitTrails({ ...fakeSnapshot(), schema: 'nope/9' }), TypeError);
  const trails = createUnitTrails(fakeSnapshot());
  assert.throws(() => trails.trailAt('u1', 'not-a-time'), TypeError);
  assert.throws(() => trails.trailAt('u1', T0_MS, null), TypeError);
  assert.throws(() => opacityAt({ region: 'R1', seq: 0, atMs: Number.NaN }, T0_MS), TypeError);
  assert.throws(() => agedPoints('nope', T0_MS), TypeError);
  assert.throws(() => buildTrails(fakeSnapshot(), 'not-an-array'), TypeError);
});

test('stored trails and points are frozen; empty trails share one frozen array', () => {
  const trails = buildTrails(fakeSnapshot(), fakeJournal());
  assert.equal(Object.isFrozen(trails.trail('u1')), true);
  assert.equal(Object.isFrozen(trails.trail('u1')[0]), true);
  assert.throws(() => trails.trail('u1').push({ region: 'R9', seq: 9, atMs: 0 }), TypeError);
  assert.equal(trails.trail('ghost'), trails.trail('u3'));
  assert.equal(Object.isFrozen(trails.trailAt('u1', T0_MS)[0]), true);
});

test('the real snapshot seeds every unit untouched until a region change', () => {
  const snap = JSON.parse(readFileSync(new URL('../data/snapshot/world.json', import.meta.url), 'utf8'));
  const trails = createUnitTrails(snap);
  assert.deepEqual(trails.stats(), {
    seq: 0, deltas: 0, units: snap.units.length, units_trailed: 0,
    no_history: snap.units.length, points: 0, dropped: 0,
  });
  assert.equal(snap.units.length, 77);
  const first = snap.units[0];
  const other = REGIONS.map((r) => r.id).find((id) => id !== first.region);
  const result = trails.applyDelta({
    schema: SCHEMA,
    at: new Date(Date.parse(snap.at) + 60_000).toISOString(),
    seq: 1,
    ops: [move(first.id, other)],
  });
  assert.deepEqual(result.changed, [first.id]);
  assert.deepEqual(trails.trail(first.id), [
    { region: first.region, seq: 0, atMs: Date.parse(snap.at) },
    { region: other, seq: 1, atMs: Date.parse(snap.at) + 60_000 },
  ]);
  assert.deepEqual(trails.trail(snap.units[1].id), []);
  assert.equal(trails.stats().no_history, 76);
});

test('a one-point maximum keeps only the newest point; an exact fit drops nothing; one delta can overflow it', () => {
  const one = createUnitTrails(fakeSnapshot(), { maxPoints: 1 });
  one.applyDelta(delta(1, 60, [move('u1', 'R4')]));
  assert.deepEqual(one.trail('u1'), [{ region: 'R4', seq: 1, atMs: T0_MS + 60_000 }]);
  assert.equal(one.trailInfo('u1').dropped, 1);

  const exact = createUnitTrails(fakeSnapshot(), { maxPoints: 3 });
  exact.applyJournal([delta(1, 10, [move('u1', 'R4')]), delta(2, 20, [move('u1', 'R5')])]);
  assert.equal(exact.trail('u1').length, 3);
  assert.equal(exact.trailInfo('u1').dropped, 0);

  const burst = createUnitTrails(fakeSnapshot(), { maxPoints: 2 });
  burst.applyDelta(delta(1, 60, [move('u1', 'R4'), move('u1', 'R5'), move('u1', 'R6')]));
  assert.deepEqual(burst.trail('u1').map((p) => p.region), ['R5', 'R6']);
  assert.equal(burst.trailInfo('u1').dropped, 2);
  assert.equal(burst.stats().dropped, 2);
});

test('insert-then-remove in one delta leaves no trace; remove-then-reinsert restarts with the shared empty trail', () => {
  const trails = createUnitTrails(fakeSnapshot());
  const inserted = trails.applyDelta(delta(1, 60, [
    { op: 'upsert', coll: 'units', id: 'u9', value: unit('u9', 'R8') },
    { op: 'remove', coll: 'units', id: 'u9' },
  ]));
  assert.deepEqual(inserted.changed, []);
  assert.equal(trails.currentRegion('u9'), undefined);
  assert.deepEqual(trails.ids(), ['u1', 'u2', 'u3']);
  assert.equal(trails.stats().units, 3);

  const grown = buildTrails(fakeSnapshot(), fakeJournal());
  const restarted = grown.applyDelta(delta(4, 240, [
    { op: 'remove', coll: 'units', id: 'u1' },
    { op: 'upsert', coll: 'units', id: 'u1', value: unit('u1', 'R9') },
  ]));
  assert.deepEqual(restarted.changed, ['u1']);
  assert.equal(grown.trail('u1'), grown.trail('ghost'));
  assert.equal(grown.currentRegion('u1'), 'R9');
  assert.deepEqual(grown.trailInfo('u1'), {
    id: 'u1', currentRegion: 'R9', points: 0, dropped: 0, hasHistory: false,
  });
  assert.equal(grown.stats().units_trailed, 1);
  assert.equal(grown.stats().no_history, 2);
});

test('a delta with an unparseable time is refused before anything moves', () => {
  const trails = buildTrails(fakeSnapshot(), fakeJournal());
  const before = trails.trail('u1');
  assert.throws(
    () => trails.applyDelta({ schema: SCHEMA, at: 'junk', seq: 4, ops: [move('u1', 'R10')] }),
    TypeError,
  );
  assert.equal(trails.trail('u1'), before);
  assert.equal(trails.stats().seq, 3);
  assert.equal(trails.currentRegion('u1'), 'R6');
});

// Regression (the phone-review defect): the bench assumed the snapshot it loads has seq 0 and
// journaled from seq 1, so a snapshot carrying seq 41 had its first delta refused by
// src/feed/apply.js (the first delta must be (snap.seq ?? 0) + 1) and printed no JSON line.
// The bench takes no snapshot input — it loads ../../data/snapshot/world.json relative to
// itself — so the seq-41 snapshot reaches it through a mirrored tree in tmpdir, the house
// pattern of test/seat-health.test.mjs; world_lab/data/ is never written.
test('bench.mjs prints one JSON line for a snapshot carrying seq 41', () => {
  const real = JSON.parse(readFileSync(new URL('../data/snapshot/world.json', import.meta.url), 'utf8'));
  const dir = mkdtempSync(join(tmpdir(), 'unit-trails-bench-'));
  try {
    mkdirSync(join(dir, 'pieces/unit-trails'), { recursive: true });
    mkdirSync(join(dir, 'src/feed'), { recursive: true });
    mkdirSync(join(dir, 'data/snapshot'), { recursive: true });
    for (const rel of [
      'pieces/unit-trails/bench.mjs',
      'pieces/unit-trails/unit-trails.mjs',
      'src/feed/contract.js',
      'src/feed/apply.js',
    ]) {
      copyFileSync(fileURLToPath(new URL(`../${rel}`, import.meta.url)), join(dir, rel));
    }
    writeFileSync(join(dir, 'data/snapshot/world.json'), JSON.stringify({ ...real, seq: 41 }));
    const res = spawnSync(process.execPath, [join(dir, 'pieces/unit-trails/bench.mjs')], { encoding: 'utf8' });
    assert.equal(res.status, 0, res.stderr);
    const lines = res.stdout.trim().split('\n');
    assert.equal(lines.length, 1, 'the bench prints one JSON line and nothing else');
    const bench = JSON.parse(lines[0]);
    assert.equal(bench.piece, 'unit-trails');
    assert.equal(bench.units, 77);
    assert.equal(bench.deltas, 59);
    assert.equal(bench.units_trailed, 30);
    assert.equal(bench.total_points, 83);
    assert.equal(bench.no_history, 47);
    assert.equal(bench.dropped, 6);
    assert.ok(Number.isFinite(bench.ms) && bench.ms >= 0, `ms sane: ${bench.ms}`);
  } finally {
    rmSync(dir, { recursive: true, force: true });
  }
});
