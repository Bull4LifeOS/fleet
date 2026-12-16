// The seat-card piece (world_lab/pieces/seat-card): a pure per-unit detail card over the landed
// feed shapes. Real snapshot at module top (the repo convention). The oracles here restate the
// rules independently: values copied from the snapshot records, provenance from
// snapshot.sources per collection, quest join by assignee, age labels by the hud rule.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import {
  CARD_FIELDS, NO_READER_YET, NO_READER_YET_FIELDS, seatCard, seatCards, renderSeatCardText,
} from '../pieces/seat-card/seat-card.mjs';

const snap = JSON.parse(readFileSync(new URL('../data/snapshot/world.json', import.meta.url), 'utf8'));

// The hud age rule restated as an independent oracle (never rounds up; bad input 'unknown').
const plainAge = (iso, nowIso) => {
  if (iso == null || iso === '') return 'unknown';
  const t = Date.parse(iso);
  if (Number.isNaN(t)) return 'unknown';
  const now = nowIso instanceof Date ? nowIso.getTime()
    : typeof nowIso === 'number' ? nowIso : Date.parse(nowIso);
  if (Number.isNaN(now)) return 'unknown';
  const diffMs = now - t;
  if (diffMs < 1000) return 'now';
  const s = Math.floor(diffMs / 1000);
  if (s < 60) return `${s}s`;
  const m = Math.floor(s / 60);
  if (m < 60) return `${m}m`;
  const h = Math.floor(m / 60);
  if (h < 24) return `${h}h`;
  return `${Math.floor(h / 24)}d`;
};

const UNIT_FIELDS = ['id', 'region', 'kind', 'harness', 'machine', 'alive', 'model', 'rating',
  'score', 'full_power', 'row_now', 'why', 'held', 'fail_rate', 'done_7d', 'subagents', 'stealth', 'free'];
const QUEST_FIELDS = ['id', 'title', 'status', 'region', 'lane', 'difficulty', 'age_h'];

// Small synthetic shapes with the contract fields; override the deciding fields per test.
const unit = (over = {}) => ({
  id: 'u1', region: 'R4', kind: 'free_seat', harness: 'opencode', machine: 'desktop',
  alive: 'working', model: 'm-test', rating: 7, score: 6.5, full_power: true,
  row_now: 'on it', why: 'w', held: '1/2', fail_rate: 0.1, done_7d: 3,
  subagents: true, stealth: false, free: true, ...over,
});
const quest = (over = {}) => ({
  id: 'q1', region: 'R8', title: 't', status: 'claimed', lane: 'free', assignee: 'u1',
  difficulty: 3, age_h: 2, ...over,
});
const snapOf = (units, quests = [], sources) => ({
  schema: 'b4l-world/1', at: '2026-12-15T20:00:00Z',
  sources: sources ?? {
    units: { name: 'agent table', at: '2026-12-15T19:00:00Z' },
    quests: { name: 'board (open rows)', at: '2026-12-15T19:30:00Z' },
  },
  units, quests,
});

test('every snapshot unit is carded with each carried field, its source and its age', () => {
  const before = JSON.stringify(snap);
  assert.equal(snap.units.length, 77, 'snapshot premise: 77 units, cut 2026-12-15');
  const uSrc = snap.sources.units;
  const cards = seatCards(snap, snap.at);
  assert.equal(cards.length, snap.units.length);
  for (const [i, u] of snap.units.entries()) {
    const card = cards[i];
    assert.equal(card.found, true, u.id);
    assert.equal(card.id, u.id);
    assert.deepEqual(Object.keys(card.fields).sort(), [...CARD_FIELDS].sort(), `${u.id}: all 21 fields present`);
    for (const f of UNIT_FIELDS) {
      const e = card.fields[f];
      assert.deepEqual(e.value, u[f] ?? null, `${u.id}.${f} value as recorded`);
      assert.equal(e.source, uSrc.name, `${u.id}.${f} source`);
      assert.equal(e.at, uSrc.at, `${u.id}.${f} at`);
      assert.equal(e.age, plainAge(uSrc.at, snap.at), `${u.id}.${f} age`);
      assert.equal(card[f], e.value, `${u.id}.${f} flat mirror equals the entry value`);
    }
  }
  assert.equal(JSON.stringify(snap), before, 'carding never mutates the snapshot');
});

