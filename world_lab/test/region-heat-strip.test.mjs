// Tests for piece region-heat-strip (world_lab/pieces/region-heat-strip/region-heat-strip.mjs):
// per-region heat strips (load/heat samples over time) from the landed weather piece's shape plus
// the replay journal's machine deltas. Each region's strip lists exactly its samples in time order,
// a cap bounds each strip with the oldest trimmed and named, a region with no samples is an empty
// strip counted 'no reader yet' (never zeros), and adding one sample updates only its region's
// strip. Pinned to the real snapshot (cut 2026-12-15) plus planted fixtures; inputs are never
// mutated. Pure: no clock, no DOM, no I/O.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { REGION_IDS } from '../src/feed/contract.js';
import {
  buildStrips, addSample, machineSamples,
  DEFAULT_MAX_SAMPLES, SAMPLE_KINDS, NO_READER_YET,
} from '../pieces/region-heat-strip/region-heat-strip.mjs';

const snap = JSON.parse(readFileSync(new URL('../data/snapshot/world.json', import.meta.url), 'utf8'));

function machine(id, region, over = {}) {
  return {
    id, region, kind: 'box', state: 'GREEN',
    cpu_pct: 60, ram_free_gb: 5, ram_total_gb: 10, gpu_pct: 30, why: '', ...over,
  };
}
// A machine whose load reads exactly cpu_pct: no ram/gpu components present, so the weather
// mean is over cpu alone.
function plain(id, region, cpu) { return machine(id, region, { cpu_pct: cpu, ram_free_gb: null, ram_total_gb: null, gpu_pct: null }); }
function journalEntry(seq, at, machine) { return { seq, at, machine }; }
function deltaEntry(seq, at, ops) { return { seq, at, ops }; }
function machineOp(id, region, over = {}) { return { coll: 'machines', op: 'upsert', id, value: machine(id, region, over) }; }

const close = (got, want, msg) => assert.ok(Math.abs(got - want) < 1e-6, `${msg}: got ${got}, want ${want}`);

// ---------- 1. shape and constants ----------

test('exports the cap, the sample kinds, the no-reader marker and the build/apply functions', () => {
  assert.equal(DEFAULT_MAX_SAMPLES, 1000);
  assert.deepEqual(SAMPLE_KINDS, ['load', 'heat']);
  assert.equal(NO_READER_YET, 'no reader yet');
  assert.equal(typeof buildStrips, 'function');
  assert.equal(typeof addSample, 'function');
  assert.equal(typeof machineSamples, 'function');
});

// ---------- 2. one machine reading -> its load and/or heat samples (weather shape) ----------

test('machineSamples yields a load sample and/or a heat sample from the weather piece shape', () => {
  const onlyLoad = machineSamples(machine('m1', 'R7', { cpu_pct: 60, ram_free_gb: null, ram_total_gb: null, gpu_pct: null }), '2026-12-15T10:00:00Z', 'm1');
  assert.deepEqual(onlyLoad, [{ time: '2026-12-15T10:00:00Z', value: 60, source: 'm1', kind: 'load' }]);

  const loadAndHeat = machineSamples(machine('m2', 'R7', { cpu_pct: 80, temp_c: 72, ram_free_gb: null, ram_total_gb: null, gpu_pct: null }), '2026-12-15T10:01:00Z', 'm2');
  assert.deepEqual(loadAndHeat, [
    { time: '2026-12-15T10:01:00Z', value: 80, source: 'm2', kind: 'load' },
    { time: '2026-12-15T10:01:00Z', value: 72, source: 'm2', kind: 'heat' },
  ]);

  // mean of the present components (cpu 80, gpu 40, ram used 50%): load = (80+40+50)/3
  const mean = machineSamples(machine('m3', 'R7', { cpu_pct: 80, gpu_pct: 40, temp_c: null }), '2026-12-15T10:02:00Z', 'm3');
  assert.equal(mean.length, 1);
  close(mean[0].value, (80 + 40 + 50) / 3, 'load is the mean of present components');
  assert.equal(mean[0].kind, 'load');

  // a machine with no telemetry yields no samples (a gap, never a zero)
  assert.deepEqual(machineSamples(machine('m4', 'R7', { cpu_pct: null, gpu_pct: null, ram_free_gb: null, ram_total_gb: null }), '2026-12-15T10:03:00Z', 'm4'), []);
  // a null machine yields nothing
  assert.deepEqual(machineSamples(null, '2026-12-15T10:03:00Z', 'm4'), []);
  // source falls back to null when the machine has no id
  assert.deepEqual(machineSamples({ region: 'R7', cpu_pct: 10 }, '2026-12-15T10:03:00Z', null)[0].source, null);
});

// ---------- 3. each region's strip lists exactly its samples in time order ----------

