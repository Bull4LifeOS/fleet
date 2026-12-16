import { test } from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import { readFileSync } from 'node:fs';
import { SCHEMA } from '../src/feed/contract.js';
import { applyDelta, DeltaError } from '../src/feed/apply.js';
import { ReplayBuffer } from '../pieces/replay/replay.js';

const snap = JSON.parse(readFileSync(new URL('../data/snapshot/world.json', import.meta.url), 'utf8'));
const snapJSON = JSON.stringify(snap);
const unit = snap.units[0];
const meter = snap.meters[0];
const quest = snap.quests[0];

const atOf = (n) => `2026-12-15T20:00:${String(n).padStart(2, '0')}Z`;

function threeDeltas(startSeq = 0) {
  return [
    { schema: SCHEMA, at: atOf(1), seq: startSeq + 1,
      ops: [{ op: 'upsert', coll: 'units', id: unit.id, value: { alive: unit.alive === 'stopped' ? 'working' : 'stopped' } }] },
    { schema: SCHEMA, at: atOf(2), seq: startSeq + 2,
      ops: [{ op: 'remove', coll: 'quests', id: quest.id }] },
    { schema: SCHEMA, at: atOf(3), seq: startSeq + 3,
      ops: [{ op: 'upsert', coll: 'meters', id: meter.id, value: { level: meter.level === 'GREEN' ? 'RED' : 'GREEN' } }] },
  ];
}

// n small valid deltas starting after startSeq: alternate a unit alive flip and a meter level flip.
function manyDeltas(n, startSeq = 0) {
  const ALIVE = ['working', 'waiting', 'stopped'];
  const LEVELS = ['RED', 'AMBER', 'GREEN'];
  const out = [];
  for (let i = 0; i < n; i++) {
    const seq = startSeq + i + 1;
    const ops = i % 2 === 0
      ? [{ op: 'upsert', coll: 'units', id: unit.id, value: { alive: ALIVE[i % ALIVE.length] } }]
      : [{ op: 'upsert', coll: 'meters', id: meter.id, value: { level: LEVELS[i % LEVELS.length] } }];
    out.push({ schema: SCHEMA, at: `2026-12-15T20:${String(10 + Math.floor(seq / 60)).padStart(2, '0')}:${String(seq % 60).padStart(2, '0')}Z`, seq, ops });
  }
  return out;
}

function stepwise(deltas, from = snap) {
  const states = [from];
  for (const d of deltas) states.push(applyDelta(states[states.length - 1], d));
  return states;
}

test('a fresh buffer answers at(0) with the input snapshot, and push never mutates the input', () => {
  const buffer = new ReplayBuffer(snap);
  assert.equal(buffer.seq, 0);
  assert.equal(buffer.oldestSeq, 0);
  assert.deepEqual(buffer.at(0), snap);
  assert.equal(buffer.range().count, 0);

  // Caller mutation of the input afterwards must not rewrite the buffer.
  const copy = structuredClone(snap);
  const guarded = new ReplayBuffer(copy);
  copy.units[0].alive = 'stopped';
  assert.notEqual(guarded.at(0).units[0].alive, 'stopped');

  // A returned snapshot is the caller's: mutating it must not rewrite the buffer either.
  const shown = buffer.at(0);
  shown.units[0].alive = 'stopped';
  assert.deepEqual(buffer.at(0), snap);

  const [d1] = manyDeltas(1);
  buffer.push(d1);
  assert.equal(JSON.stringify(snap), snapJSON, 'the input snapshot is untouched by pushes');
});

test('constructor refuses a snapshot whose schema is not SCHEMA', () => {
  assert.throws(() => new ReplayBuffer({ ...snap, schema: 'b4l-world/0' }), TypeError);
  assert.throws(() => new ReplayBuffer(null), TypeError);
  assert.throws(() => new ReplayBuffer(snap, { maxDeltas: -1 }), RangeError);
});

