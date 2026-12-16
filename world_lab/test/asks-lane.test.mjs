// asks-lane (row t_2612160446498f128e, W-world-g15): the admin's open asks as a lane for HQ.
// Rules under test (the row's DONE WHEN): every open ask exactly once, oldest first, ages at a
// pinned read time; no ask text over 80 chars in any output and no planted long/private string
// ever in full; the summary reconciles exactly; undated asks count as undated, never age 0.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import {
  MAX_TEXT_CHARS,
  buildAsksLane,
  redactAskText,
  truncateAskText,
} from '../pieces/asks-lane/asks-lane.mjs';

const NOW = '2026-12-16T12:00:00Z';
const snap = JSON.parse(readFileSync(new URL('../data/snapshot/world.json', import.meta.url), 'utf8'));

// A long planted ask: a unique marker run plus one span of each private shape the deny-list
// catches (fake values, planted on purpose — see privacy.test.mjs plants).
const LONG_TEXT = [
  'PLANTMARKER ask the admin about the board lane',
  'person@example.com',
  '10.1.2.3',
  'FOO_API_KEY',
  'sk-abcdefghijk',
  '$ 42',
  'C:\\secret\\path',
  '/home/tester/notes',
  'x'.repeat(200),
].join(' ');

// 13 object records: 8 unique open (2 undated), 2 answered, 1 closed, 1 unknown-state, 1 duplicate.
const FIXTURE = [
  { id: 'a-old', text: 'Please bump the board lane', state: 'open', owner: 'owner-a', at: '2026-12-10T12:00:00Z' },
  { id: 'a-undated-missing', text: 'Undated ask, first in input order', state: 'open', owner: 'owner-b' },
  { id: 'a-mid', title: 'Quest-shaped title field', status: 'todo', assignee: 'seat-9', at: '2026-12-16T11:00:00Z' },
  { id: 'a-answered', text: 'Answered today', state: 'answered', at: '2026-12-15T09:00:00Z', answered_at: '2026-12-16T06:00:00Z' },
  { id: 'q-ageh', title: 'Quest shape, age only', status: 'todo', assignee: 'seat-2', age_h: 72 },
  { id: 'a-long', text: LONG_TEXT, state: 'open', owner: 'owner-c', at: '2026-12-14T12:00:00Z' },
  { id: 'a-closed', text: 'Closed ask', state: 'closed', at: '2026-12-12T12:00:00Z' },
  { id: 'a-new', text: 'Newest dated ask', status: 'claimed', created_at: '2026-12-16T11:59:00Z' },
  { id: 'a-undated-bad', text: 'Bad timestamp ask', state: 'open', timestamp: 'not-a-time' },
  { id: 'a-old', text: 'DUPLICATE copy must not appear twice', state: 'open', at: '2026-12-11T12:00:00Z' },
  { id: 'a-answered-old', text: 'Answered yesterday', state: 'answered', at: '2026-12-14T09:00:00Z', answered_at: '2026-12-15T06:00:00Z' },
  { id: 'a-mystery', text: 'Unknown state ask', state: 'mystery', at: '2026-12-13T12:00:00Z' },
  { id: 'a-future', text: 'Future timestamp ask', state: 'open', at: '2026-12-16T12:00:30Z' },
];
const EXPECTED_ORDER = [
  'a-old', 'q-ageh', 'a-long', 'a-mid', 'a-new', 'a-future', 'a-undated-missing', 'a-undated-bad',
];

