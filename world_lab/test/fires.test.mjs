// The fires piece (world_lab/pieces/fires): age, size, region totals and the owner link on top of the
// contract's firesFrom. Real snapshot at module top, the repo's test convention (test/contract.test.mjs).
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { REGION_IDS, firesFrom } from '../src/feed/contract.js';
import { fireState, sizeOf } from '../pieces/fires/fires.mjs';

const snap = JSON.parse(readFileSync(new URL('../data/snapshot/world.json', import.meta.url), 'utf8'));
const T0 = Date.parse('2026-12-15T19:00:00Z');
const iso = (ms) => new Date(ms).toISOString();

// A small synthetic snapshot: only the fields a fire reads. at is the cut time.
function small(meters, quests = [], extras = {}) {
  return { schema: 'b4l-world/1', at: iso(T0), units: [], jobs: [], meters, machines: [], quests, ...extras };
}
const meter = (id, region, level) => ({ id, region, level, value: 1, target: 't', why: 'w' });
const quest = (id, region, title, status = 'todo', assignee = '') =>
  ({ id, region, title, status, lane: 'free', assignee, difficulty: 2, age_h: 1 });
const withLevels = (byId) => ({
  ...snap,
  meters: snap.meters.map((m) => (byId[m.id] ? { ...m, level: byId[m.id] } : m)),
});
const fireIds = (fires) => fires.map((f) => f.id);

test('the update finds every fire of the reference rule and never fewer', () => {
  const fires = fireState().update(snap, snap.at);
  const reference = firesFrom(snap);
  for (const f of reference) assert.ok(fires.some((g) => g.id === f.id), f.id);
  assert.equal(fires.length, reference.length);
  for (const f of fires) {
    const ref = reference.find((r) => r.id === f.id);
    assert.equal(f.level, ref.level, f.id);
    assert.equal(f.region, ref.region, f.id);
  }
});

test('every RED meter of the snapshot is a fire, a GREEN one never', () => {
  const fires = fireState().update(snap, snap.at).filter((f) => f.id.startsWith('meter:'));
  for (const m of snap.meters.filter((m) => m.level === 'RED')) {
    assert.ok(fires.some((f) => f.id === `meter:${m.id}`), m.id);
  }
  assert.ok(!fires.some((f) => snap.meters.find((m) => m.id === f.id.slice(6)).level === 'GREEN'));
});

test('a meter that turns GREEN by a delta puts its fire out', () => {
  const s0 = small([meter('alpha', 'R1', 'RED')]);
  const s1 = small([meter('alpha', 'R1', 'GREEN')]);
  const st = fireState();
  assert.equal(st.update(s0, iso(T0)).length, 1);
  assert.deepEqual(st.update(s1, iso(T0 + 60_000)), []);
  // ...and one that turns red again is a fire again, born new (see the age-reset test).
});

test('age grows across updates', () => {
  const s = small([meter('alpha', 'R1', 'RED')]);
  const st = fireState();
  assert.equal(st.update(s, iso(T0))[0].age_s, 0);
  assert.equal(st.update(s, iso(T0 + 30_000))[0].age_s, 30);
  assert.equal(st.update(s, iso(T0 + 90_000))[0].age_s, 90);
});

test('age resets when a fire goes out and comes back', () => {
  const on = small([meter('alpha', 'R1', 'RED')]);
  const off = small([meter('alpha', 'R1', 'GREEN')]);
  const st = fireState();
  assert.equal(st.update(on, iso(T0))[0].age_s, 0);
  assert.equal(st.update(on, iso(T0 + 100_000))[0].age_s, 100);
  assert.deepEqual(st.update(off, iso(T0 + 150_000)), []);
  const back = st.update(on, iso(T0 + 250_000));
  assert.equal(back.length, 1);
  assert.equal(back[0].age_s, 0, 'a returning fire is born at age 0, not at its old age');
  assert.equal(st.update(on, iso(T0 + 310_000))[0].age_s, 60);
});

test('a fire born mid-stream starts at age 0 when it first shows', () => {
  const s0 = small([meter('alpha', 'R1', 'GREEN')]);
  const s1 = small([meter('alpha', 'R1', 'RED'), meter('beta', 'R2', 'AMBER')]);
  const st = fireState();
  st.update(s0, iso(T0));
  const born = st.update(s1, iso(T0 + 5_000));
  assert.equal(born.length, 2);
  for (const f of born) assert.equal(f.age_s, 0);
  assert.equal(st.update(s1, iso(T0 + 7_000))[0].age_s, 2);
});

test('age is zero at first sighting on the real snapshot', () => {
  const st = fireState();
  for (const f of st.update(snap, snap.at)) assert.equal(f.age_s, 0);
});