test('a base snapshot that carries a seq starts there', () => {
  const carried = { ...structuredClone(snap), seq: 40 };
  const buffer = new ReplayBuffer(carried);
  assert.equal(buffer.seq, 40);
  assert.equal(buffer.oldestSeq, 40);
  assert.deepEqual(buffer.at(40), carried);
  assert.throws(() => buffer.at(39), RangeError);
  const [d] = threeDeltas(40);
  assert.equal(buffer.push(d), 41);
  assert.equal(buffer.seq, 41);
});

test('after 3 pushes, at(1..3) equal the stepwise applyDelta states', () => {
  const deltas = threeDeltas();
  const expected = stepwise(deltas);
  const buffer = new ReplayBuffer(snap);
  for (const d of deltas) assert.equal(buffer.push(d), d.seq);
  assert.deepEqual(buffer.at(0), expected[0]);
  assert.deepEqual(buffer.at(1), expected[1]);
  assert.deepEqual(buffer.at(2), expected[2]);
  assert.deepEqual(buffer.at(3), expected[3], 'at(3) is the newest state');
  assert.equal(buffer.at(3).units.find((u) => u.id === unit.id).alive, expected[3].units.find((u) => u.id === unit.id).alive);
  assert.equal(buffer.at(2).quests.some((q) => q.id === quest.id), false);
  assert.notEqual(buffer.at(3).meters.find((m) => m.id === meter.id).level, meter.level);
});

test('an out-of-order or invalid delta throws and changes nothing', () => {
  const buffer = new ReplayBuffer(snap);
  const [d1] = threeDeltas();
  buffer.push(d1);
  const newest = buffer.at(buffer.seq);

  const gap = { schema: SCHEMA, at: atOf(9), seq: 3, ops: [{ op: 'upsert', coll: 'units', id: unit.id, value: { alive: 'working' } }] };
  assert.throws(() => buffer.push(gap), DeltaError);
  assert.equal(buffer.seq, 1);
  assert.deepEqual(buffer.at(buffer.seq), newest);
  assert.deepEqual(buffer.range(), { from_at: snap.at, to_at: d1.at, count: 1 });

  const invalid = { schema: SCHEMA, at: atOf(10), seq: 2, ops: [{ op: 'upsert', coll: 'meters', id: 'new_meter', value: { region: 'R1', level: 'PURPLE' } }] };
  assert.throws(() => buffer.push(invalid), DeltaError);
  assert.equal(buffer.seq, 1);
  assert.deepEqual(buffer.at(buffer.seq), newest);
  assert.equal(buffer.range().count, 1);
});

test('with maxDeltas = 5 and 12 pushes the buffer re-bases: oldestSeq 7, at(7) answers, at(6) throws', () => {
  const deltas = manyDeltas(12);
  const expected = stepwise(deltas);
  const buffer = new ReplayBuffer(snap, { maxDeltas: 5 });
  for (const d of deltas) buffer.push(d);
  assert.equal(buffer.seq, 12);
  assert.equal(buffer.oldestSeq, 7);
  assert.equal(buffer.range().count, 5);
  assert.deepEqual(buffer.at(7), expected[7], 'the folded base still answers at(oldestSeq)');
  assert.deepEqual(buffer.at(12), expected[12]);
  assert.throws(() => buffer.at(6), RangeError);
  assert.throws(() => buffer.at(0), RangeError);
});

test('at() of a future seq throws RangeError', () => {
  const buffer = new ReplayBuffer(snap);
  buffer.push(threeDeltas()[0]);
  assert.throws(() => buffer.at(buffer.seq + 1), RangeError);
  assert.throws(() => buffer.at(999), RangeError);
  assert.throws(() => buffer.at(-1), RangeError);
  assert.throws(() => buffer.at(1.5), RangeError);
});

test('range() reports from_at/to_at/count after pushes and after trimming', () => {
  const deltas = threeDeltas();
  const buffer = new ReplayBuffer(snap);
  assert.deepEqual(buffer.range(), { from_at: snap.at, to_at: snap.at, count: 0 });
  for (const d of deltas) buffer.push(d);
  assert.deepEqual(buffer.range(), { from_at: snap.at, to_at: deltas[2].at, count: 3 });

  const many = manyDeltas(12);
  const trimmed = new ReplayBuffer(snap, { maxDeltas: 5 });
  for (const d of many) trimmed.push(d);
  assert.deepEqual(trimmed.range(), { from_at: many[6].at, to_at: many[11].at, count: 5 });
});