test('each region lists exactly its samples in time order and other regions never leak in', () => {
  const plain = (id, region, cpu) => machine(id, region, { cpu_pct: cpu, ram_free_gb: null, ram_total_gb: null, gpu_pct: null });
  const journal = [
    journalEntry(1, '2026-12-15T10:00:00Z', plain('a', 'R7', 10)),
    journalEntry(3, '2026-12-15T10:02:00Z', plain('b', 'R3', 30)),
    journalEntry(2, '2026-12-15T10:01:00Z', plain('c', 'R7', 20)), // out of order: sorted on output
    journalEntry(4, '2026-12-15T10:03:00Z', plain('d', 'R3', 40)),
  ];
  const result = buildStrips({ ...snap, machines: [] }, journal);
  assert.equal(result.regions.length, REGION_IDS.length, 'exactly one strip per contract region');
  assert.deepEqual(result.regions.map((s) => s.region), REGION_IDS, 'strips in contract order');

  const r7 = result.regions.find((s) => s.region === 'R7');
  assert.equal(r7.count, 2);
  assert.deepEqual(r7.samples.map((s) => ({ time: s.time, value: s.value, source: s.source })),
    [
      { time: '2026-12-15T10:00:00.000Z', value: 10, source: 'a' },
      { time: '2026-12-15T10:01:00.000Z', value: 20, source: 'c' },
    ],
    'R7 samples in time order, out-of-order input sorted');
  const r3 = result.regions.find((s) => s.region === 'R3');
  assert.equal(r3.count, 2);
  assert.deepEqual(r3.samples.map((s) => s.source), ['b', 'd']);
  // no leaking: every other region is empty
  for (const s of result.regions) {
    if (s.region === 'R7' || s.region === 'R3') continue;
    assert.equal(s.count, 0, `${s.region} stays empty`);
    assert.deepEqual(s.samples, []);
  }
});

test('samples from journal deltas (machine upserts) are bucketed by the machine region', () => {
  const journal = [
    deltaEntry(1, '2026-12-15T11:00:00Z', [machineOp('m1', 'R5', { cpu_pct: 5 }), { coll: 'units', op: 'upsert', id: 'u', value: { id: 'u', region: 'R5' } }]),
    deltaEntry(2, '2026-12-15T11:01:00Z', [machineOp('m2', 'R5', { cpu_pct: 9 })]),
    deltaEntry(3, '2026-12-15T11:02:00Z', [machineOp('m3', 'R9', { cpu_pct: 1 })]),
  ];
  const result = buildStrips({ ...snap, machines: [] }, journal);
  const r5 = result.regions.find((s) => s.region === 'R5');
  const r9 = result.regions.find((s) => s.region === 'R9');
  assert.equal(r5.count, 2, 'R5 gets its two machine samples, the units op is skipped');
  assert.deepEqual(r5.samples.map((s) => s.source), ['m1', 'm2']);
  assert.equal(r9.count, 1, 'R9 gets its one machine sample');
  assert.deepEqual(r9.samples.map((s) => s.source), ['m3']);
});

test('replay-delta machine ops that are not upserts emit no readings', () => {
  const journal = [
    deltaEntry(1, '2026-12-15T11:10:00Z', [
      { coll: 'machines', op: 'remove', id: 'gone', value: plain('gone', 'R7', 80) },
      { coll: 'machines', op: 'update', id: 'odd', value: plain('odd', 'R3', 70) },
    ]),
    deltaEntry(2, '2026-12-15T11:11:00Z', [machineOp('live', 'R5', { cpu_pct: 25 })]),
  ];
  const result = buildStrips({ ...snap, machines: [] }, journal);
  const byRegion = Object.fromEntries(result.regions.map((s) => [s.region, s]));
  assert.equal(byRegion.R7.count, 0, 'a remove op carrying a machine value emits no reading');
  assert.equal(byRegion.R3.count, 0, 'a non-upsert op carrying a machine value emits no reading');
  assert.equal(byRegion.R5.count, 1, 'an upsert op still emits its reading');
  assert.equal(result.totalSamples, 1, 'only the upsert contributes samples');
});

test('readings in regions outside the contract are skipped, never forced into a strip', () => {
  const journal = [journalEntry(1, '2026-12-15T10:00:00Z', machine('m', 'R99', { cpu_pct: 50 }))];
  const result = buildStrips({ ...snap, machines: [] }, journal);
  for (const s of result.regions) assert.equal(s.count, 0, `${s.region} has no sample from an unknown region`);
  assert.equal(result.totalSamples, 0);
});

// ---------- 4. cap and downsample: oldest trimmed, named ----------

