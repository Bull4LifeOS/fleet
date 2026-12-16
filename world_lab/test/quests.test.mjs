// The quests piece (world_lab/pieces/quests): per-region stage counts, oldest_h, age heat and the
// sitting detector. Real snapshot at module top, the repo's test convention (test/fires.test.mjs).
// Sitting rule under test (see pieces/quests/README.md): claimed only, finite age strictly greater
// than budgetH(difficulty) = 24h (<=2), 48h (>2 and <=4), 72h (>4); unknown age/difficulty never sits.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { REGION_IDS } from '../src/feed/contract.js';
import { questBoard, budgetH, ageHeat, isSitting } from '../pieces/quests/quests.mjs';

const snap = JSON.parse(readFileSync(new URL('../data/snapshot/world.json', import.meta.url), 'utf8'));

// A small synthetic quest with the contract shape; override the deciding fields per test.
const q = (over = {}) => ({
  id: 'q1', region: 'R1', title: 't', status: 'todo', lane: 'free', assignee: '',
  difficulty: 3, age_h: 1, ...over,
});
const board = (quests) => questBoard({ schema: 'b4l-world/1', at: snap.at, quests });
// The sitting ladder restated independently of the piece, as a plain filter over the snapshot.
const plainBudget = (d) => (typeof d !== 'number' || !Number.isFinite(d) || d <= 0 ? null
  : d <= 2 ? 24 : d <= 4 ? 48 : 72);

test('per-region counts equal a plain count over the snapshot', () => {
  const got = questBoard(snap);
  let total = 0;
  for (const rid of REGION_IDS) {
    const sub = snap.quests.filter((x) => x.region === rid);
    const plain = {
      todo: sub.filter((x) => x.status === 'todo').length,
      claimed: sub.filter((x) => x.status === 'claimed').length,
      blocked: sub.filter((x) => x.status === 'blocked').length,
    };
    assert.deepEqual(
      { todo: got[rid].todo, claimed: got[rid].claimed, blocked: got[rid].blocked },
      plain, rid);
    const plainSitting = sub
      .filter((x) => x.status === 'claimed' && plainBudget(x.difficulty) !== null
        && Number.isFinite(x.age_h) && Math.max(x.age_h, 0) > plainBudget(x.difficulty))
      .map((x) => x.id).sort();
    assert.deepEqual(got[rid].sitting, plainSitting, `${rid} sitting`);
    const counted = sub.filter((x) => ['todo', 'claimed', 'blocked'].includes(x.status));
    const plainOldest = counted.length ? Math.max(...counted.map((x) => Math.max(x.age_h, 0))) : 0;
    assert.equal(got[rid].oldest_h, plainOldest, `${rid} oldest_h`);
    total += got[rid].todo + got[rid].claimed + got[rid].blocked;
  }
  assert.equal(total, snap.quests.length, 'every snapshot quest is counted exactly once');
  assert.deepEqual(Object.keys(got).sort(), [...REGION_IDS].sort(), 'no extra or missing regions');
});

test('the snapshot ships exactly the six stale claimed D3 rows as sitting, all in R8', () => {
  const got = questBoard(snap);
  const all = Object.entries(got).flatMap(([rid, b]) => b.sitting.map((id) => [rid, id]));
  assert.equal(all.length, 6);
  assert.ok(all.every(([rid]) => rid === 'R8'), 'every sitting quest is in R8');
  const byId = new Map(snap.quests.map((x) => [x.id, x]));
  const ages = all.map(([, id]) => byId.get(id).age_h).sort((a, b) => a - b);
  assert.deepEqual(ages, [262.9, 264.5, 271.4, 274.5, 278.1, 297.9]);
  assert.ok(all.every(([, id]) => byId.get(id).status === 'claimed' && byId.get(id).difficulty === 3));
  // The next-oldest claimed quest (18.9h, the sole D6) is far inside its 72h budget.
  const d6 = snap.quests.find((x) => x.difficulty === 6);
  assert.ok(!got[d6.region].sitting.includes(d6.id));
});