test('every open ask appears exactly once, oldest first, ages at the pinned read time', () => {
  const { lane } = buildAsksLane(FIXTURE, { now: NOW });
  assert.deepEqual(lane.map((e) => e.id), EXPECTED_ORDER);
  const byId = Object.fromEntries(lane.map((e) => [e.id, e]));
  assert.equal(byId['a-old'].age_s, 6 * 24 * 3600);
  assert.equal(byId['a-old'].age_label, '6d');
  assert.equal(byId['a-old'].at, '2026-12-10T12:00:00.000Z');
  assert.equal(byId['q-ageh'].age_s, 72 * 3600);
  assert.equal(byId['q-ageh'].at, '2026-12-13T12:00:00.000Z'); // derived: now - age_h
  assert.equal(byId['a-long'].age_s, 2 * 24 * 3600);
  assert.equal(byId['a-mid'].age_s, 3600);
  assert.equal(byId['a-new'].age_s, 60);
  assert.equal(byId['a-future'].age_s, 0); // clock skew reads fresh, never negative (hud rule)
  assert.equal(byId['a-future'].age_label, 'now');
  assert.equal(byId['a-future'].undated, false);
  // the duplicate id kept the first occurrence only
  assert.equal(lane.filter((e) => e.id === 'a-old').length, 1);
  assert.ok(!JSON.stringify(lane).includes('DUPLICATE'));
});

test('no output text exceeds 80 chars and planted long/private strings never appear in full', () => {
  const { lane } = buildAsksLane(FIXTURE, { now: NOW });
  for (const e of lane) {
    assert.ok(e.preview.length <= MAX_TEXT_CHARS, `${e.id} preview ${e.preview.length} chars`);
    assert.ok((e.owner ?? '').length <= MAX_TEXT_CHARS, `${e.id} owner over cap`);
  }
  const long = lane.find((e) => e.id === 'a-long');
  assert.ok(!long.preview.includes(LONG_TEXT), 'full planted text emitted');
  assert.notEqual(long.preview, LONG_TEXT);
  // the clean head survives the cut (first 79 chars); what must never survive is the full
  // original text or any private span inside it (checked below)
  for (const plant of ['@example.com', '10.1.2.3', 'FOO_API_KEY', 'sk-abcdefghijk', '$ 42', 'C:\\secret', '/home/tester']) {
    assert.ok(!long.preview.includes(plant), `private span leaked: ${plant}`);
  }
  assert.ok(long.preview.endsWith('…'), 'truncated preview carries the ellipsis inside the cap');
  assert.equal(long.preview.length, MAX_TEXT_CHARS);
});

test('redactAskText scrubs each private shape, truncation cuts at 80 with the ellipsis inside', () => {
  assert.equal(MAX_TEXT_CHARS, 80);
  assert.equal(redactAskText('clean ask text'), 'clean ask text');
  assert.equal(redactAskText('mail person@example.com now'), 'mail [redacted] now');
  for (const [raw, gone] of [
    ['host 10.1.2.3 down', '10.1.2.3'],
    ['key FOO_API_KEY set', 'FOO_API_KEY'],
    ['tok sk-abcdefghijk', 'sk-abcdefghijk'],
    ['cost $ 42 total', '$ 42'],
    ['path C:\\secret\\x', 'C:\\secret\\x'],
    ['path /home/tester/x', '/home/tester/x'],
  ]) {
    assert.ok(!redactAskText(raw).includes(gone), gone);
  }
  assert.equal(redactAskText(null), '');
  assert.equal(redactAskText(42), '');
  const exact80 = 'y'.repeat(80);
  assert.equal(truncateAskText(exact80), exact80);
  const over = truncateAskText('y'.repeat(81));
  assert.equal(over.length, 80);
  assert.ok(over.endsWith('…'));
  assert.ok(!over.includes('y'.repeat(81)));
  assert.equal(truncateAskText('short'), 'short');
  // redaction happens before the cut, so a private span past the cut cannot leak by slicing
  const tail = truncateAskText(`${'z'.repeat(90)} person@example.com`);
  assert.ok(!tail.includes('@'));
});