// --- 24 h window, snapshots every N minutes, seek(t) (row t_261215234738d42ca8) ---

const BASE_MS = Date.parse(snap.at);
const iso = (ms) => new Date(ms).toISOString();

// Seeded LCG (same shape as the bench): the random picks are the same on every run.
function makeRand(seed0) {
  let seed = seed0;
  return () => {
    seed = (seed * 1103515245 + 12345) & 0x7fffffff;
    return seed / 0x80000000;
  };
}

// n one-record unit-flip deltas, 1 s apart, starting at BASE_MS + 1000 ms.
function timedDeltas(n, startSeq = 0, stepMs = 1000) {
  const ALIVE = ['working', 'waiting', 'stopped'];
  const out = [];
  for (let i = 0; i < n; i++) {
    const seq = startSeq + i + 1;
    out.push({
      schema: SCHEMA, at: iso(BASE_MS + seq * stepMs), seq,
      ops: [{ op: 'upsert', coll: 'units', id: unit.id, value: { alive: ALIVE[seq % ALIVE.length] } }],
    });
  }
  return out;
}

test('seek(t) equals stepwise applyDelta at 50 random t (ISO string, epoch ms and Date forms)', () => {
  const deltas = timedDeltas(1200);
  const expected = stepwise(deltas);
  const buffer = new ReplayBuffer(snap);
  for (const d of deltas) buffer.push(d);

  const rand = makeRand(261215234738);
  for (let k = 0; k < 50; k++) {
    const seq = Math.floor(rand() * 1201); // 0..1200, base included
    const tMs = seq === 0 ? BASE_MS : BASE_MS + seq * 1000;
    const form = k % 3;
    const got = form === 0 ? buffer.seek(iso(tMs))
      : form === 1 ? buffer.seek(tMs)
      : buffer.seek(new Date(tMs));
    assert.deepEqual(got, expected[seq], `seek at seq ${seq} (form ${form})`);
    // Between two deltas the world is still the earlier state.
    if (seq >= 1 && seq < 1200) assert.deepEqual(buffer.seek(tMs + 500), expected[seq], `seek halfway to seq ${seq + 1}`);
  }
  assert.deepEqual(buffer.atTime(BASE_MS + 42_000), expected[42], 'atTime(t) is the seek alias');
});

test('seek() outside the kept time range throws RangeError and junk times throw TypeError', () => {
  const deltas = timedDeltas(3);
  const buffer = new ReplayBuffer(snap);
  for (const d of deltas) buffer.push(d);

  assert.deepEqual(buffer.seek(BASE_MS + 500), snap, 'before the first delta the world is the base snapshot');
  assert.throws(() => buffer.seek(BASE_MS - 1), RangeError, 'before the base time');
  assert.throws(() => buffer.seek(BASE_MS + 3001), RangeError, 'after the newest delta');
  assert.throws(() => buffer.seek('not a time'), TypeError);
  assert.throws(() => buffer.seek(Number.NaN), TypeError);
  assert.throws(() => buffer.seek(null), TypeError);
  assert.throws(() => buffer.seek(new Date('junk')), TypeError);
});

test('deltas exactly at the window edge are kept and anything older than the window is dropped', () => {
  const deltas = timedDeltas(10);
  const expected = stepwise(deltas);
  const buffer = new ReplayBuffer(snap, { windowMs: 5000, snapshotEveryMs: 2000 });
  for (const d of deltas) buffer.push(d);

  assert.equal(buffer.seq, 10);
  assert.equal(buffer.oldestSeq, 4, 'seq 1-4 folded into the base');
  assert.equal(buffer.range().count, 6, 'seq 5..10 kept: age of seq 5 is exactly the 5 s window');
  assert.deepEqual(buffer.seek(BASE_MS + 5000), expected[5], 'exactly windowMs old is still seekable');
  assert.throws(() => buffer.seek(BASE_MS + 4999), RangeError, '1 ms older than the window is dropped');
  assert.deepEqual(buffer.seek(BASE_MS + 10000), expected[10]);
  assert.deepEqual(buffer.at(4), expected[4], 'the seq API still answers at the folded base');
});

