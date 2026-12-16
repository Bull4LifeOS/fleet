// journal-bookmarks: named seq/time marks over the landed replay journal (row t_261216071614fcf5a4).
// Every rule of the brief has its test here: goto head/middle/oldest, the trimmed report with no seek at
// all, the duplicate-name rule, the seq-sorted list, the serialise/parse round-trip, the 80-code-point
// note cap, the future-seq refusal, and the real ReplayBuffer integration (seek(t) route agreement).
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { SCHEMA } from '../src/feed/contract.js';
import { ReplayBuffer } from '../pieces/replay/replay.js';
import {
  BOOKMARK_FORMAT,
  BOOKMARK_VERSION,
  NOTE_LIMIT,
  STATUS,
  JournalBookmarks,
} from '../pieces/journal-bookmarks/journal-bookmarks.mjs';

const snap = JSON.parse(readFileSync(new URL('../data/snapshot/world.json', import.meta.url), 'utf8'));
const unit = snap.units[0];
const BASE_MS = Date.parse(snap.at);
const iso = (ms) => new Date(ms).toISOString();
const atOf = (s) => `2026-12-15T20:${String(s).padStart(2, '0')}Z`;

/**
 * A fake replay journal with the three members this piece reads (seq, oldestSeq, at(seq)) plus a
 * counting seek(t): the piece must never call seek when it cannot seek, so the count is the evidence.
 * trimTo(s) simulates the replay fold moving the retention floor forward.
 */
function fakeJournal({ seq = 10, oldestSeq = 3 } = {}) {
  let floor = oldestSeq;
  let seeks = 0;
  const at = (s) => {
    if (!Number.isInteger(s) || s < floor || s > seq) {
      throw new RangeError(`seq ${s} outside kept range [${floor}, ${seq}]`);
    }
    return { schema: SCHEMA, seq: s, at: atOf(s) };
  };
  return {
    get seq() { return seq; },
    get oldestSeq() { return floor; },
    at,
    seek(t) { seeks += 1; return { schema: SCHEMA, seq: floor, at: `seek:${t}` }; },
    trimTo(s) { if (!Number.isInteger(s) || s < floor || s > seq) throw new RangeError(`cannot trim to ${s}`); floor = s; },
    get seekCalls() { return seeks; },
  };
}

/** n one-record unit-flip deltas, 1 s apart, with distinct times, after startSeq. */
function timedDeltas(n, startSeq = 0, stepMs = 1000) {
  const ALIVE = ['working', 'waiting', 'stopped'];
  const out = [];
  for (let i = 0; i < n; i++) {
    const seq = startSeq + i + 1;
    out.push({
      schema: SCHEMA, at: iso(BASE_MS + seq * stepMs), seq,
      ops: [{ op: 'upsert', coll: 'units', id: unit.id, value: { alive: ALIVE[seq % ALIVE.length] } }],
    });
  }
  return out;
}

// --- add / list -------------------------------------------------------------------------------------------------

test('add() defaults to the journal head and records the state time of that seq', () => {
  const journal = fakeJournal({ seq: 10, oldestSeq: 3 });
  const marks = new JournalBookmarks(journal);
  const got = marks.add('live');
  assert.deepEqual(got, {
    status: STATUS.CREATED,
    name: 'live',
    bookmark: { name: 'live', seq: 10, time: atOf(10), note: null },
    replaced: null,
    window: { oldest_seq: 3, head_seq: 10 },
  });
  assert.deepEqual(marks.list(), [got.bookmark]);
  assert.equal(marks.has('live'), true);
  assert.equal(marks.has('nope'), false);
  assert.deepEqual(marks.get('live'), got.bookmark);
  assert.equal(marks.get('nope'), null);
});