test('the summary reconciles with the fixture counts exactly', () => {
  const { summary } = buildAsksLane(FIXTURE, { now: NOW });
  assert.deepEqual(summary, {
    asks_in: 13,
    open_count: 8,
    answered_count: 2,
    closed_count: 1,
    unknown_state_count: 1,
    duplicates_dropped: 1,
    malformed_skipped: 0,
    undated_count: 2,
    oldest_age_s: 6 * 24 * 3600,
    oldest_age_label: '6d',
    oldest_id: 'a-old',
    answered_today_count: 1,
  });
  assert.equal(
    summary.asks_in,
    summary.open_count + summary.answered_count + summary.closed_count
      + summary.unknown_state_count + summary.duplicates_dropped,
  );
});

test('missing or unparseable timestamps count as undated, never age 0, never thrown on', () => {
  const { lane, summary } = buildAsksLane(FIXTURE, { now: NOW });
  const byId = Object.fromEntries(lane.map((e) => [e.id, e]));
  for (const id of ['a-undated-missing', 'a-undated-bad']) {
    assert.equal(byId[id].undated, true, id);
    assert.equal(byId[id].age_s, null, id);
    assert.equal(byId[id].age_label, 'unknown', id);
    assert.equal(byId[id].at, null, id);
  }
  assert.equal(summary.undated_count, 2);
  // undated entries sort last, in input order
  assert.deepEqual(lane.slice(-2).map((e) => e.id), ['a-undated-missing', 'a-undated-bad']);
});

test('state and owner read the shape that carries them; missing state reads open', () => {
  const { lane } = buildAsksLane(FIXTURE, { now: NOW });
  const byId = Object.fromEntries(lane.map((e) => [e.id, e]));
  assert.equal(byId['a-mid'].state, 'open');
  assert.equal(byId['a-mid'].raw_state, 'todo');
  assert.equal(byId['a-mid'].owner, 'seat-9'); // assignee is the quest shape's owner word
  assert.equal(byId['a-new'].raw_state, 'claimed');
  assert.equal(byId['a-new'].owner, null); // no owner on the record -> null, never invented
  assert.equal(byId['a-old'].owner, 'owner-a');

  const bare = buildAsksLane(
    [{ id: 'b1', text: 'no state no owner', at: '2026-12-16T11:00:00Z' }, { id: 'b2', text: 'empty owner', owner: '', at: '2026-12-16T11:30:00Z' }],
    { now: NOW },
  );
  assert.deepEqual(bare.lane.map((e) => e.id), ['b1', 'b2']);
  assert.equal(bare.lane[0].raw_state, null);
  assert.equal(bare.lane[0].owner, null);
  assert.equal(bare.lane[1].owner, null);
  // no answered timestamp anywhere in this shape -> answered-today is absent (null), never 0
  assert.equal(bare.summary.answered_today_count, null);
});

test('answered-today counts the pinned UTC date only, and only where the shape carries it', () => {
  const carried = buildAsksLane(
    [
      { id: 't1', state: 'answered', answered_at: '2026-12-16T00:00:00Z' },
      { id: 't2', state: 'answered', answered_at: '2026-12-15T23:59:59Z' },
      { id: 't3', state: 'answered', answered_at: 'bogus' },
    ],
    { now: NOW },
  );
  assert.equal(carried.summary.answered_today_count, 1);
  assert.equal(carried.summary.answered_count, 3);
  const unparseableOnly = buildAsksLane([{ id: 'u1', state: 'answered', answered_at: 'bogus' }], { now: NOW });
  assert.equal(unparseableOnly.summary.answered_today_count, 0); // carried, but none parseable today
});