test('the default 24 h window drops a delta once the newest delta is more than 24 h past it', () => {
  const H = 3600_000;
  const d = (seq, ms) => ({ schema: SCHEMA, at: iso(BASE_MS + ms), seq,
    ops: [{ op: 'upsert', coll: 'units', id: unit.id, value: { alive: 'working' } }] });
  const buffer = new ReplayBuffer(snap);
  buffer.push(d(1, H));
  buffer.push(d(2, 25 * H));
  assert.equal(buffer.range().count, 2, 'the first delta is exactly 24 h old: kept');
  buffer.push(d(3, 25 * H + 1000));
  assert.equal(buffer.range().count, 2, 'now the first delta is 24 h + 1 s old: dropped');
  assert.equal(buffer.oldestSeq, 1);
  assert.throws(() => buffer.seek(BASE_MS + H), RangeError, 'older than 24 h of stream time');
  assert.equal(buffer.seek(BASE_MS + H + 1000).seq, 1, 'the window edge itself answers with the folded base state');
});

test('push refuses an unparseable or backwards delta time and changes nothing; equal times are kept', () => {
  const [d1] = timedDeltas(1);
  const buffer = new ReplayBuffer(snap);
  buffer.push(d1);
  const before = buffer.range();

  const backwards = { schema: SCHEMA, at: iso(BASE_MS), seq: 2,
    ops: [{ op: 'upsert', coll: 'units', id: unit.id, value: { alive: 'waiting' } }] };
  assert.throws(() => buffer.push(backwards), RangeError);
  const junk = { ...backwards, at: 'soon' };
  assert.throws(() => buffer.push(junk), TypeError);
  assert.equal(buffer.seq, 1);
  assert.deepEqual(buffer.range(), before, 'a refused push changed nothing');

  const sameTime = { ...backwards, at: d1.at, ops: [{ op: 'upsert', coll: 'units', id: unit.id, value: { alive: 'waiting' } }] };
  buffer.push(sameTime);
  assert.equal(buffer.seq, 2, 'a second delta at the same time is kept');
  assert.equal(buffer.seek(BASE_MS + 1000).seq, 2, 'seek at a shared time includes both deltas');
  assert.deepEqual(buffer.seek(BASE_MS + 999), snap, 'before the shared time the world is the base (which carries no seq)');
});

test('checkpoints every snapshotEveryMs keep at(seq) exact at every seq', () => {
  const deltas = timedDeltas(60);
  const expected = stepwise(deltas);
  const buffer = new ReplayBuffer(snap, { snapshotEveryMs: 3000 });
  for (const d of deltas) buffer.push(d);

  assert.equal(buffer.stats().checkpoints, 20, 'a snapshot every 3 s of stream time over 60 s');
  for (let seq = 0; seq <= 60; seq++) assert.deepEqual(buffer.at(seq), expected[seq], `at(${seq})`);
});

test('stats() counts held deltas, checkpoints and delta bytes; the constructor validates the window options', () => {
  assert.throws(() => new ReplayBuffer(snap, { windowMs: 0 }), RangeError);
  assert.throws(() => new ReplayBuffer(snap, { windowMs: Number.NaN }), RangeError);
  assert.throws(() => new ReplayBuffer(snap, { snapshotEveryMs: -1 }), RangeError);
  assert.throws(() => new ReplayBuffer({ ...snap, at: 'junk' }), TypeError, 'the base time must parse');

  const deltas = timedDeltas(3);
  const buffer = new ReplayBuffer(snap);
  assert.deepEqual(buffer.stats(), { seq: 0, oldest_seq: 0, count: 0, checkpoints: 0,
    from_at: snap.at, to_at: snap.at, delta_bytes: 0 });
  for (const d of deltas) buffer.push(d);
  const st = buffer.stats();
  assert.equal(st.seq, 3);
  assert.equal(st.oldest_seq, 0);
  assert.equal(st.count, 3);
  assert.equal(st.checkpoints, 0, 'no snapshot interval elapsed in 3 s');
  assert.equal(st.from_at, snap.at);
  assert.equal(st.to_at, deltas[2].at);
  assert.equal(st.delta_bytes, deltas.reduce((a, d) => a + JSON.stringify(d).length, 0),
    'delta_bytes counts the stored compact texts exactly');
});

