import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { SCHEMA } from '../src/feed/contract.js';
import { buildIndex, queryReads, readAt } from '../pieces/snapshot-index/snapshot-index.mjs';

const snap = JSON.parse(readFileSync(new URL('../data/snapshot/world.json', import.meta.url), 'utf8'));
const BASE_MS = Date.parse(snap.at);
const iso = (ms) => new Date(ms).toISOString();
const unit = snap.units[0].id;
const meter = snap.meters[0].id;
const quest = snap.quests[0].id;
const machine = snap.machines[0].id;

// A planted delta line, exactly the journal-export shape {schema, at, seq, ops}.
function delta(seq, atMs, ops) {
  return { schema: SCHEMA, at: iso(atMs), seq, ops };
}
function op(kind, coll, id, value) {
  const o = { op: kind, coll, id };
  if (value !== undefined) o.value = value;
  return o;
}
const timed = (n, startSeq = 1, startMs = BASE_MS + 1000) =>
  Array.from({ length: n }, (_, i) => delta(startSeq + i, startMs + i * 1000, [
    op('upsert', 'units', unit, { alive: 'working' }),
    op('upsert', 'quests', quest, { status: 'claimed' }),
  ]));

const DIGEST = /^seq \d+ @ \d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}\.\d{3}Z \| (upsert|remove|mixed|empty) \| units \d+, quests \d+, fires \d+$/;

// Guard over invalid-entry reasons: each reason names a category and never echoes a schema
// value. It requires a real non-empty schema string so a guard can never go dead checking a
// missing field (`undefined`), and throws as soon as a reason contains that schema value.
function assertReasonsNeverEchoSchema(entries, schema) {
  assert.equal(typeof schema, 'string', 'schema guard needs a real schema string');
  assert.ok(schema.length > 0, 'schema guard needs a non-empty schema string');
  for (const e of entries) {
    for (const r of e.reasons) assert.ok(!r.includes(schema), `reason echoes schema: ${r}`);
  }
}

test('buildIndex indexes a planted export exactly: one entry per retained read, seq order', () => {
  const deltas = timed(5);
  const index = buildIndex(deltas);
  assert.equal(index.piece, 'snapshot-index');
  assert.equal(index.reads.length, 5);
  assert.equal(index.linesRead, 5);
  assert.equal(index.invalid, 0);
  assert.equal(index.trimmed, false);
  assert.equal(index.trimmedSkipped, 0);
  assert.equal(index.from_seq, 1);
  assert.equal(index.to_seq, 5);
  assert.equal(index.gapCount, 0);
  assert.deepEqual(index.gaps, []);
  for (let i = 0; i < 5; i++) {
    const e = index.reads[i];
    assert.equal(e.seq, 1 + i);
    assert.deepEqual(e.seqRange, [1 + i, 1 + i]);
    assert.equal(e.at, deltas[i].at);
    assert.equal(e.atMs, BASE_MS + (1 + i) * 1000);
    assert.deepEqual(e.timeRange, [e.atMs, e.atMs]);
    assert.equal(e.kind, 'upsert');
    assert.deepEqual(e.collections, ['quests', 'units']);
    assert.deepEqual(e.counts, { units: 1, quests: 1, fires: 2 }); // units + quests are both fire collections
    assert.ok(DIGEST.test(e.digest), e.digest);
    assert.equal(e.digest.split('\n').length, 1);
    // seqs strictly ascending
    if (i > 0) assert.ok(e.seq > index.reads[i - 1].seq);
  }
});

test('time-range query returns exactly the overlapping reads, inclusive both boundaries', () => {
  const deltas = timed(3);
  const index = buildIndex(deltas);
  const t1 = index.reads[0].atMs;
  const t2 = index.reads[1].atMs;
  const t3 = index.reads[2].atMs;

  let q = queryReads(index, { fromTime: t1, toTime: t2 });
  assert.equal(q.total, 2);
  assert.equal(q.reads.length, 2);
  assert.deepEqual(q.reads.map((r) => r.seq), [1, 2]);
  assert.deepEqual(q.gaps, []);

  q = queryReads(index, { fromTime: t1, toTime: t1 }); // lower boundary, point window
  assert.equal(q.total, 1);
  assert.deepEqual(q.reads.map((r) => r.seq), [1]);

  q = queryReads(index, { fromTime: t2, toTime: t2 }); // upper boundary, point window
  assert.equal(q.total, 1);
  assert.deepEqual(q.reads.map((r) => r.seq), [2]);

  q = queryReads(index, { fromTime: BASE_MS + 500, toTime: BASE_MS + 1500 }); // only t1 inside
  assert.equal(q.total, 1);
  assert.deepEqual(q.reads.map((r) => r.seq), [1]);

  q = queryReads(index, { fromTime: BASE_MS - 1000, toTime: BASE_MS + 100000 }); // all inside
  assert.equal(q.total, 3);
  assert.deepEqual(q.reads.map((r) => r.seq), [1, 2, 3]);

  // epoch-ms and ISO-string bounds agree
  const qIso = queryReads(index, { fromTime: iso(t1), toTime: iso(t3) });
  assert.equal(qIso.total, 3);
  assert.deepEqual(qIso.reads.map((r) => r.seq), [1, 2, 3]);
  assert.deepEqual(qIso, queryReads(index, { fromTime: t1, toTime: t3 }));

  // nothing outside
  assert.equal(queryReads(index, { fromTime: BASE_MS + 100000 }).total, 0);
  assert.equal(queryReads(index, { toTime: BASE_MS - 1000 }).total, 0);
});