test('the real snapshot lane reconciles with an independent oracle over its quests', () => {
  const { lane, summary, source } = buildAsksLane(snap, { now: snap.at });
  const openStatuses = new Set(['todo', 'claimed', 'blocked']);
  const oracleOpen = snap.quests.filter((q) => openStatuses.has(q.status));
  const oracleUndated = oracleOpen.filter((q) => typeof q.age_h !== 'number' || !Number.isFinite(q.age_h)).length;
  const oracleOldest = oracleOpen.reduce(
    (best, q) => (q.age_h > best.age_h ? q : best),
    { age_h: -1, id: null },
  );
  assert.equal(summary.asks_in, snap.quests.length);
  assert.equal(summary.open_count, oracleOpen.length);
  assert.equal(summary.undated_count, oracleUndated);
  assert.equal(summary.answered_today_count, null); // the cut carries no answered_at
  assert.equal(summary.oldest_id, oracleOldest.id);
  assert.equal(summary.oldest_age_s, Math.round(oracleOldest.age_h * 3600));
  assert.equal(summary.oldest_age_label, '12d'); // 297.9h floored by hud's whole-unit rule
  assert.equal(lane.length, oracleOpen.length);
  assert.equal(new Set(lane.map((e) => e.id)).size, lane.length); // exactly once each
  for (let i = 1; i < lane.length; i += 1) {
    assert.ok(lane[i - 1].age_s >= lane[i].age_s, `lane not oldest-first at ${i}`);
  }
  for (const e of lane) assert.ok(e.preview.length <= MAX_TEXT_CHARS);
  assert.equal(source.name, snap.sources.quests.name);
  assert.equal(source.at, snap.sources.quests.at);
  // a snapshot feeds its own pinned now when none is given
  assert.equal(buildAsksLane(snap).summary.oldest_age_s, summary.oldest_age_s);
});

test('a bad or missing pinned now makes ages unknown, never invented, and never throws', () => {
  const asks = [
    { id: 'n1', text: 'timestamped', at: '2026-12-16T11:00:00Z' },
    { id: 'n2', text: 'aged by hours', age_h: 3 },
    { id: 'n3', text: 'undated' },
  ];
  const { lane, summary } = buildAsksLane(asks, { now: 'bogus' });
  const byId = Object.fromEntries(lane.map((e) => [e.id, e]));
  assert.equal(byId.n1.undated, false);
  assert.equal(byId.n1.age_s, null);
  assert.equal(byId.n1.age_label, 'unknown');
  assert.equal(byId.n2.age_s, 3 * 3600); // age_h is the record's own reading, clock-free
  assert.equal(byId.n3.undated, true);
  assert.equal(summary.oldest_id, 'n2');
  assert.equal(buildAsksLane(asks).summary.oldest_id, 'n2'); // no now at all: same rule
});

test('numeric timestamps read as epoch ms; a negative age_h is bad data and reads undated', () => {
  const { lane } = buildAsksLane(
    [
      { id: 'm1', text: 'epoch ms', at: Date.parse('2026-12-16T10:00:00Z') },
      { id: 'm2', text: 'negative age', age_h: -5 },
    ],
    { now: NOW },
  );
  const byId = Object.fromEntries(lane.map((e) => [e.id, e]));
  assert.equal(byId.m1.age_s, 2 * 3600);
  assert.equal(byId.m1.at_source, 'carried');
  assert.equal(byId.m2.age_s, null); // never aged 0 on bad data
  assert.equal(byId.m2.undated, true);
  assert.equal(byId.m2.at_source, null);
});

test('malformed top-level inputs read as an empty lane, never thrown on', () => {
  for (const input of [null, undefined, 42, 'asks', {}, { asks: 'nope' }, { quests: null }, [null, 42, 'text']]) {
    const { lane, summary } = buildAsksLane(input, { now: NOW });
    assert.deepEqual(lane, []);
    assert.equal(summary.asks_in, 0);
    assert.equal(summary.open_count, 0);
    assert.equal(summary.oldest_age_s, null);
    assert.equal(summary.oldest_id, null);
    assert.equal(summary.answered_today_count, null);
  }
});

test('the input is never mutated', () => {
  const before = JSON.stringify(FIXTURE);
  const snapBefore = JSON.stringify(snap.quests);
  buildAsksLane(FIXTURE, { now: NOW });
  buildAsksLane(snap, { now: snap.at });
  assert.equal(JSON.stringify(FIXTURE), before);
  assert.equal(JSON.stringify(snap.quests), snapBefore);
});