test('a strip past the cap keeps the newest samples, trims the oldest, and names it', () => {
  const max = 3;
  const journal = [
    journalEntry(1, '2026-12-15T10:00:00Z', machine('old1', 'R7', { cpu_pct: 1 })),
    journalEntry(2, '2026-12-15T10:01:00Z', machine('old2', 'R7', { cpu_pct: 2 })),
    journalEntry(3, '2026-12-15T10:02:00Z', machine('old3', 'R7', { cpu_pct: 3 })),
    journalEntry(4, '2026-12-15T10:03:00Z', machine('new1', 'R7', { cpu_pct: 4 })),
  ];
  const result = buildStrips({ ...snap, machines: [] }, journal, { maxSamples: max });
  const r7 = result.regions.find((s) => s.region === 'R7');
  assert.equal(r7.count, max, 'count stays at the cap');
  assert.equal(r7.dropped, 1, 'one sample dropped');
  assert.equal(r7.trimmed.source, 'old1', 'the oldest trimmed sample is named');
  assert.deepEqual(r7.samples.map((s) => s.source), ['old2', 'old3', 'new1'], 'newest samples kept, in time order');
  assert.equal(result.noReaderCount, REGION_IDS.length - 1, 'every other region still no-reader');
});

test('a strip under the cap trims nothing and names nothing', () => {
  const journal = [journalEntry(1, '2026-12-15T10:00:00Z', machine('a', 'R7', { cpu_pct: 1 }))];
  const result = buildStrips({ ...snap, machines: [] }, journal, { maxSamples: 1000 });
  const r7 = result.regions.find((s) => s.region === 'R7');
  assert.equal(r7.count, 1);
  assert.equal(r7.trimmed, null, 'nothing trimmed under the cap');
  assert.equal(r7.dropped, 0);
});

test('an invalid maxSamples is refused', () => {
  assert.throws(() => buildStrips(snap, [], { maxSamples: 0 }), /maxSamples/);
  assert.throws(() => buildStrips(snap, [], { maxSamples: 2.5 }), /maxSamples/);
  assert.throws(() => buildStrips(snap, [], { maxSamples: -3 }), /maxSamples/);
});

// ---------- 5. no samples: empty strip counted 'no reader yet', never zeros ----------

test('a region with no samples yields an empty strip counted no-reader, never a zero line', () => {
  const result = buildStrips({ ...snap, machines: [] }, []);
  for (const s of result.regions) {
    assert.equal(s.count, 0, `${s.region} count is zero`);
    assert.equal(s.noReader, true, `${s.region} is no-reader`);
    assert.deepEqual(s.samples, [], `${s.region} strip is empty`);
    assert.equal(s.trimmed, null, `${s.region} names no trimmed sample`);
    assert.equal(s.dropped, 0, `${s.region} dropped nothing`);
  }
  assert.equal(result.noReaderCount, REGION_IDS.length, 'every region is no-reader');
  assert.equal(result.totalSamples, 0);
});

test('the real snapshot: only R7 holds machines, all other regions are no-reader', () => {
  const result = buildStrips(snap, []);
  assert.equal(result.regions.length, 10);
  const r7 = result.regions.find((s) => s.region === 'R7');
  assert.equal(r7.count, 4, 'R7 carries the 4 load-reporting machines as load samples (runners_5 reports none)');
  assert.equal(r7.noReader, false);
  for (const s of result.regions) {
    if (s.region === 'R7') continue;
    assert.equal(s.count, 0, `${s.region} no-reader on the real cut`);
    assert.equal(s.noReader, true);
  }
  assert.equal(result.noReaderCount, 9);
  assert.equal(result.source, 'machines feed');
  assert.equal(typeof result.age_s, 'number');
});

// ---------- 6. adding one sample updates only its region's strip ----------

test('addSample applies one new sample to one region and leaves every other strip byte-identical', () => {
  const base = buildStrips({ ...snap, machines: [] }, [
    journalEntry(1, '2026-12-15T10:00:00Z', plain('a', 'R7', 10)),
    journalEntry(2, '2026-12-15T10:00:00Z', plain('b', 'R3', 30)),
  ]);
  const before = base.regions;
  const next = addSample(base, { at: '2026-12-15T10:05:00Z', machine: plain('c', 'R7', 70) });

  const r7 = next.regions.find((s) => s.region === 'R7');
  assert.equal(r7.count, 2, 'R7 gained the new sample');
  assert.deepEqual(r7.samples.map((s) => s.source), ['a', 'c'], 'R7 has the original and the new sample');
  assert.equal(next.totalSamples, base.totalSamples + 1);

  for (const s of before) {
    const other = next.regions.find((n) => n.region === s.region);
    if (s.region === 'R7') continue;
    assert.equal(other, s, `${s.region} strip is the same object (byte-identical)`);
  }
  assert.notEqual(next.regions.find((s) => s.region === 'R7'), base.regions.find((s) => s.region === 'R7'), 'R7 strip is a new object');
  // base state itself is untouched (immutable)
  assert.equal(base.regions.find((s) => s.region === 'R7').count, 1, 'the input state still shows the old count');
  // an add to R3 leaves R7's strip byte-identical too
  const again = addSample(base, { at: '2026-12-15T10:06:00Z', machine: plain('d', 'R3', 40) });
  assert.equal(again.regions.find((s) => s.region === 'R7'), base.regions.find((s) => s.region === 'R7'), 'R7 untouched by an R3 add');
});