test('invalid lines are counted with seq named and absent from the index', () => {
  const good1 = delta(1, BASE_MS + 1000, [op('upsert', 'units', unit, { alive: 'working' })]);
  const good2 = delta(2, BASE_MS + 2000, [op('upsert', 'quests', quest, { status: 'claimed' })]);
  const badSeq = { schema: SCHEMA, at: iso(BASE_MS + 3000), seq: 3, ops: 'nope' }; // bad ops, seq readable
  const badShape = { at: iso(BASE_MS + 4000), seq: 4, ops: [] }; // missing schema
  const text = [
    JSON.stringify(good1),
    '{not json',
    JSON.stringify(good2),
    JSON.stringify(badSeq),
    JSON.stringify(badShape),
    'just a string',
  ].join('\n');
  const index = buildIndex(text);
  assert.equal(index.linesRead, 6);
  assert.equal(index.invalid, 4);
  assert.equal(index.reads.length, 2);
  assert.deepEqual(index.reads.map((r) => r.seq), [1, 2]);
  const seqs = index.invalidEntries.map((e) => e.seq);
  assert.ok(seqs.includes(3), 'seq 3 named for the bad-ops line');
  assert.ok(seqs.includes(4), 'seq 4 named for the missing-schema line');
  assert.ok(seqs.includes(null), 'unparseable lines carry seq null');
  const byIndex = index.invalidEntries.map((e) => e.index);
  assert.deepEqual(byIndex.sort(), [1, 3, 4, 5]);
  // reasons name categories, never echo values
  for (const e of index.invalidEntries) {
    for (const r of e.reasons) {
      assert.ok(!r.includes('{not json'), r);
      assert.ok(!r.includes('just a string'), r);
    }
  }
  // checked against the real schema value carried by a planted line, never a missing field
  assertReasonsNeverEchoSchema(index.invalidEntries, badSeq.schema);
  // absent from the index
  assert.equal(queryReads(index, { fromTime: BASE_MS + 3000 }).total, 0);
  assert.equal(queryReads(index, { fromTime: BASE_MS + 4000 }).total, 0);
});

test('a trimmed range reports as a gap with the oldest-retained seq', () => {
  const deltas = timed(10); // seqs 1..10
  const index = buildIndex(deltas, { baseSeq: 5 });
  assert.equal(index.trimmed, true);
  assert.equal(index.trimmedSkipped, 5);
  assert.equal(index.base_seq, 5);
  assert.equal(index.from_seq, 6);
  assert.equal(index.to_seq, 10);
  assert.equal(index.reads.length, 5);
  assert.deepEqual(index.reads.map((r) => r.seq), [6, 7, 8, 9, 10]);
  const trimmed = index.gaps.find((g) => g.kind === 'trimmed');
  assert.ok(trimmed);
  assert.deepEqual(trimmed.seqRange, [1, 5]);
  assert.equal(trimmed.oldestRetainedSeq, 6);
  assert.equal(index.gapCount, 1);
  assert.deepEqual(index.gaps, [trimmed]);
});

