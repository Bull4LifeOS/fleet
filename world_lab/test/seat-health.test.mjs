// The seat-health piece (world_lab/pieces/seat-health/): the fleet health rollup
// partitioning seats into alive/waiting/stopped/undated, per region and in total,
// with the longest-silent seat at a pinned read time and apply(delta) bucket moves.
// Real snapshot at module top, the repo's test convention.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { spawnSync } from 'node:child_process';
import { copyFileSync, mkdirSync, mkdtempSync, readFileSync, rmSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';
import {
  SEAT_BUCKETS,
  SEAT_TIME_FIELDS,
  createSeatHealth,
  parseSeatTime,
  renderText,
  seatHealth,
} from '../pieces/seat-health/seat-health.mjs';

const snap = JSON.parse(readFileSync(new URL('../data/snapshot/world.json', import.meta.url), 'utf8'));

const T = (hms) => `2026-12-16T${hms}Z`;
const READ = T('12:00:00');

// A minimal contract-shaped snapshot: two full unit records plus sources, so the
// units inherit the collection read time 2026-12-16T11:00:00Z.
function synthSnap(over = {}) {
  return {
    schema: 'b4l-world/1',
    at: READ,
    seq: 0,
    sources: { units: { name: 'agent table', at: T('11:00:00') } },
    units: [
      { id: 's1', region: 'R4', kind: 'free_seat', alive: 'working', model: 'm', rating: null },
      { id: 's2', region: 'R4', kind: 'paid_seat', alive: 'waiting', model: 'm', rating: null },
    ],
    ...over,
  };
}

test('partition buckets sum to seats in per region and in total on planted fixtures', () => {
  const seats = [
    { id: 'a1', region: 'R1', alive: 'working', last_seen: T('10:00:00') },
    { id: 'a2', region: 'R1', alive: 'waiting', last_seen: T('11:00:00') },
    { id: 'a3', region: 'R2', alive: 'stopped', updated_at: T('09:00:00') },
    { id: 'a4', region: 'R2', alive: 'working' },
    { id: 'a5', region: 'R2', alive: 'waiting', last_seen: 'not-a-time' },
    { id: 'a6', region: 'R3', alive: 'stopped', lastSeen: T('13:00:00') },
  ];
  const report = seatHealth(seats, { readTime: READ });
  assert.equal(report.seats_in, 6);
  assert.deepEqual(Object.keys(report.counts), [...SEAT_BUCKETS]);
  assert.deepEqual(report.counts, { alive: 1, waiting: 1, stopped: 2, undated: 2 });
  assert.equal(report.counts.alive + report.counts.waiting + report.counts.stopped + report.counts.undated, 6);
  assert.equal(report.working, report.counts.alive, 'working is the alive count under its contract name');
  assert.equal(report.undated_count, 2);
  assert.deepEqual(report.regions.R1, {
    region: 'R1', seats: 2, counts: { alive: 1, waiting: 1, stopped: 0, undated: 0 },
    longest_silent: { id: 'a1', region: 'R1', seconds: 7200 },
  });
  assert.deepEqual(report.regions.R2.counts, { alive: 0, waiting: 0, stopped: 1, undated: 2 });
  assert.equal(report.regions.R2.seats, 3);
  assert.deepEqual(report.regions.R3.counts, { alive: 0, waiting: 0, stopped: 1, undated: 0 });
  for (const id of ['R4', 'R5', 'R6', 'R7', 'R8', 'R9', 'R10']) {
    assert.equal(report.regions[id].seats, 0, id);
    assert.equal(
      report.regions[id].counts.alive + report.regions[id].counts.waiting
        + report.regions[id].counts.stopped + report.regions[id].counts.undated, 0, id,
    );
  }
  const regionSum = Object.values(report.regions).reduce((n, r) => n + r.seats, 0);
  assert.equal(regionSum, report.seats_in, 'per-region seats sum to the total');
});

test('longest-silent is exact at a pinned read time and ties break by smallest id', () => {
  const seats = [
    { id: 'zeta', region: 'R4', alive: 'waiting', last_seen: T('08:00:00') },
    { id: 'beta', region: 'R4', alive: 'stopped', last_seen: T('08:00:00') },
    { id: 'alpha', region: 'R5', alive: 'working', last_seen: T('08:00:00') },
    { id: 'gamma', region: 'R5', alive: 'working', last_seen: T('09:00:00') },
    { id: 'aaa-future', region: 'R5', alive: 'stopped', last_seen: T('13:00:00') },
  ];
  const report = seatHealth(seats, { readTime: READ });
  assert.deepEqual(report.longest_silent, { id: 'alpha', region: 'R5', seconds: 14400 });
  assert.equal(report.longest_silent_id, 'alpha');
  assert.equal(report.longest_silent_seconds, 14400);
  assert.equal(report.read_time_ms, Date.parse(READ));
  assert.equal(report.read_time, '2026-12-16T12:00:00.000Z');
  assert.deepEqual(report.regions.R4.longest_silent, { id: 'beta', region: 'R4', seconds: 14400 });
  assert.deepEqual(report.regions.R5.longest_silent, { id: 'alpha', region: 'R5', seconds: 14400 });
  assert.equal(report.regions.R6.longest_silent, null, 'an empty region has no silent pick');
});

test('apply(delta) moves exactly one bucket for a changed seat and leaves others unchanged', () => {
  const health = createSeatHealth(synthSnap());
  const before = health.report();
  assert.deepEqual(before.counts, { alive: 1, waiting: 1, stopped: 0, undated: 0 });
  assert.equal(before.read_time, '2026-12-16T12:00:00.000Z');
  const delta = {
    schema: 'b4l-world/1', at: T('12:30:00'), seq: 1,
    ops: [{ op: 'upsert', coll: 'units', id: 's1', value: { alive: 'stopped' } }],
  };
  const after = health.apply(delta);
  assert.deepEqual(after.counts, { alive: 0, waiting: 1, stopped: 1, undated: 0 });
  assert.equal(after.seats_in, before.seats_in);
  assert.equal(after.read_time, '2026-12-16T12:30:00.000Z', 'the delta pin advances the read time');
  assert.equal(after.longest_silent_seconds, 5400, 'both seats inherit 11:00, read at 12:30');
  assert.equal(after.longest_silent_id, 's1', 'equal silence breaks to the smallest id');
  for (const id of Object.keys(before.regions)) {
    if (id !== 'R4') assert.deepEqual(after.regions[id], before.regions[id], `region ${id} unchanged`);
  }
  const byId = new Map(health.seats().map((s) => [s.id, s]));
  assert.equal(byId.get('s1').alive, 'stopped');
  assert.equal(byId.get('s2').alive, 'waiting', 'the untouched seat keeps its record');
  assert.deepEqual(byId.get('s1'), {
    id: 's1', region: 'R4', kind: 'free_seat', alive: 'stopped', bucket: 'stopped',
    seen_ms: Date.parse(T('11:00:00')), seen_at: '2026-12-16T11:00:00.000Z',
  });
  assert.deepEqual(health.report(), after, 'apply returns the committed report');
  health.apply({ ops: [] });
  assert.equal(health.apply({ schema: 'b4l-world/1', at: T('12:30:00'), seq: 3, ops: [] }).seats_in, 2,
    'an unseqd apply advances the held seq by one, so seq 3 is next');
});

test('apply refuses bad deltas atomically; remove and new-seat upserts move one bucket each', () => {
  const health = createSeatHealth(synthSnap());
  const before = health.report();
  assert.throws(() => health.apply({ schema: 'b4l-world/1', at: READ, seq: 7, ops: [] }), /seq/);
  assert.deepEqual(health.report(), before, 'a seq gap changes nothing');
  assert.throws(() => health.apply({ schema: 'other/9', at: READ, seq: 1, ops: [] }), /schema/);
  assert.throws(() => health.apply({
    ops: [{ op: 'upsert', coll: 'bogus', id: 's1', value: { alive: 'stopped' } }],
  }), /bogus/);
  assert.throws(() => health.apply({
    ops: [
      { op: 'upsert', coll: 'units', id: 's1', value: { alive: 'stopped' } },
      { op: 'upsert', coll: 'units', id: 'bad', value: { alive: 'sleeping', last_seen: T('10:00:00') } },
    ],
  }), /bad/, 'a dated seat with an unknown state refuses the whole delta');
  assert.deepEqual(health.report(), before, 'a refused delta is atomic: s1 did not move');
  const afterRemove = health.apply({ ops: [{ op: 'remove', coll: 'units', id: 's2' }] });
  assert.equal(afterRemove.seats_in, 1);
  assert.deepEqual(afterRemove.counts, { alive: 1, waiting: 0, stopped: 0, undated: 0 });
  const afterAdd = health.apply({
    ops: [{ op: 'upsert', coll: 'units', id: 's3', value: { region: 'R5', alive: 'waiting', last_seen: T('11:30:00') } }],
  });
  assert.equal(afterAdd.seats_in, 2);
  assert.deepEqual(afterAdd.counts, { alive: 1, waiting: 1, stopped: 0, undated: 0 });
  assert.equal(afterAdd.regions.R5.seats, 1);
  const afterNoop = health.apply({ ops: [{ op: 'remove', coll: 'units', id: 'ghost' }] });
  assert.deepEqual(afterNoop.counts, afterAdd.counts, 'removing an unknown id is a no-op');
  const afterArrayForm = health.apply([{ op: 'upsert', coll: 'units', id: 's1', value: { alive: 'waiting' } }]);
  assert.deepEqual(afterArrayForm.counts, { alive: 0, waiting: 2, stopped: 0, undated: 0 },
    'a bare ops array applies like a delta');
  const afterSkip = health.apply({ ops: [{ op: 'upsert', coll: 'jobs', id: 'job1', value: { enabled: false } }] });
  assert.deepEqual(afterSkip.counts, afterArrayForm.counts, 'a known non-units op is skipped');
  assert.throws(() => health.apply({ ops: [{ op: 'bogus', coll: 'jobs', id: 'job1' }] }), /bogus/,
    'op shape is validated even on a skipped collection');
  const afterSingle = health.apply({ op: 'remove', coll: 'units', id: 's1' });
  assert.equal(afterSingle.seats_in, 1, 'a single op object applies like a one-op delta');
  assert.deepEqual(health.report(), afterSingle);
});

test('missing and unparseable timestamps are counted undated and excluded from the silent race', () => {
  const seats = [
    { id: 'aaa-nofield', region: 'R4', alive: 'working' },
    { id: 'dated', region: 'R4', alive: 'waiting', last_seen: T('11:00:00') },
    { id: 'garbage', region: 'R4', alive: 'stopped', last_seen: 'yesterday-ish' },
    { id: 'nulltime', region: 'R4', alive: 'working', updated_at: null },
    { id: 'precedence', region: 'R4', alive: 'stopped', last_seen: 'junk', updated_at: T('01:00:00') },
  ];
  const report = seatHealth(seats, { readTime: READ });
  assert.deepEqual(report.counts, { alive: 0, waiting: 1, stopped: 0, undated: 4 });
  assert.equal(report.longest_silent_id, 'dated', 'an excluded seat never wins, however small its id');
  assert.equal(report.longest_silent_seconds, 3600);
  assert.equal(report.regions.R4.longest_silent.id, 'dated');
});

test('parseSeatTime parses ISO strings, epoch ms and Dates, and returns null otherwise', () => {
  assert.equal(parseSeatTime(T('10:00:00')), Date.parse(T('10:00:00')));
  assert.equal(parseSeatTime(1765888800000), 1765888800000);
  assert.equal(parseSeatTime(new Date(T('10:00:00'))), Date.parse(T('10:00:00')));
  for (const bad of ['', '   ', 'not-a-time', null, undefined, NaN, Infinity, true, {}, [], 1e20, -1e20]) {
    assert.equal(parseSeatTime(bad), null, JSON.stringify(bad));
  }
  assert.equal(
    seatHealth([{ id: 'huge', region: 'R4', alive: 'working', last_seen: 1e20 }], { readTime: READ }).counts.undated,
    1, 'an out-of-range numeric timestamp counts undated instead of crashing');
  assert.throws(() => seatHealth([], { readTime: 1e20 }), TypeError);
  assert.deepEqual([...SEAT_BUCKETS], ['alive', 'waiting', 'stopped', 'undated']);
  assert.ok(Object.isFrozen(SEAT_BUCKETS));
  assert.deepEqual([...SEAT_TIME_FIELDS], [
    'last_seen', 'lastSeen', 'seen_at', 'last_seen_at', 'updated_at', 'updatedAt', 'timestamp', 'at',
  ]);
  assert.ok(Object.isFrozen(SEAT_TIME_FIELDS));
});

test('real snapshot counts match an independent walk of the units', () => {
  const report = seatHealth(snap);
  const expected = { alive: 0, waiting: 0, stopped: 0, undated: 0 };
  const perRegion = new Map();
  for (const u of snap.units) {
    const bucket = u.alive === 'working' ? 'alive' : u.alive;
    expected[bucket] += 1;
    if (!perRegion.has(u.region)) perRegion.set(u.region, { alive: 0, waiting: 0, stopped: 0, undated: 0, seats: 0 });
    const r = perRegion.get(u.region);
    r[bucket] += 1;
    r.seats += 1;
  }
  assert.equal(report.seats_in, snap.units.length);
  assert.equal(report.seats_in, 77);
  assert.deepEqual(report.counts, expected);
  assert.deepEqual(report.counts, { alive: 17, waiting: 56, stopped: 4, undated: 0 });
  for (const [region, counts] of perRegion) {
    assert.deepEqual(report.regions[region].counts, {
      alive: counts.alive, waiting: counts.waiting, stopped: counts.stopped, undated: counts.undated,
    }, region);
    assert.equal(report.regions[region].seats, counts.seats, region);
  }
  assert.equal(report.read_time, '2026-12-15T19:34:26.000Z');
  // Every unit inherits sources.units.at (19:31:27Z): a uniform 179 s of silence,
  // so the pick is the smallest unit id under the tie rule.
  const smallestId = snap.units.map((u) => u.id).sort()[0];
  assert.equal(report.longest_silent_seconds, 179);
  assert.equal(report.longest_silent_id, smallestId);
  // The seat-kind subset: 15 working, 5 waiting, 4 stopped of 24.
  const kinds = seatHealth(snap, { kinds: ['free_seat', 'paid_seat', 'phone_seat'] });
  assert.equal(kinds.seats_in, 24);
  assert.deepEqual(kinds.counts, { alive: 15, waiting: 5, stopped: 4, undated: 0 });
});

test('renderText emits the summary and per-region lines', () => {
  const report = seatHealth(synthSnap());
  const text = renderText(report);
  const lines = text.split('\n');
  assert.equal(lines.length, 12, 'one summary line, ten region lines, one silent line');
  assert.ok(lines[0].startsWith('seat-health seats=2 alive=1 waiting=1 stopped=0 undated=0'), lines[0]);
  assert.ok(lines[0].includes('working=1'), lines[0]);
  assert.ok(lines[0].includes('read_time=2026-12-16T12:00:00.000Z'), lines[0]);
  assert.ok(lines.some((l) => l.startsWith('R4 seats=2 alive=1 waiting=1 stopped=0 undated=0')), text);
  assert.ok(lines.some((l) => l.startsWith('R1 seats=0')), text);
  assert.ok(lines.some((l) => l === 'longest_silent=s1 3600s'), text);
  const empty = seatHealth([]);
  assert.ok(renderText(empty).includes('longest_silent=none'));
  assert.equal(renderText(null), '');
  assert.equal(renderText({}), '');
  assert.ok(renderText({ counts: { alive: 0, waiting: 0, stopped: 0, undated: 0 }, regions: {} })
    .includes('seats=0'), 'a partial report renders with zeroed headline counts');
});

test('seatHealth accepts input shapes: snapshot, seats object and bare array', () => {
  const units = [
    { id: 'x1', region: 'R4', kind: 'free_seat', alive: 'working' },
    { id: 'x2', region: 'R5', kind: 'phone_seat', alive: 'stopped' },
  ];
  const fromSnap = seatHealth(synthSnap({ units, at: READ }));
  const fromSeats = seatHealth({ seats: units }, { readTime: READ, sourceAt: T('11:00:00') });
  const fromArray = seatHealth(units, { readTime: READ, sourceAt: T('11:00:00') });
  assert.deepEqual(fromSeats, fromArray);
  assert.deepEqual(fromSnap.counts, fromArray.counts, 'the snapshot collection time dates its units');
  assert.deepEqual(fromSnap.counts, { alive: 1, waiting: 0, stopped: 1, undated: 0 });
  assert.equal(fromSnap.longest_silent_seconds, 3600);
  const bare = seatHealth(units, { readTime: READ });
  assert.deepEqual(bare.counts, { alive: 0, waiting: 0, stopped: 0, undated: 2 },
    'a bare array with no source time dates nothing');
  assert.equal(seatHealth({}).seats_in, 0, 'an object with no units/seats field reads as zero seats');
});

test('kinds filter keeps only the named kinds', () => {
  const seats = [
    { id: 'k1', region: 'R4', kind: 'free_seat', alive: 'working', last_seen: T('11:00:00') },
    { id: 'k2', region: 'R6', kind: 'runner', alive: 'waiting', last_seen: T('11:00:00') },
    { id: 'k3', region: 'R4', alive: 'stopped', last_seen: T('11:00:00') },
  ];
  const onlySeats = seatHealth(seats, { readTime: READ, kinds: ['free_seat'] });
  assert.equal(onlySeats.seats_in, 1);
  assert.deepEqual(onlySeats.counts, { alive: 1, waiting: 0, stopped: 0, undated: 0 });
  const none = seatHealth(seats, { readTime: READ, kinds: [] });
  assert.equal(none.seats_in, 0);
  assert.equal(none.longest_silent, null);
});

test('seatHealth refuses a bad explicit pin or source instead of guessing', () => {
  const seats = [{ id: 'p1', region: 'R4', alive: 'working', last_seen: T('11:00:00') }];
  assert.throws(() => seatHealth(seats, { readTime: 'garbage' }), TypeError);
  assert.throws(() => seatHealth(seats, { readTime: {} }), TypeError);
  assert.throws(() => seatHealth(seats, { sourceAt: 'garbage' }), TypeError);
  assert.throws(() => seatHealth(seats, { kinds: 'free_seat' }), TypeError);
  assert.throws(() => seatHealth(seats, { kinds: ['free_seat', 3] }), TypeError);
  assert.throws(() => seatHealth(seats, 'nope'), TypeError);
  assert.equal(seatHealth(seats, { readTime: Date.parse(READ) }).longest_silent_seconds, 3600,
    'an epoch-ms pin is accepted verbatim');
});

test('seatHealth refuses malformed seats and a dated seat with unknown state', () => {
  assert.throws(() => seatHealth(null), TypeError);
  assert.throws(() => seatHealth(42), TypeError);
  assert.throws(() => seatHealth({ units: 'nope' }), TypeError);
  assert.throws(() => seatHealth([
    { id: 'd1', region: 'R4', alive: 'working', last_seen: T('11:00:00') },
    { id: 'd1', region: 'R4', alive: 'waiting', last_seen: T('11:00:00') },
  ], { readTime: READ }), /duplicate seat id d1/);
  assert.throws(() => seatHealth([null], { readTime: READ }), TypeError);
  assert.throws(() => seatHealth([{ region: 'R4', alive: 'working' }], { readTime: READ }), TypeError);
  assert.throws(() => seatHealth([{ id: '', region: 'R4', alive: 'working' }], { readTime: READ }), TypeError);
  assert.throws(
    () => seatHealth([{ id: 'sleepy', region: 'R4', alive: 'sleeping', last_seen: T('11:00:00') }], { readTime: READ }),
    /sleepy.*state|state.*sleepy/s,
  );
  const undatedUnknown = seatHealth([{ id: 'sleepy2', region: 'R4', alive: 'sleeping' }], { readTime: READ });
  assert.deepEqual(undatedUnknown.counts, { alive: 0, waiting: 0, stopped: 0, undated: 1 },
    'an undated seat lands in the undated bucket whatever its state text');
});

test('seatHealth never mutates its inputs and repeat calls agree', () => {
  const s = synthSnap();
  const before = structuredClone(s);
  const arraySeats = [{ id: 'm1', region: 'R4', alive: 'working', last_seen: T('11:00:00') }];
  const arrayBefore = structuredClone(arraySeats);
  const first = seatHealth(s);
  seatHealth(arraySeats, { readTime: READ });
  const health = createSeatHealth(s);
  const delta = { ops: [{ op: 'upsert', coll: 'units', id: 's1', value: { alive: 'stopped' } }] };
  const deltaBefore = structuredClone(delta);
  health.apply(delta);
  assert.deepEqual(s, before);
  assert.deepEqual(arraySeats, arrayBefore);
  assert.deepEqual(delta, deltaBefore);
  assert.deepEqual(seatHealth(s), first);
  assert.notEqual(seatHealth(s), first, 'each call returns a fresh report object');
  first.counts.alive = 999;
  assert.equal(seatHealth(s).counts.alive, 1, 'mutating a returned report cannot poison the next');
});

test('state reads alive first, then state, then status; working and alive share the alive bucket', () => {
  const seats = [
    { id: 'v1', region: 'R4', alive: 'working', last_seen: T('11:00:00') },
    { id: 'v2', region: 'R4', state: 'alive', last_seen: T('11:00:00') },
    { id: 'v3', region: 'R4', status: 'waiting', last_seen: T('11:00:00') },
    { id: 'v4', region: 'R4', alive: 'stopped', state: 'working', last_seen: T('11:00:00') },
  ];
  const report = seatHealth(seats, { readTime: READ });
  assert.deepEqual(report.counts, { alive: 2, waiting: 1, stopped: 1, undated: 0 });
});

test('a future-dated seat counts by state with no silent pick; no pin means no silent pick', () => {
  const future = seatHealth(
    [{ id: 'f1', region: 'R4', alive: 'working', last_seen: T('13:00:00') }],
    { readTime: READ },
  );
  assert.deepEqual(future.counts, { alive: 1, waiting: 0, stopped: 0, undated: 0 });
  assert.equal(future.longest_silent, null);
  assert.equal(future.longest_silent_seconds, null);
  const unpinned = seatHealth([{ id: 'u1', region: 'R4', alive: 'waiting', last_seen: T('11:00:00') }]);
  assert.deepEqual(unpinned.counts, { alive: 0, waiting: 1, stopped: 0, undated: 0 });
  assert.equal(unpinned.read_time, null);
  assert.equal(unpinned.longest_silent, null, 'a duration with no read pin would be invented');
  const badPinSnap = synthSnap({ at: 'garbage' });
  const fromGarbage = seatHealth(badPinSnap);
  assert.deepEqual(fromGarbage.counts, { alive: 1, waiting: 1, stopped: 0, undated: 0 },
    'the collection time still dates the units even when the snapshot pin is junk');
  assert.equal(fromGarbage.longest_silent, null);
});

test('createSeatHealth keeps kind-filtered duplicates by id without refusing', () => {
  const seats = [
    { id: 'dup', region: 'R4', kind: 'runner', alive: 'waiting', last_seen: T('11:00:00') },
    { id: 'dup', region: 'R4', kind: 'free_seat', alive: 'working', last_seen: T('11:00:00') },
  ];
  const filtered = createSeatHealth(seats, { readTime: READ, kinds: ['free_seat'] });
  assert.equal(filtered.report().seats_in, 1, 'the runner copy is dormant, the seat copy counts once');
  assert.deepEqual(filtered.report().counts, { alive: 1, waiting: 0, stopped: 0, undated: 0 });
  assert.deepEqual(filtered.report(), seatHealth(seats, { readTime: READ, kinds: ['free_seat'] }),
    'the bound state and the pure builder agree on the same input');
  assert.throws(() => createSeatHealth(seats, { readTime: READ }), /duplicate seat id dup/);
});

test('a dormant seat promotes from its held base record and removes by id', () => {
  const dormant = { id: 'p1', region: 'R6', kind: 'runner', alive: 'waiting', last_seen: T('11:00:00') };
  const health = createSeatHealth([dormant], { readTime: READ, kinds: ['free_seat'] });
  assert.equal(health.report().seats_in, 0, 'the runner copy starts dormant under the seat filter');
  dormant.alive = 'stopped';
  dormant.region = 'R1';
  const promoted = health.apply({ ops: [{ op: 'upsert', coll: 'units', id: 'p1', value: { kind: 'free_seat' } }] });
  assert.equal(promoted.seats_in, 1);
  assert.deepEqual(promoted.counts, { alive: 0, waiting: 1, stopped: 0, undated: 0 },
    'promotion merges onto the held base record (caller mutation after create cannot leak in)');
  assert.equal(health.seats()[0].region, 'R6', 'the dormant base region survives promotion');
  health.apply({ ops: [{ op: 'remove', coll: 'units', id: 'p1' }] });
  const readded = health.apply({
    ops: [{ op: 'upsert', coll: 'units', id: 'p1', value: { kind: 'free_seat', alive: 'working', last_seen: T('11:00:00') } }],
  });
  assert.equal(readded.seats_in, 1);
  assert.equal(health.seats()[0].region, 'unknown', 'remove by id deleted the dormant base with the kept copy');
});

test('seats with unknown or missing regions group under their own keys beside R1 to R10', () => {
  const seats = [
    { id: 'r1x', region: 'R99', alive: 'working', last_seen: T('11:00:00') },
    { id: 'r2x', alive: 'waiting', last_seen: T('11:00:00') },
    { id: 'r3x', region: 7, alive: 'stopped', last_seen: T('11:00:00') },
    { id: 'r4x', region: '__proto__', alive: 'working', last_seen: T('11:00:00') },
  ];
  const report = seatHealth(seats, { readTime: READ });
  assert.equal(report.seats_in, 4);
  assert.equal(report.regions.R99.seats, 1);
  assert.equal(report.regions.unknown.seats, 2, 'missing and non-string regions read as unknown');
  assert.equal(report.regions.R1.seats, 0);
  assert.ok(Object.prototype.hasOwnProperty.call(report.regions, '__proto__'),
    'a __proto__ region is a listed own key, never swallowed by the object setter');
  assert.equal(report.regions['__proto__'].seats, 1);
  assert.deepEqual(Object.keys(report.regions), [
    'R1', 'R2', 'R3', 'R4', 'R5', 'R6', 'R7', 'R8', 'R9', 'R10', 'R99', '__proto__', 'unknown',
  ]);
});

// The bench hardcodes ../../data/snapshot/world.json relative to its own location
// and takes no input injection, so a planted snapshot reaches it only through a
// temp mirror of that layout (bench + module + the contract they import).
test('bench counts a dated seat whose state is in state/status instead of alive', () => {
  const units = [
    { id: 'b1', region: 'R4', kind: 'free_seat', state: 'working', last_seen: T('11:00:00') },
    { id: 'b2', region: 'R4', kind: 'free_seat', status: 'alive', last_seen: T('11:00:00') },
    { id: 'b3', region: 'R4', kind: 'paid_seat', status: 'waiting', last_seen: T('11:00:00') },
    { id: 'b4', region: 'R4', kind: 'runner', state: 'stopped', last_seen: T('11:00:00') },
    { id: 'b5', region: 'R4', kind: 'free_seat', alive: 'stopped', state: 'working', last_seen: T('11:00:00') },
    { id: 'b6', region: 'R4', kind: 'phone_seat', state: 'working', last_seen: 'not-a-time' },
  ];
  const dir = mkdtempSync(join(tmpdir(), 'seat-health-bench-'));
  try {
    mkdirSync(join(dir, 'pieces/seat-health'), { recursive: true });
    mkdirSync(join(dir, 'src/feed'), { recursive: true });
    mkdirSync(join(dir, 'data/snapshot'), { recursive: true });
    copyFileSync(
      fileURLToPath(new URL('../pieces/seat-health/bench.mjs', import.meta.url)),
      join(dir, 'pieces/seat-health/bench.mjs'),
    );
    copyFileSync(
      fileURLToPath(new URL('../pieces/seat-health/seat-health.mjs', import.meta.url)),
      join(dir, 'pieces/seat-health/seat-health.mjs'),
    );
    copyFileSync(
      fileURLToPath(new URL('../src/feed/contract.js', import.meta.url)),
      join(dir, 'src/feed/contract.js'),
    );
    writeFileSync(join(dir, 'data/snapshot/world.json'), JSON.stringify(synthSnap({ units })));
    const res = spawnSync(process.execPath, [join(dir, 'pieces/seat-health/bench.mjs')], { encoding: 'utf8' });
    assert.equal(res.status, 0, res.stderr);
    const lines = res.stdout.trim().split('\n');
    assert.equal(lines.length, 1, 'the bench prints one JSON line and nothing else');
    const j = JSON.parse(lines[0]);
    assert.equal(j.piece, 'seat-health');
    assert.equal(j.seats_in, 6);
    assert.deepEqual(j.counts, { alive: 2, waiting: 1, stopped: 2, undated: 1 });
    assert.equal(j.seat_kinds_in, 5, 'the runner seat stays out of the seat-kind subset');
    assert.deepEqual(j.seat_kind_counts, { alive: 2, waiting: 1, stopped: 1, undated: 1 });
  } finally {
    rmSync(dir, { recursive: true, force: true });
  }
});

// Phone-review fix row t_261216093234693916: the state/status fallback treats
// only `undefined` as absent, so a JSON null blocks it — a dated unit with
// alive: null and state: "working" (or no alive, state: null, status: "working")
// must count by the later field, in the piece and in the bench oracle that
// re-derives it; the bench ran the module first and the piece refused such a
// seat outright (unknown state null), and expected[null] would have written
// expected.null = NaN off every real bucket.
test('a JSON null state field falls through to the next state in the bench oracle', () => {
  const nulls = [
    { id: 'n1', region: 'R4', alive: null, state: 'working', last_seen: T('11:00:00') },
    { id: 'n2', region: 'R4', state: null, status: 'working', last_seen: T('11:00:00') },
    { id: 'n3', region: 'R6', alive: null, status: 'waiting', last_seen: T('11:00:00') },
  ];
  const report = seatHealth(nulls, { readTime: READ });
  assert.equal(report.seats_in, 3);
  assert.deepEqual(report.counts, { alive: 2, waiting: 1, stopped: 0, undated: 0 });
  assert.equal(createSeatHealth(nulls, { readTime: READ }).seats()[0].alive, 'working',
    'the resolved raw state is the later field, not null');

  // A null-skip is not a guess: a dated seat whose every state field is null or missing is still refused.
  assert.throws(
    () => seatHealth([
      { id: 'n4', region: 'R4', alive: null, state: null, status: null, last_seen: T('11:00:00') },
    ], { readTime: READ }),
    /n4.*state|state.*n4/s,
  );
  assert.throws(() => seatHealth([{ id: 'n5', region: 'R4', last_seen: T('11:00:00') }], { readTime: READ }), TypeError);
  // Timestamp chain now follows null-means-absent too: a null first-present
  // timestamp falls through to a later field or the collection fallback.
  const nullTime = seatHealth([
    { id: 'n6', region: 'R4', alive: 'working', updated_at: null, updatedAt: T('11:00:00') },
    { id: 'n7', region: 'R4', alive: 'working', updated_at: null },
  ], { readTime: READ, sourceAt: T('11:00:00') });
  assert.deepEqual(nullTime.counts, { alive: 2, waiting: 0, stopped: 0, undated: 0 });

  const units = [
    { id: 'n1', region: 'R4', kind: 'free_seat', alive: null, state: 'working', last_seen: T('11:00:00') },
    { id: 'n2', region: 'R4', kind: 'paid_seat', state: null, status: 'working', last_seen: T('11:00:00') },
    { id: 'n3', region: 'R6', kind: 'runner', alive: null, status: 'waiting', last_seen: T('11:00:00') },
  ];
  const dir = mkdtempSync(join(tmpdir(), 'seat-health-nullstate-'));
  try {
    mkdirSync(join(dir, 'pieces/seat-health'), { recursive: true });
    mkdirSync(join(dir, 'src/feed'), { recursive: true });
    mkdirSync(join(dir, 'data/snapshot'), { recursive: true });
    copyFileSync(
      fileURLToPath(new URL('../pieces/seat-health/bench.mjs', import.meta.url)),
      join(dir, 'pieces/seat-health/bench.mjs'),
    );
    copyFileSync(
      fileURLToPath(new URL('../pieces/seat-health/seat-health.mjs', import.meta.url)),
      join(dir, 'pieces/seat-health/seat-health.mjs'),
    );
    copyFileSync(
      fileURLToPath(new URL('../src/feed/contract.js', import.meta.url)),
      join(dir, 'src/feed/contract.js'),
    );
    writeFileSync(join(dir, 'data/snapshot/world.json'), JSON.stringify(synthSnap({ units })));
    const res = spawnSync(process.execPath, [join(dir, 'pieces/seat-health/bench.mjs')], { encoding: 'utf8' });
    assert.equal(res.status, 0, res.stderr);
    const lines = res.stdout.trim().split('\n');
    assert.equal(lines.length, 1, 'the bench prints one JSON line and nothing else');
    const j = JSON.parse(lines[0]);
    assert.equal(j.piece, 'seat-health');
    assert.equal(j.seats_in, 3);
    assert.deepEqual(j.counts, { alive: 2, waiting: 1, stopped: 0, undated: 0 });
    assert.equal(j.seat_kinds_in, 2, 'the runner seat stays out of the seat-kind subset');
    assert.deepEqual(j.seat_kind_counts, { alive: 2, waiting: 0, stopped: 0, undated: 0 });
  } finally {
    rmSync(dir, { recursive: true, force: true });
  }
});


// Phone-review fix row t_2612161940557618f1: the null-means-absent principle
// was applied only to the state fields, so a JSON null first-present timestamp
// blocked the later field or collection fallback and counted the seat undated.
test('a JSON null first-present timestamp falls through to the next timestamp field', () => {
  const times = [
    { id: 't1', region: 'R4', alive: 'working', last_seen: null, updated_at: T('11:00:00') },
    { id: 't2', region: 'R6', alive: 'waiting', last_seen: null },
    { id: 't3', region: 'R4', alive: 'stopped', last_seen: 'not-a-time', updated_at: T('11:00:00') },
  ];
  const report = seatHealth(times, { readTime: READ, sourceAt: T('11:00:00') });
  assert.equal(report.seats_in, 3);
  assert.deepEqual(report.counts, { alive: 1, waiting: 1, stopped: 0, undated: 1 });
  // An unparseable first-present timestamp still reads undated: no fall-through
  // past a value that is present but garbage.
  assert.equal(report.regions.R4.counts.undated, 1);

  const health = createSeatHealth(times, { readTime: READ, sourceAt: T('11:00:00') });
  assert.equal(health.seats()[0].seen_ms, Date.parse(T('11:00:00')),
    'a null first timestamp falls through to the next timestamp field');
  assert.equal(health.seats()[1].seen_ms, Date.parse(T('11:00:00')),
    'a null-only timestamp falls back to the collection time');
  const before = health.report();
  assert.equal(before.counts.undated, 1);
  const after = health.apply({ ops: [{ op: 'upsert', coll: 'units', id: 't3', value: { last_seen: T('10:00:00') } }] });
  assert.equal(after.counts.undated, 0, 'the upsert moves the seat out of undated');
  assert.equal(after.counts.stopped, 1, 'the seat now counts by its state');
  assert.equal(health.seats()[2].seen_ms, Date.parse(T('10:00:00')));
});

test('bench counts a seat whose first-present timestamp is JSON null', () => {
  const units = [
    { id: 't1', region: 'R4', kind: 'free_seat', alive: 'working', last_seen: null, updated_at: T('11:00:00') },
    { id: 't2', region: 'R6', kind: 'runner', alive: 'waiting', last_seen: null },
    { id: 't3', region: 'R4', kind: 'paid_seat', alive: 'stopped', last_seen: 'not-a-time', updated_at: T('11:00:00') },
  ];
  const dir = mkdtempSync(join(tmpdir(), 'seat-health-nulltime-'));
  try {
    mkdirSync(join(dir, 'pieces/seat-health'), { recursive: true });
    mkdirSync(join(dir, 'src/feed'), { recursive: true });
    mkdirSync(join(dir, 'data/snapshot'), { recursive: true });
    copyFileSync(
      fileURLToPath(new URL('../pieces/seat-health/bench.mjs', import.meta.url)),
      join(dir, 'pieces/seat-health/bench.mjs'),
    );
    copyFileSync(
      fileURLToPath(new URL('../pieces/seat-health/seat-health.mjs', import.meta.url)),
      join(dir, 'pieces/seat-health/seat-health.mjs'),
    );
    copyFileSync(
      fileURLToPath(new URL('../src/feed/contract.js', import.meta.url)),
      join(dir, 'src/feed/contract.js'),
    );
    writeFileSync(join(dir, 'data/snapshot/world.json'), JSON.stringify(synthSnap({ units })));
    const res = spawnSync(process.execPath, [join(dir, 'pieces/seat-health/bench.mjs')], { encoding: 'utf8' });
    assert.equal(res.status, 0, res.stderr);
    const lines = res.stdout.trim().split('\n');
    assert.equal(lines.length, 1, 'the bench prints one JSON line and nothing else');
    const j = JSON.parse(lines[0]);
    assert.equal(j.piece, 'seat-health');
    assert.equal(j.seats_in, 3);
    assert.deepEqual(j.counts, { alive: 1, waiting: 1, stopped: 0, undated: 1 });
    assert.equal(j.seat_kinds_in, 2, 'the runner seat stays out of the seat-kind subset');
    assert.deepEqual(j.seat_kind_counts, { alive: 1, waiting: 0, stopped: 0, undated: 1 });
  } finally {
    rmSync(dir, { recursive: true, force: true });
  }
});