test('quest join equals the quests whose assignee is the unit, snapshot order, copied summaries', () => {
  const qSrc = snap.sources.quests;
  let joinedTotal = 0;
  for (const u of snap.units) {
    const card = seatCard(snap, u.id, snap.at);
    const plain = snap.quests.filter((q) => q.assignee === u.id);
    joinedTotal += plain.length;
    assert.deepEqual(card.fields.quest.value.map((q) => q.id), plain.map((q) => q.id), `${u.id} quest ids`);
    for (const [j, q] of plain.entries()) {
      const got = card.fields.quest.value[j];
      for (const f of QUEST_FIELDS) assert.deepEqual(got[f], q[f] ?? null, `${u.id} quest ${q.id}.${f}`);
      assert.deepEqual(Object.keys(got).sort(), [...QUEST_FIELDS].sort(), 'summary carries no invented fields');
    }
    assert.equal(card.fields.quest.source, qSrc.name, `${u.id} quest source is the quests collection`);
    assert.equal(card.fields.quest.at, qSrc.at);
    assert.equal(card.fields.quest.age, plainAge(qSrc.at, snap.at));
    assert.equal(card.quest, card.fields.quest.value, 'flat quest mirror is the joined list');
  }
  const assigned = snap.quests.filter((q) => q.assignee).length;
  assert.equal(joinedTotal, assigned, 'every assigned quest joins exactly one card');
  assert.equal(assigned, 57, 'snapshot premise: 57 of 100 quests carry an assignee');
});

test('no reader yet exactly sessions and child_sessions on every card, and the shape lacks them', () => {
  // The shape itself: no session-shaped key in any unit or quest record to read from.
  const unitKeys = new Set(snap.units.flatMap((u) => Object.keys(u)));
  const questKeys = new Set(snap.quests.flatMap((q) => Object.keys(q)));
  for (const name of NO_READER_YET_FIELDS) {
    assert.equal(unitKeys.has(name), false, `${name} absent from every unit record`);
    assert.equal(questKeys.has(name), false, `${name} absent from every quest record`);
  }
  for (const f of UNIT_FIELDS) assert.ok(unitKeys.has(f), `${f} is carried by the unit shape`);
  let total = 0;
  for (const card of seatCards(snap, snap.at)) {
    const unread = CARD_FIELDS.filter((f) => card.fields[f].value === NO_READER_YET);
    assert.deepEqual(unread, [...NO_READER_YET_FIELDS], `${card.id}: exactly the two unread fields`);
    assert.deepEqual(card.noReaderYet, [...NO_READER_YET_FIELDS]);
    assert.equal(card.noReaderYetCount, 2);
    total += unread.length;
    for (const f of NO_READER_YET_FIELDS) {
      assert.deepEqual(card.fields[f], { value: NO_READER_YET, source: null, at: null, age: null }, `${card.id}.${f}`);
    }
  }
  assert.equal(total, 2 * snap.units.length, 'no-reader-yet total equals 2 per card over all 77 units');
});

test('recorded nulls (rating, full_power) stay null and are not no reader yet', () => {
  const runner = snap.units.find((u) => u.rating === null && u.full_power === null);
  assert.ok(runner, 'snapshot premise: a unit with null rating and null full_power exists');
  const card = seatCard(snap, runner.id, snap.at);
  assert.equal(card.fields.rating.value, null);
  assert.equal(card.fields.full_power.value, null);
  assert.equal(card.fields.rating.source, snap.sources.units.name, 'a recorded null still names its source');
  assert.equal(card.noReaderYetCount, 2, 'recorded nulls never join the unread count');
  const c2 = seatCard(snapOf([unit({ rating: null, full_power: null })]), 'u1');
  assert.equal(c2.fields.rating.value, null);
  assert.equal(c2.fields.full_power.value, null);
  assert.deepEqual(c2.noReaderYet, ['sessions', 'child_sessions']);
});

