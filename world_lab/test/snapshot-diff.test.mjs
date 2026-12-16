// snapshot-diff (G-24): what changed between two reads. Pure function over two snapshot-shaped
// inputs; every DONE-WHEN rule of the brief has a test here against the real snapshot fixture
// (data/snapshot/world.json, cut 2026-12-15) and planted synthetic pairs.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { COLLECTIONS, firesFrom } from '../src/feed/contract.js';
import { HEADLINE_FIELDS, snapshotDiff } from '../pieces/snapshot-diff/snapshot-diff.mjs';

const snap = JSON.parse(readFileSync(new URL('../data/snapshot/world.json', import.meta.url), 'utf8'));

const unit = (id, over = {}) => ({ id, region: 'R8', kind: 'free_seat', alive: 'waiting', score: 1, ...over });
const job = (id, enabled = true, over = {}) => ({ id, region: 'R8', enabled, every_s: 60, ...over });
const meter = (id, level, over = {}) => ({ id, region: 'R8', level, value: 1, ...over });
const machine = (id, state, over = {}) => ({ id, region: 'R7', state, cpu_pct: 1, ...over });
const quest = (id, status, over = {}) => ({ id, region: 'R8', status, difficulty: 2, age_h: 1, ...over });
const mk = (over = {}) => ({
  schema: 'b4l-world/1', at: '2026-12-16T00:00:00Z', sources: {},
  units: [], jobs: [], meters: [], machines: [], quests: [], ...over,
});

function assertReconciles(d) {
  for (const coll of COLLECTIONS) {
    const c = d.collections[coll];
    if (c.before === null || c.after === null) {
      assert.equal(c.delta, null, `${coll} delta null when a side is absent`);
      assert.equal(c.added, null);
      assert.equal(c.removed, null);
      continue;
    }
    assert.equal(c.before + c.delta, c.after, `${coll}: before + delta = after`);
    assert.equal(c.delta, c.added.length - c.removed.length, `${coll}: delta = |added| - |removed|`);
    assert.equal(c.before, c.unchanged + c.changed.length + c.removed.length, `${coll}: before accounts`);
    assert.equal(c.after, c.unchanged + c.changed.length + c.added.length, `${coll}: after accounts`);
    assert.deepEqual(c.added, [...c.added].sort(), `${coll}: added sorted`);
    assert.deepEqual(c.removed, [...c.removed].sort(), `${coll}: removed sorted`);
    assert.equal(new Set(c.added).size, c.added.length, `${coll}: added deduped`);
    assert.equal(new Set(c.removed).size, c.removed.length, `${coll}: removed deduped`);
  }
  if (d.totals.before !== null && d.totals.after !== null) {
    assert.equal(d.totals.before + d.totals.delta, d.totals.after, 'totals reconcile');
  }
}

test('identity diff(x,x) is all-zero for the snapshot fixture', () => {
  const d = snapshotDiff(snap, structuredClone(snap));
  assert.equal(d.gapCount, 0);
  assert.deepEqual(d.gaps, []);
  for (const coll of COLLECTIONS) {
    const c = d.collections[coll];
    assert.equal(c.delta, 0, coll);
    assert.deepEqual(c.added, []);
    assert.deepEqual(c.removed, []);
    assert.deepEqual(c.changed, []);
    assert.deepEqual(c.stateChanged, []);
    assert.equal(c.unchanged, snap[coll].length, coll);
    assert.equal(c.before, snap[coll].length, coll);
    assert.equal(c.after, snap[coll].length, coll);
  }
  assert.equal(d.totals.delta, 0);
  assert.equal(d.totals.added, 0);
  assert.deepEqual(d.questStages.transitions, {});
  assert.deepEqual(d.questStages.regressions, {});
  for (const [stage, s] of Object.entries(d.questStages.stages)) {
    assert.equal(s.entries, 0, stage);
    assert.equal(s.exits, 0, stage);
    assert.equal(s.stayed, s.before, stage);
  }
  assert.deepEqual(d.questStages.stages.todo.before, 67);
  assert.deepEqual(d.questStages.stages.claimed.before, 33);
  assert.deepEqual(d.fires.opened, []);
  assert.deepEqual(d.fires.cleared, []);
  assert.equal(d.fires.aged.length, firesFrom(snap).length);
  assert.equal(d.fires.before, firesFrom(snap).length);
  assert.deepEqual(d.fires.levelChanged, []);
  assert.equal(d.fires.ageDeltaS, 0);
  assertReconciles(d);
});