test('add() at an explicit middle or oldest seq records that seq, and list() is seq-sorted (ties by name)', () => {
  const journal = fakeJournal({ seq: 10, oldestSeq: 3 });
  const marks = new JournalBookmarks(journal);
  marks.add('middle', 5);
  marks.add('oldest', 3);
  marks.add('head', 10);
  marks.add('also-five', 5);
  assert.deepEqual(marks.list().map((b) => b.name), ['oldest', 'also-five', 'middle', 'head']);
  assert.deepEqual(marks.list().map((b) => b.seq), [3, 5, 5, 10]);
  assert.deepEqual(marks.get('oldest'), { name: 'oldest', seq: 3, time: atOf(3), note: null });
  assert.deepEqual(marks.get('middle'), { name: 'middle', seq: 5, time: atOf(5), note: null });
  // The store hands back fresh data: mutating a returned bookmark or the array never rewrites it.
  marks.get('middle').seq = 999;
  marks.list().length = 0;
  assert.deepEqual(marks.list().map((b) => b.seq), [3, 5, 5, 10]);
});

test('the returned state of a bookmark is the journal\'s own: the store never mutates the journal', () => {
  const journal = fakeJournal({ seq: 10, oldestSeq: 3 });
  const marks = new JournalBookmarks(journal);
  marks.add('at-five', 5);
  const state = marks.goto('at-five').state;
  assert.deepEqual(state, { schema: SCHEMA, seq: 5, at: atOf(5) });
});

// --- duplicate names (the stated rule) ---------------------------------------------------------------------------

test('a duplicate-name add is refused unless overwrite is asked for, and a refusal changes nothing', () => {
  const journal = fakeJournal({ seq: 10, oldestSeq: 3 });
  const marks = new JournalBookmarks(journal);
  marks.add('cp', 5, 'before the incident');
  const before = marks.list();

  const dup = marks.add('cp', 9, 'moved');
  assert.equal(dup.status, STATUS.DUPLICATE);
  assert.equal(dup.name, 'cp');
  assert.deepEqual(dup.bookmark, { name: 'cp', seq: 5, time: atOf(5), note: 'before the incident' });
  assert.equal(dup.replaced, null);
  assert.equal(dup.window.head_seq, 10);
  assert.deepEqual(marks.list(), before, 'a refused add changes nothing');

  // A note too long is refused the same way and also changes nothing.
  const long = 'x'.repeat(NOTE_LIMIT + 1);
  const refused = marks.add('cp', 6, long);
  assert.equal(refused.status, STATUS.REFUSED);
  assert.equal(refused.reason, 'note-too-long');
  assert.equal(refused.limit, NOTE_LIMIT);
  assert.equal(refused.length, long.length);
  assert.deepEqual(marks.list(), before);

  // Overwritten only when asked: the mark moves and the displaced one is named.
  const moved = marks.add('cp', 9, 'moved', { overwrite: true });
  assert.equal(moved.status, STATUS.MOVED);
  assert.deepEqual(moved.bookmark, { name: 'cp', seq: 9, time: atOf(9), note: 'moved' });
  assert.deepEqual(moved.replaced, { name: 'cp', seq: 5, time: atOf(5), note: 'before the incident' });
  assert.equal(marks.list().length, 1);
  assert.equal(marks.goto('cp').state.seq, 9);
});

// --- note cap ----------------------------------------------------------------------------------------------------