test('unknown unit id yields an explicit empty card with no other unit data', () => {
  const card = seatCard(snap, 'no-such-unit-zzz', snap.at);
  assert.equal(card.found, false);
  assert.equal(card.id, 'no-such-unit-zzz');
  assert.equal(card.fields.id.value, 'no-such-unit-zzz');
  for (const f of UNIT_FIELDS) {
    if (f === 'id') continue;
    assert.equal(card.fields[f].value, null, `${f} empty on the unknown card`);
  }
  assert.deepEqual(card.fields.quest.value, [], 'quest join is empty, not borrowed');
  assert.equal(card.fields.sessions.value, NO_READER_YET);
  assert.equal(card.fields.child_sessions.value, NO_READER_YET);
  assert.equal(card.noReaderYetCount, 2);
  assert.equal(card.sources.units.name, snap.sources.units.name, 'collection provenance still named');
  for (const u of snap.units) {
    assert.notDeepEqual(card, seatCard(snap, u.id, snap.at), `empty card is not ${u.id}'s card`);
  }
  const blank = seatCard(snap, '', snap.at);
  assert.equal(blank.found, false);
  assert.equal(blank.id, '');
  assert.equal(seatCard(snapOf([]), 'u1').found, false, 'no units at all still yields the empty card');
});

test('pure function: same input twice gives the same card and later input mutation changes nothing', () => {
  const s = snapOf([unit()], [quest()]);
  const a = seatCard(s, 'u1', '2026-12-15T20:00:00Z');
  const b = seatCard(s, 'u1', '2026-12-15T20:00:00Z');
  assert.deepEqual(a, b, 'same input, same card');
  assert.notEqual(a, b, 'each call builds a fresh card object');
  const frozenImage = JSON.stringify(a);
  // Mutate every input the card was built from; the built card must not move.
  s.units[0].rating = 999;
  s.units[0].model = 'mutated-model';
  s.quests[0].title = 'mutated-title';
  s.quests.push(quest({ id: 'q2' }));
  s.sources.units.name = 'mutated-source';
  assert.equal(JSON.stringify(a), frozenImage, 'post-build input mutation changes nothing');
});

test('the built card is deeply frozen', () => {
  const card = seatCard(snapOf([unit()], [quest()]), 'u1');
  assert.ok(Object.isFrozen(card));
  assert.ok(Object.isFrozen(card.fields));
  assert.ok(Object.isFrozen(card.noReaderYet));
  assert.ok(Object.isFrozen(card.sources));
  assert.ok(Object.isFrozen(card.sources.units));
  assert.ok(Object.isFrozen(card.fields.alive));
  assert.ok(Object.isFrozen(card.fields.quest.value));
  assert.ok(Object.isFrozen(card.fields.quest.value[0]));
  assert.throws(() => { card.alive = 'waiting'; }, TypeError, 'flat mirror is frozen with the card');
  assert.throws(() => { card.fields.alive.value = 'waiting'; }, TypeError, 'entries are frozen');
});

test('batch seatCards follows snapshot order and matches seatCard per unit', () => {
  const cards = seatCards(snap, snap.at);
  assert.deepEqual(cards.map((c) => c.id), snap.units.map((u) => u.id));
  assert.ok(Object.isFrozen(cards));
  for (const u of snap.units) {
    assert.deepEqual(cards.find((c) => c.id === u.id), seatCard(snap, u.id, snap.at), u.id);
  }
  assert.deepEqual(seatCards(snapOf([])), [], 'empty input gives an empty batch');
});

test('refusals: non-string id and malformed snapshot or collections throw TypeError', () => {
  for (const bad of [42, null, undefined, {}, [], true]) {
    assert.throws(() => seatCard(snap, bad), TypeError, `id ${String(bad)}`);
  }
  for (const bad of [null, undefined, 42, 'snap', []]) {
    assert.throws(() => seatCard(bad, 'u1'), TypeError, `snapshot ${String(bad)}`);
  }
  assert.throws(() => seatCard({ units: 'nope' }, 'u1'), TypeError, 'units present but not an array');
  assert.throws(() => seatCard({ units: [], quests: 'nope' }, 'u1'), TypeError, 'quests present but not an array');
  assert.throws(() => seatCards({ units: 'nope' }), TypeError);
  assert.throws(() => renderSeatCardText(null), TypeError);
  assert.throws(() => renderSeatCardText({}), TypeError);
});