test('the budget boundary is strict: age equal to the budget is heat 1, not sitting', () => {
  assert.equal(isSitting(q({ status: 'claimed', difficulty: 2, age_h: 24 })), false);
  assert.equal(isSitting(q({ status: 'claimed', difficulty: 2, age_h: 24.1 })), true);
  assert.equal(isSitting(q({ status: 'claimed', difficulty: 3, age_h: 48 })), false);
  assert.equal(isSitting(q({ status: 'claimed', difficulty: 3, age_h: 48.1 })), true);
  assert.equal(isSitting(q({ status: 'claimed', difficulty: 5, age_h: 72 })), false);
  assert.equal(isSitting(q({ status: 'claimed', difficulty: 5, age_h: 72.1 })), true);
  assert.equal(ageHeat(q({ difficulty: 3, age_h: 48 })), 1);
});

test('only claimed quests can be sitting: an old todo, blocked, done or void quest never sits', () => {
  for (const status of ['todo', 'blocked', 'done', 'void']) {
    assert.equal(isSitting(q({ status, difficulty: 2, age_h: 999 })), false, status);
  }
  const got = board([
    q({ id: 'old-todo', status: 'todo', difficulty: 2, age_h: 999 }),
    q({ id: 'old-blocked', status: 'blocked', difficulty: 2, age_h: 999 }),
    q({ id: 'old-claimed', status: 'claimed', difficulty: 2, age_h: 999 }),
  ]);
  assert.deepEqual(got.R1, { todo: 1, claimed: 1, blocked: 1, sitting: ['old-claimed'], oldest_h: 999 });
});

test('sitting is stable for the same input: repeat calls and shuffled order give the same board', () => {
  const before = JSON.stringify(snap);
  const a = questBoard(snap);
  const b = questBoard(snap);
  assert.deepEqual(a, b);
  const shuffled = { ...snap, quests: [...snap.quests].reverse() };
  assert.deepEqual(questBoard(shuffled), a, 'quest order must not change the board (sitting ids are sorted)');
  assert.equal(JSON.stringify(snap), before, 'the input snapshot is never mutated');
});

test('sitting changes only with age or status', () => {
  const young = q({ id: 'w1', status: 'claimed', difficulty: 3, age_h: 10 });
  assert.deepEqual(board([young]).R1.sitting, []);
  assert.deepEqual(board([{ ...young, age_h: 49 }]).R1.sitting, ['w1'], 'age past the budget sits');
  assert.deepEqual(board([{ ...young, age_h: 49, status: 'todo' }]).R1.sitting, [], 'unclaiming unsits');
  assert.deepEqual(board([{ ...young, age_h: 49, status: 'blocked' }]).R1.sitting, [], 'blocked never sits');
  assert.equal(board([{ ...young, age_h: 49, status: 'todo' }]).R1.todo, 1);
});

test('an empty region gives zeros, never a crash', () => {
  const got = board([q({ id: 'only', region: 'R1', status: 'claimed', age_h: 2 })]);
  assert.deepEqual(Object.keys(got).sort(), [...REGION_IDS].sort(), 'all 10 contract regions present');
  for (const rid of REGION_IDS.filter((r) => r !== 'R1')) {
    assert.deepEqual(got[rid], { todo: 0, claimed: 0, blocked: 0, sitting: [], oldest_h: 0 }, rid);
  }
  assert.deepEqual(got.R1, { todo: 0, claimed: 1, blocked: 0, sitting: [], oldest_h: 2 });
});

test('empty and malformed snapshots give the zero board, never a crash', () => {
  const zero = { todo: 0, claimed: 0, blocked: 0, sitting: [], oldest_h: 0 };
  for (const bad of [undefined, null, {}, { quests: null }, { quests: [] }, { quests: 'nope' }, 42, 'snap']) {
    const got = questBoard(bad);
    assert.deepEqual(Object.keys(got).sort(), [...REGION_IDS].sort(), String(bad));
    assert.deepEqual(got.R8, zero, String(bad));
  }
  const got = board([null, undefined, 42, 'x', {}, q({ id: 'ok', region: 'R3', age_h: 5 })]);
  assert.equal(got.R3.todo, 1, 'the one usable quest is still counted');
  assert.equal(got.R3.oldest_h, 5);
});