test('age never goes negative when a delta arrives out of order', () => {
  const s = small([meter('alpha', 'R1', 'RED')]);
  const st = fireState();
  st.update(s, iso(T0 + 1_000));
  const late = st.update(s, iso(T0 - 500));
  assert.ok(late[0].age_s >= 0, `age_s ${late[0].age_s} is negative`);
  assert.equal(late[0].age_s, 0);
});

test('the same at keeps the same ages (an update is a reading, not a burn)', () => {
  const s = small([meter('alpha', 'R1', 'RED')]);
  const st = fireState();
  const first = st.update(s, iso(T0));
  assert.equal(first[0].age_s, 0);
  const second = st.update(s, iso(T0));
  assert.deepEqual(second, first);
  assert.equal(second[0].age_s, 0, 'a second reading at the same at burns no time');
});

test('size grows with age', () => {
  assert.equal(sizeOf('RED', 0), 4);
  assert.equal(sizeOf('RED', 3600), 8);
  assert.ok(sizeOf('RED', 7200) > sizeOf('RED', 3600));
  assert.ok(sizeOf('RED', 10) > sizeOf('RED', 0));
  const s = small([meter('alpha', 'R1', 'RED')]);
  const st = fireState();
  st.update(s, iso(T0));
  assert.equal(st.update(s, iso(T0 + 3600_000))[0].size, sizeOf('RED', 3600));
});

test('size grows with level', () => {
  assert.ok(sizeOf('RED', 1000) > sizeOf('AMBER', 1000));
  assert.equal(sizeOf('AMBER', 0), 1);
  assert.equal(sizeOf('GREEN', 3600), 0, 'a fire that is not burning has no size');
});

// PHONE REVIEW (row t_261216083230b0f108): the age comment above AGE_TAU_S claimed a fire "doubles its size
// every hour it stays unput-out" while the shipped rule grows linearly, so the comment and the formula
// disagreed. The named repair was measured first: the stated doubling, base * 2 ** (age_s / 3600), reads RED
// 4/8/16 at 0/1/2 h and turns world-summary.test.mjs:356 red (a 5 h AMBER fire reads 32 and beats the 2 h RED
// at 16 in that test's dated set, where worstSize is the max sizeOf over dated fires) — a pin outside this
// row's FILES that the brief holds exactly as it is. The row therefore corrects the one contradictory line it
// owns, the comment, to state the linear rule the piece implements. This test is the consistency guard: RED
// on the old comment, GREEN on the fix, and RED again the day a comment and the formula ever disagree.
test('the age comment and the size formula state the same growth rule', () => {
  const src = readFileSync(new URL('../pieces/fires/fires.mjs', import.meta.url), 'utf8');
  const comment = /One age unit \(seconds\):([\s\S]*?)\*\//.exec(src);
  assert.ok(comment, 'the age comment above AGE_TAU_S is present');
  const claimsDoubling = /doubl/i.test(comment[1]);
  // A rule that really doubles every hour reads RED base 4 as 8 at 1 h and 16 at 2 h; the linear rule reads 12.
  const sizeDoubles = sizeOf('RED', 3600) === 8 && sizeOf('RED', 7200) === 16;
  assert.equal(
    claimsDoubling,
    sizeDoubles,
    `the comment and the formula disagree: the comment claims doubling=${claimsDoubling} while the formula doubles=${sizeDoubles} ` +
      `(sizeOf('RED', 2 h) = ${sizeOf('RED', 7200)}); the stated doubling is blocked by world-summary.test.mjs:356, a pin outside this row's FILES`,
  );
  // The shipped rule, pinned: base * (1 + age_s / 3600), so a RED fire at 2 h is 12, not the doubled-twice 16.
  assert.equal(sizeOf('RED', 7200), 12, 'the linear rule at 2 h: 4 * (1 + 2), not the doubled-twice 16');
});

test('region totals equal the sum of their fires', () => {
  const st = fireState();
  const fires = st.update(snap, snap.at);
  const totals = st.totals();
  assert.deepEqual(totals.map((t) => t.region), [...REGION_IDS]);
  for (const t of totals) {
    const own = fires.filter((f) => f.region === t.region);
    assert.equal(t.fires, own.length, t.region);
    assert.ok(Math.abs(t.size - own.reduce((a, f) => a + f.size, 0)) < 1e-9, t.region);
  }
});

test('region totals are zero for a region with no fire', () => {
  const st = fireState();
  st.update(small([meter('alpha', 'R1', 'RED')]), iso(T0));
  for (const t of st.totals().filter((t) => t.region !== 'R1')) {
    assert.deepEqual(t, { region: t.region, fires: 0, size: 0 });
  }
});