test('a seek() result is the caller\'s: mutating it does not rewrite the buffer', () => {
  const deltas = timedDeltas(3);
  const expected = stepwise(deltas);
  const buffer = new ReplayBuffer(snap);
  for (const d of deltas) buffer.push(d);
  const shown = buffer.seek(BASE_MS + 2000);
  shown.units[0].alive = 'stopped';
  shown.units.splice(0, 1);
  assert.deepEqual(buffer.seek(BASE_MS + 2000), expected[2]);
});

test('after 20,000 folds the ring compaction and retained checkpoints still seek to the stepwise states', () => {
  // 20 s window at 1 delta/s: every push after the first 20 folds one delta into the base, so #head
  // crosses the compaction threshold (16,384) during the run; checkpoints every 3 s survive in the tail.
  const deltas = timedDeltas(20000);
  const expected = stepwise(deltas);
  const buffer = new ReplayBuffer(snap, { windowMs: 20000, snapshotEveryMs: 3000 });
  for (const d of deltas) buffer.push(d);

  assert.equal(buffer.oldestSeq, 19979, 'all but the last 20 s folded into the base');
  assert.equal(buffer.range().count, 21, 'the edge delta plus 20 s of deltas');
  assert.equal(buffer.stats().checkpoints, 7, 'checkpoints at seq 19980, 19983, ..., 19998 survive');
  for (const seq of [19979, 19980, 19981, 19982, 19983, 19999, 20000]) {
    assert.deepEqual(buffer.at(seq), expected[seq], `at(${seq}) after compaction and folding`);
  }
  assert.deepEqual(buffer.seek(BASE_MS + 19980_000), expected[19980], 'seek at the window edge starts from a retained checkpoint');
  assert.deepEqual(buffer.seek(BASE_MS + 19985_000), expected[19985], 'seek between checkpoints replays from the nearest one');
  assert.throws(() => buffer.seek(BASE_MS + 19979_000), RangeError, 'older than the window edge is dropped');
});