test('a query into a gap returns the gap verdict, never a nearest read', () => {
  // trimmed gap: readAt(3) -> trimmed gap, oldest-retained seq named
  const index = buildIndex(timed(10), { baseSeq: 5 });
  let r = readAt(index, { seq: 3 });
  assert.equal(r.verdict, 'gap');
  assert.equal(r.gap.kind, 'trimmed');
  assert.deepEqual(r.gap.seqRange, [1, 5]);
  assert.equal(r.gap.oldestRetainedSeq, 6);

  // missing seq gap: deltas 1, 2, 4 -> seq 3 is a gap
  const deltas = [delta(1, BASE_MS + 1000, []), delta(2, BASE_MS + 2000, []), delta(4, BASE_MS + 4000, [])];
  const index2 = buildIndex(deltas);
  r = readAt(index2, { seq: 3 });
  assert.equal(r.verdict, 'gap');
  assert.equal(r.gap.kind, 'missing');
  assert.equal(r.gap.seq, 3);

  // outside the indexed span: a gap verdict too, no nearest read
  r = readAt(index2, { seq: 99 });
  assert.equal(r.verdict, 'gap');
  assert.equal(r.gap.kind, 'outside-index');
  assert.equal(r.gap.seq, 99);

  // a seq-range query overlapping a trimmed gap returns the gap verdict alongside the reads
  const index3 = buildIndex(timed(10), { baseSeq: 2 }); // retained 3..10, trimmed [1,2]
  const q = queryReads(index3, { fromSeq: 1, toSeq: 4 });
  assert.equal(q.total, 2);
  assert.deepEqual(q.reads.map((r) => r.seq), [3, 4]);
  assert.equal(q.gaps.length, 1);
  assert.equal(q.gaps[0].verdict, 'gap');
  assert.equal(q.gaps[0].gap.kind, 'trimmed');
  assert.equal(q.gaps[0].gap.oldestRetainedSeq, 3);
});

test('readAt by seq returns the read, by time returns the read or none', () => {
  const index = buildIndex(timed(3));
  let r = readAt(index, { seq: 2 });
  assert.equal(r.verdict, 'read');
  assert.equal(r.read.seq, 2);
  assert.equal(r.read.atMs, index.reads[1].atMs);

  r = readAt(index, { time: index.reads[0].atMs });
  assert.equal(r.verdict, 'read');
  assert.equal(r.read.seq, 1);

  r = readAt(index, { time: BASE_MS + 1500 }); // between reads: not a seq gap, no read
  assert.equal(r.verdict, 'none');

  assert.throws(() => readAt(index, { seq: 0 }), TypeError);
  assert.throws(() => readAt(index, { time: 'whenever' }), TypeError);
  assert.throws(() => readAt(index, {}), TypeError);
});

test('per-read counts reconcile with the export lines they came from', () => {
  const deltas = [
    delta(1, BASE_MS + 1000, [op('upsert', 'units', unit, {}), op('upsert', 'units', unit, {}),
      op('upsert', 'quests', quest, {}), op('upsert', 'meters', meter, {}),
      op('upsert', 'machines', machine, {}), op('upsert', 'jobs', 'planted_job', {})]),
    delta(2, BASE_MS + 2000, [op('remove', 'quests', quest)]),
    delta(3, BASE_MS + 3000, []),
  ];
  const index = buildIndex(deltas);
  const expected = [
    { units: 2, quests: 1, fires: 5 }, // units x2 + meters + machines + quests
    { units: 0, quests: 1, fires: 1 },
    { units: 0, quests: 0, fires: 0 },
  ];
  for (let i = 0; i < deltas.length; i++) {
    const e = index.reads[i];
    let units = 0, quests = 0, fires = 0;
    for (const o of deltas[i].ops) {
      if (o.coll === 'units') units += 1;
      if (o.coll === 'quests') quests += 1;
      if (['units', 'meters', 'machines', 'quests'].includes(o.coll)) fires += 1;
    }
    assert.deepEqual(e.counts, expected[i]);
    assert.deepEqual(e.counts, { units, quests, fires });
  }
});

test('kind search is exact: upsert / remove / mixed / empty', () => {
  const deltas = [
    delta(1, BASE_MS + 1000, [op('upsert', 'units', unit, {})]),
    delta(2, BASE_MS + 2000, [op('remove', 'meters', meter)]),
    delta(3, BASE_MS + 3000, [op('upsert', 'units', unit, {}), op('remove', 'jobs', 'j')]),
    delta(4, BASE_MS + 4000, []),
  ];
  const index = buildIndex(deltas);
  assert.equal(index.reads.map((r) => r.kind).join(','), 'upsert,remove,mixed,empty');
  for (const k of ['upsert', 'remove', 'mixed', 'empty']) {
    const q = queryReads(index, { kind: k });
    assert.equal(q.total, 1);
    assert.equal(q.reads[0].kind, k);
  }
  assert.equal(queryReads(index, { kind: 'nope' }).total, 0);
});