test('the owner is a quest whose title names the meter, else the region', () => {
  const named = small([meter('alpha_beta', 'R1', 'RED')], [quest('q1', 'R1', 'fix alpha_beta now')]);
  assert.equal(fireState().update(named, iso(T0))[0].owner, 'q1');
  const unnamed = small([meter('gamma', 'R1', 'RED')], [quest('q9', 'R1', 'something else')]);
  assert.equal(fireState().update(unnamed, iso(T0))[0].owner, 'R1');
});

test('the title match is case-insensitive and spans the underscore/space spellings', () => {
  const s = small([meter('alpha_beta', 'R1', 'RED')], [quest('q2', 'R1', 'Fix ALPHA-BETA')]);
  assert.equal(fireState().update(s, iso(T0))[0].owner, 'q2');
});

test('a claimed quest outranks an unclaimed one as the owner link', () => {
  const s = small([meter('alpha_beta', 'R1', 'RED')], [
    quest('q_todo', 'R1', 'fix alpha_beta'),
    quest('q_claimed', 'R1', 'fix alpha_beta properly', 'claimed', 'kaia'),
  ]);
  assert.equal(fireState().update(s, iso(T0))[0].owner, 'q_claimed');
});

test('the owner link works for any fire kind, not only meters', () => {
  const s = {
    ...small([], [quest('q3', 'R4', 'look at server_x')]),
    units: [{ id: 'server_x', region: 'R4', kind: 'free_seat', alive: 'stopped' }],
  };
  const fires = fireState().update(s, iso(T0));
  assert.deepEqual(fireIds(fires), ['unit:server_x']);
  assert.equal(fires[0].owner, 'q3');
});

test('every fire carries exactly the six fields of the contract of this piece', () => {
  const fires = fireState().update(snap, iso(T0 + 5_000));
  assert.ok(fires.length > 0);
  for (const f of fires) {
    assert.deepEqual(Object.keys(f), ['id', 'region', 'level', 'age_s', 'size', 'owner']);
    assert.equal(typeof f.age_s, 'number');
    assert.equal(typeof f.size, 'number');
  }
});

test('at is an ISO time, an epoch ms, or the snapshot itself', () => {
  const s = small([meter('alpha', 'R1', 'RED')]);
  const byIso = fireState();
  const byMs = fireState();
  const byDefault = fireState();
  byIso.update(s, iso(T0));
  byMs.update(s, T0);
  byDefault.update({ ...s, at: iso(T0) });
  assert.equal(byIso.update(s, iso(T0 + 12_000))[0].age_s, 12);
  assert.equal(byMs.update(s, T0 + 12_000)[0].age_s, 12);
  assert.equal(byDefault.update({ ...s, at: iso(T0 + 12_000) })[0].age_s, 12);
});

test('a stopped unit and a machine not ok are fires in their own region', () => {
  const fires = fireState().update(snap, snap.at);
  const stopped = fires.find((f) => f.id === 'unit:engine_standin');
  assert.equal(stopped.region, 'R4');
  assert.equal(stopped.level, 'AMBER');
  assert.equal(fires.find((f) => f.id === 'machine:box').region, 'R7');
});

test('update never mutates the snapshot it reads', () => {
  const before = structuredClone(snap);
  const st = fireState();
  st.update(snap, snap.at);
  st.update(withLevels({ card_parity: 'GREEN', free_power: 'GREEN' }), iso(T0 + 1000));
  st.update(snap, iso(T0 + 2000));
  assert.deepEqual(snap, before);
});

test('a GREEN delta really closes the real snapshot fire and it stays closed', () => {
  const st = fireState();
  st.update(snap, snap.at);
  const green = withLevels({ card_parity: 'GREEN' });
  const after = st.update(green, iso(Date.parse(snap.at) + 60_000));
  assert.ok(!fireIds(after).includes('meter:card_parity'));
  assert.equal(st.update(green, iso(Date.parse(snap.at) + 120_000)).some((f) => f.id === 'meter:card_parity'), false);
});

test('fires() returns the last update and seen() the first-seen map', () => {
  const s = small([meter('alpha', 'R1', 'RED')]);
  const st = fireState();
  const first = st.update(s, iso(T0));
  assert.deepEqual(st.fires(), first);
  st.update(s, iso(T0 + 30_000));
  assert.equal(st.seen().get('meter:alpha'), T0);
});

test('an empty world has no fires and all-zero totals', () => {
  const st = fireState();
  assert.deepEqual(st.update(small([]), iso(T0)), []);
  for (const t of st.totals()) assert.deepEqual(t, { region: t.region, fires: 0, size: 0 });
  assert.equal(st.totals().length, REGION_IDS.length);
});