test('addSample keeps time order when the new sample is older than existing ones', () => {
  const base = buildStrips({ ...snap, machines: [] }, [
    journalEntry(1, '2026-12-15T10:02:00Z', plain('later', 'R7', 20)),
  ]);
  const next = addSample(base, { at: '2026-12-15T10:00:00Z', machine: plain('earlier', 'R7', 10) });
  const r7 = next.regions.find((s) => s.region === 'R7');
  assert.deepEqual(r7.samples.map((s) => ({ time: s.time, source: s.source })),
    [
      { time: '2026-12-15T10:00:00.000Z', source: 'earlier' },
      { time: '2026-12-15T10:02:00.000Z', source: 'later' },
    ],
    're-sorted into time order');
});

test('addSample applies the cap and re-trims when a new sample pushes past it', () => {
  const base = buildStrips({ ...snap, machines: [] }, [
    journalEntry(1, '2026-12-15T10:00:00Z', plain('o1', 'R7', 1)),
    journalEntry(2, '2026-12-15T10:01:00Z', plain('o2', 'R7', 2)),
    journalEntry(3, '2026-12-15T10:02:00Z', plain('o3', 'R7', 3)),
  ], { maxSamples: 3 });
  const next = addSample(base, { at: '2026-12-15T10:03:00Z', machine: plain('n', 'R7', 4) });
  const r7 = next.regions.find((s) => s.region === 'R7');
  assert.equal(r7.count, 3, 'still at the cap');
  assert.equal(r7.trimmed.source, 'o1', 'the oldest trimmed sample renamed');
  assert.deepEqual(r7.samples.map((s) => s.source), ['o2', 'o3', 'n']);
});

test('addSample refuses a bad state or an unreadable time', () => {
  assert.throws(() => addSample(null, { at: '2026-12-15T10:00:00Z', machine: machine('a', 'R7') }), /strips state/);
  assert.throws(() => addSample(buildStrips(snap, []), { at: 'not-a-time', machine: machine('a', 'R7') }), /time is not a time/);
  // a reading for an unknown region changes nothing and returns the same state
  const base = buildStrips(snap, []);
  const untouched = addSample(base, { at: '2026-12-15T10:00:00Z', machine: machine('x', 'R99', { cpu_pct: 5 }) });
  assert.equal(untouched, base, 'unknown region returns the same state');
});

// ---------- 7. determinism and purity ----------

test('buildStrips is deterministic: same input, same output', () => {
  const journal = [
    journalEntry(1, '2026-12-15T10:00:00Z', machine('a', 'R7', { cpu_pct: 10 })),
    journalEntry(2, '2026-12-15T10:01:00Z', machine('b', 'R3', { cpu_pct: 30 })),
  ];
  const a = buildStrips(snap, journal);
  const b = buildStrips(snap, journal);
  assert.deepEqual(a, b);
  assert.equal(JSON.stringify(a.regions), JSON.stringify(b.regions));
});

test('buildStrips never mutates the snapshot or the journal', () => {
  const journal = [
    journalEntry(1, '2026-12-15T10:00:00Z', machine('a', 'R7', { cpu_pct: 10 })),
    deltaEntry(2, '2026-12-15T10:01:00Z', [machineOp('b', 'R3', { cpu_pct: 30 })]),
  ];
  const beforeSnap = JSON.stringify(snap);
  const beforeJournal = JSON.stringify(journal);
  buildStrips(snap, journal);
  addSample(buildStrips(snap, []), { at: '2026-12-15T10:00:00Z', machine: machine('x', 'R7', { cpu_pct: 5 }) });
  assert.equal(JSON.stringify(snap), beforeSnap);
  assert.equal(JSON.stringify(journal), beforeJournal);
});

// ---------- 8. the bench's surface: one JSON line ----------

test('buildStrips output carries the fields the bench prints', () => {
  const result = buildStrips(snap, []);
  assert.ok(Array.isArray(result.regions));
  assert.equal(typeof result.totalSamples, 'number');
  assert.equal(typeof result.noReaderCount, 'number');
  assert.equal(typeof result.maxSamples, 'number');
  assert.equal(result.maxSamples, DEFAULT_MAX_SAMPLES);
  assert.equal(typeof result.source, 'string');
});