test('a note is capped at 80 code points: exactly 80 with an emoji is kept, 81 is refused and counted', () => {
  const journal = fakeJournal({ seq: 10, oldestSeq: 3 });
  const marks = new JournalBookmarks(journal);
  const eighty = 'y'.repeat(79) + '🙂'; // 80 code points, 82 UTF-16 code units
  const kept = marks.add('emoji', 5, eighty);
  assert.equal(kept.status, STATUS.CREATED);
  assert.deepEqual(kept.bookmark.note, eighty);
  assert.equal([...kept.bookmark.note].length, NOTE_LIMIT);

  const eightyOne = 'y'.repeat(80) + '🙂';
  const refused = marks.add('one-more', 6, eightyOne);
  assert.equal(refused.status, STATUS.REFUSED);
  assert.equal(refused.reason, 'note-too-long');
  assert.equal(refused.limit, NOTE_LIMIT);
  assert.equal(refused.length, 81, 'the limit is counted in Unicode code points');
  assert.equal(refused.bookmark, null);
  assert.deepEqual(marks.list().map((b) => b.name), ['emoji']);

  // A note that is not text is a type error, never a silent cast. null/absent means no note.
  assert.throws(() => marks.add('num', 7, 42), TypeError);
  const plain = marks.add('plain');
  assert.equal(plain.bookmark.note, null);
  assert.deepEqual(marks.get('plain'), { name: 'plain', seq: 10, time: atOf(10), note: null });
});

// --- seq validation at add ---------------------------------------------------------------------------------------

test('a bookmark at a future seq is refused with the valid range named', () => {
  const journal = fakeJournal({ seq: 10, oldestSeq: 3 });
  const marks = new JournalBookmarks(journal);
  const future = marks.add('ahead', 11);
  assert.equal(future.status, STATUS.REFUSED);
  assert.equal(future.reason, 'future-seq');
  assert.equal(future.requested_seq, 11);
  assert.deepEqual(future.valid_range, { oldest_seq: 3, head_seq: 10 });
  assert.equal(future.bookmark, null);
  assert.deepEqual(marks.list(), []);

  const far = marks.add('far', 999);
  assert.equal(far.reason, 'future-seq');
  assert.deepEqual(far.valid_range, { oldest_seq: 3, head_seq: 10 });

  // A dead mark cannot be created either: below the oldest retained seq is refused the same way.
  const dropped = marks.add('dropped', 2);
  assert.equal(dropped.status, STATUS.REFUSED);
  assert.equal(dropped.reason, 'trimmed-seq');
  assert.equal(dropped.window.oldest_seq, 3);
  assert.deepEqual(marks.list(), []);

  // Bad seq shapes are type/range errors, never a coerced position.
  assert.throws(() => marks.add('frac', 1.5), RangeError);
  assert.throws(() => marks.add('neg', -1), RangeError);
  assert.throws(() => marks.add('text', '5'), TypeError);
  assert.throws(() => marks.add('', 5), RangeError);
  assert.throws(() => marks.add('   ', 5), RangeError);
  assert.throws(() => marks.add(7, 5), TypeError);
});

// --- goto --------------------------------------------------------------------------------------------------------

test('goto seeks exactly to the bookmark seq: head/middle/oldest on a fake journal', () => {
  const journal = fakeJournal({ seq: 10, oldestSeq: 3 });
  const marks = new JournalBookmarks(journal);
  marks.add('head', 10);
  marks.add('middle', 5);
  marks.add('oldest', 3);

  for (const [name, seq] of [['head', 10], ['middle', 5], ['oldest', 3]]) {
    const got = marks.goto(name);
    assert.equal(got.status, STATUS.FOUND, `${name} is found`);
    assert.equal(got.name, name);
    assert.equal(got.state.seq, seq, `${name} seeks to its own seq`);
    assert.deepEqual(got.state, journal.at(seq), `${name} state is at(seq)`);
    assert.deepEqual(got.bookmark, marks.get(name));
    assert.deepEqual(got.window, { oldest_seq: 3, head_seq: 10 });
  }
  assert.equal(journal.seekCalls, 0, 'the seq route is the exact one; seek(t) is not needed at a kept seq');
});

test('goto of an unknown name reports not-found and carries no state', () => {
  const journal = fakeJournal();
  const marks = new JournalBookmarks(journal);
  marks.add('one', 4);
  const got = marks.goto('two');
  assert.equal(got.status, STATUS.NOT_FOUND);
  assert.equal(got.name, 'two');
  assert.equal(got.bookmark, null);
  assert.ok(!('state' in got));
  assert.throws(() => marks.goto(42), TypeError);
  assert.throws(() => marks.goto(null), TypeError);
  assert.throws(() => marks.get(42), TypeError);
  assert.throws(() => marks.has(42), TypeError);
  assert.equal(journal.seekCalls, 0);
});

