import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { execFileSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import {
  NO_READER, BUCKET_EDGES, BUCKET_LABELS, questDwellHistogram, bucketForDwell,
} from '../pieces/quest-dwell/quest-dwell.mjs';

const T = (h) => `2026-12-16T${String(h).padStart(2, '0')}:00:00Z`;
const HOUR_MS = 3600000;
const delta = (seq, at, ops) => ({ schema: 'b4l-world/1', at, seq, ops });
const up = (id, value) => ({ op: 'upsert', coll: 'quests', id, value });

test('bucket counts sum to completed dwells per stage (boundaries both sides)', () => {
  const d = [
    delta(1, T(1), [up('q1', { status: 'claimed' })]), // todo dwell 1h
    delta(2, T(2), [up('q1', { status: 'done' })]),    // claimed dwell 1h
    delta(3, T(3), [up('q1', { status: 'todo' })]),    // done dwell 1h (regression)
  ];
  const base = { schema: 'b4l-world/1', at: '2026-12-16T00:00:00Z', sources: { quests: { name: 'x', at: '2026-12-16T00:00:00Z' } }, regions: [], units: [], jobs: [], meters: [], machines: [], quests: [{ id: 'q1', region: 'R8', title: 't', status: 'todo', lane: 'free', assignee: '', difficulty: 3, age_h: 0 }] };
  const h = questDwellHistogram(d, { baseSnapshot: base, at: T(5) });
  assert.equal(h.quests_read, 1);
  assert.equal(h.completed_dwells, 3);
  // boundaries: exactly 1h goes to next bucket (1-6h), not <1h
  const todo = h.stages.todo;
  assert.equal(todo.buckets.reduce((a, b) => a + b, 0), todo.count);
  assert.equal(todo.count, 1);
  assert.equal(todo.buckets[1], 1, 'exactly 1h is in 1-6h bucket');
  assert.equal(todo.buckets[0], 0);
  // boundary helper both sides
  assert.equal(bucketForDwell(1, BUCKET_EDGES).index, 1);
  assert.equal(bucketForDwell(0.9999, BUCKET_EDGES).index, 0);
  assert.equal(bucketForDwell(6, BUCKET_EDGES).index, 2);
  assert.equal(bucketForDwell(24, BUCKET_EDGES).index, 3);
});

test('median and p90 match hand-computed values; <2 samples reports no-reader', () => {
  const vals = [1, 2, 3, 4, 5]; // 5 samples
  // build journal with 5 completed todo dwells of lengths 1..5 hours
  const d = [];
  let seq = 1;
  const base = { schema: 'b4l-world/1', at: '2026-12-16T00:00:00Z', sources: { quests: { name: 'x', at: '2026-12-16T00:00:00Z' } }, regions: [], units: [], jobs: [], meters: [], machines: [], quests: [{ id: 'q1', region: 'R8', title: 't', status: 'todo', lane: 'free', assignee: '', difficulty: 3, age_h: 0 }] };
  // We'll instead create 5 separate quests each with one dwell of given length by using different quest ids and base times? Simpler: one quest with repeated todo->claimed->todo cycles with varying dwell.
  // Use durations 1,2,3,4,5 by spacing transitions.
  const times = [0, 1, 3, 6, 10, 15]; // cumulative hours
  // transitions at cumulative times: todo->claimed at 1h, claimed->todo at 3h (2h dwell claimed), todo->claimed at 6h (3h), claimed->todo at 10h (4h), todo->claimed at 15h (5h)
  const stamps = times.map((h) => `2026-12-16T${String(h).padStart(2, '0')}:00:00Z`.replace('T24', 'T00'));
  // build properly with Date offsets
  const baseMs = Date.parse('2026-12-16T00:00:00Z');
  const iso = (ms) => new Date(ms).toISOString();
  const d2 = [];
  const seqs = [1, 2, 3, 4, 5];
  // todo->claimed at +1h
  d2.push(delta(1, iso(baseMs + 1 * HOUR_MS), [up('q1', { status: 'claimed' })]));
  // claimed->todo at +3h (claimed dwell 2h)
  d2.push(delta(2, iso(baseMs + 3 * HOUR_MS), [up('q1', { status: 'todo' })]));
  // todo->claimed at +6h (todo dwell 3h)
  d2.push(delta(3, iso(baseMs + 6 * HOUR_MS), [up('q1', { status: 'claimed' })]));
  // claimed->todo at +10h (claimed dwell 4h)
  d2.push(delta(4, iso(baseMs + 10 * HOUR_MS), [up('q1', { status: 'todo' })]));
  // todo->claimed at +15h (todo dwell 5h)
  d2.push(delta(5, iso(baseMs + 15 * HOUR_MS), [up('q1', { status: 'claimed' })]));
  const h = questDwellHistogram(d2, { baseSnapshot: base, at: iso(baseMs + 20 * HOUR_MS) });
  // todo dwells: 3h? Actually first todo dwell 1h? Wait base todo at 0 -> claimed at 1h = 1h. Then claimed->todo at 3h closes claimed 2h. todo->claimed at 6h closes todo 3h. claimed->todo at 10h closes claimed 4h. todo->claimed at 15h closes todo 5h. So todo samples [1,3,5], claimed [2,4].
  const todo = h.stages.todo;
  assert.deepEqual([...todo.values].sort((a, b) => a - b), [1, 3, 5]);
  assert.equal(todo.median, 3);
  assert.equal(todo.p90, 5); // nearest rank ceil(0.9*3)-1=1? actually ceil(2.7)-1=2 -> 5
  const claimed = h.stages.claimed;
  assert.deepEqual([...claimed.values].sort((a, b) => a - b), [2, 4]);
  assert.equal(claimed.count, 2);
  // <2 for blocked
  assert.equal(h.stages.blocked.count, 0);
  assert.equal(h.stages.blocked.median, NO_READER);
  assert.equal(h.stages.blocked.p90, NO_READER);
});

test('still-open dwells are censored, not completed', () => {
  const baseMs = Date.parse('2026-12-16T00:00:00Z');
  const iso = (ms) => new Date(ms).toISOString();
  const d = [delta(1, iso(baseMs + 2 * HOUR_MS), [up('q1', { status: 'claimed' })])];
  const base = { schema: 'b4l-world/1', at: iso(baseMs), sources: { quests: { name: 'x', at: iso(baseMs) } }, regions: [], units: [], jobs: [], meters: [], machines: [], quests: [{ id: 'q1', region: 'R8', title: 't', status: 'todo', lane: 'free', assignee: '', difficulty: 3, age_h: 0 }] };
  const h = questDwellHistogram(d, { baseSnapshot: base, at: iso(baseMs + 5 * HOUR_MS) });
  assert.equal(h.completed_dwells, 1); // todo dwell 2h closed
  assert.equal(h.censored, 1); // claimed still open
  assert.equal(h.stages.claimed.count, 0);
});

test('stage regressions start a new dwell record and are counted', () => {
  const baseMs = Date.parse('2026-12-16T00:00:00Z');
  const iso = (ms) => new Date(ms).toISOString();
  const d = [
    delta(1, iso(baseMs + 1 * HOUR_MS), [up('q1', { status: 'claimed' })]),
    delta(2, iso(baseMs + 2 * HOUR_MS), [up('q1', { status: 'done' })]),
    delta(3, iso(baseMs + 3 * HOUR_MS), [up('q1', { status: 'todo' })]), // regression
  ];
  const base = { schema: 'b4l-world/1', at: iso(baseMs), sources: { quests: { name: 'x', at: iso(baseMs) } }, regions: [], units: [], jobs: [], meters: [], machines: [], quests: [{ id: 'q1', region: 'R8', title: 't', status: 'todo', lane: 'free', assignee: '', difficulty: 3, age_h: 0 }] };
  const h = questDwellHistogram(d, { baseSnapshot: base, at: iso(baseMs + 4 * HOUR_MS) });
  assert.equal(h.regressions, 1);
  assert.equal(h.reopened_count, 1);
});

test('object input honors bucket edge and label aliases like opts', () => {
  const baseMs = Date.parse('2026-12-16T00:00:00Z');
  const iso = (ms) => new Date(ms).toISOString();
  const d = [delta(1, iso(baseMs + 2 * HOUR_MS), [up('q1', { status: 'claimed' })])];
  const base = { schema: 'b4l-world/1', at: iso(baseMs), sources: { quests: { name: 'x', at: iso(baseMs) } }, regions: [], units: [], jobs: [], meters: [], machines: [], quests: [{ id: 'q1', region: 'R8', title: 't', status: 'todo', lane: 'free', assignee: '', difficulty: 3, age_h: 0 }] };
  const edges = [1, 2, 4];
  const labels = ['<1h', '1-2h', '2-4h', '>=4h'];
  for (const edgeKey of ['bucketEdges', 'bucket_edges', 'bucketEdgesHours']) {
    const input = { deltas: d, baseSnapshot: base, at: iso(baseMs + 5 * HOUR_MS), bucketLabels: labels };
    input[edgeKey] = edges;
    const h = questDwellHistogram(input);
    assert.deepEqual([...h.bucket_edges], edges, `${edgeKey} sets edges from input`);
    assert.deepEqual([...h.bucket_labels], labels, `${edgeKey} keeps bucketLabels from input`);
    assert.equal(h.completed_dwells, 1);
    // todo dwell is 2h: with edges [1,2,4] it lands in index 2 (2-4h), not the default 1-6h
    assert.equal(h.stages.todo.buckets.length, edges.length + 1);
    assert.equal(h.stages.todo.buckets[2], 1);
  }
  // opts still honors the same aliases
  const viaOpts = questDwellHistogram(
    { deltas: d, baseSnapshot: base, at: iso(baseMs + 5 * HOUR_MS) },
    { bucketEdges: edges, bucketLabels: labels },
  );
  assert.deepEqual([...viaOpts.bucket_edges], edges);
  assert.deepEqual([...viaOpts.bucket_labels], labels);
  // opts wins over input for the same alias key
  const both = questDwellHistogram(
    { deltas: d, baseSnapshot: base, at: iso(baseMs + 5 * HOUR_MS), bucketEdges: [3, 9], bucketLabels: ['<3h', '3-9h', '>=9h'] },
    { bucketEdges: edges, bucketLabels: labels },
  );
  assert.deepEqual([...both.bucket_edges], edges);
  assert.deepEqual([...both.bucket_labels], labels);
});

test('opts bucket edge and label aliases override input when spellings differ', () => {
  const baseMs = Date.parse('2026-12-16T00:00:00Z');
  const iso = (ms) => new Date(ms).toISOString();
  const d = [delta(1, iso(baseMs + 2 * HOUR_MS), [up('q1', { status: 'claimed' })])];
  const base = { schema: 'b4l-world/1', at: iso(baseMs), sources: { quests: { name: 'x', at: iso(baseMs) } }, regions: [], units: [], jobs: [], meters: [], machines: [], quests: [{ id: 'q1', region: 'R8', title: 't', status: 'todo', lane: 'free', assignee: '', difficulty: 3, age_h: 0 }] };
  const optsEdges = [1, 2, 4];
  const inputEdges = [3, 9];
  const optsLabels = ['<1h', '1-2h', '2-4h', '>=4h'];
  const inputLabels = ['i0', 'i1', 'i2', 'i3'];
  const edgeAliases = ['edges', 'buckets', 'bucketEdges', 'bucket_edges', 'bucketEdgesHours'];
  for (const optsKey of edgeAliases) {
    for (const inputKey of edgeAliases) {
      const input = { deltas: d, baseSnapshot: base, at: iso(baseMs + 5 * HOUR_MS), [inputKey]: inputEdges };
      const opts = { [optsKey]: optsEdges };
      const h = questDwellHistogram(input, opts);
      assert.deepEqual([...h.bucket_edges], optsEdges, `opts.${optsKey} beats input.${inputKey}`);
      assert.equal(h.stages.todo.buckets.length, optsEdges.length + 1);
      // 2h dwell: input edges [3,9] would put it in bucket 0, opts edges [1,2,4] in bucket 2
      assert.equal(h.stages.todo.buckets[0], 0);
      assert.equal(h.stages.todo.buckets[2], 1);
    }
  }
  for (const optsKey of ['labels', 'bucketLabels']) {
    for (const inputKey of ['labels', 'bucketLabels']) {
      const input = { deltas: d, baseSnapshot: base, at: iso(baseMs + 5 * HOUR_MS), bucketEdges: optsEdges, [inputKey]: inputLabels };
      const opts = { bucketEdges: optsEdges, [optsKey]: optsLabels };
      const h = questDwellHistogram(input, opts);
      assert.deepEqual([...h.bucket_labels], optsLabels, `opts.${optsKey} beats input.${inputKey}`);
    }
  }
});

test('bench prints one JSON line with required fields', () => {
  const out = execFileSync('node', ['pieces/quest-dwell/bench.mjs'], { cwd: process.cwd(), encoding: 'utf8' });
  const lines = out.trim().split(/\n/).filter(Boolean);
  assert.equal(lines.length, 1);
  const j = JSON.parse(lines[0]);
  assert.equal(j.piece, 'quest-dwell');
  assert.ok(typeof j.quests_read === 'number');
  assert.ok(j.completed_dwells_per_stage);
  assert.ok(typeof j.censored === 'number' || typeof j.censored_count === 'number');
  assert.ok(typeof j.ms === 'number');
});