test('planted fixtures reconcile: before + delta = after for every counted kind', () => {
  const before = mk({
    units: [unit('u1'), unit('u2', { alive: 'working' }), unit('u3')],
    jobs: [job('j1'), job('j2', false)],
    meters: [meter('m1', 'GREEN'), meter('m2', 'RED')],
    machines: [machine('box', 'GREEN'), machine('laptop', 'RED')],
    quests: [quest('q1', 'todo'), quest('q2', 'claimed')],
  });
  const after = mk({
    at: '2026-12-16T01:00:00Z',
    units: [unit('u1', { score: 2 }), unit('u2', { alive: 'stopped' }), unit('u4')],
    jobs: [job('j1', false), job('j3')],
    meters: [meter('m1', 'AMBER'), meter('m3', 'GREEN')],
    machines: [machine('box', 'RED'), machine('laptop', 'RED')],
    quests: [quest('q1', 'claimed'), quest('q3', 'todo')],
  });
  const d = snapshotDiff(before, after);
  assertReconciles(d);
  assert.equal(d.collections.units.before, 3);
  assert.equal(d.collections.units.after, 3);
  assert.equal(d.collections.units.delta, 0);
  assert.equal(d.totals.before, 3 + 2 + 2 + 2 + 2);
  assert.equal(d.totals.after, 3 + 2 + 2 + 2 + 2);
  assert.equal(d.totals.delta, 0);
  assert.equal(d.totals.added, d.totals.removed);
  assert.equal(d.gapCount, 0);
});

test('stage movements are counted per transition with per-stage entry/exit sums', () => {
  const before = mk({
    quests: [
      quest('q1', 'todo'), quest('q2', 'todo'), quest('q8', 'todo'),
      quest('q3', 'claimed'), quest('q4', 'claimed'), quest('q7', 'claimed'),
      quest('q5', 'READY'), quest('q6', 'landed'), quest('q9', 'blocked'),
    ],
  });
  const after = mk({
    quests: [
      quest('q1', 'claimed'), quest('q2', 'READY'), quest('q10', 'todo'),
      quest('q3', 'READY'), quest('q4', 'landed'), quest('q7', 'claimed'),
      quest('q5', 'landed'), quest('q6', 'todo'), quest('q9', 'todo'), quest('q11', 'done'),
    ],
  });
  const d = snapshotDiff(before, after);
  const qs = d.questStages;
  assert.deepEqual(qs.transitions, {
    '(added)->done': 1,
    '(added)->todo': 1,
    'READY->landed': 1,
    'blocked->todo': 1,
    'claimed->READY': 1,
    'claimed->landed': 1,
    'landed->todo': 1,
    'todo->(removed)': 1,
    'todo->READY': 1,
    'todo->claimed': 1,
  });
  assert.deepEqual(Object.keys(qs.transitions), Object.keys(qs.transitions).sort());
  assert.deepEqual(qs.progressions, {
    'READY->landed': 1, 'claimed->READY': 1, 'claimed->landed': 1, 'todo->READY': 1, 'todo->claimed': 1,
  });
  assert.deepEqual(qs.regressions, { 'landed->todo': 1 });
  assert.deepEqual(qs.stages, {
    READY: { before: 1, after: 2, entries: 2, exits: 1, stayed: 0 },
    blocked: { before: 1, after: 0, entries: 0, exits: 1, stayed: 0 },
    claimed: { before: 3, after: 2, entries: 1, exits: 2, stayed: 1 },
    done: { before: 0, after: 1, entries: 1, exits: 0, stayed: 0 },
    landed: { before: 1, after: 2, entries: 2, exits: 1, stayed: 0 },
    todo: { before: 3, after: 3, entries: 3, exits: 3, stayed: 0 },
  });
  // Sum of exits = sum of outgoing transitions per stage; sum of entries = sum of incoming.
  for (const [stage, s] of Object.entries(qs.stages)) {
    const out = Object.entries(qs.transitions)
      .filter(([k]) => k.startsWith(`${stage}->`))
      .reduce((n, [, v]) => n + v, 0);
    const inn = Object.entries(qs.transitions)
      .filter(([k]) => k.endsWith(`->${stage}`))
      .reduce((n, [, v]) => n + v, 0);
    assert.equal(s.exits, out, `${stage} exits = outgoing transitions`);
    assert.equal(s.entries, inn, `${stage} entries = incoming transitions`);
    assert.equal(s.before + s.entries - s.exits, s.after, `${stage} reconciles`);
  }
  const stageBefore = Object.values(qs.stages).reduce((n, s) => n + s.before, 0);
  assert.equal(stageBefore, d.collections.quests.before);
});

