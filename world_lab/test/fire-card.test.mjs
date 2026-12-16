// The fire-card piece (world_lab/pieces/fire-card): one fire expanded — source, age at a pinned read
// time, size class by age, owner-or-none — plus its journal history. Real snapshot at module top, the repo's
// test convention (test/fires.test.mjs). The journal fixture below is fake by design (DONE-WHEN 2): no real
// fire journal exists on disk, so history rules are proved on a hand-built fixture, never on an invented file.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { firesFrom } from '../src/feed/contract.js';
import { fireState } from '../pieces/fires/fires.mjs';
import {
  buildFireCard,
  buildFireCards,
  eventsForFire,
  normalizeJournal,
  sizeClassForAge,
} from '../pieces/fire-card/fire-card.mjs';

const snap = JSON.parse(readFileSync(new URL('../data/snapshot/world.json', import.meta.url), 'utf8'));
const T0 = Date.parse('2026-12-15T19:00:00Z');
const iso = (ms) => new Date(ms).toISOString();
const H = 3_600_000;

// A small synthetic snapshot with the sources block the provenance reads (same shape as the real cut).
function small(meters, quests = [], extras = {}) {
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
const meter = (id, region, level, extra = {}) => ({ id, region, level, value: 7, target: 'tgt', why: 'because', ...extra });
const quest = (id, region, title, status = 'todo', assignee = '') =>
  ({ id, region, title, status, lane: 'free', assignee, difficulty: 2, age_h: 1 });
const contractFire = (id, ref, extra = {}) =>
  ({ id, region: 'R1', source: 'meter', ref, level: 'RED', why: 'because', ...extra });

// Fake journal fixture, deliberately shuffled out of seq order on the way in.
const alphaJournal = () => ([
  { seq: 12, at: iso(T0 + 10 * 60_000), type: 'resized', fireId: 'meter:alpha_beta', size: 6 },
  { seq: 11, at: iso(T0 + 2 * 60_000), type: 'opened', fireId: 'meter:other_one' },
  { seq: 13, at: iso(T0 + 42 * 60_000), type: 'cleared', fireId: 'meter:alpha_beta' },
  { seq: 10, at: iso(T0), type: 'opened', fireId: 'meter:alpha_beta', level: 'RED' },
]);

test('card shows source, age at a pinned read time, size class and owner-or-none, each with provenance', () => {
  const s = small(
    [meter('alpha_beta', 'R1', 'RED')],
    [quest('q_claimed', 'R1', 'fix alpha_beta properly', 'claimed', 'seat_a')],
  );
  const readAt = T0 + 90 * 60_000; // 90 min after the journal opened the fire
  const card = buildFireCard(contractFire('meter:alpha_beta', 'alpha_beta'), {
    snapshot: s,
    journal: [{ seq: 1, at: iso(T0), type: 'opened', fireId: 'meter:alpha_beta' }],
    at: iso(readAt),
  });
  // source: kind/ref/collection from the contract fire, record joined from the snapshot, provenance aged.
  assert.equal(card.id, 'meter:alpha_beta');
  assert.equal(card.source.kind, 'meter');
  assert.equal(card.source.ref, 'alpha_beta');
  assert.equal(card.source.collection, 'meters');
  assert.equal(card.source.why, 'because');
  assert.deepEqual(card.source.record, { value: 7, level: 'RED', target: 'tgt' });
  assert.equal(card.source.name, 'vitals');
  assert.equal(card.source.at, iso(T0 - 5 * 60_000));
  assert.equal(card.source.age_ms, readAt - (T0 - 5 * 60_000));
  // age at the pinned read time, from the journal opened event.
  assert.equal(card.read_at, iso(readAt));
  assert.equal(card.age.basis, 'journal');
  assert.equal(card.age.opened_at, iso(T0));
  assert.equal(card.age.age_ms, 90 * 60_000);
  assert.equal(card.age.age_s, 5400);
  // size class by age: 90 min is past 1h, inside 6h.
  assert.equal(card.size_class, '<6h');
  // owner: the claimed naming row, with its own provenance source + age.
  assert.equal(card.owner.quest_id, 'q_claimed');
  assert.equal(card.owner.assignee, 'seat_a');
  assert.equal(card.owner.status, 'claimed');
  assert.equal(card.owner.name, 'board (open rows)');
  assert.equal(card.owner.at, iso(T0 - 60_000));
  assert.equal(card.owner.age_ms, readAt - (T0 - 60_000));
  // provenance block: each headline field's source name, reading time and age at the read time.
  assert.deepEqual(card.provenance.source, { name: 'vitals', at: iso(T0 - 5 * 60_000), age_ms: readAt - (T0 - 5 * 60_000) });
  assert.deepEqual(card.provenance.age, { name: 'journal', at: iso(T0), age_ms: 90 * 60_000 });
  assert.deepEqual(card.provenance.size_class, { name: 'age', at: iso(readAt), age_ms: 90 * 60_000 });
  assert.deepEqual(card.provenance.owner, { name: 'board (open rows)', at: iso(T0 - 60_000), age_ms: readAt - (T0 - 60_000) });
  assert.equal(card.row.quest_id, 'q_claimed');
  assert.equal(card.status, 'active');
  assert.equal(card.generation, 1);
});

test('owner is none when no claimed row names the fire, and a todo naming row still shows as the row', () => {
  const s = small(
    [meter('alpha_beta', 'R1', 'RED')],
    [quest('q_todo', 'R1', 'fix alpha_beta later', 'todo', '')],
  );
  const card = buildFireCard(contractFire('meter:alpha_beta', 'alpha_beta'), { snapshot: s, at: iso(T0) });
  assert.equal(card.owner, null, 'nobody claimed it: owner-or-none is none, not the region');
  assert.equal(card.row.quest_id, 'q_todo');
  assert.equal(card.row.assignee, null);
  assert.equal(card.row.status, 'todo');
});

test('owner requires a claimed row: an assignee string on a todo row does not claim it', () => {
  // Measured on the real snapshot 2026-12-16: 24 todo rows carry an assignee string, so assignee
  // presence alone cannot be the claimed rule — status is (the fires piece's claimed flag).
  const todoWithSeat = small(
    [meter('alpha_beta', 'R1', 'RED')],
    [quest('q_todo_seat', 'R1', 'fix alpha_beta someday', 'todo', 'seat_d')],
  );
  const todoCard = buildFireCard(contractFire('meter:alpha_beta', 'alpha_beta'), { snapshot: todoWithSeat, at: iso(T0) });
  assert.equal(todoCard.owner, null);
  assert.equal(todoCard.row.assignee, 'seat_d', 'the row still shows who the board pencilled in');
  assert.deepEqual(todoCard.provenance.owner, {
    name: 'board (open rows)', at: iso(T0 - 60_000), age_ms: 60_000,
  });

  const claimedNoSeat = small(
    [meter('alpha_beta', 'R1', 'RED')],
    [quest('q_claimed_empty', 'R1', 'fix alpha_beta now', 'claimed', '')],
  );
  const claimedCard = buildFireCard(contractFire('meter:alpha_beta', 'alpha_beta'), { snapshot: claimedNoSeat, at: iso(T0) });
  assert.equal(claimedCard.owner.quest_id, 'q_claimed_empty');
  assert.equal(claimedCard.owner.assignee, null);
});

test('a claimed naming row outranks a todo naming row as owner', () => {
  const s = small(
    [meter('alpha_beta', 'R1', 'RED')],
    [
      quest('q_todo', 'R1', 'fix alpha_beta', 'todo', ''),
      quest('q_claimed', 'R1', 'Fix ALPHA-BETA properly', 'claimed', 'seat_b'),
    ],
  );
  const card = buildFireCard(contractFire('meter:alpha_beta', 'alpha_beta'), { snapshot: s, at: iso(T0) });
  assert.equal(card.owner.quest_id, 'q_claimed');
  assert.equal(card.owner.assignee, 'seat_b');
});

test('size class boundaries at the 1h/6h/24h edges', () => {
  assert.equal(sizeClassForAge(0), '<1h');
  assert.equal(sizeClassForAge(H - 1), '<1h');
  assert.equal(sizeClassForAge(H), '<6h', 'exactly 1h is no longer <1h');
  assert.equal(sizeClassForAge(6 * H - 1), '<6h');
  assert.equal(sizeClassForAge(6 * H), '<24h', 'exactly 6h is no longer <6h');
  assert.equal(sizeClassForAge(24 * H - 1), '<24h');
  assert.equal(sizeClassForAge(24 * H), 'older', 'exactly 24h is older');
  assert.equal(sizeClassForAge(24 * H + 1), 'older');
  assert.equal(sizeClassForAge(-5_000), '<1h', 'a negative age clamps to zero, like sizeOf');
  assert.equal(sizeClassForAge(null), null, 'an unknown age has no invented class');
  assert.equal(sizeClassForAge(undefined), null);
  assert.equal(sizeClassForAge(Number.NaN), null);
});

test('history lists exactly the journal events for that fire id in seq order, and no other fire leaks in', () => {
  const s = small([meter('alpha_beta', 'R1', 'RED'), meter('other_one', 'R2', 'AMBER')]);
  const card = buildFireCard(contractFire('meter:alpha_beta', 'alpha_beta'), {
    snapshot: s, journal: alphaJournal(), at: iso(T0 + 3 * H),
  });
  assert.equal(card.history.status, 'ok');
  assert.equal(card.history.count, 3);
  assert.deepEqual(card.history.events.map((e) => e.seq), [10, 12, 13]);
  assert.deepEqual(card.history.events.map((e) => e.type), ['opened', 'resized', 'cleared']);
  assert.ok(card.history.events.every((e) => e.fireId === 'meter:alpha_beta'));
  assert.equal(card.history.events[0].at, iso(T0));
  assert.equal(card.history.events[0].atMs, T0);
  assert.equal(card.history.events[0].level, 'RED');
  assert.equal(card.history.events[1].size, 6);
  // The same fixture read for the other fire carries only its own event.
  assert.deepEqual(eventsForFire(alphaJournal(), 'meter:other_one').map((e) => e.seq), [11]);
});

test('a fire absent from the journal shows history no reader yet, with no invented timeline', () => {
  const s = small([meter('alpha_beta', 'R1', 'RED')]);
  const otherOnly = [{ seq: 1, at: iso(T0), type: 'opened', fireId: 'meter:someone_else' }];
  for (const journal of [otherOnly, [], undefined]) {
    const card = buildFireCard(contractFire('meter:alpha_beta', 'alpha_beta'), {
      snapshot: s, journal, at: iso(T0 + H),
    });
    assert.equal(card.history.status, 'no reader yet');
    assert.deepEqual(card.history.events, []);
    assert.equal(card.history.count, 0);
    assert.equal(card.age.opened_at, null, 'no journal opening, no invented birth');
    assert.equal(card.age.basis, 'unknown');
    assert.equal(card.age.age_ms, null);
    assert.equal(card.size_class, null, 'an unknown age gets no invented size class');
  }
});

test('normalizeJournal reads direct entries and replay-delta fires ops, sorted by seq', () => {
  const journal = [
    { schema: 'b4l-world/1', at: iso(T0 + 20 * 60_000), seq: 21, ops: [
      { op: 'upsert', coll: 'meters', id: 'alpha_beta', value: { level: 'GREEN' } },
      { op: 'upsert', coll: 'fires', id: 'meter:alpha_beta', value: { type: 'resized', size: 9 } },
    ] },
    { seq: 20, at: iso(T0), type: 'opened', fireId: 'meter:alpha_beta' },
  ];
  const events = normalizeJournal(journal);
  assert.deepEqual(events.map((e) => [e.seq, e.type]), [[20, 'opened'], [21, 'resized']]);
  assert.equal(events[1].fireId, 'meter:alpha_beta');
  assert.equal(events[1].size, 9);
  assert.equal(events[1].at, iso(T0 + 20 * 60_000));
});

test('normalizeJournal refuses a malformed entry instead of guessing at it', () => {
  assert.throws(() => normalizeJournal([{ at: iso(T0), type: 'opened', fireId: 'meter:x' }]), TypeError);
  assert.throws(() => normalizeJournal([{ seq: 1, at: 'not a time', type: 'opened', fireId: 'meter:x' }]), TypeError);
  assert.throws(() => normalizeJournal([{ seq: 1, at: iso(T0), type: 'exploded', fireId: 'meter:x' }]), TypeError);
  assert.throws(() => normalizeJournal([{ seq: 1, at: iso(T0), type: 'opened' }]), TypeError);
  assert.throws(() => normalizeJournal('a journal is an array'), TypeError);
  assert.throws(() => normalizeJournal([{ seq: 1.5, at: iso(T0), type: 'opened', fireId: 'meter:x' }]), TypeError);
  assert.throws(() => normalizeJournal([{ seq: -1, at: iso(T0), type: 'opened', fireId: 'meter:x' }]), TypeError);
  // A delta that cannot read as a replay delta refuses whole, even when none of its ops are fires.
  assert.throws(() => normalizeJournal([
    { schema: 'b4l-world/1', at: iso(T0), seq: 'soon', ops: [{ op: 'upsert', coll: 'meters', id: 'x', value: {} }] },
  ]), TypeError);
  assert.throws(() => eventsForFire([], ''), TypeError);
});

test('journal extras of the wrong type are dropped from events, never frozen into the caller object', () => {
  const sizeObj = { big: true };
  const journal = [{ seq: 1, at: iso(T0), type: 'resized', fireId: 'meter:x', size: sizeObj, level: 7 }];
  const events = normalizeJournal(journal);
  assert.equal(events.length, 1);
  assert.ok(!('size' in events[0] && typeof events[0].size === 'object'));
  assert.ok(!Object.hasOwn(events[0], 'level'));
  assert.equal(Object.isFrozen(sizeObj), false, 'the caller\'s object is not frozen by our card');
});

test('cleared ends the card as cleared with its final age, not the age at read time', () => {
  const s = small([meter('alpha_beta', 'R1', 'RED')]);
  const journal = [
    { seq: 1, at: iso(T0), type: 'opened', fireId: 'meter:alpha_beta' },
    { seq: 2, at: iso(T0 + 10 * 60_000), type: 'resized', fireId: 'meter:alpha_beta' },
    { seq: 3, at: iso(T0 + 42 * 60_000), type: 'cleared', fireId: 'meter:alpha_beta' },
  ];
  const card = buildFireCard(contractFire('meter:alpha_beta', 'alpha_beta'), {
    snapshot: s, journal, at: iso(T0 + 5 * H),
  });
  assert.equal(card.status, 'cleared');
  assert.equal(card.cleared_at, iso(T0 + 42 * 60_000));
  assert.equal(card.age.age_ms, 42 * 60_000, 'final age is cleared_at - opened_at');
  assert.equal(card.age.age_s, 2520);
  assert.equal(card.size_class, '<1h');
  assert.equal(card.generation, 1);
  assert.deepEqual(card.generations, [
    { generation: 1, opened_at: iso(T0), cleared_at: iso(T0 + 42 * 60_000), status: 'cleared', events: 3 },
  ]);
});

test('reopen after a clear starts a new card generation with its own age', () => {
  const s = small([meter('alpha_beta', 'R1', 'RED')]);
  const journal = [
    { seq: 1, at: iso(T0), type: 'opened', fireId: 'meter:alpha_beta' },
    { seq: 2, at: iso(T0 + 30 * 60_000), type: 'cleared', fireId: 'meter:alpha_beta' },
    { seq: 3, at: iso(T0 + 2 * H), type: 'opened', fireId: 'meter:alpha_beta' },
    { seq: 4, at: iso(T0 + 2 * H + 10 * 60_000), type: 'resized', fireId: 'meter:alpha_beta' },
  ];
  const card = buildFireCard(contractFire('meter:alpha_beta', 'alpha_beta'), {
    snapshot: s, journal, at: iso(T0 + 2 * H + 30 * 60_000),
  });
  assert.equal(card.generation, 2);
  assert.equal(card.status, 'active');
  assert.equal(card.cleared_at, null);
  assert.equal(card.age.opened_at, iso(T0 + 2 * H), 'age counts from the reopen, not the first birth');
  assert.equal(card.age.age_ms, 30 * 60_000);
  assert.equal(card.history.count, 4, 'history still lists every generation\'s events');
  assert.deepEqual(card.generations.map((g) => [g.generation, g.status, g.events]), [[1, 'cleared', 2], [2, 'active', 2]]);
  assert.equal(card.generations[0].cleared_at, iso(T0 + 30 * 60_000));
});

test("'reopened' journal events open the next generation like opened", () => {
  const s = small([meter('alpha_beta', 'R1', 'RED')]);
  const journal = [
    { seq: 1, at: iso(T0), type: 'opened', fireId: 'meter:alpha_beta' },
    { seq: 2, at: iso(T0 + 30 * 60_000), type: 'cleared', fireId: 'meter:alpha_beta' },
    { seq: 3, at: iso(T0 + H), type: 'reopened', fireId: 'meter:alpha_beta' },
  ];
  const card = buildFireCard(contractFire('meter:alpha_beta', 'alpha_beta'), {
    snapshot: s, journal, at: iso(T0 + H + 15 * 60_000),
  });
  assert.equal(card.generation, 2);
  assert.equal(card.status, 'active');
  assert.equal(card.age.basis, 'journal');
  assert.equal(card.age.age_ms, 15 * 60_000);
  assert.equal(card.history.events[2].type, 'reopened', 'the event reads as the journal wrote it');
});

test('a cleared-only journal ends cleared with unknown final age, no borrowed fallback age', () => {
  const s = small([meter('alpha_beta', 'R1', 'RED')]);
  const journal = [{ seq: 7, at: iso(T0 + H), type: 'cleared', fireId: 'meter:alpha_beta' }];
  const enriched = { id: 'meter:alpha_beta', region: 'R1', level: 'RED', age_s: 9900, size: 12, owner: 'R1' };
  const card = buildFireCard(enriched, { snapshot: s, journal, at: iso(T0 + 2 * H) });
  assert.equal(card.status, 'cleared');
  assert.equal(card.cleared_at, iso(T0 + H));
  assert.equal(card.age.age_ms, null, 'no opening recorded in this journal: the final age is not derivable');
  assert.equal(card.age.basis, 'unknown');
  assert.equal(card.size_class, null);
  assert.deepEqual(card.provenance.age, { name: 'journal', at: iso(T0 + H), age_ms: null });
});

test('a resized-only journal starts generation 1 with an unknown opened_at', () => {
  const s = small([meter('alpha_beta', 'R1', 'RED')]);
  const journal = [{ seq: 5, at: iso(T0 + H), type: 'resized', fireId: 'meter:alpha_beta', size: 3 }];
  const enriched = { id: 'meter:alpha_beta', region: 'R1', level: 'RED', age_s: 3600, size: 8, owner: 'R1' };
  const card = buildFireCard(enriched, { snapshot: s, journal, at: iso(T0 + 2 * H) });
  assert.equal(card.history.status, 'ok');
  assert.equal(card.generation, 1);
  assert.equal(card.age.opened_at, null);
  assert.equal(card.age.basis, 'fire-state', 'the journal names no birth, so the enriched age stands');
  assert.equal(card.age.age_ms, H);
  assert.equal(card.size_class, '<6h');
});

test('without a journal, age falls back to fireState first-seen, then to an enriched age_s', () => {
  const s = small([meter('alpha_beta', 'R1', 'RED')]);
  const st = fireState();
  st.update(s, iso(T0));
  const seen = st.seen();
  const bySeen = buildFireCard(contractFire('meter:alpha_beta', 'alpha_beta'), {
    snapshot: s, seen, at: iso(T0 + 90 * 60_000),
  });
  assert.equal(bySeen.age.basis, 'seen');
  assert.equal(bySeen.age.age_ms, 90 * 60_000);
  assert.equal(bySeen.age.opened_at, iso(T0));

  const enriched = { id: 'meter:alpha_beta', region: 'R1', level: 'RED', age_s: 7200, size: 12, owner: 'R1' };
  const byAge = buildFireCard(enriched, { snapshot: s, at: iso(T0 + 3 * H) });
  assert.equal(byAge.age.basis, 'fire-state');
  assert.equal(byAge.age.age_ms, 2 * H);
  assert.equal(byAge.size_class, '<6h');
});

test('the read time is pinned: ISO, epoch ms, readAt and the snapshot default agree; a bad time refuses', () => {
  const s = small([meter('alpha_beta', 'R1', 'RED')]);
  const fire = contractFire('meter:alpha_beta', 'alpha_beta');
  const journal = [{ seq: 1, at: iso(T0), type: 'opened', fireId: 'meter:alpha_beta' }];
  const readAt = T0 + H;
  const ages = [
    buildFireCard(fire, { snapshot: s, journal, at: iso(readAt) }).age.age_ms,
    buildFireCard(fire, { snapshot: s, journal, at: readAt }).age.age_ms,
    buildFireCard(fire, { snapshot: s, journal, readAt: iso(readAt) }).age.age_ms,
  ];
  assert.deepEqual(ages, [H, H, H]);
  // Default: the snapshot's own at (T0) is the read time, so a fire opened at T0 is age 0 there.
  assert.equal(buildFireCard(fire, { snapshot: s, journal }).age.age_ms, 0);
  assert.throws(() => buildFireCard(fire, { snapshot: s, at: 'whenever' }), TypeError);
});

test('an opened event after the read time clamps age to zero, never negative', () => {
  const s = small([meter('alpha_beta', 'R1', 'RED')]);
  const journal = [{ seq: 1, at: iso(T0 + 10 * 60_000), type: 'opened', fireId: 'meter:alpha_beta' }];
  const card = buildFireCard(contractFire('meter:alpha_beta', 'alpha_beta'), {
    snapshot: s, journal, at: iso(T0),
  });
  assert.equal(card.age.age_ms, 0);
  assert.equal(card.size_class, '<1h');
});

test('buildFireCards cards every firesFrom fire of the real snapshot, in order, each with provenance', () => {
  const cards = buildFireCards(snap, { at: snap.at });
  const reference = firesFrom(snap);
  assert.deepEqual(cards.map((c) => c.id), reference.map((f) => f.id));
  assert.equal(cards.length, 24);
  const readMs = Date.parse(snap.at);
  for (const [i, card] of cards.entries()) {
    const ref = reference[i];
    assert.equal(card.level, ref.level, card.id);
    assert.equal(card.region, ref.region, card.id);
    assert.equal(card.source.kind, ref.source, card.id);
    assert.equal(card.source.ref, ref.ref, card.id);
    assert.equal(card.source.name, snap.sources[card.source.collection].name, card.id);
    const sourceAt = snap.sources[card.source.collection].at;
    assert.equal(card.source.age_ms, sourceAt ? readMs - Date.parse(sourceAt) : null, card.id);
    assert.equal(card.history.status, 'no reader yet', card.id);
    assert.equal(card.age.age_ms, 0, `${card.id}: primed at first sight on a one-shot snapshot`);
    assert.equal(card.age.basis, 'seen', `${card.id}: first-sight, not a dated birth`);
    assert.equal(card.size_class, '<1h', card.id);
    assert.equal(card.owner, null, `${card.id}: no claimed row names it on the real snapshot`);
  }
  // The two todo rows that token-name a meter still show as the row; nobody is on them.
  assert.deepEqual(cards.filter((c) => c.row).map((c) => c.id), ['meter:broadcast', 'meter:laptop_load']);
});

test('buildFireCards attaches each fire its own journal history and nothing else', () => {
  const s = small([meter('alpha_beta', 'R1', 'RED'), meter('other_one', 'R2', 'AMBER')]);
  const journal = [
    { seq: 1, at: iso(T0), type: 'opened', fireId: 'meter:alpha_beta' },
    { seq: 2, at: iso(T0), type: 'opened', fireId: 'meter:other_one' },
    { seq: 3, at: iso(T0 + H), type: 'cleared', fireId: 'meter:other_one' },
  ];
  const cards = buildFireCards(s, { journal, at: iso(T0 + 2 * H) });
  assert.equal(cards.length, 2);
  const [alpha, other] = cards;
  assert.equal(alpha.history.count, 1);
  assert.equal(alpha.status, 'active');
  assert.equal(alpha.age.age_ms, 2 * H);
  assert.equal(other.history.count, 2);
  assert.equal(other.status, 'cleared');
  assert.equal(other.age.age_ms, H, 'the cleared fire\'s final age');
});

test('buildFireCards honours a caller-supplied seen Map instead of re-priming ages', () => {
  const s = small([meter('alpha_beta', 'R1', 'RED')]);
  const st = fireState();
  st.update(s, iso(T0)); // the caller's clock first saw the fire at T0
  const cards = buildFireCards(s, { seen: st.seen(), at: iso(T0 + H) });
  assert.equal(cards[0].age.basis, 'seen');
  assert.equal(cards[0].age.age_ms, H, 'age counts from the caller\'s first-seen, not the read time');
  // A fireState object is honoured the same way.
  const cards2 = buildFireCards(s, { seen: st, at: iso(T0 + H) });
  assert.equal(cards2[0].age.age_ms, H);
});

test('a bare fire id cards from its prefix joined to the snapshot record', () => {
  const s = small([meter('alpha_beta', 'R1', 'RED')], [], {
    units: [{ id: 'seat_x', region: 'R4', kind: 'free_seat', alive: 'stopped' }],
  });
  const unitCard = buildFireCard('unit:seat_x', { snapshot: s, at: iso(T0) });
  assert.equal(unitCard.source.kind, 'unit');
  assert.equal(unitCard.source.collection, 'units');
  assert.equal(unitCard.source.record.alive, 'stopped');
  assert.equal(unitCard.level, 'AMBER');
  assert.equal(unitCard.region, 'R4');
  const meterCard = buildFireCard('meter:alpha_beta', { snapshot: s, at: iso(T0) });
  assert.equal(meterCard.level, 'RED');
  assert.equal(meterCard.source.why, 'because');
});

test('a null entry before the matching record is skipped in the record lookup, never crashed on', () => {
  // The phone-review defect (fix row t_261216080225481089): the record lookup's find dereferenced
  // r.id on every entry, so a null collection entry sitting before the matching record threw a
  // TypeError instead of carding the fire. The collection is chosen per fire kind, so both a meters
  // and a units hole are carded; a hole where no record matches still reads as no record.
  const s = small([null, meter('alpha_beta', 'R1', 'RED'), meter('other_one', 'R2', 'AMBER')], [], {
    units: [null, { id: 'seat_x', region: 'R4', kind: 'free_seat', alive: 'stopped' }],
  });
  const card = buildFireCard(contractFire('meter:alpha_beta', 'alpha_beta'), { snapshot: s, at: iso(T0) });
  assert.deepEqual(card.source.record, { value: 7, level: 'RED', target: 'tgt' }, 'the record after the null hole is found');
  assert.equal(card.region, 'R1');
  assert.equal(card.level, 'RED');
  const unitCard = buildFireCard('unit:seat_x', { snapshot: s, at: iso(T0) });
  assert.deepEqual(unitCard.source.record, { alive: 'stopped', unit_kind: 'free_seat' });
  assert.equal(unitCard.level, 'AMBER');
  const missing = buildFireCard(contractFire('meter:nobody', 'nobody'), { snapshot: s, at: iso(T0) });
  assert.equal(missing.source.record, null, 'no matching record reads as no record, never a crash');
  assert.equal(missing.source.name, 'vitals', 'the collection provenance still reads');
});

test('a quest fire cards its own row as the naming row', () => {
  const s = small([], [quest('q_blocked', 'R8', 'unblock the thing', 'blocked', 'seat_c')]);
  const fire = { id: 'quest:q_blocked', region: 'R8', source: 'quest', ref: 'q_blocked', level: 'AMBER', why: 'unblock the thing' };
  const card = buildFireCard(fire, { snapshot: s, at: iso(T0) });
  assert.equal(card.source.kind, 'quest');
  assert.equal(card.source.collection, 'quests');
  assert.equal(card.source.record.status, 'blocked');
  assert.equal(card.row.quest_id, 'q_blocked');
  assert.equal(card.owner.assignee, 'seat_c');
});

test('a source with no read time ages to null, and an unknown fire kind invents no record', () => {
  const s = small([meter('alpha_beta', 'R1', 'RED')]);
  s.sources.meters = { name: 'vitals', at: '' };
  const card = buildFireCard(contractFire('meter:alpha_beta', 'alpha_beta'), { snapshot: s, at: iso(T0) });
  assert.equal(card.source.name, 'vitals');
  assert.equal(card.source.at, null);
  assert.equal(card.source.age_ms, null);

  const mystery = buildFireCard('widget:mystery', { snapshot: s, at: iso(T0) });
  assert.equal(mystery.source.kind, null);
  assert.equal(mystery.source.collection, null);
  assert.equal(mystery.source.record, null);
  assert.equal(mystery.source.name, null);
  assert.equal(mystery.owner, null);
  assert.equal(mystery.history.status, 'no reader yet');
});

test('buildFireCard never mutates its inputs and the card it returns is frozen', () => {
  const s = small([meter('alpha_beta', 'R1', 'RED')], [quest('q1', 'R1', 'fix alpha_beta', 'claimed', 'seat_a')]);
  const fire = contractFire('meter:alpha_beta', 'alpha_beta');
  const journal = alphaJournal();
  const before = structuredClone({ s, fire, journal });
  const card = buildFireCard(fire, { snapshot: s, journal, at: iso(T0 + H) });
  assert.deepEqual({ s, fire, journal }, before, 'inputs untouched, journal order included');
  assert.ok(Object.isFrozen(card));
  assert.ok(Object.isFrozen(card.source));
  assert.ok(Object.isFrozen(card.history.events));
  assert.throws(() => { card.id = 'meter:changed'; }, TypeError);
});