test('collections search: a read matches only when it touches every named collection', () => {
  const deltas = [
    delta(1, BASE_MS + 1000, [op('upsert', 'units', unit, {})]),
    delta(2, BASE_MS + 2000, [op('upsert', 'units', unit, {}), op('upsert', 'meters', meter, {})]),
    delta(3, BASE_MS + 3000, [op('upsert', 'units', unit, {}), op('upsert', 'quests', quest, {})]),
  ];
  const index = buildIndex(deltas);
  assert.deepEqual(queryReads(index, { collections: ['units'] }).reads.map((r) => r.seq), [1, 2, 3]);
  assert.deepEqual(queryReads(index, { collections: ['units', 'meters'] }).reads.map((r) => r.seq), [2]);
  assert.deepEqual(queryReads(index, { collections: ['meters', 'quests'] }).reads.map((r) => r.seq), []);
  assert.deepEqual(queryReads(index, { collections: ['units', 'quests'] }).reads.map((r) => r.seq), [3]);
  // combined with time range
  const q = queryReads(index, { collections: ['units'], fromTime: BASE_MS + 1500, toTime: BASE_MS + 3500 });
  assert.deepEqual(q.reads.map((r) => r.seq), [2, 3]);
});

test('empty journal in every form: zeros, no throw', () => {
  for (const input of [[], {}, { deltas: undefined }, { deltas: [] }, '', '   \n  ', null, undefined]) {
    const index = buildIndex(input);
    assert.equal(index.reads.length, 0);
    assert.equal(index.linesRead, 0);
    assert.equal(index.invalid, 0);
    assert.equal(index.trimmed, false);
    assert.equal(index.trimmedSkipped, 0);
    assert.equal(index.base_seq, null);
    assert.equal(index.from_seq, null);
    assert.equal(index.to_seq, null);
    assert.deepEqual(index.gaps, []);
    assert.equal(index.gapCount, 0);
  }
  assert.equal(buildIndex([]).reads.length, 0);
});

test('duplicate seq: first wins, later duplicates invalid, named by seq, absent', () => {
  const d1 = delta(1, BASE_MS + 1000, [op('upsert', 'units', unit, { alive: 'working' })]);
  const d1b = delta(1, BASE_MS + 2000, [op('upsert', 'units', unit, { alive: 'stopped' })]);
  const d2 = delta(2, BASE_MS + 3000, [op('upsert', 'quests', quest, {})]);
  const index = buildIndex([d1, d1b, d2]);
  assert.equal(index.reads.length, 2);
  assert.deepEqual(index.reads.map((r) => r.seq), [1, 2]);
  assert.equal(index.reads[0].at, d1.at); // first entry kept, duplicate dropped
  assert.equal(index.invalid, 1);
  assert.equal(index.invalidEntries[0].seq, 1);
  assert.ok(index.invalidEntries[0].reasons.includes('duplicate seq'));
  assert.equal(index.linesRead, 3);
});

test('digest is one deterministic ASCII line with counts and keywords only', () => {
  const deltas = timed(2);
  const index = buildIndex(deltas);
  const again = buildIndex(deltas);
  for (const e of index.reads) assert.ok(DIGEST.test(e.digest), e.digest);
  assert.deepEqual(index.reads.map((r) => r.digest), again.reads.map((r) => r.digest));
  // no free text: no record ids, no whitespace runs
  for (const e of index.reads) {
    assert.ok(!e.digest.includes(unit) && !e.digest.includes(quest) && !e.digest.includes(meter), e.digest);
    assert.ok(!/\s{2,}/.test(e.digest), e.digest);
  }
});

test('the input journal is never mutated', () => {
  const deltas = timed(3);
  const before = JSON.stringify(deltas);
  buildIndex(deltas);
  buildIndex(deltas, { baseSeq: 1 });
  assert.equal(JSON.stringify(deltas), before);
  assert.deepEqual(deltas[1].seq, 2);
});

test('an unparseable JSON line reports seq null with its input index', () => {
  const text = JSON.stringify(delta(1, BASE_MS + 1000, [])) + '\n{broken\n' + JSON.stringify(delta(2, BASE_MS + 2000, []));
  const index = buildIndex(text);
  assert.equal(index.reads.length, 2);
  assert.equal(index.invalid, 1);
  assert.deepEqual(index.invalidEntries[0], { seq: null, index: 1, reasons: ['unparseable line'] });
});

test('queryReads with invalid time bounds throws TypeError', () => {
  const index = buildIndex(timed(2));
  assert.throws(() => queryReads(index, { fromTime: 'whenever' }), TypeError);
  assert.throws(() => queryReads(index, { toTime: 'never' }), TypeError);
});

test('invalid-entry reason guard rejects a reason that echoes the real schema value', () => {
  const echoing = [{ seq: 3, index: 3, reasons: [`bad schema: ${SCHEMA}`] }];
  assert.throws(() => assertReasonsNeverEchoSchema(echoing, SCHEMA), /reason echoes schema/);
  const clean = [{ seq: 4, index: 4, reasons: ['bad schema'] }];
  assert.doesNotThrow(() => assertReasonsNeverEchoSchema(clean, SCHEMA));
  // a missing schema field can never silently disarm the guard
  assert.throws(() => assertReasonsNeverEchoSchema(clean, undefined), /schema guard/);
});
