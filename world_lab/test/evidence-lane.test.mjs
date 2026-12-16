// The evidence-lane piece (world_lab/pieces/evidence-lane): per-row timelines of board-note-shaped
// evidence events (SEEN/READY/LANDED/FIX/RED), first-try lands, READY->FIX->READY fix rounds (K05),
// still-open FIXes, undated events counted separately, and per-region/per-piece rollups that
// reconcile with the per-row counts. Rules and DECIDED choices in pieces/evidence-lane/README.md.
// The real snapshot is loaded at module top, the repo's test convention; it carries no notes, so
// planted events are laid over its real quest ids/regions for one test.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { REGION_IDS } from '../src/feed/contract.js';
import { EVENT_KINDS, kindOf, parseEventTime, evidenceData } from '../pieces/evidence-lane/evidence-lane.mjs';

const snap = JSON.parse(readFileSync(new URL('../data/snapshot/world.json', import.meta.url), 'utf8'));

const T = Date.parse('2026-12-15T00:00:00.000Z');
const H = 60 * 60 * 1000;
const at = (h) => new Date(T + h * H).toISOString();
const E = (row, kind, when, over = {}) => ({ row, kind, at: when, ...over });
const byRow = (got) => Object.fromEntries(got.rows.map((r) => [r.row, r]));

test('groups planted events per row in timestamp order and counts first-try lands exactly', () => {
  const got = evidenceData([
    E('a', 'LANDED', at(3)), // input order is scrambled on purpose: sorting is the lane's job
    E('b', 'READY', at(1)),
    E('a', 'SEEN', at(0.5)),
    E('d', 'READY', at(1)),
    E('a', 'READY', at(1)),
    E('b', 'FIX', at(2)),
    E('b', 'READY', at(2.5)),
    E('b', 'LANDED', at(3)),
    E('c', 'SEEN', at(1)),
  ]);
  const rows = byRow(got);
  assert.deepEqual(rows.a.timeline.map((x) => x.kind), ['SEEN', 'READY', 'LANDED'], 'row a timeline is in timestamp order');
  assert.deepEqual(rows.a.timeline.map((x) => x.atMs), [T + 0.5 * H, T + H, T + 3 * H]);
  assert.equal(rows.a.firstTryLand, true, 'READY never followed by FIX before LANDED is a first-try land');
  assert.equal(rows.a.firstTryLands, 1);
  assert.equal(rows.a.lane, 'first-try-land');
  assert.equal(rows.a.firstReadyAtMs, T + H);
  assert.equal(rows.a.landedAtMs, T + 3 * H);
  assert.equal(rows.a.timeToLandMs, 2 * H, 'time-to-land is LANDED minus the qualifying READY');
  assert.equal(rows.b.firstTryLand, false, 'a FIX between READY and LANDED is not first-try');
  assert.equal(rows.b.lane, 'fixed-land');
  assert.equal(rows.c.lane, 'no-ready');
  assert.equal(rows.c.timeToLandMs, null);
  assert.equal(rows.d.lane, 'ready-no-land');
  assert.equal(got.totals.firstTryLands, 1);
  assert.equal(got.totals.rows, 4);
  assert.deepEqual(got.rows.map((r) => r.row), ['a', 'b', 'c', 'd'], 'rows are sorted by row id');
});

test('planted READY and LANDED events over the real snapshot quests land first-try per region', () => {
  const events = [];
  for (const q of [...snap.quests].reverse()) {
    events.push(E(q.id, 'READY', at(1), { region: q.region }));
    events.push(E(q.id, 'LANDED', at(2), { region: q.region }));
  }
  const got = evidenceData(events);
  assert.equal(snap.quests.length, 100, 'snapshot fixture sanity');
  assert.equal(got.totals.eventsIn, 200);
  assert.equal(got.totals.rows, 100);
  assert.equal(got.totals.firstTryLands, 100, 'every snapshot quest lands first-try on the planted pair');
  for (const rid of REGION_IDS) {
    const plain = snap.quests.filter((q) => q.region === rid).length;
    const bucket = got.regions.find((r) => r.id === rid);
    assert.equal(bucket.rows, plain, `${rid} rollup rows equal the plain snapshot count`);
    assert.equal(bucket.firstTryLands, plain, `${rid} rollup first-try lands`);
    assert.equal(bucket.events, plain * 2, `${rid} rollup events`);
  }
  assert.ok(got.rows.every((r) => r.timeToLandMs === H), 'every planted land took exactly one hour');
});