test('added and removed ids are exact sets (no duplicates, sorted)', () => {
  const before = mk({ units: [unit('b'), unit('a'), unit('c'), unit('a', { score: 9 })] });
  const after = mk({ units: [unit('c'), unit('d'), unit('a'), unit('e')] });
  const d = snapshotDiff(before, after);
  assert.deepEqual(d.collections.units.added, ['d', 'e']);
  assert.deepEqual(d.collections.units.removed, ['b']);
  // The duplicate 'a' in before is a gap (first wins), never a second set member.
  assert.deepEqual(d.gaps, [{ side: 'before', collection: 'units', kind: 'duplicate-id', id: 'a', index: 3 }]);
});

test('a changed-but-same-count field is reported as changed, not as add+remove', () => {
  const before = mk({
    units: [unit('u1'), unit('u2')],
    jobs: [job('j1', true)],
    meters: [meter('m1', 'GREEN')],
    machines: [machine('box', 'GREEN')],
  });
  const after = mk({
    units: [unit('u1', { alive: 'working', score: 2 }), unit('u2')],
    jobs: [job('j1', false)],
    meters: [meter('m1', 'RED')],
    machines: [machine('box', 'RED')],
  });
  const d = snapshotDiff(before, after);
  assert.deepEqual(HEADLINE_FIELDS, {
    units: 'alive', jobs: 'enabled', meters: 'level', machines: 'state', quests: 'status',
  });
  for (const coll of COLLECTIONS) assert.equal(d.collections[coll].delta, 0, coll);
  assert.deepEqual(d.collections.units.added, []);
  assert.deepEqual(d.collections.units.removed, []);
  assert.deepEqual(d.collections.units.changed, [{ id: 'u1', fields: ['alive', 'score'] }]);
  assert.deepEqual(d.collections.units.stateChanged, [{ id: 'u1', from: 'waiting', to: 'working' }]);
  assert.equal(d.collections.units.unchanged, 1);
  assert.deepEqual(d.collections.jobs.changed, [{ id: 'j1', fields: ['enabled'] }]);
  assert.deepEqual(d.collections.jobs.stateChanged, [{ id: 'j1', from: true, to: false }]);
  assert.deepEqual(d.collections.meters.stateChanged, [{ id: 'm1', from: 'GREEN', to: 'RED' }]);
  assert.deepEqual(d.collections.machines.stateChanged, [{ id: 'box', from: 'GREEN', to: 'RED' }]);
});