test('a trimmed bookmark reports trimmed with the oldest retained seq and never a silent wrong seek', () => {
  const journal = fakeJournal({ seq: 10, oldestSeq: 3 });
  const marks = new JournalBookmarks(journal);
  marks.add('early', 5, 'before the fold');
  assert.equal(marks.goto('early').state.seq, 5);

  // The fold moves the retention floor past seq 5; the time route still answers (a different state),
  // which is exactly the silent wrong seek this rule forbids.
  journal.trimTo(8);
  const got = marks.goto('early');
  assert.equal(got.status, STATUS.TRIMMED);
  assert.equal(got.name, 'early');
  assert.equal(got.window.oldest_seq, 8, 'the oldest retained seq is named');
  assert.equal(got.window.head_seq, 10);
  assert.deepEqual(got.bookmark, { name: 'early', seq: 5, time: atOf(5), note: 'before the fold' });
  assert.ok(!('state' in got), 'a trimmed mark seeks nowhere');
  assert.equal(journal.seekCalls, 0, 'the seek route was never used, so no state was shown under a trimmed mark');
  assert.deepEqual(marks.list().map((b) => b.name), ['early'], 'trimming a journal never deletes a bookmark');
});

test('goto of a mark the journal never reached reports ahead with the valid range and no state', () => {
  const journal = fakeJournal({ seq: 10, oldestSeq: 3 });
  const marks = JournalBookmarks.parse({
    format: BOOKMARK_FORMAT,
    version: BOOKMARK_VERSION,
    bookmarks: [{ name: 'ahead', seq: 40, time: atOf(40), note: null }],
  }, journal);
  const got = marks.goto('ahead');
  assert.equal(got.status, STATUS.AHEAD);
  assert.equal(got.reason, 'seq-ahead-of-journal');
  assert.deepEqual(got.window, { oldest_seq: 3, head_seq: 10 });
  assert.ok(!('state' in got));
  assert.equal(journal.seekCalls, 0);
});

test('a bookmark whose recorded time disagrees with the state at that seq reports mismatch, never a wrong state', () => {
  const journal = fakeJournal({ seq: 10, oldestSeq: 3 });
  const marks = JournalBookmarks.parse({
    format: BOOKMARK_FORMAT,
    version: BOOKMARK_VERSION,
    bookmarks: [{ name: 'foreign', seq: 5, time: '1999-01-01T00:00:00Z', note: null }],
  }, journal);
  const got = marks.goto('foreign');
  assert.equal(got.status, STATUS.MISMATCH);
  assert.equal(got.name, 'foreign');
  assert.equal(got.recorded_time, '1999-01-01T00:00:00Z');
  assert.equal(got.state_time, atOf(5));
  assert.ok(!('state' in got));
  assert.equal(journal.seekCalls, 0);
});

// --- PHONE-REVIEW fix (row t_2612161042346c78a8): the time cross-check's null side ---------------------------------
// The defect: goto's guard compared the two times only when BOTH existed, so a null on either side
// fell through to FOUND and handed the admin the journal's state — the silent wrong seek goto's own
// docstring refuses. Two sides to the defect, plus the agreement side the fix must NOT refuse.

/**
 * A journal dialect whose kept states are exactly what atState(s) returns (no time, {at:null}, null
 * or a real one): the cross-check must read the state's own `at`, whatever the keeping dialect holds.
 */
function dialectJournal(atState, { seq = 10, oldestSeq = 3 } = {}) {
  return {
    get seq() { return seq; },
    get oldestSeq() { return oldestSeq; },
    at(s) { return atState(s); },
  };
}