test('READY-FIX-READY counts as one fix round and a FIX with no following READY is still-open', () => {
  const got = evidenceData([
    E('r1', 'READY', at(1)), E('r1', 'FIX', at(2)), E('r1', 'FIX', at(3)),
    E('r1', 'READY', at(4)), E('r1', 'LANDED', at(5)),
    E('r2', 'READY', at(1)), E('r2', 'FIX', at(2)),
    E('r3', 'READY', at(1)), E('r3', 'FIX', at(2)), E('r3', 'READY', at(3)),
  ]);
  const rows = byRow(got);
  assert.equal(rows.r1.fixRounds, 1, 'two FIX notes in one interval are one round (K05 shape)');
  assert.equal(rows.r1.fixCount, 2, 'fixCount counts notes, fixRounds counts closed intervals');
  assert.equal(rows.r1.lane, 'fixed-land');
  assert.equal(rows.r1.timeToLandMs, H, 'measured from the READY that closed the round');
  assert.equal(rows.r2.fixRounds, 0, 'an unclosed FIX is not a round yet');
  assert.equal(rows.r2.stillOpen, true);
  assert.equal(rows.r2.lane, 'still-open');
  assert.equal(rows.r3.fixRounds, 1);
  assert.equal(rows.r3.lane, 'ready-no-land', 'the closing READY is still waiting to land');
  assert.equal(got.totals.fixRounds, 2);
  assert.equal(got.totals.stillOpenRows, 1);
});

test('undated events are counted separately and excluded from ordering and time-to-land', () => {
  const got = evidenceData([
    E('u1', 'READY', at(1)),
    { row: 'u1', kind: 'FIX' }, // undated FIX must not open a round or block the land
    E('u1', 'LANDED', at(3)),
    { row: 'u2', note: 'READY br abc1234' }, // undated-only row
    { row: 'u3', note: 'READY br abc1234', at: '' },
    E('u3', 'LANDED', at(2)), // dated LANDED never saw the undated READY
    { row: 'u4', kind: 'SEEN', at: 'missing-source' },
    { row: 'u4', kind: 'SEEN', at: 'not-a-time' },
  ]);
  const rows = byRow(got);
  assert.equal(rows.u1.firstTryLand, true, 'the undated FIX is invisible to the state machine');
  assert.equal(rows.u1.undatedCount, 1);
  assert.equal(rows.u1.datedCount, 2);
  assert.equal(rows.u1.fixCount, 1, 'kind counts include undated notes of that kind');
  assert.deepEqual(rows.u1.timeline.map((x) => x.kind), ['READY', 'LANDED'], 'undated events never enter the timeline');
  assert.equal(rows.u1.timeToLandMs, 2 * H);
  assert.equal(rows.u2.lane, 'undated-only');
  assert.equal(rows.u2.timeline.length, 0);
  assert.equal(rows.u2.firstReadyAtMs, null, 'an undated READY has no readable time');
  assert.equal(rows.u3.lane, 'landed-no-ready', 'dated machine sees a LANDED with no dated READY before it');
  assert.equal(rows.u3.timeToLandMs, null, 'undated events are never aged into a duration');
  assert.equal(rows.u4.undatedCount, 2, "'missing-source' and unparseable spellings are undated, not epoch 0");
  assert.equal(got.totals.undatedEvents, 5);
  assert.equal(got.totals.datedEvents, 3);
  assert.equal(got.totals.eventsIn, got.totals.malformedEvents + got.totals.unknownKindEvents + got.totals.undatedEvents + got.totals.datedEvents);
});