test('malformed and missing sections are counted as gaps, never thrown on', () => {
  const before = mk({ units: [null, { region: 'R8' }, { id: 7 }, { id: '' }, unit('u1'), unit('u1', { score: 5 })] });
  delete before.machines;
  const after = mk({ units: [unit('u1')], machines: { not: 'an array' } });
  let d;
  assert.doesNotThrow(() => { d = snapshotDiff(before, after); });
  assert.equal(d.collections.units.before, 1, 'only the first valid u1 counts');
  assert.equal(d.collections.units.unchanged, 1);
  assert.deepEqual(d.collections.machines.before, null);
  assert.deepEqual(d.collections.machines.after, null);
  assert.deepEqual(d.collections.machines.delta, null);
  assert.deepEqual(d.collections.machines.added, null);
  assert.deepEqual(d.questStages, { stages: {}, transitions: {}, progressions: {}, regressions: {} });
  assert.equal(d.fires, null, 'a missing machines collection makes fires honestly null');
  assert.ok(d.gaps.some((g) => g.side === 'before' && g.collection === 'machines' && g.kind === 'missing-collection'));
  assert.ok(d.gaps.some((g) => g.side === 'after' && g.collection === 'machines' && g.kind === 'malformed-collection'));
  assert.equal(d.gaps.filter((g) => g.kind === 'malformed-record').length, 4);
  assert.equal(d.gaps.filter((g) => g.kind === 'duplicate-id').length, 1);
  assert.equal(d.gapCount, d.gaps.length);
  assert.equal(d.totals.before, null, 'a missing side makes the total honestly null');
  // Whole inputs malformed: all five collections missing on both sides, still no throw.
  let d2;
  assert.doesNotThrow(() => { d2 = snapshotDiff(null, 'junk'); });
  assert.equal(d2.gapCount, 10);
  assert.equal(d2.questStages, null);
  assert.equal(d2.fires, null);
  for (const coll of COLLECTIONS) {
    assert.equal(d2.collections[coll].before, null, coll);
    assert.equal(d2.collections[coll].after, null, coll);
  }
});

test('an absent collection is never silent zero: null stays distinct from empty', () => {
  const empty = mk({});
  const dEmpty = snapshotDiff(empty, structuredClone(empty));
  assert.equal(dEmpty.collections.units.before, 0);
  assert.equal(dEmpty.collections.units.delta, 0);
  assert.deepEqual(dEmpty.collections.units.added, []);
  assert.equal(dEmpty.gapCount, 0, 'a present empty collection is data, not a gap');

  const missing = mk({});
  delete missing.units;
  const dMissing = snapshotDiff(missing, mk({}));
  assert.equal(dMissing.collections.units.before, null);
  assert.equal(dMissing.collections.units.delta, null);
  assert.equal(dMissing.collections.units.added, null);
  assert.equal(dMissing.gapCount, 1);
  assertReconciles(dMissing);
});

test('fires opened, cleared, aged and level-changed follow firesFrom ids', () => {
  const before = mk({
    at: '2026-12-16T00:00:00Z',
    meters: [meter('m1', 'RED'), meter('m2', 'GREEN'), meter('m3', 'AMBER')],
    units: [unit('u1', { alive: 'waiting' }), unit('u2', { alive: 'stopped' })],
    machines: [machine('box', 'GREEN')],
    quests: [quest('q1', 'claimed'), quest('q2', 'blocked')],
  });
  const after = mk({
    at: '2026-12-16T01:00:00Z',
    meters: [meter('m1', 'GREEN'), meter('m2', 'AMBER'), meter('m3', 'RED')],
    units: [unit('u1', { alive: 'stopped' }), unit('u2', { alive: 'working' })],
    machines: [machine('box', 'RED')],
    quests: [quest('q1', 'blocked'), quest('q2', 'claimed')],
  });
  const d = snapshotDiff(before, after);
  assert.equal(d.fires.before, firesFrom(before).length);
  assert.equal(d.fires.after, firesFrom(after).length);
  assert.deepEqual(d.fires.opened, ['machine:box', 'meter:m2', 'quest:q1', 'unit:u1']);
  assert.deepEqual(d.fires.cleared, ['meter:m1', 'quest:q2', 'unit:u2']);
  assert.deepEqual(d.fires.aged, ['meter:m3']);
  assert.deepEqual(d.fires.levelChanged, [{ id: 'meter:m3', from: 'AMBER', to: 'RED' }]);
  assert.equal(d.fires.ageDeltaS, 3600);
  const noTimes = snapshotDiff(mk({ ...before, at: 'nope' }), mk({ ...after, at: '' }));
  assert.equal(noTimes.fires.ageDeltaS, null);
});