test('lane entries carry exactly the documented fields, preview from the shape text word', () => {
  const { lane } = buildAsksLane(FIXTURE, { now: NOW });
  assert.deepEqual(
    Object.keys(lane[0]).sort(),
    ['age_label', 'age_s', 'at', 'at_source', 'id', 'owner', 'preview', 'raw_state', 'state', 'undated'],
  );
  const byId = Object.fromEntries(lane.map((e) => [e.id, e]));
  assert.equal(byId['a-mid'].preview, 'Quest-shaped title field'); // title word
  assert.equal(byId['a-old'].preview, 'Please bump the board lane'); // text word
  assert.equal(byId['a-old'].state, 'open');
  assert.equal(byId['a-old'].at_source, 'carried'); // the record's own timestamp
  assert.equal(byId['q-ageh'].at_source, 'age_h'); // derived from age_h at the pinned now
  assert.equal(byId['a-undated-bad'].at_source, null);
});

test('huge numeric stamps never throw: out-of-Date-range reads as unparseable', () => {
  const asks = [
    { id: 'h1', text: 'huge at', at: 1e308 },
    { id: 'h2', text: 'huge age', age_h: 1e308 },
    { id: 'h3', text: 'huge answered', state: 'answered', answered_at: 1e308 },
    { id: 'h4', text: 'normal', at: '2026-12-16T11:00:00Z' },
  ];
  const { lane, summary } = buildAsksLane(asks, { now: NOW });
  const byId = Object.fromEntries(lane.map((e) => [e.id, e]));
  assert.equal(byId.h1.undated, true);
  assert.equal(byId.h2.undated, true);
  assert.equal(summary.answered_today_count, 0); // carried but unparseable
  assert.equal(buildAsksLane(asks, { now: 1e308 }).summary.open_count, 3); // bogus now, no throw
  assert.equal(buildAsksLane(asks, { now: 1e308 }).summary.answered_today_count, null);
});

test('a closed-then-open duplicate id does not swallow the open ask', () => {
  const { lane, summary } = buildAsksLane(
    [
      { id: 'x1', text: 'closed first', state: 'closed' },
      { id: 'x1', text: 'open second', state: 'open', at: '2026-12-16T11:00:00Z' },
      { id: 'x1', text: 'open again', state: 'open', at: '2026-12-16T10:00:00Z' },
    ],
    { now: NOW },
  );
  assert.deepEqual(lane.map((e) => e.preview), ['open second']); // first open wins, once
  assert.equal(summary.closed_count, 1);
  assert.equal(summary.open_count, 1);
  assert.equal(summary.duplicates_dropped, 1);
});

test('id-less records each appear (no identity to dedupe by)', () => {
  const { lane, summary } = buildAsksLane(
    [
      { text: 'no id one', at: '2026-12-16T11:00:00Z' },
      { text: 'no id one', at: '2026-12-16T11:00:00Z' },
    ],
    { now: NOW },
  );
  assert.equal(lane.length, 2);
  assert.equal(lane[0].id, null);
  assert.equal(summary.duplicates_dropped, 0);
});

test('answered-today counts answered asks only; a closed_at is not an answer', () => {
  const { summary } = buildAsksLane(
    [
      { id: 'o1', state: 'open', at: '2026-12-16T11:00:00Z', answered_at: '2026-12-16T06:00:00Z' },
      { id: 'c1', state: 'closed', closed_at: '2026-12-16T06:00:00Z' },
    ],
    { now: NOW },
  );
  assert.equal(summary.answered_count, 0);
  assert.equal(summary.answered_today_count, 0); // answered_at carried, but no answered ask today
  const closedAtOnly = buildAsksLane([{ id: 'c2', state: 'closed', closed_at: '2026-12-16T06:00:00Z' }], { now: NOW });
  assert.equal(closedAtOnly.summary.answered_today_count, null); // shape carries no answered stamp
});