test('missing collections and missing sources read empty and unknown, never invented', () => {
  const noQ = snapOf([unit()], []);
  delete noQ.quests;
  const c1 = seatCard(noQ, 'u1');
  assert.deepEqual(c1.fields.quest.value, [], 'a missing quests collection joins to empty');
  assert.equal(c1.fields.quest.source, 'board (open rows)', 'named quests source kept as given');
  const bare = { units: [unit({ id: 'u9' })] };
  const c2 = seatCard(bare, 'u9');
  assert.equal(c2.found, true);
  assert.equal(c2.fields.alive.source, 'unknown', 'no named source reads unknown, never invented');
  assert.equal(c2.fields.alive.at, null);
  assert.equal(c2.fields.alive.age, 'unknown');
  assert.equal(c2.fields.quest.source, 'unknown');
  const empty = seatCard({}, 'u1');
  assert.equal(empty.found, false, 'a snapshot with no units collection yields the empty card');
  assert.equal(empty.fields.alive.source, 'unknown');
});

test('a unit record missing keys reads null values, still reader-backed', () => {
  const sparse = unit();
  delete sparse.rating;
  delete sparse.full_power;
  delete sparse.why;
  const card = seatCard(snapOf([sparse]), 'u1');
  for (const f of ['rating', 'full_power', 'why']) {
    assert.equal(card.fields[f].value, null, `${f} absent in this record reads null`);
    assert.equal(card.fields[f].source, 'agent table', `${f} still carries the units source`);
    assert.notEqual(card.fields[f].value, NO_READER_YET);
  }
  assert.equal(card.noReaderYetCount, 2);
});

test('age labels come from the collection source time against the reference clock', () => {
  const at = (iso) => ({ units: { name: 'agent table', at: iso }, quests: { name: 'board (open rows)', at: iso } });
  const now = '2026-12-15T20:00:00Z';
  assert.equal(seatCard(snapOf([unit()], [], at(now)), 'u1', now).fields.alive.age, 'now');
  assert.equal(seatCard(snapOf([unit()], [], at('2026-12-15T18:00:00Z')), 'u1', now).fields.alive.age, '2h');
  assert.equal(seatCard(snapOf([unit()], [], at('2026-12-13T20:00:00Z')), 'u1', now).fields.alive.age, '2d');
  assert.equal(seatCard(snapOf([unit()], [], at('')), 'u1', now).fields.alive.age, 'unknown');
  assert.equal(seatCard(snapOf([unit()], [], at('junk')), 'u1', now).fields.alive.age, 'unknown');
  assert.equal(seatCard(snapOf([unit()], [], at(now)), 'u1', 'junk').fields.alive.age, 'unknown', 'a bad reference clock never guesses');
  // Default reference clock is the snapshot's own at.
  assert.equal(seatCard(snapOf([unit()], [], at('2026-12-15T20:00:00Z')), 'u1').fields.alive.age, 'now');
  // The quest entry ages from the quests source, not the units source.
  const mixed = snapOf([unit()], [quest()], {
    units: { name: 'agent table', at: '2026-12-15T19:00:00Z' },
    quests: { name: 'board (open rows)', at: '2026-12-15T18:00:00Z' },
  });
  const c = seatCard(mixed, 'u1', now);
  assert.equal(c.fields.alive.age, '1h');
  assert.equal(c.fields.quest.age, '2h');
});