test('text (titles) are never diffed or quoted beyond ids', () => {
  const marker = 'planted_title_marker_xyz';
  const before = mk({
    quests: [quest('q1', 'todo', { title: 'original title text' })],
    units: [unit('u1', { why: 'some prose reason', row_now: 'doing a thing' })],
  });
  const after = mk({
    quests: [quest('q1', 'todo', { title: marker })],
    units: [unit('u1', { why: 'different prose', row_now: 'another thing' })],
  });
  const d = snapshotDiff(before, after);
  assert.deepEqual(d.collections.quests.changed, [], 'a title-only change is not a diff');
  assert.deepEqual(d.collections.units.changed, [], 'prose-only changes are not a diff');
  assert.equal(d.collections.quests.unchanged, 1);
  assert.ok(!JSON.stringify(d).includes(marker), 'no title text anywhere in the output');
});

test('snapshotDiff never mutates either input and repeat calls agree', () => {
  const before = mk({ units: [unit('u1')], quests: [quest('q1', 'todo')] });
  const after = mk({ units: [unit('u1', { alive: 'stopped' }), unit('u2')], quests: [quest('q1', 'claimed')] });
  const beforeCopy = structuredClone(before);
  const afterCopy = structuredClone(after);
  const d1 = snapshotDiff(before, after);
  const d2 = snapshotDiff(before, after);
  assert.deepEqual(before, beforeCopy);
  assert.deepEqual(after, afterCopy);
  assert.deepEqual(d1, d2);
  const deepFreeze = (v) => {
    if (v && typeof v === 'object') { Object.values(v).forEach(deepFreeze); Object.freeze(v); }
    return v;
  };
  assert.doesNotThrow(() => snapshotDiff(deepFreeze(structuredClone(before)), deepFreeze(structuredClone(after))));
});

test('key order in a record does not mint a phantom change', () => {
  const before = mk({ units: [{ id: 'u1', region: 'R8', alive: 'waiting', score: 1 }] });
  const after = mk({ units: [{ score: 1, alive: 'waiting', region: 'R8', id: 'u1' }] });
  const d = snapshotDiff(before, after);
  assert.deepEqual(d.collections.units.changed, []);
  assert.equal(d.collections.units.unchanged, 1);
});

test('a quest with no usable status sits in the (missing) stage, counted not dropped', () => {
  const before = mk({ quests: [{ id: 'q1', region: 'R8', difficulty: 1 }, quest('q2', '')] });
  const after = mk({ quests: [quest('q1', 'todo'), quest('q2', '')] });
  const d = snapshotDiff(before, after);
  assert.deepEqual(d.questStages.stages['(missing)'], { before: 2, after: 1, entries: 0, exits: 1, stayed: 1 });
  assert.equal(d.questStages.transitions['(missing)->todo'], 1);
  assert.deepEqual(d.questStages.regressions, {});
  assertReconciles(d);
});

test('the real snapshot against a planted mutated copy diffs exactly', () => {
  const after = structuredClone(snap);
  const todoQ = after.quests.find((q) => q.status === 'todo');
  const claimedQ = after.quests.find((q) => q.status === 'claimed');
  todoQ.status = 'claimed';
  claimedQ.status = 'todo';
  const removedUnit = after.units.shift();
  after.units.push({ ...structuredClone(snap.units[0]), id: 'bench_new_unit' });
  const greenMeter = after.meters.find((m) => m.level === 'GREEN');
  const redMeter = after.meters.find((m) => m.level === 'RED');
  greenMeter.level = 'RED';
  redMeter.level = 'GREEN';
  after.machines[0].state = after.machines[0].state === 'GREEN' ? 'RED' : 'GREEN';

  const d = snapshotDiff(snap, after);
  assertReconciles(d);
  assert.equal(d.questStages.transitions['todo->claimed'], 1);
  assert.equal(d.questStages.transitions['claimed->todo'], 1);
  assert.equal(d.questStages.regressions['claimed->todo'], 1);
  assert.deepEqual(d.collections.units.removed, [removedUnit.id]);
  assert.deepEqual(d.collections.units.added, ['bench_new_unit']);
  assert.ok(d.fires.opened.includes(`meter:${greenMeter.id}`));
  assert.ok(d.fires.cleared.includes(`meter:${redMeter.id}`));
  assert.equal(d.gapCount, 0);
});

