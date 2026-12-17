// Tests for piece seat-assigner (G-42): pure seat assignment suggester over board-shaped
// quests and seat-shaped workloads. Real snapshot loaded at module top for the oracle and
// bench checks; planted fixtures pin every rule of the brief.
import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { spawnSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import {
  NO_READER_YET,
  RULE,
  TIE_BREAK,
  suggestSeat,
  suggestAssignments,
} from '../pieces/seat-assigner/seat-assigner.mjs';

const snap = JSON.parse(readFileSync(new URL('../data/snapshot/world.json', import.meta.url), 'utf8'));

const workload = (seat, claimed, ready, alive = 'working', extra = {}) => ({
  seat,
  alive,
  open: { claimed, READY: ready },
  ...extra,
});
const quest = (stage = 'claimed', region = 'R4', age_h = 2, extra = {}) => ({
  id: 'q1',
  stage,
  region,
  age_h,
  ...extra,
});

test('constants carry the stated rule, tie-break and no-reader marker', () => {
  assert.equal(NO_READER_YET, 'no reader yet');
  assert.equal(RULE, 'least-open-claimed+READY');
  assert.equal(TIE_BREAK, 'seat-id');
});

test('planted winner: least open claimed+READY load wins among alive seats', () => {
  const workloads = [
    workload('alpha', 2, 1, 'working'),   // load 3
    workload('beta', 1, 0, 'waiting'),    // load 1
    workload('gamma', 1, 1, 'working'),   // load 2
    workload('delta', 0, 0, 'stopped'),   // not alive, load 0 ignored
  ];
  const s = suggestSeat(quest('claimed', 'R4', 2), workloads);
  assert.equal(s.seat, 'beta');
  assert.equal(s.reason, RULE);
  assert.deepEqual(s.winner, {
    seat: 'beta', alive: 'waiting', counts: { claimed: 1, READY: 0 }, load: 1,
  });
  assert.deepEqual(s.runner_up, {
    seat: 'gamma', alive: 'working', counts: { claimed: 1, READY: 1 }, load: 2,
  });
  assert.deepEqual(s.quest, { id: 'q1', stage: 'claimed', region: 'R4', age_h: 2 });
  assert.equal(s.reasons.rule, RULE);
  assert.equal(s.reasons.tie_break, TIE_BREAK);
  assert.equal(s.reasons.seats_considered, 4);
  assert.equal(s.reasons.eligible_seats, 3);
  assert.equal(s.reasons.ineligible_seats, 1);
  assert.equal(s.reasons.no_reader_seats, 0);
  assert.deepEqual(s.reasons.tied_with_winner, ['beta']);
  assert.equal(s.reasons.tie_break_applied, false);
  assert.equal(s.reasons.load_gap, 1);
  assert.ok(Object.isFrozen(s));
  assert.ok(Object.isFrozen(s.winner));
  assert.ok(Object.isFrozen(s.winner.counts));
  assert.ok(Object.isFrozen(s.runner_up));
  assert.ok(Object.isFrozen(s.reasons));
  assert.ok(Object.isFrozen(s.reasons.tied_with_winner));
});

test('exact tie on load breaks by seat id in code-unit order', () => {
  const workloads = [
    workload('zeta', 1, 0),
    workload('beta', 0, 1),
    workload('alpha', 1, 0, 'waiting'),
    workload('omega', 2, 0),
  ];
  const s = suggestSeat(quest(), workloads);
  assert.equal(s.seat, 'alpha');
  assert.equal(s.runner_up.seat, 'beta');
  assert.deepEqual(s.reasons.tied_with_winner, ['alpha', 'beta', 'zeta']);
  assert.equal(s.reasons.tie_break_applied, true);
  assert.equal(s.reasons.load_gap, 0);

  // Code-unit order, not locale order: uppercase 'B' (66) sorts before lowercase 'a' (97).
  const upper = suggestSeat(quest(), [
    workload('a', 0, 0),
    workload('B', 0, 0),
  ]);
  assert.equal(upper.seat, 'B');
  assert.equal(upper.runner_up.seat, 'a');
});

test('all-idle input picks the first seat id', () => {
  const workloads = [
    workload('c', 0, 0),
    workload('b', 0, 0, 'waiting'),
    workload('a', 0, 0, 'working'),
  ];
  const s = suggestSeat(quest(), workloads);
  assert.equal(s.seat, 'a');
  assert.equal(s.runner_up.seat, 'b');
  assert.deepEqual(s.winner.counts, { claimed: 0, READY: 0 });
  assert.equal(s.winner.load, 0);
  assert.deepEqual(s.reasons.tied_with_winner, ['a', 'b', 'c']);
  assert.equal(s.reasons.tie_break_applied, true);
});

test('no-workload seat is no reader yet, never suggested, and counted', () => {
  const workloads = [
    { seat: 'a', alive: 'working', open: null },           // no open reader
    { seat: 'b', alive: 'working' },                      // no open counts at all
    { seat: 'c', alive: null, open: { claimed: 0, READY: 0 } }, // no alive reader
    { seat: 'd', alive: 'stopped', open: { claimed: 0, READY: 0 } }, // reader, stopped
    workload('e', 2, 1, 'waiting'),                       // load 3
    workload('f', 3, 0, 'working'),                       // load 3, larger id
  ];
  const s = suggestSeat(quest(), workloads);
  assert.equal(s.seat, 'e');
  assert.equal(s.runner_up.seat, 'f');
  assert.equal(s.reasons.seats_considered, 6);
  assert.equal(s.reasons.eligible_seats, 2);
  assert.equal(s.reasons.ineligible_seats, 1);
  assert.equal(s.reasons.no_reader_seats, 3);
  assert.deepEqual(s.reasons.no_reader, ['a', 'b', 'c']);
  for (const id of ['a', 'b', 'c']) {
    assert.notEqual(s.seat, id, 'a no-reader seat is never suggested');
  }

  const onlyGaps = suggestSeat(quest(), [
    { seat: 'a', alive: 'working' },
    { seat: 'b', alive: 'working', open: null },
  ]);
  assert.equal(onlyGaps.seat, null);
  assert.equal(onlyGaps.reason, 'no-eligible-seat');
  assert.equal(onlyGaps.winner, null);
  assert.equal(onlyGaps.runner_up, null);
  assert.equal(onlyGaps.reasons.no_reader_seats, 2);
  assert.equal(onlyGaps.reasons.eligible_seats, 0);
  assert.equal(onlyGaps.reasons.winner_counts, null);
  assert.equal(onlyGaps.reasons.runner_up_counts, null);
});

test('suggestion carries winner and runner-up counts as data', () => {
  const workloads = [
    workload('a', 2, 0),      // load 2
    workload('b', 0, 3),      // load 3
    workload('c', 1, 1),      // load 2, tie with a
  ];
  const s = suggestSeat(quest(), workloads);
  assert.equal(s.seat, 'a');
  assert.deepEqual(s.winner.counts, { claimed: 2, READY: 0 });
  assert.equal(s.winner.load, 2);
  assert.equal(s.runner_up.seat, 'c');
  assert.deepEqual(s.runner_up.counts, { claimed: 1, READY: 1 });
  assert.equal(s.runner_up.load, 2);
  assert.deepEqual(s.reasons.winner_counts, { claimed: 2, READY: 0 });
  assert.deepEqual(s.reasons.runner_up_counts, { claimed: 1, READY: 1 });
  assert.equal(s.reasons.winner.seat, 'a');
  assert.equal(s.reasons.runner_up.seat, 'c');
  assert.equal(s.reasons.load_gap, 0);

  // READY rows count in the load, and the lowercase/alias inputs normalize to READY.
  const readyLoad = suggestSeat(quest(), [
    { seat: 'x', state: 'waiting', open_counts: { claimed: 1, ready: 2 } },
  ]);
  assert.equal(readyLoad.seat, 'x');
  assert.equal(readyLoad.winner.alive, 'waiting');
  assert.deepEqual(readyLoad.winner.counts, { claimed: 1, READY: 2 });
  assert.equal(readyLoad.winner.load, 3);
});

test('single-seat input suggests it with runner-up null', () => {
  const s = suggestSeat(quest(), [workload('solo', 2, 1)]);
  assert.equal(s.seat, 'solo');
  assert.equal(s.runner_up, null);
  assert.equal(s.reasons.runner_up, null);
  assert.equal(s.reasons.runner_up_counts, null);
  assert.equal(s.reasons.load_gap, null);
  assert.equal(s.reasons.tie_break_applied, false);
  assert.deepEqual(s.reasons.tied_with_winner, ['solo']);
  assert.deepEqual(s.winner.counts, { claimed: 2, READY: 1 });
  assert.equal(s.winner.load, 3);

  const stoppedOnly = suggestSeat(quest(), [workload('solo', 0, 0, 'stopped')]);
  assert.equal(stoppedOnly.seat, null);
  assert.equal(stoppedOnly.reason, 'no-eligible-seat');
  assert.equal(stoppedOnly.runner_up, null);
  assert.equal(stoppedOnly.reasons.ineligible_seats, 1);
});

test('empty quest input yields no suggestion, explicit null and reason', () => {
  const workloads = [workload('a', 0, 0)];
  for (const empty of [null, undefined, {}, [], { id: 'q-only' }]) {
    const s = suggestSeat(empty, workloads);
    assert.equal(s.seat, null);
    assert.equal(s.reason, 'no-quest');
    assert.ok(s.reason.length > 0);
    assert.equal(s.winner, null);
    assert.equal(s.runner_up, null);
    assert.equal(s.quest, null);
    assert.equal(s.reasons.quest, null);
    assert.equal(s.reasons.winner_counts, null);
    assert.equal(s.reasons.runner_up_counts, null);
    assert.equal(s.reasons.seats_considered, 1);
    assert.equal(s.reasons.no_reader_seats, 0);
  }
  for (const empty of [[], null, undefined]) {
    const batch = suggestAssignments(empty, workloads);
    assert.deepEqual(batch.suggestions, []);
    assert.equal(batch.suggestion, null);
    assert.equal(batch.seat, null);
    assert.equal(batch.reason, 'no-quests');
    assert.equal(batch.suggestions_made, 0);
    assert.equal(batch.seats_considered, 1);
    assert.equal(batch.no_reader_seats, 0);
    assert.match(batch.reasons.detail, /empty quest input/i);
  }
});

test('quest stage/region/age normalize from board aliases and echo in the suggestion', () => {
  const workouts = [workload('a', 0, 0)];
  const fromStatus = suggestSeat({ id: 'q2', status: 'READY', region: 'R5', age: 1.5 }, workouts);
  assert.deepEqual(fromStatus.quest, { id: 'q2', stage: 'READY', region: 'R5', age_h: 1.5 });
  const stageWins = suggestSeat({ id: 'q3', stage: 'todo', status: 'done', region: 'R8', age_h: 0 }, workouts);
  assert.deepEqual(stageWins.quest, { id: 'q3', stage: 'todo', region: 'R8', age_h: 0 });
  const sparse = suggestSeat({ stage: 'claimed' }, workouts);
  assert.equal(sparse.seat, 'a');
  assert.deepEqual(sparse.quest, { id: null, stage: 'claimed', region: null, age_h: null });
});

test('batch suggestion maps every quest, is pure, frozen and never mutates input', () => {
  // The stated rule on this fixture: beta claimed 1 + READY 0 = load 1 beats
  // alpha 0 + 2 = load 2, so beta wins and alpha is the runner-up (gamma stopped).
  const workloads = [
    workload('beta', 1, 0),     // load 1 — the rule's winner
    workload('alpha', 0, 2),    // load 2 — runner-up
    workload('gamma', 0, 0, 'stopped'),
  ];
  const quests = [
    { id: 'q1', stage: 'todo', region: 'R4', age_h: 0.5 },
    { id: 'q2', status: 'claimed', region: 'R8', age_h: 12 },
    { id: 'q3', stage: 'READY', region: 'R10', age_h: null },
  ];
  const wBefore = JSON.stringify(workloads);
  const qBefore = JSON.stringify(quests);
  const res = suggestAssignments(quests, workloads);
  assert.equal(res.suggestions.length, 3);
  assert.equal(res.suggestions_made, 3);
  assert.equal(res.suggestion, res.suggestions[0]);
  assert.equal(res.seat, 'beta');
  assert.equal(res.reason, RULE);
  assert.deepEqual(res.reasons.winner_counts, { claimed: 1, READY: 0 });
  assert.deepEqual(res.reasons.runner_up_counts, { claimed: 0, READY: 2 });
  assert.equal(res.seats_considered, 3);
  assert.equal(res.eligible_seats, 2);
  assert.equal(res.ineligible_seats, 1);
  assert.equal(res.no_reader_seats, 0);
  assert.ok(Object.isFrozen(res));
  assert.ok(Object.isFrozen(res.suggestions));
  for (const [i, s] of res.suggestions.entries()) {
    assert.ok(Object.isFrozen(s));
    assert.equal(s.seat, 'beta');
    assert.equal(s.runner_up.seat, 'alpha');
    assert.equal(s.quest.id, quests[i].id);
  }
  assert.deepEqual(res.suggestions[0], suggestSeat(quests[0], workloads));
  assert.equal(JSON.stringify(workloads), wBefore, 'workloads input is not mutated');
  assert.equal(JSON.stringify(quests), qBefore, 'quests input is not mutated');
  const again = suggestAssignments(quests, workloads);
  assert.deepEqual(again, res, 'repeat calls are identical');

  workloads[0].open.claimed = 99;
  workloads.push(workload('delta', 0, 0));
  quests[0].stage = 'changed';
  assert.equal(res.suggestions[0].quest.stage, 'todo', 'result is decoupled from later mutation');
  assert.equal(res.suggestions[0].winner.seat, 'beta', 'result keeps its captured winner');
  assert.equal(res.suggestions[0].winner.load, 1, 'result keeps its captured winner load');
});

test('malformed inputs are refused with the piece prefix', () => {
  const okWorkloads = [workload('a', 0, 0)];
  assert.throws(() => suggestSeat(quest(), null), /seat-assigner: workloads must be an array/);
  assert.throws(() => suggestSeat(quest(), [null]), /seat-assigner: workload must be an object/);
  assert.throws(() => suggestSeat(quest(), [{}]), /seat-assigner: workload seat id/);
  assert.throws(() => suggestSeat(quest(), [workload('a', 0, 0), workload('a', 1, 0)]), /seat-assigner: duplicate seat id a/);
  assert.throws(() => suggestSeat(quest(), [{ seat: 'a', alive: 'dead', open: { claimed: 0, READY: 0 } }]), /seat-assigner:.*alive/);
  assert.throws(() => suggestSeat(quest(), [{ seat: 'a', alive: 'working', open: 3 }]), /seat-assigner:.*open/);
  assert.throws(() => suggestSeat(quest(), [{ seat: 'a', alive: 'working', open: { claimed: -1, READY: 0 } }]), /seat-assigner:.*claimed/);
  assert.throws(() => suggestSeat(quest(), [{ seat: 'a', alive: 'working', open: { claimed: 0, READY: NaN } }]), /seat-assigner:.*READY/);
  assert.throws(() => suggestSeat('not-a-quest', okWorkloads), /seat-assigner: quest must be an object/);
  assert.throws(() => suggestSeat({ stage: 7 }, okWorkloads), /seat-assigner:.*stage/);
  assert.throws(() => suggestSeat({ stage: 'todo', region: 5 }, okWorkloads), /seat-assigner:.*region/);
  assert.throws(() => suggestSeat({ stage: 'todo', age_h: -1 }, okWorkloads), /seat-assigner:.*age/);
  assert.throws(() => suggestSeat([quest()], okWorkloads), /seat-assigner: quest must be a single object/);
  assert.throws(() => suggestAssignments('nope', okWorkloads), /seat-assigner: quests must be an array/);
});

test('a count that JSON.stringify cannot serialize keeps the prefixed refusal naming seat and key', () => {
  // The phone-review defect: readCount built its fail() message by interpolating
  // JSON.stringify(value), so a count JSON cannot serialize (a BigInt, a circular object) threw
  // the engine's unprefixed "Do not know how to serialize a BigInt" TypeError before fail() ran,
  // dropping the seat-assigner: prefix and the seat/key. RED on the unfixed piece (the caught
  // message is the unprefixed serialize error); GREEN once the value renders through a
  // never-throwing show() so the promised prefixed TypeError names the seat and count field.
  const caught = (fn) => { try { fn(); return null; } catch (e) { return e; } };
  for (const [which, open] of [['claimed', { claimed: 2n, READY: 0 }], ['READY', { claimed: 0, READY: 2n }]]) {
    const err = caught(() => suggestSeat(quest(), [{ seat: 'atlas_seat', alive: 'working', open }]));
    assert.ok(err instanceof TypeError, `${which}: refused with a TypeError`);
    assert.ok(err.message.startsWith('seat-assigner: '), `${which}: message carries the piece prefix`);
    assert.match(err.message, new RegExp(`workload atlas_seat: ${which} count`));
  }
});

test('every fail() diagnostic survives a value JSON.stringify cannot serialize', () => {
  // One cause at all seven diagnostic sites (count :41, workload seat id :61, alive :69, quest
  // stage :172, region :176, age :181, id :185): a non-serializable value must keep the prefixed
  // TypeError that names the field, never the engine's unprefixed serialize error.
  const caught = (fn) => { try { fn(); return null; } catch (e) { return e; } };
  const okWorkloads = [workload('a', 0, 0)];
  const cases = [
    ['seat id', () => suggestSeat(quest(), [{ seat: 2n, alive: 'working', open: { claimed: 0, READY: 0 } }])],
    ['count', () => suggestSeat(quest(), [{ seat: 'a', alive: 'working', open: { claimed: 2n, READY: 0 } }])],
    ['alive', () => suggestSeat(quest(), [{ seat: 'a', alive: 2n, open: { claimed: 0, READY: 0 } }])],
    ['stage', () => suggestSeat({ stage: 2n, region: 'R4' }, okWorkloads)],
    ['region', () => suggestSeat({ stage: 'todo', region: 2n }, okWorkloads)],
    ['age', () => suggestSeat({ stage: 'todo', age_h: 2n }, okWorkloads)],
    ['quest id', () => suggestSeat({ id: 2n, stage: 'todo' }, okWorkloads)],
  ];
  for (const [field, call] of cases) {
    const err = caught(call);
    assert.ok(err instanceof TypeError, `${field}: refused with a TypeError`);
    assert.ok(err.message.startsWith('seat-assigner: '), `${field}: message carries the piece prefix`);
    assert.doesNotMatch(err.message, /serialize a BigInt|Do not know how/, `${field}: not the engine serialize error`);
  }
});

test('real snapshot oracle: 24 seats, one no-reader probe, id tie-break picks atlas', () => {
  const SEAT_KINDS = ['paid_seat', 'free_seat', 'phone_seat'];
  const seatUnits = snap.units.filter((u) => SEAT_KINDS.includes(u.kind));
  assert.equal(seatUnits.length, 24);
  const claimedBySeat = new Map(seatUnits.map((u) => [u.id, 0]));
  let claimedTotal = 0;
  for (const q of snap.quests) {
    if (q.status === 'claimed' && claimedBySeat.has(q.assignee)) {
      claimedBySeat.set(q.assignee, claimedBySeat.get(q.assignee) + 1);
      claimedTotal += 1;
    }
  }
  assert.equal(claimedTotal, 33);
  const zeroAlive = seatUnits
    .filter((u) => u.alive !== 'stopped' && claimedBySeat.get(u.id) === 0)
    .map((u) => u.id)
    .sort();
  const probe = zeroAlive[zeroAlive.length - 1];
  assert.equal(probe, 'sirius');
  const workloads = seatUnits.map((u) => (u.id === probe
    ? { seat: u.id, alive: u.alive }
    : { seat: u.id, alive: u.alive, open: { claimed: claimedBySeat.get(u.id), READY: 0 } }));

  // Independent oracle: eligible alive seats with reader counts, ranked (load, seat id).
  const expected = workloads
    .filter((w) => w.open && (w.alive === 'working' || w.alive === 'waiting'))
    .map((w) => ({ seat: w.seat, load: w.open.claimed + w.open.READY }))
    .sort((a, b) => (a.load - b.load) || (a.seat < b.seat ? -1 : a.seat > b.seat ? 1 : 0));
  assert.equal(expected.length, 19);
  assert.equal(expected[0].seat, 'atlas');
  assert.equal(expected[1].seat, 'gemini_paid');
  assert.deepEqual(expected.filter((e) => e.load === 0).map((e) => e.seat), ['atlas', 'gemini_paid', 'nous1']);

  const quests = snap.quests.map((q) => ({ id: q.id, stage: q.status, region: q.region, age_h: q.age_h }));
  const res = suggestAssignments(quests, workloads);
  assert.equal(res.seats_considered, 24);
  assert.equal(res.eligible_seats, 19);
  assert.equal(res.ineligible_seats, 4);
  assert.equal(res.no_reader_seats, 1);
  assert.deepEqual(res.no_reader, [probe]);
  assert.equal(res.suggestions_made, 100);
  assert.equal(res.suggestions.length, 100);
  for (const s of res.suggestions) {
    assert.equal(s.seat, expected[0].seat);
    assert.equal(s.winner.seat, 'atlas');
    assert.equal(s.runner_up.seat, 'gemini_paid');
    assert.deepEqual(s.winner.counts, { claimed: 0, READY: 0 });
    assert.deepEqual(s.runner_up.counts, { claimed: 0, READY: 0 });
    assert.notEqual(s.seat, probe);
  }
  assert.deepEqual(res.suggestions[0].quest, {
    id: snap.quests[0].id, stage: snap.quests[0].status, region: snap.quests[0].region, age_h: snap.quests[0].age_h,
  });
});

test('bench prints exactly one JSON line with required counts and timing', () => {
  const bench = fileURLToPath(new URL('../pieces/seat-assigner/bench.mjs', import.meta.url));
  const res = spawnSync(process.execPath, [bench], { encoding: 'utf8' });
  assert.equal(res.status, 0, res.stderr);
  const lines = res.stdout.trim().split('\n');
  assert.equal(lines.length, 1, 'the bench prints exactly one JSON line');
  const j = JSON.parse(lines[0]);
  assert.equal(j.piece, 'seat-assigner');
  assert.equal(j.seats_considered, 24);
  assert.equal(j.eligible_seats, 19);
  assert.equal(j.ineligible_seats, 4);
  assert.equal(j.no_reader_seats, 1);
  assert.equal(j.no_reader_seats, j.no_reader.length);
  assert.ok(j.no_reader.includes('sirius'));
  assert.equal(j.suggestions_made, 1000);
  assert.equal(j.suggested_seat, 'atlas');
  assert.equal(j.runner_up_seat, 'gemini_paid');
  assert.equal(typeof j.ms_per_1000_suggestions, 'number');
  assert.ok(Number.isFinite(j.ms_per_1000_suggestions) && j.ms_per_1000_suggestions >= 0);
  assert.equal(j.snapshot.units, snap.units.length);
  assert.equal(j.snapshot.quests, snap.quests.length);
});