test('budgetH is the difficulty ladder and null for unknown difficulty', () => {
  assert.equal(budgetH(1), 24);
  assert.equal(budgetH(2), 24);
  assert.equal(budgetH(2.5), 48);
  assert.equal(budgetH(3), 48);
  assert.equal(budgetH(4), 48);
  assert.equal(budgetH(5), 72);
  assert.equal(budgetH(6), 72);
  assert.equal(budgetH(100), 72);
  for (const bad of [null, undefined, 0, -3, NaN, Infinity, '3', {}]) {
    assert.equal(budgetH(bad), null, String(bad));
  }
});

test('ageHeat is age over budget, uncapped, negative age clamped, unknown data null', () => {
  assert.equal(ageHeat(q({ difficulty: 3, age_h: 96 })), 2);
  assert.equal(ageHeat(q({ difficulty: 3, age_h: 24 })), 0.5);
  assert.equal(ageHeat(q({ difficulty: 2, age_h: 2400 })), 100, 'heat has no cap of its own');
  assert.equal(ageHeat(q({ difficulty: 3, age_h: -5 })), 0, 'a negative (future) age clamps to 0');
  assert.equal(ageHeat(q({ difficulty: null, age_h: 96 })), null);
  assert.equal(ageHeat(q({ difficulty: 3, age_h: null })), null);
  assert.equal(ageHeat(q({ difficulty: 3, age_h: NaN })), null);
  assert.equal(ageHeat(null), null);
});

test('unknown difficulty or age is never sitting, however old the quest looks', () => {
  assert.equal(isSitting(q({ status: 'claimed', difficulty: null, age_h: 9999 })), false);
  assert.equal(isSitting(q({ status: 'claimed', difficulty: 3, age_h: null })), false);
  assert.equal(isSitting(q({ status: 'claimed', difficulty: 3, age_h: NaN })), false);
  assert.equal(isSitting(q({ status: 'claimed', difficulty: 3, age_h: -10 })), false);
  assert.equal(isSitting(null), false);
  assert.equal(isSitting(undefined), false);
});

test('oldest_h is the max usable age among counted stages; done and void feed neither counts nor oldest', () => {
  const got = board([
    q({ id: 'a', region: 'R4', status: 'todo', age_h: 3 }),
    q({ id: 'b', region: 'R4', status: 'claimed', age_h: 7.5 }),
    q({ id: 'c', region: 'R4', status: 'blocked', age_h: null }),
    q({ id: 'd', region: 'R4', status: 'done', age_h: 500 }),
    q({ id: 'e', region: 'R4', status: 'void', age_h: 900 }),
    q({ id: 'f', region: 'R5', status: 'todo', age_h: null }),
    q({ id: 'g', region: 'R5', status: 'claimed', age_h: -4 }),
  ]);
  assert.deepEqual(got.R4, { todo: 1, claimed: 1, blocked: 1, sitting: [], oldest_h: 7.5 });
  assert.equal(got.R5.oldest_h, 0, 'no usable age in the region reads 0, not a crash or a negative');
});

test('a quest region outside the contract keeps its bucket and is counted, never coerced', () => {
  const got = board([
    q({ id: 'x1', region: 'R99', status: 'claimed', difficulty: 2, age_h: 100 }),
    q({ id: 'x2', region: '', status: 'todo', age_h: 5 }),
    q({ id: 'x3', region: undefined, status: 'todo', age_h: 5 }),
  ]);
  assert.deepEqual(got.R99, { todo: 0, claimed: 1, blocked: 0, sitting: ['x1'], oldest_h: 100 });
  assert.equal(got.R1.todo, 0, 'a quest with no usable region is not coerced into R1 (or anywhere)');
  assert.equal(Object.keys(got).length, REGION_IDS.length + 1, 'only the carried unknown region is added');
  // A region string that is a prototype key must land in its own bucket, not corrupt the board.
  const hostile = board([q({ id: 'p1', region: '__proto__', status: 'todo', age_h: 1 })]);
  assert.deepEqual(hostile['__proto__'], { todo: 1, claimed: 0, blocked: 0, sitting: [], oldest_h: 1 });
  assert.equal(Object.getPrototypeOf(hostile), Object.prototype);
});