test('text form shows every field, two no reader yet lines and source tails', () => {
  const card = seatCard(snap, snap.units[0].id, snap.at);
  const text = renderSeatCardText(card);
  const lines = text.split('\n');
  assert.equal(lines.length, CARD_FIELDS.length + 1, 'header plus one line per field');
  assert.ok(lines[0].includes(snap.units[0].id), 'header names the unit');
  for (const f of CARD_FIELDS) {
    assert.ok(lines.some((l) => l.startsWith(`${f}:`)), `${f} line present`);
  }
  assert.equal(lines.filter((l) => l.includes(NO_READER_YET)).length, 2, 'exactly two unread lines');
  assert.ok(lines.some((l) => l === 'sessions: no reader yet'));
  assert.ok(lines.some((l) => l === 'child_sessions: no reader yet'));
  assert.ok(lines.some((l) => l.startsWith('alive:') && l.includes(`[src ${snap.sources.units.name},`)), 'alive carries its source tail');
  assert.ok(lines.some((l) => l.startsWith('quest:') && l.includes(`[src ${snap.sources.quests.name},`)), 'quest carries the quests source tail');
  const emptyText = renderSeatCardText(seatCard(snap, 'no-such-unit-zzz', snap.at));
  assert.ok(emptyText.split('\n')[0].includes('no-such-unit-zzz'));
  assert.match(emptyText.split('\n')[0], /unknown|empty/, 'empty card header says so explicitly');
});

test('exported constants pin the 21-field universe and the marker', () => {
  assert.equal(NO_READER_YET, 'no reader yet');
  assert.deepEqual([...NO_READER_YET_FIELDS], ['sessions', 'child_sessions']);
  assert.equal(CARD_FIELDS.length, 21);
  assert.equal(new Set(CARD_FIELDS).size, CARD_FIELDS.length, 'field names are unique');
  for (const f of [...UNIT_FIELDS, 'quest', ...NO_READER_YET_FIELDS]) {
    assert.ok(CARD_FIELDS.includes(f), `${f} in the universe`);
  }
  assert.ok(Object.isFrozen(CARD_FIELDS));
  assert.ok(Object.isFrozen(NO_READER_YET_FIELDS));
});

test('duplicate unit ids: the first record wins, as in a plain find', () => {
  const s = snapOf([unit({ model: 'first-model' }), unit({ model: 'second-model' })]);
  const card = seatCard(s, 'u1');
  assert.equal(card.fields.model.value, 'first-model');
  assert.equal(card.model, 'first-model');
});

test('edge readings: marker-valued strings, non-string source times and duplicate batches stay honest', () => {
  // A recorded string that happens to read 'no reader yet' is a recorded value, not an unread
  // field: it keeps its source tail in the text form and never joins the unread count.
  const c1 = seatCard(snapOf([unit({ why: 'no reader yet' })]), 'u1');
  assert.equal(c1.fields.why.value, 'no reader yet');
  assert.equal(c1.fields.why.source, 'agent table');
  assert.equal(c1.noReaderYetCount, 2);
  const text = renderSeatCardText(c1);
  assert.ok(
    text.split('\n').some((l) => l.startsWith('why:') && l.includes('[src agent table,')),
    'marker-valued why keeps its source tail');
  assert.equal(
    text.split('\n').filter((l) => l === 'sessions: no reader yet' || l === 'child_sessions: no reader yet').length,
    2, 'only the two unread fields print bare');
  // A non-string source time reads unknown and retains no caller reference to mutate later.
  const evilAt = { toString: () => '2026-01-01T00:00:00Z' };
  const s2 = snapOf([unit()], [], {
    units: { name: 'agent table', at: evilAt },
    quests: { name: 'board (open rows)', at: '2026-12-15T19:30:00Z' },
  });
  const c2 = seatCard(s2, 'u1', '2026-12-15T20:00:00Z');
  assert.equal(c2.fields.alive.at, null);
  assert.equal(c2.fields.alive.age, 'unknown');
  evilAt.toString = () => 'changed';
  assert.equal(c2.fields.alive.at, null, 'no retained reference to the caller object');
  // Duplicate ids: every batch card equals the single lookup (first record wins).
  const s3 = snapOf([unit({ model: 'first-model' }), unit({ model: 'second-model' })]);
  const batch = seatCards(s3);
  assert.equal(batch.length, 2);
  assert.deepEqual(batch[0], seatCard(s3, 'u1'));
  assert.deepEqual(batch[1], seatCard(s3, 'u1'), 'batch card for the duplicate reads the first record');
  assert.equal(batch[1].model, 'first-model');
});