test('goto reports mismatch when the state at a kept seq carries no time but the mark recorded one', () => {
  for (const [shape, atState] of [
    ['{seq:n} with no at', (s) => ({ schema: SCHEMA, seq: s })],
    ['{at:null}', (s) => ({ schema: SCHEMA, seq: s, at: null })],
    ['a null state', () => null],
  ]) {
    const journal = dialectJournal(atState);
    const marks = JournalBookmarks.parse({
      format: BOOKMARK_FORMAT,
      version: BOOKMARK_VERSION,
      bookmarks: [{ name: 'kept-time', seq: 5, time: atOf(5), note: null }],
    }, journal);
    const got = marks.goto('kept-time');
    assert.equal(got.status, STATUS.MISMATCH, `${shape}: the state no longer carries the mark's time`);
    assert.equal(got.recorded_time, atOf(5), `${shape}: the mark's recorded time is named`);
    assert.equal(got.state_time, null, `${shape}: the state carries no time`);
    assert.ok(!('state' in got), `${shape}: no state is shown under a mismatch`);
  }
});

test('goto reports mismatch when the mark recorded no time and the state at that seq carries one', () => {
  const journal = fakeJournal({ seq: 10, oldestSeq: 3 });
  const marks = JournalBookmarks.parse({
    format: BOOKMARK_FORMAT,
    version: BOOKMARK_VERSION,
    bookmarks: [{ name: 'no-recorded-time', seq: 5, time: null, note: null }],
  }, journal);
  const got = marks.goto('no-recorded-time');
  assert.equal(got.status, STATUS.MISMATCH);
  assert.equal(got.recorded_time, null, 'the mark recorded no time');
  assert.equal(got.state_time, atOf(5), 'the state at that seq carries one');
  assert.ok(!('state' in got), 'no state is shown under a mismatch, whatever at or seek would answer');
  assert.equal(journal.seekCalls, 0);
});

test('a mark and a state that both carry no time still answer found: the seq route stays exact', () => {
  // The agreement side: a journal whose states carry no `at` records time null at add time, so both
  // sides of the cross-check agree and the fix must not over-refuse this honest seek.
  const journal = dialectJournal((s) => ({ seq: s }));
  const marks = new JournalBookmarks(journal);
  const added = marks.add('no-times-here', 5);
  assert.equal(added.bookmark.time, null);
  const got = marks.goto('no-times-here');
  assert.equal(got.status, STATUS.FOUND);
  assert.deepEqual(got.state, { seq: 5 });
});

// --- serialise / parse -------------------------------------------------------------------------------------------

test('serialise->parse round-trips every bookmark exactly (plain object and JSON text)', () => {
  const journal = fakeJournal({ seq: 10, oldestSeq: 3 });
  const marks = new JournalBookmarks(journal);
  marks.add('a', 10, 'head');
  marks.add('b', 3, '🙂 a note with an emoji');
  marks.add('c', 5);

  const data = marks.serialize();
  assert.deepEqual(data, {
    format: BOOKMARK_FORMAT,
    version: BOOKMARK_VERSION,
    bookmarks: [
      { name: 'b', seq: 3, time: atOf(3), note: '🙂 a note with an emoji' },
      { name: 'c', seq: 5, time: atOf(5), note: null },
      { name: 'a', seq: 10, time: atOf(10), note: 'head' },
    ],
  });
  // Plain data: a JSON text round-trip and JSON.stringify(store) agree with it exactly.
  const text = JSON.stringify(marks);
  assert.equal(text, JSON.stringify(data));

  const back = JournalBookmarks.parse(text, journal);
  assert.deepEqual(back.list(), marks.list());
  assert.deepEqual(back.serialize(), data);
  const fromObject = JournalBookmarks.parse(data, journal);
  assert.deepEqual(fromObject.list(), marks.list());
  // The reloaded store works: goto answers on the new object too.
  assert.equal(back.goto('c').state.seq, 5);
  assert.equal(fromObject.goto('a').state.seq, 10);
});