test('per-region and per-piece rollups reconcile with the per-row counts', () => {
  const got = evidenceData([
    E('a', 'READY', at(1), { region: 'R1', piece: 'quests' }),
    E('a', 'LANDED', at(2), { region: 'R1', piece: 'quests' }),
    E('b', 'READY', at(1), { region: 'R1', piece: 'replay' }),
    E('b', 'FIX', at(2), { region: 'R1', piece: 'replay' }),
    E('c', 'SEEN', at(1), { region: 'R8', piece: 'quests' }),
    { row: 'c', kind: 'READY', region: 'R8', piece: 'quests' },
    E('d', 'READY', at(1), { region: 'R99' }),
    E('e', 'FIX', at(1)),
    null,
    E('', 'READY', at(1)),
    E('a', 'WAT', at(1), { region: 'R1', piece: 'quests' }),
    { row: 'z', note: 'hello there', at: at(1) },
    { row: 'f', region: 'R8', piece: 'replay', note: 'READY br abc1234' },
  ]);
  assert.equal(got.totals.eventsIn, 13);
  assert.equal(got.totals.malformedEvents, 2);
  assert.equal(got.totals.unknownKindEvents, 2);
  assert.equal(got.totals.undatedEvents, 2);
  assert.equal(got.totals.datedEvents, 7);
  assert.equal(got.totals.rows, 6, 'rows a,b,c,d,e,f (z has only an unknown-kind note)');
  const sum = (list, f) => list.reduce((n, x) => n + f(x), 0);
  for (const field of ['rows', 'events', 'datedEvents', 'undatedEvents', 'firstTryLands', 'fixedLands', 'fixRounds', 'stillOpenRows', 'orphanFixes']) {
    assert.equal(sum(got.regions, (r) => r[field]), sum(got.rows, (r) => ({ rows: 1, events: r.events, datedEvents: r.datedCount, undatedEvents: r.undatedCount, firstTryLands: r.firstTryLands, fixedLands: r.fixedLands, fixRounds: r.fixRounds, stillOpenRows: r.stillOpen ? 1 : 0, orphanFixes: r.orphanFixes })[field]), `regions sum for ${field}`);
    assert.equal(sum(got.pieces, (r) => r[field]), sum(got.rows, (r) => ({ rows: 1, events: r.events, datedEvents: r.datedCount, undatedEvents: r.undatedCount, firstTryLands: r.firstTryLands, fixedLands: r.fixedLands, fixRounds: r.fixRounds, stillOpenRows: r.stillOpen ? 1 : 0, orphanFixes: r.orphanFixes })[field]), `pieces sum for ${field}`);
  }
  assert.equal(sum(got.rows, (r) => r.events), got.totals.datedEvents + got.totals.undatedEvents, 'sum of lanes = total events classified');
  const lanes = got.rows.reduce((acc, r) => ((acc[r.lane] = (acc[r.lane] ?? 0) + 1), acc), {});
  assert.equal(Object.values(lanes).reduce((n, x) => n + x, 0), got.totals.rows, 'lanes partition the rows exactly once');
  const region = (id) => got.regions.find((r) => r.id === id);
  assert.equal(region('R1').rows, 2);
  assert.equal(region('R1').firstTryLands, 1);
  assert.equal(region('R1').stillOpenRows, 1);
  assert.equal(region('R8').rows, 2);
  assert.equal(region('R99').rows, 1, 'a carried unknown region keeps its own bucket, never coerced');
  assert.equal(region('unmapped').rows, 1, "row e carries no region and reads 'unmapped'");
  assert.deepEqual(got.regions.slice(0, REGION_IDS.length).map((r) => r.id), [...REGION_IDS], 'contract regions first, in contract order');
  assert.equal(got.regions.length, REGION_IDS.length + 2, 'plus R99 and unmapped');
  const piece = (id) => got.pieces.find((p) => p.id === id);
  assert.equal(piece('quests').rows, 2);
  assert.equal(piece('replay').rows, 2);
  assert.equal(piece('unknown').rows, 2);
  assert.equal(got.totals.firstTryLands, 1);
  assert.equal(got.totals.stillOpenRows, 1);
  assert.equal(got.totals.orphanFixes, 1);
});

