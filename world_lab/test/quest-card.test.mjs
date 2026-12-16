// The quest-card piece (world_lab/pieces/quest-card): one board row expanded — region (producer
// fallthrough to R8 counted), stage, age at a pinned read time, owner-or-none, and stage history
// read from replay deltas for that row id only (see pieces/quest-card/README.md, DECIDED there).
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { execFileSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import { REGION_IDS } from '../src/feed/contract.js';
import {
  NO_READER_YET, regionOfQuest, stageHistoryFromDeltas, stageHistoryFromSnapshots,
  stageHistoryFromReplay, questCard, questCards,
} from '../pieces/quest-card/quest-card.mjs';
import { ReplayBuffer } from '../pieces/replay/replay.js';

const snap = JSON.parse(readFileSync(new URL('../data/snapshot/world.json', import.meta.url), 'utf8'));

const q = (over = {}) => ({
  id: 'q1', region: 'R1', title: 't', status: 'todo', lane: 'free', assignee: '',
  difficulty: 3, age_h: 5, ...over,
});
const delta = (seq, at, ops) => ({ schema: 'b4l-world/1', at, seq, ops });
const up = (id, value) => ({ op: 'upsert', coll: 'quests', id, value });

// A journal in which q1 walks todo -> claimed -> blocked -> done -> todo (re-opened), while q2
// changes stage, an age-only patch touches q1, and a units op shares a delta. Times are pinned.
const T = (h) => `2026-12-16T${String(h).padStart(2, '0')}:00:00Z`;
const journal = () => [
  delta(1, T(1), [up('q1', { status: 'claimed', assignee: 'a1' }), up('q2', { status: 'claimed' })]),
  delta(2, T(2), [up('q1', { age_h: 3 }), { op: 'upsert', coll: 'units', id: 'u1', value: { alive: 'stopped' } }]),
  delta(3, '2026-12-16T03:30:00Z', [up('q1', { status: 'blocked' }), up('q2', { status: 'blocked' })]),
  delta(4, '2026-12-16T05:30:00Z', [up('q1', { status: 'done' })]),
  delta(5, T(8), [up('q1', { status: 'todo' })]),
];
const BASE = { fromStatus: 'todo', baseAt: '2026-12-16T00:00:00Z', at: '2026-12-16T10:30:00Z' };

test('card shows region, stage, age at a pinned read time and owner-or-none, each with source', () => {
  const card = questCard(q({ region: 'R8', status: 'claimed', assignee: 'polaris', age_h: 15.6, title: '[D2] AUDIT-FIX x' }), {
    sourceAt: '2026-12-15T19:34:26Z', at: T(2), deltas: journal(),
  });
  assert.equal(card.id, 'q1');
  assert.equal(card.title, '[D2] AUDIT-FIX x');
  assert.equal(card.region, 'R8');
  assert.equal(card.region_info.reason, 'unmapped');
  assert.equal(card.region_info.mapped, false);
  assert.ok(card.region_info.source.includes('quest.region'), card.region_info.source);
  assert.equal(card.stage, 'claimed');
  assert.ok(card.stage_source.includes('quest.status'), card.stage_source);
  // 15.6h at the 2026-12-15 cut + (2026-12-16T02:00 - cut) projected at the pinned read time.
  const cutMs = Date.parse('2026-12-15T19:34:26Z');
  const expectAge = Math.round((15.6 + (Date.parse(T(2)) - cutMs) / 3600000) * 1e6) / 1e6;
  assert.equal(card.age.age_h, 15.6);
  assert.equal(card.age.age_h_at_read, expectAge);
  assert.equal(card.age.read_at, new Date(T(2)).toISOString());
  assert.equal(card.age.source_at, new Date(cutMs).toISOString());
  assert.ok(card.age.source.includes('quest.age_h'), card.age.source);
  assert.equal(card.owner, 'polaris');
  assert.ok(card.owner_source.includes('quest.assignee'), card.owner_source);
  assert.equal(card.sources.region, card.region_info.source);
  assert.equal(card.sources.stage, card.stage_source);
  assert.equal(card.sources.owner, card.owner_source);
  assert.equal(card.sources.age, card.age.source);
  // owner-or-none: an empty or absent assignee reads none (null), never '' dressed as someone.
  assert.equal(questCard(q({ assignee: '' })).owner, null);
  assert.equal(questCard(q({ assignee: undefined })).owner, null);
  assert.equal(questCard(q({ assignee: 42 })).owner, null);
  assert.equal(questCard(q({ assignee: '   ' })).owner, null);
  // Ages never invent: unknown age stays null at both fields; a pinned read before the cut
  // clamps the projection at 0 instead of going negative.
  const unknown = questCard(q({ age_h: null }), { sourceAt: T(5), at: T(9) });
  assert.equal(unknown.age.age_h, null);
  assert.equal(unknown.age.age_h_at_read, null);
  assert.equal(questCard(q({ age_h: 1 }), { sourceAt: T(5), at: T(3) }).age.age_h_at_read, 0);
  // Exactly one pin: the projection is unknown (null), never silently the record age.
  assert.equal(questCard(q({ age_h: 10 }), { at: T(5) }).age.age_h_at_read, null);
  assert.equal(questCard(q({ age_h: 10 }), { sourceAt: T(5) }).age.age_h_at_read, 10);
  // Sitting/heat extend the quests rule at the PINNED read age the card shows:
  // age 20h is inside the D3 budget (48h) at the cut, but +40h project sits.
  const projected = questCard(q({ status: 'claimed', difficulty: 3, age_h: 20 }), { sourceAt: T(0), at: '2026-12-17T16:00:00Z' });
  assert.equal(projected.age.age_h_at_read, 60);
  assert.equal(projected.sitting, true);
  assert.equal(projected.age_heat, 60 / 48);
  assert.ok(projected.sources.sitting.includes('isSitting'));
  // A status outside the contract enum reads unknown, never a shown stage.
  assert.equal(questCard(q({ status: 'banana' })).stage, null);
});

test('regionOf keeps a valid record region verbatim and reads snapshot R8 as the producer fallthrough', () => {
  assert.deepEqual(
    (({ mapped, reason, given, key, name }) => ({ mapped, reason, given, key, name }))(regionOfQuest(q({ region: 'R1' }))),
    { mapped: true, reason: 'record', given: 'R1', key: 'engine', name: 'Engine and hunts' });
  const r8 = regionOfQuest(q({ region: 'R8' }));
  assert.equal(r8.id, 'R8');
  assert.equal(r8.mapped, false);
  assert.equal(r8.reason, 'unmapped');
  assert.ok(r8.source.includes('snapshot.py'), r8.source);
});

test('regionOf derives a missing or invalid region by producer keyword priority, else R8', () => {
  // Producer priority (tools/snapshot.py:60-70): R5, R6, R1, R2, ... first tuple match wins.
  assert.equal(regionOfQuest(q({ region: undefined, title: 'fix the bot fund' })).id, 'R2');
  assert.equal(regionOfQuest(q({ region: '', title: 'gpu and bot hunt' })).reason, 'keyword:gpu');
  assert.equal(regionOfQuest(q({ region: '', title: 'gpu and bot hunt' })).id, 'R1');
  assert.equal(regionOfQuest(q({ region: 'R99', title: 'phone seat', lane: '' })).id, 'R5');
  // The producer lowercases the whole title+lane string (snapshot.py:74): case never decides.
  assert.equal(regionOfQuest(q({ region: undefined, title: 'GPU HUNT', lane: 'FREE' })).id, 'R1');
  assert.equal(regionOfQuest(q({ region: 'R99', title: 'PHONE SEAT', lane: '' })).reason, 'keyword:phone');
  const none = regionOfQuest(q({ region: undefined, title: 'zzz nothing' }));
  assert.deepEqual([none.id, none.mapped, none.reason, none.given], ['R8', false, 'unmapped-missing-region', null]);
  const unknown = regionOfQuest(q({ region: 'R99', title: 'zzz nothing' }));
  assert.deepEqual([unknown.id, unknown.mapped, unknown.reason, unknown.given],
    ['R8', false, 'unmapped-unknown-region', 'R99']);
  assert.equal(regionOfQuest(null).id, 'R8');
});

test('unmapped R8 fallthrough is counted in the cards summary with its reasons', () => {
  const { cards, summary } = questCards({
    schema: 'b4l-world/1', at: snap.at,
    quests: [
      q({ id: 'a', region: 'R1' }),
      q({ id: 'b', region: 'R8' }),
      q({ id: 'c', region: undefined, title: 'zzz' }),
      q({ id: 'd', region: 'R99', title: 'zzz' }),
      q({ id: 'e', region: '', title: 'bot work' }),
    ],
  });
  assert.equal(cards.length, 5);
  assert.equal(summary.unmapped_r8_count, 3);
  assert.deepEqual(summary.region_reasons, {
    record: 1, unmapped: 1, 'unmapped-missing-region': 1, 'unmapped-unknown-region': 1, 'keyword:bot': 1,
  });
});

test('history lists exactly the journal stage events for the row in order with dwell per stage', () => {
  const h = stageHistoryFromDeltas('q1', journal(), BASE);
  assert.equal(h.status, 'ok');
  assert.equal(h.event_count, 4);
  assert.deepEqual(h.events.map((e) => [e.seq, e.from, e.to]), [
    [1, 'todo', 'claimed'], [3, 'claimed', 'blocked'], [4, 'blocked', 'done'], [5, 'done', 'todo'],
  ]);
  assert.deepEqual(h.events.map((e) => e.dwell_h), [1, 2.5, 2, 2.5]);
  assert.deepEqual(h.dwell_h_by_stage, { todo: 1, claimed: 2.5, blocked: 2, done: 2.5 });
  assert.equal(h.current_dwell_h, 2.5); // pinned read 10:30, in todo since 08:00
  assert.ok(h.source.includes('deltas'), h.source);
  // Without a baseline the first sighting is from:null with unknown dwell — never invented.
  const bare = stageHistoryFromDeltas('q1', journal());
  assert.deepEqual([bare.events[0].from, bare.events[0].to, bare.events[0].dwell_h], [null, 'claimed', null]);
  assert.equal(bare.dwell_h_by_stage.todo, undefined);
});

test('other rows never leak into a row history: no other id, no other collection, no age-only patch', () => {
  const h = stageHistoryFromDeltas('q1', journal(), BASE);
  assert.ok(h.events.every((e) => e.seq !== 2), 'the age-only patch delta emitted nothing');
  const h2 = stageHistoryFromDeltas('q2', journal(), BASE);
  assert.deepEqual(h2.events.map((e) => [e.seq, e.from, e.to]), [[1, 'todo', 'claimed'], [3, 'claimed', 'blocked']]);
  const card = questCard(q({ id: 'q1' }), { deltas: journal(), ...BASE });
  assert.equal(card.history.event_count, 4);
  assert.equal(card.sources.history, card.history.source);
});

test('no reader yet shows for a row with no journal history, counted in the summary', () => {
  assert.equal(NO_READER_YET, 'no reader yet');
  for (const [deltas, reason] of [[undefined, 'no-deltas'], [[], 'no-deltas'], [journal(), 'no-stage-events']]) {
    const h = stageHistoryFromDeltas(deltas === undefined ? 'q1' : 'nobody', deltas, BASE);
    assert.equal(h.status, 'no reader yet');
    assert.equal(h.reason, reason);
    assert.deepEqual(h.events, []);
    assert.equal(h.current_dwell_h, null);
  }
  const { summary } = questCards(snap);
  assert.equal(summary.no_reader_count, 100);
  assert.equal(summary.history_events_read, 0);
  const card = questCard(q({ id: 'q1' }));
  assert.equal(card.history.status, 'no reader yet');
  assert.equal(card.history.reason, 'no-deltas');
});

test('a landed->todo regression renders as its own re-opened entry, never hidden', () => {
  const h = stageHistoryFromDeltas('q1', journal(), BASE);
  const reopened = h.events.filter((e) => e.reopened);
  assert.equal(reopened.length, 1);
  assert.deepEqual([reopened[0].from, reopened[0].to, reopened[0].kind], ['done', 'todo', 're-opened']);
  const { summary } = questCards(
    { schema: 'b4l-world/1', at: '2026-12-16T00:00:00Z', quests: [q({ id: 'q1' }), q({ id: 'q2' })] },
    { deltas: journal(), ...BASE });
  assert.equal(summary.reopened_count, 1);
  assert.equal(summary.history_events_read, 6); // q1's 4 + q2's 2, in one journal
});

test('the landed ReplayBuffer diffed by seq yields the same events as the delta journal', () => {
  const base = {
    schema: 'b4l-world/1', at: '2026-12-16T00:00:00Z', sources: {}, regions: [],
    units: [{ id: 'u1', region: 'R1', kind: 'lead', alive: 'working', model: 'm', rating: null, score: null, fail_rate: null, done_7d: null, stealth: false, free: false }],
    jobs: [], meters: [], machines: [],
    quests: [q({ id: 'q1', status: 'todo' }), q({ id: 'q2', status: 'todo' })],
  };
  const buffer = new ReplayBuffer(base);
  for (const d of journal()) buffer.push(d);
  const viaBuffer = stageHistoryFromReplay('q1', buffer, { at: BASE.at });
  const viaDeltas = stageHistoryFromDeltas('q1', journal(), BASE);
  assert.deepEqual(viaBuffer.events, viaDeltas.events);
  assert.deepEqual(viaBuffer.dwell_h_by_stage, viaDeltas.dwell_h_by_stage);
  assert.equal(questCard(q({ id: 'q1' }), { replay: buffer, ...BASE }).history.event_count, 4);
  assert.equal(stageHistoryFromReplay('q1', null).status, 'no reader yet');
  assert.equal(stageHistoryFromReplay('q1', null).reason, 'no-replay-buffer');
});

test('snapshot-sequence diffing baselines on the first snapshot and reports removals', () => {
  const at = (seq, quests, time) => ({ schema: 'b4l-world/1', at: time, seq, quests });
  const snaps = [
    at(0, [q({ id: 'q1', status: 'todo' })], T(0)),
    at(1, [q({ id: 'q1', status: 'claimed' })], T(2)),
    at(2, [q({ id: 'q1', status: 'claimed', age_h: 9 })], T(3)),
    at(3, [], T(5)),
    at(4, [q({ id: 'q1', status: 'todo' })], T(6)),
  ];
  const h = stageHistoryFromSnapshots('q1', snaps, { at: T(9) });
  assert.deepEqual(h.events.map((e) => [e.seq, e.from, e.to, e.removed, e.dwell_h]), [
    [1, 'todo', 'claimed', false, 2],
    [3, 'claimed', null, true, 3],
    [4, null, 'todo', false, null],
  ]);
  assert.equal(h.current_dwell_h, 3);
  assert.equal(stageHistoryFromSnapshots('q1', null).reason, 'no-snapshots');
});

test('real snapshot cards match a plain oracle over all 100 quests', () => {
  const { cards, summary } = questCards(snap);
  assert.equal(cards.length, snap.quests.length);
  const plainBudget = (d) => (typeof d !== 'number' || !Number.isFinite(d) || d <= 0 ? null
    : d <= 2 ? 24 : d <= 4 ? 48 : 72);
  let unmapped = 0;
  let sitting = 0;
  cards.forEach((card, i) => {
    const src = snap.quests[i];
    assert.deepEqual([card.id, card.title, card.stage, card.owner, card.age.age_h, card.age.age_h_at_read],
      [src.id, src.title, src.status, src.assignee || null, src.age_h, src.age_h],
      `card ${i} fields come verbatim from the snapshot record`);
    assert.equal(card.age.read_at, new Date(snap.at).toISOString());
    if (!REGION_IDS.includes(src.region) || src.region === 'R8') unmapped += 1;
    const sits = src.status === 'claimed' && plainBudget(src.difficulty) !== null
      && Number.isFinite(src.age_h) && Math.max(src.age_h, 0) > plainBudget(src.difficulty);
    if (sits) sitting += 1;
    assert.equal(card.sitting, sits, `${src.id} sitting extends the quests rule`);
  });
  assert.equal(unmapped, 51);
  assert.equal(sitting, 6);
  assert.deepEqual(
    [summary.quests_carded, summary.skipped, summary.unmapped_r8_count, summary.no_reader_count,
      summary.history_events_read, summary.reopened_count, summary.sitting_count],
    [100, 0, 51, 100, 0, 0, 6]);
  assert.deepEqual(summary.region_reasons, { record: 49, unmapped: 51 });
});

test('malformed quests, deltas and snapshots never crash and read as unknown', () => {
  const card = questCard(null);
  assert.deepEqual([card.id, card.title, card.region, card.stage, card.owner, card.age.age_h, card.sitting],
    [null, null, 'R8', null, null, null, false]);
  assert.equal(card.history.status, 'no reader yet');
  assert.equal(questCard({ id: 7, status: 9, assignee: [], age_h: 'x', region: 3 }).stage, null);
  for (const bad of [undefined, null, {}, { quests: null }, { quests: [] }, 42]) {
    const { cards, summary } = questCards(bad);
    assert.equal(cards.length, 0, String(bad));
    assert.equal(summary.quests_carded, 0);
    assert.equal(summary.read_at, null);
  }
  const mixed = questCards({ at: snap.at, quests: [null, 42, {}, q({ id: 'ok' })] });
  assert.equal(mixed.summary.quests_carded, 2, 'the {} record still cards (to nulls/R8)');
  assert.equal(mixed.summary.skipped, 2);
  for (const [id, deltas] of [['', journal()], [null, journal()], ['q1', 'nope'], ['q1', [null, {}, { ops: 'x' }]]]) {
    const h = stageHistoryFromDeltas(id, deltas);
    assert.equal(h.status, 'no reader yet', JSON.stringify([id, deltas]));
    assert.equal(h.event_count, 0);
  }
  // A backwards/atypical journal time never yields a negative or invented dwell.
  const backwards = stageHistoryFromDeltas('q1', [
    delta(1, T(5), [up('q1', { status: 'claimed' })]),
    delta(2, T(2), [up('q1', { status: 'blocked' })]),
  ], { fromStatus: 'todo', baseAt: T(0) });
  assert.deepEqual(backwards.events.map((e) => e.dwell_h), [5, null]);
});

test('finite numeric pinned times outside the Date range read as unreadable, never RangeError', () => {
  // 1e20 is finite, so it passes a Number.isFinite-only parser, but no Date can hold it:
  // new Date(1e20).toISOString() throws RangeError. Such a pin is unreadable (exactly like
  // NaN/Infinity/a garbage string): read_at/source_at null, never a throw.
  const atOnly = questCard(q(), { at: 1e20 });
  assert.equal(atOnly.age.read_at, null);
  assert.equal(atOnly.age.source_at, null);
  assert.equal(atOnly.age.age_h_at_read, 5); // no readable pin, so the record age stands
  const sourceOnly = questCard(q(), { sourceAt: 1e20, at: T(2) });
  assert.equal(sourceOnly.age.source_at, null);
  assert.equal(sourceOnly.age.read_at, new Date(T(2)).toISOString());
  assert.equal(sourceOnly.age.age_h_at_read, null); // exactly one readable pin: no projection
  const readUnusable = questCard(q(), { sourceAt: T(0), at: 1e20 });
  assert.equal(readUnusable.age.read_at, null);
  assert.equal(readUnusable.age.source_at, new Date(T(0)).toISOString());
  assert.equal(readUnusable.age.age_h_at_read, null);
  const negative = questCard(q(), { at: -1e20, sourceAt: -1e20 });
  assert.equal(negative.age.read_at, null);
  assert.equal(negative.age.source_at, null);
  // The same pin arriving as a whole snapshot must not crash the batch builder either.
  for (const badPin of [1e20, -1e20, 8640000000000001]) {
    const { cards, summary } = questCards({ at: badPin, quests: [q({ id: 'q1' }), q({ id: 'q2' })] });
    assert.equal(cards.length, 2, String(badPin));
    assert.ok(cards.every((c) => c.age.read_at === null && c.age.source_at === null), String(badPin));
    assert.equal(summary.read_at, null, String(badPin));
  }
  // History reads the same pins through the same parser: an out-of-range read pin is unknown
  // dwell, not an enormous invented one, and an invalid Date object already read unreadable.
  assert.equal(stageHistoryFromDeltas('q1', journal(), { ...BASE, at: 1e20 }).current_dwell_h, null);
  assert.equal(questCard(q(), { at: new Date(1e20) }).age.read_at, null);
  // The exact Date bounds stay readable: +/-8.64e15 ms is a real Date, one ms past it is not.
  const maxEdge = questCard(q(), { at: 8640000000000000, sourceAt: 8640000000000000 });
  assert.equal(maxEdge.age.read_at, new Date(8640000000000000).toISOString());
  assert.equal(maxEdge.age.source_at, new Date(8640000000000000).toISOString());
  assert.equal(maxEdge.age.age_h_at_read, 5);
  const minEdge = questCard(q(), { at: -8640000000000000, sourceAt: -8640000000000000 });
  assert.equal(minEdge.age.read_at, new Date(-8640000000000000).toISOString());
});

test('cards are frozen pure outputs: inputs never mutated, repeat calls equal', () => {
  const beforeSnap = JSON.stringify(snap);
  const journalText = JSON.stringify(journal());
  const a = questCards(snap, { deltas: journal(), ...BASE });
  const b = questCard(q({ id: 'q1', status: 'claimed' }), { deltas: journal(), ...BASE });
  assert.deepEqual(questCards(snap, { deltas: journal(), ...BASE }), a);
  assert.equal(JSON.stringify(snap), beforeSnap, 'the snapshot is never mutated');
  assert.equal(JSON.stringify(journal()), journalText, 'the journal is never mutated');
  assert.ok(Object.isFrozen(a.cards) && Object.isFrozen(a.summary) && Object.isFrozen(b)
    && Object.isFrozen(b.history) && Object.isFrozen(b.history.events) && Object.isFrozen(b.age));
  assert.throws(() => { b.history.events.push({}); }, TypeError);
  assert.ok(b.history.events.every((e) => Object.isFrozen(e)));
});

test('reviewer edges: null fallthrough, malformed snapshot status, intra-delta collapse, remove+recreate', () => {
  // An explicit replay:null does not block the delta journal.
  const viaNull = questCard(q({ id: 'q1' }), { replay: null, deltas: journal(), snapshots: null, ...BASE });
  assert.equal(viaNull.history.event_count, 4);
  // A present record with no readable status is skipped, never a spurious to:null stage event.
  const at = (seq, quests, time) => ({ schema: 'b4l-world/1', at: time, seq, quests });
  const skipped = stageHistoryFromSnapshots('q1', [
    at(0, [q({ id: 'q1', status: 'todo' })], T(0)),
    at(1, [{ id: 'q1' }], T(1)),
    at(2, [q({ id: 'q1', status: 'todo' })], T(2)),
  ]);
  assert.equal(skipped.event_count, 0);
  assert.equal(skipped.status, 'no reader yet');
  // Two stage changes inside ONE delta: the journal keeps both; a snapshot diff (all a
  // ReplayBuffer can answer) necessarily collapses them to the net change. Pinned, not hidden.
  const twoSteps = [delta(1, T(1), [up('q1', { status: 'claimed' }), up('q1', { status: 'blocked' })])];
  assert.deepEqual(stageHistoryFromDeltas('q1', twoSteps, { fromStatus: 'todo', baseAt: T(0) })
    .events.map((e) => [e.from, e.to]), [['todo', 'claimed'], ['claimed', 'blocked']]);
  assert.deepEqual(stageHistoryFromSnapshots('q1', [
    at(0, [q({ id: 'q1', status: 'todo' })], T(0)),
    at(1, [q({ id: 'q1', status: 'blocked' })], T(1)),
  ]).events.map((e) => [e.from, e.to]), [['todo', 'blocked']]);
  // done -> removed -> recreated todo: the reappearance is its own re-opened entry.
  const recreated = stageHistoryFromDeltas('q1', [
    delta(1, T(1), [up('q1', { status: 'done' })]),
    delta(2, T(2), [{ op: 'remove', coll: 'quests', id: 'q1' }]),
    delta(3, T(3), [up('q1', { status: 'todo' })]),
  ], { fromStatus: 'claimed', baseAt: T(0), at: T(5) });
  assert.deepEqual(recreated.events.map((e) => [e.from, e.to, e.kind]),
    [['claimed', 'done', 'stage'], ['done', null, 'removed'], [null, 'todo', 're-opened']]);
  // No stage is current after a removal: current dwell null however late the read.
  const removed = stageHistoryFromDeltas('q1', [
    delta(1, T(1), [up('q1', { status: 'claimed' })]),
    delta(2, T(2), [{ op: 'remove', coll: 'quests', id: 'q1' }]),
  ], { fromStatus: 'todo', baseAt: T(0), at: T(5) });
  assert.equal(removed.current_dwell_h, null);
  assert.equal(removed.events.at(-1).kind, 'removed');
});

test('backwards journal times null only that dwell; the next dwell reads its own timestamps', () => {
  const h = stageHistoryFromDeltas('q1', [
    delta(1, T(5), [up('q1', { status: 'claimed' })]),
    delta(2, T(2), [up('q1', { status: 'blocked' })]),
    delta(3, T(8), [up('q1', { status: 'done' })]),
  ], { fromStatus: 'todo', baseAt: T(0) });
  assert.deepEqual(h.events.map((e) => e.dwell_h), [5, null, 6]);
  assert.deepEqual(h.dwell_h_by_stage, { todo: 5, blocked: 6 });
});

test('bench prints exactly one JSON line naming the piece and the four DONE-WHEN numbers', () => {
  const bench = fileURLToPath(new URL('../pieces/quest-card/bench.mjs', import.meta.url));
  const out = execFileSync(process.execPath, [bench], { encoding: 'utf8' });
  const lines = out.trim().split('\n');
  assert.equal(lines.length, 1, 'the bench prints one JSON line and nothing else');
  const j = JSON.parse(lines[0]);
  assert.equal(j.piece, 'quest-card');
  assert.equal(j.quests_carded, 100);
  assert.equal(j.history_events_read, 0);
  assert.equal(j.no_reader_count, 100);
  assert.equal(j.unmapped_r8_count, 51);
  assert.equal(typeof j.ms, 'number');
  assert.ok(Number.isFinite(j.ms) && j.ms >= 0);
});