test('under a bad clock, durations order oldest-first before timestamp-only asks', () => {
  const { lane } = buildAsksLane(
    [
      { id: 'explicit-2020', text: 'old stamp', at: '2020-01-01T00:00:00Z' },
      { id: 'ageh-1h', text: 'one hour old', age_h: 1 },
      { id: 'ageh-9h', text: 'nine hours old', age_h: 9 },
      { id: 'undated', text: 'no stamp' },
    ],
    { now: 'bogus' },
  );
  assert.deepEqual(lane.map((e) => e.id), ['ageh-9h', 'ageh-1h', 'explicit-2020', 'undated']);
});

test('a non-string owner word reads as absent, never coerced garbage', () => {
  const { lane } = buildAsksLane(
    [
      { id: 'w1', text: 'object owner', owner: { name: 'x' }, at: '2026-12-16T11:00:00Z' },
      { id: 'w2', text: 'array owner', owner: ['x'], at: '2026-12-16T11:30:00Z' },
    ],
    { now: NOW },
  );
  assert.equal(lane[0].owner, null);
  assert.equal(lane[1].owner, null);
});

test('redaction also catches cloud key ids, phones and localhost mail; truncation keeps surrogates whole', () => {
  for (const [raw, gone] of [
    ['key AKIAIOSFODNN7EXAMPLE here', 'AKIAIOSFODNN7EXAMPLE'],
    ['call 555-123-4567 now', '555-123-4567'],
    ['mail person@localhost please', 'person@localhost'],
  ]) {
    assert.ok(!redactAskText(raw).includes(gone), gone);
  }
  const cut = truncateAskText('\u{1F600}'.repeat(100));
  assert.equal(cut, '\u{1F600}'.repeat(79) + '…');
  assert.equal([...cut].length, 80);
});

test('malformed entries are counted, and asks_in counts object records only', () => {
  const { lane, summary } = buildAsksLane(
    [null, { id: 'ok1', text: 'fine', at: '2026-12-16T11:00:00Z' }, 42, 'text'],
    { now: NOW },
  );
  assert.equal(lane.length, 1);
  assert.equal(summary.asks_in, 1);
  assert.equal(summary.malformed_skipped, 3);
  assert.equal(summary.asks_in + summary.malformed_skipped, 4);
});

// PHONE-REVIEW fix (row t_261216075230646b5c): a blank state word is absent, not present — it
// must never mask the real word carried on the next key, or a closed ask leaks into the open
// lane (state '' + status 'done' bucketed open, closed_count 0).
test('a blank state never masks the real status word: state "" with status "done" reads closed', () => {
  const { lane, summary } = buildAsksLane(
    [
      { id: 'blank-done', text: 'Blank state, done status', state: '', status: 'done', at: '2026-12-10T12:00:00Z' },
      { id: 'blank-todo', text: 'Blank state, todo status', state: '', status: 'todo', at: '2026-12-16T11:00:00Z' },
      { id: 'blank-only', text: 'Blank state and no other word', state: '' },
    ],
    { now: NOW },
  );
  assert.equal(lane.length, 2); // the done ask is closed, not in the open lane
  assert.equal(lane[0].id, 'blank-todo');
  assert.equal(lane[0].raw_state, 'todo'); // the real word is read, not the blank in front of it
  assert.equal(lane[1].id, 'blank-only');
  assert.equal(lane[1].raw_state, null); // DECIDED unchanged: a blank state alone still reads open
  assert.equal(summary.closed_count, 1);
  assert.equal(summary.open_count, 2);
  assert.equal(summary.asks_in, 3);
});

test('a blank timestamp word never masks the carried one: at "" falls through to created_at', () => {
  const { lane } = buildAsksLane(
    [{ id: 'blank-at', text: 'Blank at word', at: '', created_at: '2026-12-16T11:00:00Z' }],
    { now: NOW },
  );
  assert.equal(lane.length, 1);
  assert.equal(lane[0].at_source, 'carried');
  assert.equal(lane[0].undated, false);
  assert.equal(lane[0].age_s, 3600);
});