test('parse refuses a malformed envelope or bookmark with the offender named, and returns nothing', () => {
  const journal = fakeJournal({ seq: 10, oldestSeq: 3 });
  const good = { format: BOOKMARK_FORMAT, version: BOOKMARK_VERSION, bookmarks: [{ name: 'a', seq: 4, time: atOf(4), note: null }] };

  assert.throws(() => JournalBookmarks.parse(JSON.stringify({ ...good, format: 'other/1' }), journal), RangeError);
  assert.throws(() => JournalBookmarks.parse(JSON.stringify({ ...good, version: 2 }), journal), RangeError);
  assert.throws(() => JournalBookmarks.parse(JSON.stringify({ ...good, bookmarks: {} }), journal), TypeError);
  assert.throws(() => JournalBookmarks.parse(JSON.stringify({ ...good, extra: 1 }), journal), TypeError);
  assert.throws(() => JournalBookmarks.parse(JSON.stringify({ ...good, bookmarks: [{ name: 'a', seq: '4', time: atOf(4), note: null }] }), journal), TypeError);
  assert.throws(() => JournalBookmarks.parse(JSON.stringify({ ...good, bookmarks: [{ name: 'a', seq: 4, time: 5, note: null }] }), journal), TypeError);
  assert.throws(() => JournalBookmarks.parse(JSON.stringify({ ...good, bookmarks: [{ name: 'a', seq: 4, time: atOf(4), colour: 'red' }] }), journal), TypeError);
  assert.throws(() => JournalBookmarks.parse(JSON.stringify({ ...good, bookmarks: [{ name: '', seq: 4, time: atOf(4), note: null }] }), journal), RangeError);
  const longNote = { ...good, bookmarks: [{ name: 'a', seq: 4, time: atOf(4), note: 'x'.repeat(NOTE_LIMIT + 1) }] };
  assert.throws(() => JournalBookmarks.parse(JSON.stringify(longNote), journal), /80/);
  const dupes = { ...good, bookmarks: [
    { name: 'a', seq: 4, time: atOf(4), note: null },
    { name: 'a', seq: 7, time: atOf(7), note: null },
  ] };
  assert.throws(() => JournalBookmarks.parse(JSON.stringify(dupes), journal), RangeError);
  assert.throws(() => JournalBookmarks.parse('not json', journal), TypeError);
  assert.throws(() => JournalBookmarks.parse(null, journal), TypeError);
  assert.throws(() => JournalBookmarks.parse(good, null), TypeError);
});

// --- delete ------------------------------------------------------------------------------------------------------

test('delete is non-destructive and idempotent: it removes the mark, never the journal', () => {
  const journal = fakeJournal({ seq: 10, oldestSeq: 3 });
  const marks = new JournalBookmarks(journal);
  marks.add('one', 5, 'a note');
  marks.add('two', 6);

  const gone = marks.delete('one');
  assert.equal(gone.status, STATUS.DELETED);
  assert.equal(gone.name, 'one');
  assert.equal(gone.count, 1);
  assert.deepEqual(gone.bookmark, { name: 'one', seq: 5, time: atOf(5), note: 'a note' });
  assert.equal(marks.has('one'), false);
  assert.equal(journal.seekCalls, 0);
  // The journal is untouched: its seq and its states are exactly as they were.
  assert.equal(journal.seq, 10);
  assert.deepEqual(journal.at(5), { schema: SCHEMA, seq: 5, at: atOf(5) });

  const again = marks.delete('one');
  assert.equal(again.status, STATUS.NOT_FOUND);
  assert.equal(again.count, 0);
  assert.equal(again.bookmark, null);
  assert.equal(marks.delete('two').count, 1);
  assert.deepEqual(marks.list(), []);
  assert.throws(() => marks.delete(3), TypeError);
});