test('kindOf reads board-note shapes and rejects FIXED and lowercase kinds', () => {
  assert.deepEqual([...EVENT_KINDS], ['SEEN', 'READY', 'LANDED', 'FIX', 'RED']);
  const cases = [
    [{ kind: 'FIX', note: 'READY br abc' }, 'FIX', 'explicit kind wins over note text'],
    [{ kind: 'WAT', note: 'READY br abc' }, null, 'an unknown explicit kind never falls through to the note'],
    [{ type: 'LANDED' }, 'LANDED', 'type is the fallback explicit field'],
    [{ note: 'READY br abc1234' }, 'READY'],
    [{ note: 'READY: br abc1234' }, 'READY', 'colon form (ready_note.py)'],
    [{ note: 'READY:br abc1234' }, 'READY', 'colon-attached form counts (ready_note.py startswith)'],
    [{ note: 'FIX:tests failed' }, 'FIX', 'colon-attached FIX counts'],
    [{ note: 'SEEN:x' }, 'SEEN', 'colon-attached SEEN counts'],
    [{ note: 'READY:: double' }, 'READY', 'a KIND: prefix counts however many colons follow (startswith)'],
    [{ note: 'RED:hot' }, 'RED', 'colon-attached RED counts the same way'],
    [{ kind: 'READY:' }, null, 'a phone-review fix pin: an explicit kind must be an exact member, colon included'],
    [{ kind: 'READY::' }, null, 'an explicit kind with two trailing colons is not a member either'],
    [{ kind: 'READY: ' }, null, 'the colon survives trimming, so the stripped-for member is still not one'],
    [{ type: 'READY:' }, null, 'the type field reads the same way as kind'],
    [{ kind: 'READY :' }, null, 'a colon before trailing space is no member either'],
    [{ note: 'LANDED br abc1234' }, 'LANDED'],
    [{ note: 'SEEN: evidence here' }, 'SEEN'],
    [{ note: 'SEEN evidence here' }, 'SEEN'],
    [{ note: 'FIX: tests failed' }, 'FIX'],
    [{ note: 'FIX tests failed' }, 'FIX'],
    [{ note: 'FIX' }, 'FIX', 'bare FIX is a FIX (land_gate.py)'],
    [{ note: '\tREADY\tbr abc1234' }, 'READY', 'tab-separated counts'],
    [{ note: '\ufeffREADY br abc1234' }, 'READY', 'a leading BOM is ignored'],
    [{ note: 'RED now' }, 'RED'],
    [{ note: 'FIXED it already' }, null, 'FIXED is not FIX (land_gate.py:58-59)'],
    [{ note: 'ready br abc1234' }, null, 'kinds are exact uppercase'],
    [{ note: 'READYX br abc1234' }, null],
    [{ note: 'hello there' }, null],
    [{ note: '' }, null],
    [{ note: 'hello', text: 'READY br abc1234' }, null, 'note wins over text when present'],
    [{ text: 'FIX fell over' }, 'FIX', 'text is the fallback note field'],
    [{}, null],
    [null, null],
    [42, null],
    ['READY br abc1234', null, 'a bare string event carries no explicit kind field'],
  ];
  for (const [input, want, why] of cases) assert.equal(kindOf(input), want, why ?? JSON.stringify(input));
});