test('odd stage names stay counted in their own buckets', () => {
  const before = mk({
    quests: [quest('q1', 'a->b'), quest('q2', '__proto__'), quest('q3', 'todo')],
  });
  const after = mk({
    quests: [quest('q1', 'c'), quest('q2', 'todo'), quest('q3', 'a->b')],
  });
  const d = snapshotDiff(before, after);
  // A status containing '->' and one named '__proto__' keep exact per-stage accounting.
  assert.deepEqual(d.questStages.stages['a->b'], { before: 1, after: 1, entries: 1, exits: 1, stayed: 0 });
  assert.deepEqual(d.questStages.stages.c, { before: 0, after: 1, entries: 1, exits: 0, stayed: 0 });
  assert.ok(Object.hasOwn(d.questStages.stages, '__proto__'), 'the __proto__ bucket is an own key');
  assert.deepEqual(d.questStages.stages['__proto__'], { before: 1, after: 0, entries: 0, exits: 1, stayed: 0 });
  assert.ok(JSON.stringify(d.questStages).includes('__proto__'));
  assertReconciles(d);
});

test('non-JSON field values in a damaged read never throw', () => {
  const circA = { id: 'u1', region: 'R8', alive: 'waiting', score: 10n };
  circA.meta = circA;
  const circB = { id: 'u1', region: 'R8', alive: 'waiting', score: 10n };
  circB.meta = circB;
  const before = mk({
    units: [circA],
    machines: [{ id: 'box', region: 'R7', state: Symbol('odd'), cpu_pct: 1 }],
    at: Symbol('when'),
  });
  const after = mk({
    units: [circB],
    machines: [{ id: 'box', region: 'R7', state: Symbol('odd'), cpu_pct: 1 }],
    at: Symbol('when'),
  });
  let d;
  assert.doesNotThrow(() => { d = snapshotDiff(before, after); });
  assert.deepEqual(d.collections.units.changed, [], 'equal BigInt/circular fields read unchanged');
  assert.equal(d.fires.before, 0, 'a non-string machine state opens no fire and throws nothing');
  assert.equal(d.fires.ageDeltaS, null);
});

test('a deeply nested non-text field value is compared, never a RangeError', () => {
  // Phone-review defect (row t_2612160752329b4a38): a damaged read can carry a non-text field value
  // nested deeper than the JS stack; snapshotDiff must return a total diff for it, never crash.
  const DEPTH = 12000; // the old recursive canon overflows the stack at ~5k
  const nest = (leaf) => {
    let v = { leaf };
    for (let i = 0; i < DEPTH; i += 1) v = { up: v };
    return v;
  };
  const unit1 = (meta, alive) => unit('u1', { meta, alive });
  const before = mk({ units: [unit1(nest('before'), nest('waiting'))] });
  const same = mk({ units: [unit1(nest('before'), nest('waiting'))] });
  const other = mk({ units: [unit1(nest('after'), nest('stopped'))] });
  // Identity at depth: both fields still read unchanged and the diff still totals.
  let d1;
  assert.doesNotThrow(() => { d1 = snapshotDiff(before, same); });
  assert.equal(d1.gapCount, 0);
  assert.deepEqual(d1.collections.units.changed, []);
  assert.deepEqual(d1.collections.units.stateChanged, []);
  assert.equal(d1.collections.units.unchanged, 1);
  assert.equal(d1.totals.delta, 0);
  assert.equal(d1.fires.before, 0, 'a non-string alive opens no fire');
  assertReconciles(d1);
  // One differing leaf at depth: the field set is reported and the headline move is reported,
  // with the total diff returned instead of a RangeError.
  let d2;
  assert.doesNotThrow(() => { d2 = snapshotDiff(before, other); });
  assert.deepEqual(d2.collections.units.changed, [{ id: 'u1', fields: ['alive', 'meta'] }]);
  assert.equal(d2.collections.units.stateChanged.length, 1);
  assert.equal(d2.collections.units.stateChanged[0].id, 'u1');
  assert.equal(d2.collections.units.stateChanged[0].from, before.units[0].alive);
  assert.equal(d2.collections.units.stateChanged[0].to, other.units[0].alive);
  assert.equal(d2.collections.units.unchanged, 0);
  assert.equal(d2.totals.before, 1);
  assert.equal(d2.totals.changed, 1);
  assert.equal(d2.totals.unchanged, 0);
  assertReconciles(d2);
});