test('the constructor refuses a journal that is not the replay piece\'s API', () => {
  assert.throws(() => new JournalBookmarks(null), TypeError);
  assert.throws(() => new JournalBookmarks({}), TypeError);
  assert.throws(() => new JournalBookmarks({ seq: 1, oldestSeq: 0 }), TypeError);
  assert.throws(() => new JournalBookmarks({ seq: 1, oldestSeq: 0, at: 'yes' }), TypeError);
  assert.throws(() => new JournalBookmarks({ seq: 1.5, oldestSeq: 0, at: () => ({}) }), TypeError);
  // A journal that answers is accepted as-is: the store reads it live and never copies it.
  const journal = fakeJournal();
  const marks = new JournalBookmarks(journal);
  marks.add('one', 5);
  assert.equal(marks.add('two', 5).window.head_seq, 10);
});

// --- the real replay journal -------------------------------------------------------------------------------------

test('on the real replay journal goto seeks exactly to its seq and the seek(t) route agrees at the mark', () => {
  const deltas = timedDeltas(300);
  const buffer = new ReplayBuffer(snap);
  for (const d of deltas) buffer.push(d);
  const marks = new JournalBookmarks(buffer);

  marks.add('base', 0, 'the snapshot the run started from');
  marks.add('middle', 175, 'halfway');
  marks.add('head', buffer.seq, 'the newest state');
  assert.deepEqual(marks.list().map((b) => b.name), ['base', 'middle', 'head']);

  for (const [name, seq] of [['middle', 175], ['head', 300]]) {
    const got = marks.goto(name);
    assert.equal(got.status, STATUS.FOUND, `${name} is found`);
    assert.equal(got.state.seq, seq, `${name} seeks to its own seq`);
    assert.deepEqual(got.state, buffer.at(seq), `${name} state is at(seq)`);
    // The bookmark's own time reaches the same state through the replay piece's time route.
    assert.deepEqual(buffer.seek(got.bookmark.time), got.state, `${name} agrees with seek(time)`);
    assert.deepEqual(got.window, { oldest_seq: buffer.oldestSeq, head_seq: buffer.seq });
  }
  // The oldest mark: the folded base snapshot (which carries no seq of its own), reachable by both routes.
  const base = marks.goto('base');
  assert.equal(base.status, STATUS.FOUND);
  assert.ok(!('seq' in base.state), 'the base snapshot carries no seq');
  assert.deepEqual(base.state, buffer.at(0));
  assert.deepEqual(base.state, snap);
  assert.deepEqual(buffer.seek(base.bookmark.time), base.state, 'the base agrees with seek(time)');
  assert.deepEqual(marks.get('base').time, snap.at);
});

test('a mark whose seq the real journal folded away reports trimmed with the oldest retained seq', () => {
  const buffer = new ReplayBuffer(snap, { windowMs: 5000, snapshotEveryMs: 1000 });
  for (const d of timedDeltas(60)) buffer.push(d);
  // A 5 s window at 1 delta/s keeps only the tail, so the oldest kept seq is the floor right now.
  const floor = buffer.oldestSeq;
  assert.ok(floor > 0, `the first deltas were already folded (oldestSeq ${floor})`);
  const marks = new JournalBookmarks(buffer);
  marks.add('mid', floor, 'at the retention floor');
  assert.equal(marks.goto('mid').state.seq, floor, 'the floor state is answerable right now');

  for (const d of timedDeltas(140, 60)) buffer.push(d);
  assert.ok(buffer.oldestSeq > floor, `the fold passed seq ${floor} (oldestSeq ${buffer.oldestSeq})`);

  const got = marks.goto('mid');
  assert.equal(got.status, STATUS.TRIMMED);
  assert.equal(got.window.oldest_seq, buffer.oldestSeq, 'the oldest retained seq is named');
  assert.ok(!('state' in got), 'a trimmed mark seeks nowhere');
  assert.ok(!('state' in marks.goto('mid')));
});