test('an explicit kind carrying a trailing colon reads unknown-kind and lands nothing', () => {
  // PHONE-REVIEW fix (row t_261216073238e6009e). The landed line was
  // `if (k.endsWith(':')) k = k.slice(0, -1);` in kindOf's explicit-kind branch: it stripped one
  // trailing colon, so `{kind: 'READY:'}` counted as a ready event and could produce a first-try
  // land. An explicit kind must be an exact EVENT_KINDS member after trimming; an unknown explicit
  // kind reads null, never falls through to the note text, and never becomes a READY.
  for (const [input, field] of [[{ kind: 'READY:' }, 'kind'], [{ type: 'READY:' }, 'type']]) {
    assert.equal(kindOf(input), null, `an explicit ${field} carrying a colon is unknown-kind`);
  }
  const got = evidenceData([
    { row: 'k1', kind: 'READY:', at: at(1) }, // the defect: a colon-attached explicit READY
    { row: 'k1', kind: 'READY:', at: at(2) },
    E('k1', 'LANDED', at(3)),
    E('k2', 'READY', at(1)), // the control: a clean explicit kind still reads
    E('k2', 'LANDED', at(2)),
  ]);
  assert.equal(got.totals.eventsIn, 5);
  assert.equal(got.totals.unknownKindEvents, 2, 'both READY: events are unknown-kind, not ready events');
  assert.equal(got.totals.datedEvents, 3);
  assert.equal(got.totals.eventsIn, got.totals.malformedEvents + got.totals.unknownKindEvents + got.totals.undatedEvents + got.totals.datedEvents);
  const rows = byRow(got);
  assert.equal(rows.k1.readyCount, 0, 'the READY: event never enters the ready count');
  assert.equal(rows.k1.landedNoReady, 1, 'its LANDED lands-no-ready, not first-try');
  assert.equal(rows.k1.firstTryLands, 0);
  assert.equal(rows.k1.firstTryLand, false);
  assert.equal(rows.k1.lane, 'landed-no-ready');
  assert.equal(rows.k2.firstTryLand, true, 'the control row still lands first-try');
  assert.equal(got.totals.firstTryLands, 1, 'only the clean control row lands');
  // the note-text colon rule is a different branch and is untouched by the fix
  assert.equal(kindOf({ note: 'READY: br abc1234' }), 'READY', 'a note prefix still counts (ready_note.py)');
  assert.equal(kindOf({ note: 'READY:: double' }), 'READY', 'a KIND: prefix counts however many colons follow');
  assert.equal(kindOf({ note: 'FIXED it' }), null, 'FIXED is still not FIX');
});

test('parseEventTime reads ISO, epoch seconds, epoch ms and Dates, and returns null for undated spellings', () => {
  assert.equal(parseEventTime('2026-12-15T00:00:00.000Z'), T, 'ISO string (the contract spelling)');
  assert.equal(parseEventTime(T), T, 'epoch ms number (the JS spelling)');
  assert.equal(parseEventTime(T / 1000), T, 'epoch seconds number (the board spelling)');
  assert.equal(parseEventTime(String(T / 1000)), T, 'numeric string follows the same magnitude rule');
  assert.equal(parseEventTime(new Date(T)), T, 'a Date reads as ms');
  assert.equal(parseEventTime({ at: at(2) }), T + 2 * H, 'event objects read their at field');
  assert.equal(parseEventTime({ at: at(2), ts: at(5) }), T + 2 * H, 'the first present time field wins');
  assert.equal(parseEventTime({ t: T + H }), T + H, 'events.py t field');
  assert.equal(parseEventTime({ created_at: T / 1000 }), T, 'created_at in epoch seconds');
  for (const bad of ['', 'missing-source', 'not-a-time', null, undefined, NaN, Infinity, true, {}, []]) {
    assert.equal(parseEventTime(bad), null, `undated spelling ${JSON.stringify(bad)} reads null, never 0`);
  }
  assert.equal(parseEventTime({}), null);
  assert.equal(parseEventTime({ at: '' }), null);
  assert.equal(parseEventTime({ at: 'missing-source', ts: at(1) }), null, 'first present field decides, even when it is a hole');
});

test('duplicate READY and multiple FIX notes in one interval are one attempt and one round', () => {
  const got = evidenceData([
    E('dup', 'READY', at(1)), E('dup', 'READY', at(2)),
    E('dup', 'FIX', at(3)), E('dup', 'FIX', at(4)),
    E('dup', 'READY', at(5)), E('dup', 'READY', at(6)),
    E('dup', 'LANDED', at(7)),
  ]);
  const [row] = got.rows;
  assert.equal(row.readyCount, 4);
  assert.equal(row.fixCount, 2);
  assert.equal(row.fixRounds, 1, 'READY READY FIX FIX READY READY LAND = one fix round');
  assert.equal(row.firstReadyAtMs, T + H);
  assert.equal(row.timeToLandMs, H, 'measured from the newest READY before the land (t6 -> t7)');
  assert.equal(row.lane, 'fixed-land');
});