test('malformed records in the collections are skipped, never crashed on', () => {
  const s = snapOf([null, 42, 'x', {}, unit({ id: 'ok' })], [null, quest({ id: 'qk', assignee: 'ok' }), quest({ id: 'q-other', assignee: 'someone-else' })]);
  const card = seatCard(s, 'ok');
  assert.equal(card.found, true);
  assert.deepEqual(card.fields.quest.value.map((q) => q.id), ['qk'], 'only this unit quests join; null quest skipped');
  assert.deepEqual(seatCards(s).map((c) => c.id), ['ok'], 'batch skips records with no string id');
});

// PHONE-REVIEW fix (row t_26121608122874fcab): a source whose name is missing, empty or non-string used
// to read at:null and age:'unknown' wholesale, discarding a valid string `at`. The name and the time are
// read independently: the name reads 'unknown' (never invented), the string timestamp is carried, and
// the age is computed from it.
test('a source with no valid name still carries its string timestamp and ages from it', () => {
  const now = '2026-12-15T20:00:00Z';
  const anonymous = {
    units: { at: '2026-12-15T19:00:00Z' },
    quests: { name: '', at: '2026-12-15T18:00:00Z' },
  };
  const card = seatCard(snapOf([unit()], [quest()], anonymous), 'u1', now);
  assert.equal(card.sources.units.name, 'unknown', 'a missing name reads unknown, never invented');
  assert.equal(card.sources.units.at, '2026-12-15T19:00:00Z', 'the units timestamp survives the missing name');
  assert.equal(card.sources.units.age, '1h', 'the age is computed from the carried timestamp');
  assert.equal(card.sources.quests.name, 'unknown', 'an empty-string name reads unknown too');
  assert.equal(card.sources.quests.at, '2026-12-15T18:00:00Z');
  assert.equal(card.sources.quests.age, '2h');
  // Every field of the collection carries the timestamp and its computed age, not null/'unknown'.
  for (const f of UNIT_FIELDS) {
    assert.equal(card.fields[f].source, 'unknown', `${f} names no source`);
    assert.equal(card.fields[f].at, '2026-12-15T19:00:00Z', `${f} carries the units timestamp`);
    assert.equal(card.fields[f].age, '1h', `${f} ages from the units timestamp`);
  }
  assert.equal(card.fields.quest.source, 'unknown');
  assert.equal(card.fields.quest.at, '2026-12-15T18:00:00Z');
  assert.equal(card.fields.quest.age, '2h');
  // A non-string name falls the same way; a non-string timestamp still reads null.
  const numeric = seatCard(snapOf([unit()], [], {
    units: { name: 42, at: '2026-12-15T19:00:00Z' },
    quests: { name: 'board (open rows)', at: 42 },
  }), 'u1', now);
  assert.equal(numeric.sources.units.name, 'unknown');
  assert.equal(numeric.sources.units.at, '2026-12-15T19:00:00Z');
  assert.equal(numeric.sources.units.age, '1h');
  assert.equal(numeric.sources.quests.at, null, 'a non-string timestamp still reads null');
  assert.equal(numeric.sources.quests.age, 'unknown');
  // An empty-string timestamp is still a string: carried, aged unknown (no time in it).
  const emptyAt = seatCard(snapOf([unit()], [], { units: { name: '', at: '' }, quests: { name: '', at: '' } }), 'u1', now);
  assert.equal(emptyAt.sources.units.name, 'unknown');
  assert.equal(emptyAt.sources.units.at, '');
  assert.equal(emptyAt.sources.units.age, 'unknown');
  // The text form tails the unnamed source with its real age.
  const text = renderSeatCardText(card);
  assert.ok(text.includes('[src unknown, 1h old]'), 'unnamed units source keeps its computed age in text');
  assert.ok(text.includes('[src unknown, 2h old]'), 'unnamed quests source keeps its computed age in text');
});