test('a cap-folded mark is never answered by its time: goto refuses where seek(t) would show a newer state', () => {
  // 40 deltas where seq 1..36 share one time (the feed may send equal times, as the replay tests pin).
  // maxDeltas 5 folds 1..35 into the base, so the mark at seq 5 is trimmed by the cap while its own time
  // is still inside the kept range: seek(that time) answers the state at seq 36. Answering it would be
  // a silent wrong seek, so goto must refuse instead.
  const T = iso(BASE_MS + 36_000);
  const deltas = [];
  for (let seq = 1; seq <= 40; seq++) {
    deltas.push({
      schema: SCHEMA, at: seq <= 36 ? T : iso(BASE_MS + seq * 1000), seq,
      ops: [{ op: 'upsert', coll: 'units', id: unit.id, value: { alive: ['working', 'waiting', 'stopped'][seq % 3] } }],
    });
  }
  const buffer = new ReplayBuffer(snap, { maxDeltas: 5 });
  const marks = new JournalBookmarks(buffer);
  for (const d of deltas.slice(0, 5)) buffer.push(d);
  marks.add('shared-time', 5, 'before the cap fold');
  assert.deepEqual(marks.get('shared-time').time, T);

  for (const d of deltas.slice(5)) buffer.push(d);
  assert.equal(buffer.oldestSeq, 35, 'seq 1..35 folded into the base');
  const byTime = buffer.seek(T);
  assert.equal(byTime.seq, 36, 'the time route still answers, with a newer state than the mark names');
  assert.notEqual(byTime.seq, 5, 'the hazard is real: seek(time) would land on the wrong state');

  const got = marks.goto('shared-time');
  assert.equal(got.status, STATUS.TRIMMED);
  assert.equal(got.window.oldest_seq, 35);
  assert.ok(!('state' in got), 'no state is shown under a trimmed mark, whatever seek(time) says');

  // A mark that survived the fold still answers exactly.
  marks.add('kept', buffer.seq, 'newest');
  assert.deepEqual(marks.goto('kept').state, buffer.at(buffer.seq));
});

test('serialise/parse on the real journal round-trips marks that were folded away and keeps them readable', () => {
  const buffer = new ReplayBuffer(snap, { windowMs: 60_000, snapshotEveryMs: 5000 });
  for (const d of timedDeltas(120)) buffer.push(d);
  const marks = new JournalBookmarks(buffer);
  assert.ok(buffer.oldestSeq > 0, `the 120th second already folded the first deltas (oldestSeq ${buffer.oldestSeq})`);
  marks.add('gone', buffer.oldestSeq, 'at the retention floor');
  marks.add('mid', 90, 'halfway');
  marks.add('head', buffer.seq, 'the newest state at the time');
  assert.deepEqual(marks.list().map((b) => b.name), ['gone', 'mid', 'head']);

  for (const d of timedDeltas(100, 120)) buffer.push(d);
  assert.ok(buffer.oldestSeq > 90, `the window moved past the marks (oldestSeq ${buffer.oldestSeq})`);
  marks.add('live', buffer.seq, 'after the second batch');

  const reloaded = JournalBookmarks.parse(marks.serialize(), buffer);
  assert.deepEqual(reloaded.list(), marks.list());
  assert.deepEqual(reloaded.serialize(), marks.serialize());
  assert.equal(reloaded.goto('live').status, STATUS.FOUND);
  assert.equal(reloaded.goto('live').state.seq, buffer.seq);
  assert.equal(reloaded.goto('gone').status, STATUS.TRIMMED);
  assert.equal(reloaded.goto('mid').status, STATUS.TRIMMED);
  assert.equal(reloaded.goto('mid').window.oldest_seq, buffer.oldestSeq);
  assert.equal(reloaded.delete('gone').count, 1);
  assert.equal(reloaded.goto('gone').status, STATUS.NOT_FOUND);
});