test('a LANDED with no READY is landed-no-ready, and a LANDED under an open FIX does not land', () => {
  const got = evidenceData([
    E('n1', 'LANDED', at(1)),
    E('n2', 'READY', at(1)), E('n2', 'FIX', at(2)), E('n2', 'LANDED', at(3)),
    E('n2', 'READY', at(4)), E('n2', 'LANDED', at(5)),
  ]);
  const rows = byRow(got);
  assert.equal(rows.n1.landedNoReady, 1);
  assert.equal(rows.n1.firstTryLand, false);
  assert.equal(rows.n1.timeToLandMs, null);
  assert.equal(rows.n1.lane, 'landed-no-ready');
  assert.equal(rows.n2.landedWithOpenFix, 1, 'K05: the FIX voided that READY, so this LANDED lands nothing');
  assert.equal(rows.n2.landedCount, 2);
  assert.equal(rows.n2.fixRounds, 1, 'the next READY closed the round');
  assert.equal(rows.n2.fixedLands, 1);
  assert.equal(rows.n2.firstTryLands, 0);
  assert.equal(rows.n2.timeToLandMs, H, 't4 READY -> t5 LANDED');
  assert.equal(rows.n2.lane, 'fixed-land');
});

test('equal timestamps are ordered by input index, so READY then LANDED at one ms lands with zero time-to-land', () => {
  const got = evidenceData([
    E('e1', 'READY', at(1)), E('e1', 'LANDED', at(1)),
    E('e2', 'LANDED', at(1)), E('e2', 'READY', at(1)),
  ]);
  const rows = byRow(got);
  assert.equal(rows.e1.firstTryLand, true);
  assert.equal(rows.e1.timeToLandMs, 0, 'same-ms READY->LANDED is a valid zero duration');
  assert.equal(rows.e2.firstTryLand, false, 'input order decides ties: LANDED came first here');
  assert.equal(rows.e2.landedNoReady, 1);
  assert.equal(rows.e2.lane, 'ready-no-land');
});

test('FIX before any READY is an orphan fix and does not block a later first-try land', () => {
  const got = evidenceData([
    E('o1', 'FIX', at(1)), E('o1', 'READY', at(2)), E('o1', 'LANDED', at(3)),
    E('o2', 'FIX', at(1)),
    E('o3', 'READY', at(1)), E('o3', 'FIX', at(1)), // same-ms tie, READY first by index
    E('o3', 'READY', at(2)), E('o3', 'LANDED', at(3)),
  ]);
  const rows = byRow(got);
  assert.equal(rows.o1.orphanFixes, 1);
  assert.equal(rows.o1.firstTryLand, true, 'land_gate ignores FIXes before the first READY');
  assert.equal(rows.o1.fixRounds, 0);
  assert.equal(rows.o2.lane, 'fix-no-ready');
  assert.equal(rows.o2.orphanFixes, 1);
  assert.equal(rows.o3.fixRounds, 1, 'same-ms READY then FIX (index order) opens a round');
  assert.equal(rows.o3.lane, 'fixed-land');
  assert.equal(got.totals.orphanFixes, 2);
});

test('board-shaped rows carrying notes arrays flatten with row region and piece inherited', () => {
  const wrapper = {
    id: 't-board-1', region: 'R8', piece: 'evidence-lane',
    notes: [
      { by: 'someone', note: 'SEEN: checked', text: 'SEEN: checked', at: at(0) },
      { note: 'READY br abc1234', at: at(1) },
      { text: 'FIX: broken', at: at(2) },
      'READY br def5678', // bare string note: undated, inherits the row
    ],
  };
  const got = evidenceData([wrapper, { row: 't-board-2', events: [{ kind: 'READY', at: at(1) }, { kind: 'LANDED', at: at(3) }] }]);
  const rows = byRow(got);
  assert.equal(got.totals.eventsIn, 6, 'wrappers themselves are not events, their notes are');
  assert.equal(rows['t-board-1'].region, 'R8', 'region inherited from the wrapper');
  assert.equal(rows['t-board-1'].piece, 'evidence-lane');
  assert.equal(rows['t-board-1'].lane, 'still-open', 'dated READY -> FIX with no closing READY');
  assert.equal(rows['t-board-1'].undatedCount, 1, 'the bare string note is undated');
  assert.equal(rows['t-board-1'].readyCount, 2, 'kind counts include the undated READY note');
  assert.equal(rows['t-board-2'].lane, 'first-try-land');
  assert.equal(rows['t-board-2'].region, 'unmapped');
  const single = evidenceData(wrapper);
  assert.equal(single.totals.rows, 1, 'a lone wrapper object is accepted as a one-row input');
  assert.equal(single.rows[0].row, 't-board-1');
});