test('24 h at 1 delta/s stays under the stated 64 MB budget (measured) and drops the 25th hour', () => {
  // One-record upserts rotating over every real record: the worst churn a checkpoint can retain.
  const rand = makeRand(987654321);
  const pools = [
    ...snap.units.map((u) => ({ coll: 'units', id: u.id, value: () => ({ alive: ['working', 'waiting', 'stopped'][Math.floor(rand() * 3)] }) })),
    ...snap.meters.map((m) => ({ coll: 'meters', id: m.id, value: () => ({ level: ['RED', 'AMBER', 'GREEN'][Math.floor(rand() * 3)] }) })),
    ...snap.jobs.map((j) => ({ coll: 'jobs', id: j.id, value: () => ({ enabled: rand() < 0.5 }) })),
    ...snap.quests.map((q) => ({ coll: 'quests', id: q.id, value: () => ({ age_h: Math.floor(rand() * 100) }) })),
    ...snap.machines.map((m) => ({ coll: 'machines', id: m.id, value: () => ({ cpu_pct: Math.floor(rand() * 100) }) })),
  ];
  const BUDGET = 64 * 1024 * 1024;
  const buffer = new ReplayBuffer(snap);
  const pushOne = (seq) => {
    const p = pools[(seq - 1) % pools.length];
    buffer.push({ schema: SCHEMA, at: iso(BASE_MS + seq * 1000), seq,
      ops: [{ op: 'upsert', coll: p.coll, id: p.id, value: p.value() }] });
  };
  for (let seq = 1; seq <= 86400; seq++) pushOne(seq);

  // True retained heap, measured the only way heapUsed can mean it: a fresh child process run with
  // --expose-gc, forced collections either side of the same 86,400 pushes. (In this test process the
  // raw heapUsed delta also counts GC slack and heap expansion, which flaked past the budget once at
  // 86 MB while the counted bound below never moved; the bench prints that plainer number.)
  const childScript = `
    import { readFileSync } from 'node:fs';
    const { ReplayBuffer } = await import(process.argv[1]);
    const snap = JSON.parse(readFileSync(process.argv[2], 'utf8'));
    let seed = 987654321;
    const rand = () => { seed = (seed * 1103515245 + 12345) & 0x7fffffff; return seed / 0x80000000; };
    const pools = [
      ...snap.units.map((u) => ({ coll: 'units', id: u.id, value: () => ({ alive: ['working', 'waiting', 'stopped'][Math.floor(rand() * 3)] }) })),
      ...snap.meters.map((m) => ({ coll: 'meters', id: m.id, value: () => ({ level: ['RED', 'AMBER', 'GREEN'][Math.floor(rand() * 3)] }) })),
      ...snap.jobs.map((j) => ({ coll: 'jobs', id: j.id, value: () => ({ enabled: rand() < 0.5 }) })),
      ...snap.quests.map((q) => ({ coll: 'quests', id: q.id, value: () => ({ age_h: Math.floor(rand() * 100) }) })),
      ...snap.machines.map((m) => ({ coll: 'machines', id: m.id, value: () => ({ cpu_pct: Math.floor(rand() * 100) }) })),
    ];
    const baseMs = Date.parse(snap.at);
    globalThis.gc();
    const heap0 = process.memoryUsage().heapUsed;
    const buf = new ReplayBuffer(snap);
    for (let seq = 1; seq <= 86400; seq++) {
      const p = pools[(seq - 1) % pools.length];
      buf.push({ schema: snap.schema, at: new Date(baseMs + seq * 1000).toISOString(), seq,
        ops: [{ op: 'upsert', coll: p.coll, id: p.id, value: p.value() }] });
    }
    globalThis.gc(); globalThis.gc();
    process.stdout.write(String(process.memoryUsage().heapUsed - heap0));
  `;
  const retainedText = execFileSync(process.execPath,
    ['--expose-gc', '--input-type=module', '-e', childScript,
      fileURLToPath(new URL('../pieces/replay/replay.js', import.meta.url)),
      fileURLToPath(new URL('../data/snapshot/world.json', import.meta.url))],
    { encoding: 'utf8', timeout: 120000 });
  const retainedBytes = Number(retainedText.trim());

  const st = buffer.stats();
  assert.equal(st.count, 86400, '24 h at 1 delta/s is 86,400 held deltas');
  assert.equal(st.checkpoints, 288, 'a snapshot every 5 minutes over 24 h');
  assert.ok(st.delta_bytes > 0 && st.delta_bytes < 20 * 1024 * 1024, `stored delta texts only: ${st.delta_bytes} bytes`);
  // Conservative counted bound: stored texts + one full serialized snapshot copy per checkpoint
  // (structural sharing in memory costs less than that), still under the stated budget.
  const countedBound = st.delta_bytes + st.checkpoints * JSON.stringify(snap).length;
  assert.ok(countedBound < BUDGET, `counted bound ${countedBound} bytes under the 64 MB budget`);
  assert.ok(Number.isFinite(retainedBytes) && retainedBytes > 0 && retainedBytes < BUDGET,
    `retained heap after GC ${retainedBytes} bytes under the 64 MB budget`);

  for (let seq = 86401; seq <= 90000; seq++) pushOne(seq);
  const st2 = buffer.stats();
  assert.equal(st2.count, 86401, 'still one 24 h window after the 25th hour (boundary delta kept)');
  assert.equal(buffer.oldestSeq, 3599);
  assert.equal(buffer.seek(BASE_MS + 3600_000).seq, 3600, 'the 24 h edge answers');
  assert.throws(() => buffer.seek(BASE_MS + 3599_000), RangeError, 'older than 24 h is gone');
});