test('malformed and unknown-kind events are counted once each and never create a lane row', () => {
  const got = evidenceData([
    null, 42, 'flat string', {},
    { row: '' }, { row: 123, kind: 'READY', at: at(1) }, { kind: 'READY', at: at(1) },
    { row: 'ok', kind: 'NOPE', at: at(1) },
    { row: 'ghost', note: 'hello there', at: at(1) },
    { row: 'ok', note: 'FIXED it', at: at(2) },
    E('ok', 'READY', at(1)),
  ]);
  assert.equal(got.totals.eventsIn, 11);
  assert.equal(got.totals.malformedEvents, 7);
  assert.equal(got.totals.unknownKindEvents, 3);
  assert.equal(got.totals.datedEvents, 1);
  assert.equal(got.totals.undatedEvents, 0);
  assert.deepEqual(got.rows.map((r) => r.row), ['ok'], 'ghost/z rows with only unknown kinds never appear');
  assert.equal(got.rows[0].fixCount, 0, 'FIXED is not a FIX note');
  assert.equal(got.rows[0].readyCount, 1);
});

test('input is never mutated and shuffled input gives the same classification', () => {
  const events = [
    E('s1', 'READY', at(1), { region: 'R2', piece: 'quests' }),
    E('s1', 'FIX', at(2), { region: 'R2', piece: 'quests' }),
    E('s1', 'READY', at(3), { region: 'R2', piece: 'quests' }),
    E('s1', 'LANDED', at(4), { region: 'R2', piece: 'quests' }),
    E('s2', 'SEEN', at(1), { region: 'R2', piece: 'quests' }),
  ];
  const frozen = Object.freeze(events.map((e) => Object.freeze({ ...e })));
  const a = evidenceData(frozen); // any mutation of frozen input would throw here
  const b = evidenceData([...events].reverse());
  const stripTimeline = (got) => got.rows.map(({ timeline, ...rest }) => rest);
  assert.deepEqual(stripTimeline(b), stripTimeline(a), 'classification is input-order independent');
  assert.deepEqual(
    b.rows.map((r) => r.timeline.map(({ kind, atMs }) => [kind, atMs])),
    a.rows.map((r) => r.timeline.map(({ kind, atMs }) => [kind, atMs])),
    'timelines carry the same dated kinds in the same order',
  );
  assert.equal(a.totals.fixRounds, 1);
});

test('empty and malformed inputs give zeroed totals with all contract regions present', () => {
  for (const bad of [undefined, null, {}, 42, 'nope', [], { events: 'nope' }, { notes: 7 }]) {
    const got = evidenceData(bad);
    assert.deepEqual(got.rows, [], String(bad));
    assert.deepEqual(got.totals, {
      eventsIn: 0, malformedEvents: 0, unknownKindEvents: 0, undatedEvents: 0, datedEvents: 0,
      rows: 0, firstTryLands: 0, fixedLands: 0, fixRounds: 0, stillOpenRows: 0, orphanFixes: 0, landedNoReady: 0,
    }, String(bad));
    assert.deepEqual(got.regions.map((r) => r.id), [...REGION_IDS], 'all 10 contract regions seeded with zeros');
    assert.ok(got.regions.every((r) => r.rows === 0 && r.events === 0));
    assert.deepEqual(got.pieces, [], 'no carried piece means no piece bucket at all');
  }
});

test('SEEN and RED events are counted in the timeline without opening a fix round', () => {
  const got = evidenceData([
    E('v1', 'SEEN', at(0)), E('v1', 'READY', at(1)), E('v1', 'RED', at(2)),
    E('v1', 'SEEN', at(3)), E('v1', 'LANDED', at(4)),
    E('v2', 'RED', at(1)),
  ]);
  const rows = byRow(got);
  assert.equal(rows.v1.firstTryLand, true, 'RED between READY and LANDED does not void the READY');
  assert.equal(rows.v1.seenCount, 2);
  assert.equal(rows.v1.redCount, 1);
  assert.equal(rows.v1.fixRounds, 0);
  assert.deepEqual(rows.v1.timeline.map((x) => x.kind), ['SEEN', 'READY', 'RED', 'SEEN', 'LANDED']);
  assert.equal(rows.v2.lane, 'no-ready');
  assert.equal(rows.v2.redCount, 1);
});

test('post-land events start a new segment and do not revoke a first-try land', () => {
  const got = evidenceData([
    E('p1', 'READY', at(1)), E('p1', 'LANDED', at(2)), E('p1', 'READY', at(3)), E('p1', 'FIX', at(4)),
    E('p2', 'READY', at(1)), E('p2', 'LANDED', at(2)), E('p2', 'READY', at(3)), E('p2', 'LANDED', at(6)),
    E('p3', 'READY', at(1)), E('p3', 'LANDED', at(2)), E('p3', 'FIX', at(3)),
  ]);
  const rows = byRow(got);
  assert.equal(rows.p1.firstTryLands, 1, 'the historical first-try land stands');
  assert.equal(rows.p1.firstTryLand, true);
  assert.equal(rows.p1.lane, 'still-open', 'the lane names the final segment, not the history');
  assert.equal(rows.p2.firstTryLands, 2, 'each clean segment lands first-try');
  assert.equal(rows.p2.timeToLandMs, H, 'time-to-land comes from the first qualifying land (t1 -> t2)');
  assert.equal(rows.p2.lane, 'first-try-land');
  assert.equal(rows.p3.firstTryLands, 1);
  assert.equal(rows.p3.orphanFixes, 1, 'a FIX in the fresh segment, before any READY, is an orphan');
  assert.equal(rows.p3.lane, 'fix-no-ready');
});

test('conflicting region and piece labels keep the first carried value and an undated LANDED is excluded', () => {
  const got = evidenceData([
    E('conf', 'READY', at(1), { region: 'R1', piece: 'quests' }),
    E('conf', 'LANDED', at(2), { region: 'R8', piece: 'replay' }),
    E('u-land', 'READY', at(1)),
    { row: 'u-land', kind: 'LANDED' }, // undated LANDED: counted, never a land
  ]);
  const rows = byRow(got);
  assert.equal(rows.conf.region, 'R1', 'the first carried region wins; the row is counted once');
  assert.equal(rows.conf.piece, 'quests', 'the first carried piece wins');
  assert.equal(rows.conf.lane, 'first-try-land');
  assert.equal(got.regions.find((r) => r.id === 'R1').rows, 1, 'only conf sits in R1');
  assert.equal(got.regions.find((r) => r.id === 'R8').rows, 0, 'the conflicting later R8 label moves nothing');
  assert.equal(got.regions.find((r) => r.id === 'unmapped').rows, 1, 'u-land carries no region');
  assert.equal(rows['u-land'].landedCount, 1, 'kind counts include the undated LANDED note');
  assert.equal(rows['u-land'].landedAtMs, null, 'an undated LANDED lands nothing');
  assert.equal(rows['u-land'].firstTryLands, 0);
  assert.equal(rows['u-land'].lane, 'ready-no-land');
  assert.deepEqual(rows['u-land'].timeline.map((x) => x.kind), ['READY']);
});

test('a record with notes or events arrays is a wrapper: notes win and its own kind fields are ignored', () => {
  const both = evidenceData([{ id: 'both', notes: [{ kind: 'READY', at: at(1) }], events: [{ kind: 'LANDED', at: at(2) }] }]);
  assert.equal(both.totals.eventsIn, 1, 'only the notes array is read');
  assert.equal(both.rows[0].lane, 'ready-no-land');
  const mixed = evidenceData([{ id: 'mix', kind: 'LANDED', at: at(2), notes: [{ kind: 'READY', at: at(1) }] }]);
  assert.equal(mixed.totals.eventsIn, 1, 'the wrapper record itself is not also an event');
  assert.equal(mixed.rows[0].landedCount, 0, 'its own LANDED field is ignored in wrapper shape');
});
