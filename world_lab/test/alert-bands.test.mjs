// Alert-bands piece tests (row t_26121604475741c9e1, G-31): plain-data warn/critical bands over the
// world's readings. Boundary values are tested on both sides of warnAt and critAt in both directions,
// crossings over a planted sequence, refusals at load naming the field, and real-snapshot counts by an
// independent recomputation written in this file (never by calling the extraction it checks).
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import {
  CROSSING_KINDS,
  DEFAULT_BANDS,
  DIRECTIONS,
  KNOWN_FIELDS,
  NO_READER,
  STATES,
  classifyReading,
  classifyReadings,
  createAlertTracker,
  loadBands,
  readingsFromFires,
  readingsFromWorld,
} from '../pieces/alert-bands/alert-bands.mjs';
import { firesFrom } from '../src/feed/contract.js';

const snap = JSON.parse(readFileSync(new URL('../data/snapshot/world.json', import.meta.url), 'utf8'));

const bandOf = (field) => DEFAULT_BANDS.find((b) => b.field === field);
const reading = (id, field, value, extra = {}) => ({ id, field, value, ...extra });

// ---------- 1. exact classification (DONE-WHEN 1) ----------

test('above band classifies exactly at both boundaries', () => {
  const band = { field: 'machine.cpu_pct', warnAt: 60, critAt: 85, direction: 'above' };
  assert.equal(classifyReading(59.999, band), 'ok');
  assert.equal(classifyReading(60, band), 'warn', 'warnAt itself is warn (inclusive)');
  assert.equal(classifyReading(84.999, band), 'warn');
  assert.equal(classifyReading(85, band), 'critical', 'critAt itself is critical (inclusive)');
  assert.equal(classifyReading(-5, band), 'ok');
  assert.equal(classifyReading(0, band), 'ok', 'a reported 0 is a real reading, not a missing one');
  assert.equal(classifyReading(1000, band), 'critical');
});

test('below band classifies exactly at both boundaries', () => {
  const band = { field: 'machine.ram_free_gb', warnAt: 6, critAt: 3, direction: 'below' };
  assert.equal(classifyReading(6.001, band), 'ok');
  assert.equal(classifyReading(6, band), 'warn', 'warnAt itself is warn (inclusive)');
  assert.equal(classifyReading(3.001, band), 'warn');
  assert.equal(classifyReading(3, band), 'critical', 'critAt itself is critical (inclusive)');
  assert.equal(classifyReading(0, band), 'critical');
  assert.equal(classifyReading(100, band), 'ok');
});

test('missing and malformed values are never ok', () => {
  const band = { field: 'machine.cpu_pct', warnAt: 60, critAt: 85, direction: 'above' };
  for (const v of [null, undefined, NaN, Infinity, -Infinity, '60', true, {}, []]) {
    assert.equal(classifyReading(v, band), NO_READER, `${String(v)} must be ${NO_READER}`);
    assert.notEqual(classifyReading(v, band), 'ok');
  }
  assert.equal(NO_READER, 'no-reader');
  assert.deepEqual([...STATES], ['ok', 'warn', 'critical', 'no-reader']);
});

test('batch classification counts every state', () => {
  const bands = loadBands([
    { field: 'machine.cpu_pct', warnAt: 60, critAt: 85, direction: 'above' },
    { field: 'machine.ram_free_gb', warnAt: 6, critAt: 3, direction: 'below' },
  ]);
  const out = classifyReadings([
    reading('a', 'machine.cpu_pct', 10),
    reading('b', 'machine.cpu_pct', 70),
    reading('c', 'machine.cpu_pct', 90),
    reading('d', 'machine.cpu_pct', null),
    reading('e', 'machine.ram_free_gb', 2),
    reading('f', 'quest.age_h', 999), // no band loaded for this field
  ], bands);
  assert.deepEqual(out.counts, { total: 6, ok: 1, warn: 1, critical: 2, noReader: 2 });
  assert.deepEqual(out.readings.map((r) => r.state), ['ok', 'warn', 'critical', 'no-reader', 'critical', 'no-reader']);
  assert.equal(out.readings[5].reason, 'no-band', 'a field with no band is counted, its reason named');
  assert.equal(out.readings[3].value, null, 'a missing value stays null in the output, never 0');
});

test('default bands are valid frozen stated data over the four domains', () => {
  const loaded = loadBands(DEFAULT_BANDS); // must not throw
  assert.ok(Object.isFrozen(DEFAULT_BANDS) && DEFAULT_BANDS.every((b) => Object.isFrozen(b)));
  assert.ok(Object.isFrozen(loaded));
  const byField = Object.fromEntries(DEFAULT_BANDS.map((b) => [b.field, b]));
  assert.deepEqual(byField['machine.cpu_pct'], { field: 'machine.cpu_pct', warnAt: 60, critAt: 85, direction: 'above' });
  assert.deepEqual(byField['machine.load_pct'], { field: 'machine.load_pct', warnAt: 60, critAt: 85, direction: 'above' });
  assert.deepEqual(byField['machine.ram_used_pct'], { field: 'machine.ram_used_pct', warnAt: 70, critAt: 85, direction: 'above' });
  assert.deepEqual(byField['machine.heat_c'], { field: 'machine.heat_c', warnAt: 70, critAt: 85, direction: 'above' });
  assert.deepEqual(byField['seat.silence_h'], { field: 'seat.silence_h', warnAt: 1, critAt: 6, direction: 'above' });
  assert.deepEqual(byField['fire.age_s'], { field: 'fire.age_s', warnAt: 3600, critAt: 21600, direction: 'above' });
  assert.deepEqual(byField['fire.size'], { field: 'fire.size', warnAt: 4, critAt: 8, direction: 'above' });
  assert.deepEqual(byField['quest.age_h'], { field: 'quest.age_h', warnAt: 24, critAt: 72, direction: 'above' });
  assert.deepEqual(byField['machine.gpu_pct'], { field: 'machine.gpu_pct', warnAt: 60, critAt: 85, direction: 'above' });
  assert.equal(DEFAULT_BANDS.length, 9);
  assert.deepEqual([...KNOWN_FIELDS], [
    'machine.cpu_pct', 'machine.gpu_pct', 'machine.load_pct', 'machine.heat_c',
    'machine.ram_used_pct', 'machine.ram_free_gb', 'machine.disk_free_gb',
    'seat.silence_h', 'fire.age_s', 'fire.size', 'quest.age_h',
  ]);
  assert.deepEqual([...DIRECTIONS], ['above', 'below']);
});

// ---------- 2. band load validation (DONE-WHEN 3) ----------

test('inverted above band is refused naming the field', () => {
  assert.throws(
    () => loadBands([{ field: 'machine.cpu_pct', warnAt: 90, critAt: 80, direction: 'above' }]),
    /machine\.cpu_pct/,
  );
});

test('inverted below band is refused naming the field', () => {
  assert.throws(
    () => loadBands([{ field: 'machine.ram_free_gb', warnAt: 2, critAt: 6, direction: 'below' }]),
    /machine\.ram_free_gb/,
  );
});

test('equal warn-at and crit-at are refused naming the field', () => {
  assert.throws(
    () => loadBands([{ field: 'quest.age_h', warnAt: 24, critAt: 24, direction: 'above' }]),
    /quest\.age_h/,
  );
  assert.throws(
    () => loadBands([{ field: 'quest.age_h', warnAt: 24, critAt: 24, direction: 'below' }]),
    /quest\.age_h/,
  );
});

test('unknown fields are refused naming the field', () => {
  assert.throws(
    () => loadBands([{ field: 'machine.temp_z', warnAt: 1, critAt: 2, direction: 'above' }]),
    /machine\.temp_z/,
  );
  assert.throws(
    () => loadBands([{ field: 'cpu_pct', warnAt: 1, critAt: 2, direction: 'above' }]),
    /cpu_pct/,
    'raw unnamespaced snapshot names are not band fields',
  );
});

test('duplicate fields, bad directions and non-finite thresholds are refused naming the field', () => {
  const good = { field: 'machine.cpu_pct', warnAt: 60, critAt: 85, direction: 'above' };
  assert.throws(() => loadBands([good, { ...good }]), /machine\.cpu_pct/);
  assert.throws(() => loadBands([{ ...good, direction: 'up' }]), /machine\.cpu_pct/);
  assert.throws(() => loadBands([{ ...good, warnAt: NaN }]), /machine\.cpu_pct/);
  assert.throws(() => loadBands([{ ...good, critAt: Infinity }]), /machine\.cpu_pct/);
  assert.throws(() => loadBands([{ ...good, warnAt: '60' }]), /machine\.cpu_pct/);
  assert.throws(() => loadBands('nope'), /array/);
  assert.throws(() => loadBands([{ warnAt: 1, critAt: 2, direction: 'above' }]), /field/);
});

test('a refused band set applies nothing', () => {
  const goodBands = loadBands([{ field: 'machine.cpu_pct', warnAt: 60, critAt: 85, direction: 'above' }]);
  const tracker = createAlertTracker(goodBands);
  const defaultsBefore = structuredClone(DEFAULT_BANDS);
  // a set whose second band is inverted must refuse as a whole, never load partially
  assert.throws(() => loadBands([
    { field: 'quest.age_h', warnAt: 24, critAt: 72, direction: 'above' },
    { field: 'machine.cpu_pct', warnAt: 85, critAt: 60, direction: 'above' },
  ]), /machine\.cpu_pct/);
  assert.throws(() => createAlertTracker([{ field: 'nope.x', warnAt: 1, critAt: 2, direction: 'above' }]), /nope\.x/);
  // the existing tracker still uses its original bands: 70 is warn under 60/85, 50 is ok
  const out = tracker.applyDelta([reading('m', 'machine.cpu_pct', 70), reading('n', 'machine.cpu_pct', 50)]);
  assert.deepEqual(out.classified.map((r) => r.state), ['warn', 'ok']);
  assert.deepEqual(tracker.bands(), goodBands);
  assert.deepEqual(structuredClone(DEFAULT_BANDS), defaultsBefore);
});

test('classifyReading validates its band before classifying', () => {
  assert.throws(
    () => classifyReading(70, { field: 'machine.cpu_pct', warnAt: 85, critAt: 60, direction: 'above' }),
    /machine\.cpu_pct/,
  );
  assert.throws(
    () => classifyReading(70, { field: 'nope.x', warnAt: 1, critAt: 2, direction: 'above' }),
    /nope\.x/,
  );
});

test('loadBands returns a frozen copy and never mutates its input', () => {
  const defs = [{ field: 'machine.cpu_pct', warnAt: 60, critAt: 85, direction: 'above', note: 'extra' }];
  const before = structuredClone(defs);
  const loaded = loadBands(defs);
  assert.deepEqual(defs, before);
  assert.ok(Object.isFrozen(loaded) && Object.isFrozen(loaded[0]));
  assert.deepEqual(Object.keys(loaded[0]).sort(), ['critAt', 'direction', 'field', 'warnAt']);
});

// ---------- 3. no-value readings (DONE-WHEN 4) ----------

test('a reading with no value is no-reader and counted, never ok', () => {
  const bands = loadBands([{ field: 'machine.gpu_pct', warnAt: 60, critAt: 85, direction: 'above' }]);
  const out = classifyReadings([reading('box', 'machine.gpu_pct', null), reading('desk', 'machine.gpu_pct', 100)], bands);
  assert.equal(out.readings[0].state, 'no-reader');
  assert.equal(out.counts.noReader, 1);
  assert.equal(out.counts.ok, 0);
  assert.equal(out.counts.critical, 1);
  const tracker = createAlertTracker(bands);
  const step = tracker.applyDelta([reading('box', 'machine.gpu_pct', undefined)]);
  assert.equal(step.classified[0].state, 'no-reader');
  assert.deepEqual(tracker.counts(), { total: 1, ok: 0, warn: 0, critical: 0, noReader: 1 });
  assert.deepEqual(tracker.breaches(), [], 'a no-value reading is never a calm breach-free ok');
});

// ---------- 4. crossings (DONE-WHEN 2) ----------

test('crossings are counted exactly over a planted sequence', () => {
  const tracker = createAlertTracker(loadBands([
    { field: 'quest.age_h', warnAt: 24, critAt: 72, direction: 'above' },
  ]));
  const kinds = (out) => out.crossings.map((c) => c.kind);
  const q1 = (v) => reading('q1', 'quest.age_h', v);
  assert.deepEqual(kinds(tracker.applyDelta([q1(10)])), [], 'first sighting ok: no crossing');
  assert.deepEqual(kinds(tracker.applyDelta([q1(24)])), ['enter-warn']);
  assert.deepEqual(kinds(tracker.applyDelta([q1(30)])), [], 'staying warn: none');
  assert.deepEqual(kinds(tracker.applyDelta([q1(72)])), ['enter-critical']);
  assert.deepEqual(kinds(tracker.applyDelta([q1(100)])), [], 'staying critical: none');
  assert.deepEqual(kinds(tracker.applyDelta([q1(50)])), ['ease'], 'crit->warn is a partial recovery');
  assert.deepEqual(kinds(tracker.applyDelta([q1(74)])), ['enter-critical']);
  assert.deepEqual(kinds(tracker.applyDelta([q1(5)])), ['recover'], 'crit->ok recovers');
  assert.deepEqual(kinds(tracker.applyDelta([q1(null)])), [], 'dropping the value counts no crossing');
  assert.deepEqual(kinds(tracker.applyDelta([q1(30)])), ['enter-warn'], 'value returns in warn: enters again');
  // a direct ok->critical jump counts one enter-critical, not enter-warn plus enter-critical
  tracker.applyDelta([reading('q2', 'quest.age_h', 0)]);
  const jump = tracker.applyDelta([reading('q2', 'quest.age_h', 999)]);
  assert.deepEqual(kinds(jump), ['enter-critical']);
  assert.deepEqual(kinds(tracker.applyDelta([reading('q2', 'quest.age_h', 0)])), ['recover']);
  // a first sighting already breaching counts as entering the breach
  const born = tracker.applyDelta([reading('q3', 'quest.age_h', 30)]);
  assert.deepEqual(kinds(born), ['enter-warn']);
  assert.deepEqual(born.crossings[0], {
    id: 'q3', field: 'quest.age_h', from: 'none', to: 'warn', kind: 'enter-warn', value: 30, at: undefined,
  });
  assert.deepEqual(tracker.crossings(), {
    total: 9, 'enter-warn': 3, 'enter-critical': 3, recover: 2, ease: 1,
  });
  assert.deepEqual([...CROSSING_KINDS], ['enter-warn', 'enter-critical', 'recover', 'ease']);
});

test('staying in-band counts no crossing', () => {
  const tracker = createAlertTracker(loadBands([
    { field: 'machine.cpu_pct', warnAt: 60, critAt: 85, direction: 'above' },
  ]));
  const m = (v) => reading('m', 'machine.cpu_pct', v);
  tracker.applyDelta([m(10)]);
  for (const v of [20, 30, 10]) assert.deepEqual(tracker.applyDelta([m(v)]).crossings, []);
  tracker.applyDelta([m(70)]); // one enter-warn
  for (const v of [61, 84, 70]) assert.deepEqual(tracker.applyDelta([m(v)]).crossings, []);
  tracker.applyDelta([m(90)]); // one enter-critical
  for (const v of [86, 200]) assert.deepEqual(tracker.applyDelta([m(v)]).crossings, []);
  tracker.applyDelta([reading('m', 'machine.cpu_pct', null)]); // value vanishes: no crossing
  assert.deepEqual(tracker.applyDelta([reading('m', 'machine.cpu_pct', null)]).crossings, []);
  assert.deepEqual(tracker.crossings(), { total: 2, 'enter-warn': 1, 'enter-critical': 1, recover: 0, ease: 0 });
});

test('warn to ok recovers and a recovered reading leaves the breach list', () => {
  const tracker = createAlertTracker(loadBands([
    { field: 'machine.cpu_pct', warnAt: 60, critAt: 85, direction: 'above' },
  ]));
  tracker.applyDelta([reading('m', 'machine.cpu_pct', 70)]);
  assert.equal(tracker.breaches().length, 1);
  const out = tracker.applyDelta([reading('m', 'machine.cpu_pct', 12)]);
  assert.deepEqual(out.crossings.map((c) => c.kind), ['recover']);
  assert.deepEqual(tracker.breaches(), []);
});

// ---------- 5. delta, breaches, tracker state ----------

test('a delta reclassifies only the changed readings', () => {
  const tracker = createAlertTracker();
  const all = readingsFromWorld(snap);
  tracker.applyDelta(all);
  const countsBefore = tracker.counts();
  const breachesBefore = tracker.breaches().map((b) => `${b.id}:${b.field}`);
  const changed = all.find((r) => r.state === undefined && r.field === 'quest.age_h');
  const delta = [{ ...changed, value: 1 }];
  const out = tracker.applyDelta(delta);
  assert.equal(out.classified.length, 1, 'only the delta reading is reclassified');
  assert.equal(out.classified[0].id, delta[0].id);
  assert.deepEqual(tracker.counts().total, countsBefore.total, 'unchanged readings stay tracked');
  for (const key of breachesBefore) {
    if (key.startsWith(`${delta[0].id}:`)) continue;
    assert.ok(tracker.breaches().some((b) => `${b.id}:${b.field}` === key), `${key} still breaching`);
  }
});

test('breach list is oldest-first by entry time', () => {
  const tracker = createAlertTracker(loadBands([
    { field: 'machine.cpu_pct', warnAt: 60, critAt: 85, direction: 'above' },
  ]));
  tracker.applyDelta([
    reading('b', 'machine.cpu_pct', 70, { at: '2026-01-03T00:00:00Z' }),
    reading('a', 'machine.cpu_pct', 70, { at: '2026-01-01T00:00:00Z' }),
    reading('c', 'machine.cpu_pct', 90, { at: '2026-01-02T00:00:00Z' }),
  ]);
  assert.deepEqual(tracker.breaches().map((b) => b.id), ['a', 'c', 'b']);
  // escalating a does not move it: oldest-first is by breach entry, not by latest state
  tracker.applyDelta([reading('a', 'machine.cpu_pct', 95, { at: '2026-01-09T00:00:00Z' })]);
  assert.deepEqual(tracker.breaches().map((b) => b.id), ['a', 'c', 'b']);
  assert.equal(tracker.breaches()[0].state, 'critical');
  // easing critical->warn also keeps the original entry time
  tracker.applyDelta([reading('a', 'machine.cpu_pct', 70, { at: '2026-01-10T00:00:00Z' })]);
  assert.deepEqual(tracker.breaches().map((b) => b.id), ['a', 'c', 'b']);
  assert.equal(tracker.breaches()[0].state, 'warn');
  // a breach with no read time sorts after timed breaches, in entry order
  tracker.applyDelta([reading('d', 'machine.cpu_pct', 70)]);
  assert.deepEqual(tracker.breaches().map((b) => b.id), ['a', 'c', 'b', 'd']);
  // an epoch-ms entry time sorts by the same clock as ISO times
  tracker.applyDelta([reading('e', 'machine.cpu_pct', 70, { at: Date.parse('2025-12-31T00:00:00Z') })]);
  assert.deepEqual(tracker.breaches().map((b) => b.id), ['e', 'a', 'c', 'b', 'd']);
});

test('a delta with a repeated reading key is refused whole', () => {
  const tracker = createAlertTracker();
  tracker.applyDelta([reading('m', 'machine.cpu_pct', 10)]);
  assert.throws(() => tracker.applyDelta([
    reading('m', 'machine.cpu_pct', 90),
    reading('m', 'machine.cpu_pct', 95),
  ]), /duplicate reading "m"/);
  assert.throws(() => tracker.applyDelta([{ field: 'machine.cpu_pct', value: 90 }]), /needs an id/);
  assert.deepEqual(tracker.counts(), { total: 1, ok: 1, warn: 0, critical: 0, noReader: 0 },
    'a refused delta changed nothing');
});

test('dropping a reading removes its breach without a crossing', () => {
  const tracker = createAlertTracker();
  tracker.applyDelta([
    reading('m', 'machine.cpu_pct', 90),
    reading('m', 'machine.gpu_pct', 90),
    reading('n', 'machine.cpu_pct', 90),
  ]);
  assert.equal(tracker.breaches().length, 3);
  assert.equal(tracker.drop('m', 'machine.cpu_pct'), 1);
  assert.deepEqual(tracker.breaches().map((b) => `${b.id}:${b.field}`), ['m:machine.gpu_pct', 'n:machine.cpu_pct']);
  const crossingsBefore = tracker.crossings();
  assert.equal(tracker.drop('m'), 1, 'omitting the field drops the id\'s remaining streams');
  assert.equal(tracker.drop('ghost'), 0);
  assert.deepEqual(tracker.crossings(), crossingsBefore, 'dropping is not a recovery crossing');
  const back = tracker.applyDelta([reading('m', 'machine.cpu_pct', 90)]);
  assert.deepEqual(back.crossings.map((c) => [c.kind, c.from]), [['enter-critical', 'none']],
    'a dropped reading that returns is a first sighting again');
});

test('a recovered reading re-enters breaches at the back', () => {
  const tracker = createAlertTracker(loadBands([
    { field: 'machine.cpu_pct', warnAt: 60, critAt: 85, direction: 'above' },
  ]));
  const at = (day) => `2026-01-0${day}T00:00:00Z`;
  tracker.applyDelta([
    reading('x', 'machine.cpu_pct', 70, { at: at(1) }),
    reading('y', 'machine.cpu_pct', 70, { at: at(2) }),
  ]);
  tracker.applyDelta([reading('x', 'machine.cpu_pct', 10, { at: at(3) })]);
  tracker.applyDelta([reading('x', 'machine.cpu_pct', 70, { at: at(4) })]);
  assert.deepEqual(tracker.breaches().map((b) => b.id), ['y', 'x'],
    'recovery clears the old entry; the new breach starts at its own entry time');
});

test('tracker reset clears state and crossings', () => {
  const tracker = createAlertTracker();
  tracker.applyDelta(readingsFromWorld(snap));
  assert.ok(tracker.counts().total > 0);
  tracker.reset();
  assert.deepEqual(tracker.counts(), { total: 0, ok: 0, warn: 0, critical: 0, noReader: 0 });
  assert.deepEqual(tracker.breaches(), []);
  assert.deepEqual(tracker.crossings(), { total: 0, 'enter-warn': 0, 'enter-critical': 0, recover: 0, ease: 0 });
});

// ---------- 6. extraction from the real snapshot ----------

test('machine readings carry derived load and ram pressure with provenance', () => {
  const readings = readingsFromWorld(snap);
  const byKey = new Map(readings.map((r) => [`${r.id}:${r.field}`, r]));
  const laptop = snap.machines.find((m) => m.id === 'laptop');
  const ramUsed = 100 * (1 - laptop.ram_free_gb / laptop.ram_total_gb);
  const expectedLoad = (laptop.cpu_pct + laptop.gpu_pct + ramUsed) / 3;
  assert.ok(Math.abs(byKey.get('laptop:machine.load_pct').value - expectedLoad) < 1e-9);
  assert.ok(Math.abs(byKey.get('laptop:machine.ram_used_pct').value - ramUsed) < 1e-9);
  assert.ok(Math.abs(byKey.get('desktop:machine.load_pct').value
    - (86.8 + 100 + 100 * (1 - 17.0 / 34.2)) / 3) < 1e-9);
  for (const f of ['machine.cpu_pct', 'machine.gpu_pct', 'machine.load_pct', 'machine.ram_used_pct', 'machine.heat_c']) {
    assert.equal(byKey.get(`runners_5:${f}`).value, null, `runners_5 ${f} reports nothing and must stay null`);
  }
  const cpu = byKey.get('laptop:machine.cpu_pct');
  assert.equal(cpu.source, snap.sources.machines.name);
  assert.equal(cpu.at, snap.sources.machines.at);
  assert.equal(cpu.age_s, (Date.parse(snap.at) - Date.parse(snap.sources.machines.at)) / 1000);
  assert.equal(byKey.get('laptop:machine.heat_c').value, null, 'no machine carries a temperature field');
});

test('fire readings carry caller supplied age and size, else birth values', () => {
  const supplied = readingsFromFires([{ id: 'meter:x', age_s: 7200, size: 9 }, { id: 'meter:y', age_s: null }]);
  assert.deepEqual(supplied.map((r) => [r.id, r.field, r.value]), [
    ['meter:x', 'fire.age_s', 7200],
    ['meter:x', 'fire.size', 9],
    ['meter:y', 'fire.age_s', null],
    ['meter:y', 'fire.size', null],
  ]);
  const derived = readingsFromWorld(snap).filter((r) => r.field.startsWith('fire.'));
  const red = derived.find((r) => r.id === 'meter:card_parity');
  assert.equal(red.value, 0, 'a single snapshot sees every fire at birth (age 0)');
  assert.equal(derived.find((r) => r.id === 'meter:card_parity' && r.field === 'fire.size').value, 4);
  assert.equal(derived.find((r) => r.id === 'meter:strength_gap' && r.field === 'fire.size').value, 4);
  const amber = derived.find((r) => r.field === 'fire.size' && r.value === 1);
  assert.ok(amber, 'AMBER fires are born at size 1');
  const withStates = readingsFromWorld(snap, { fires: [{ id: 'meter:card_parity', age_s: 3600, size: 8 }] });
  const suppliedAge = withStates.find((r) => r.id === 'meter:card_parity' && r.field === 'fire.age_s');
  assert.equal(suppliedAge.value, 3600);
  assert.equal(suppliedAge.source, 'fires');
  assert.equal(suppliedAge.at, snap.at, 'caller-supplied fire readings are timed at the snapshot cut');
  assert.equal(suppliedAge.age_s, 0);
});

test('real snapshot readings match an independent recomputation', () => {
  // Independent recomputation, written here from snap alone (no library calls): the same field
  // streams the brief names, classified with the default thresholds stated as literals.
  const finite = (v) => (typeof v === 'number' && Number.isFinite(v) ? v : null);
  const clamp = (v) => Math.min(100, Math.max(0, v));
  const above = (v, w, c) => (v === null ? 'no-reader' : v >= c ? 'critical' : v >= w ? 'warn' : 'ok');
  const counts = { total: 0, ok: 0, warn: 0, critical: 0, noReader: 0 };
  const tally = (state) => { counts.total += 1; counts[state === 'no-reader' ? 'noReader' : state] += 1; };
  for (const m of snap.machines) {
    const cpu = finite(m.cpu_pct) === null ? null : clamp(m.cpu_pct);
    const gpu = finite(m.gpu_pct) === null ? null : clamp(m.gpu_pct);
    const ramUsed = finite(m.ram_free_gb) !== null && finite(m.ram_total_gb) !== null && m.ram_total_gb > 0
      ? clamp(100 * (1 - m.ram_free_gb / m.ram_total_gb)) : null;
    const parts = [cpu, gpu, ramUsed].filter((v) => v !== null);
    const load = parts.length ? parts.reduce((a, b) => a + b, 0) / parts.length : null;
    tally(above(cpu, 60, 85)); tally(above(gpu, 60, 85)); tally(above(load, 60, 85));
    tally(above(ramUsed, 70, 85)); tally('no-reader'); // heat_c: no machine carries one (checked below)
    assert.equal(m.heat_c, undefined);
  }
  const seats = snap.units.filter((u) => u.kind.endsWith('_seat'));
  assert.equal(seats.length, 24);
  for (const u of seats) { assert.equal(u.silence_h, undefined); tally('no-reader'); }
  const open = snap.quests.filter((q) => ['todo', 'claimed', 'blocked'].includes(q.status));
  for (const q of open) tally(above(finite(q.age_h), 24, 72));
  for (const f of firesFrom(snap)) {
    tally(above(0, 3600, 21600));
    tally(above(f.level === 'RED' ? 4 : 1, 4, 8));
  }
  const readings = readingsFromWorld(snap);
  const out = classifyReadings(readings, DEFAULT_BANDS);
  assert.equal(readings.length, 197, '5 machines x5 + 24 seats + 100 quests + 24 fires x2, measured 2026-12-16');
  assert.deepEqual(out.counts, counts);
  assert.equal(out.counts.noReader, 35, '11 machine + 24 seat readings carry no value on this snapshot');
});

test('seat silence and quest age extraction edge values', () => {
  const fake = {
    at: snap.at,
    sources: {
      units: { name: 'agent table', at: snap.sources.units.at },
      quests: { name: 'board (open rows)', at: snap.sources.quests.at },
    },
    machines: [],
    meters: [],
    units: [
      { id: 's1', kind: 'free_seat', silence_h: 2.5 },
      { id: 's2', kind: 'paid_seat', silent_h: 3 },
      { id: 's3', kind: 'phone_seat' },
      { id: 'r1', kind: 'runner', silence_h: 9 },
    ],
    quests: [
      { id: 'q1', status: 'claimed', age_h: -3 },
      { id: 'q2', status: 'todo', age_h: 'old' },
      { id: 'q3', status: 'done', age_h: 500 },
    ],
  };
  const readings = readingsFromWorld(fake);
  const byKey = new Map(readings.map((r) => [`${r.id}:${r.field}`, r.value]));
  assert.equal(byKey.get('s1:seat.silence_h'), 2.5);
  assert.equal(byKey.get('s2:seat.silence_h'), 3, 'silent_h is read when silence_h is absent');
  assert.equal(byKey.get('s3:seat.silence_h'), null, 'a seat with neither field is a null reading');
  assert.equal(byKey.has('r1:seat.silence_h'), false, 'non-seat units emit no silence reading');
  assert.equal(byKey.get('q1:quest.age_h'), 0, 'a negative age clamps to 0 (the quests usable-age rule)');
  assert.equal(byKey.get('q2:quest.age_h'), null, 'a non-numeric age is a null reading');
  assert.equal(byKey.has('q3:quest.age_h'), false, 'finished quests are not open readings');
});

test('inputs are never mutated', () => {
  const snapBefore = structuredClone(snap);
  const readings = readingsFromWorld(snap);
  const readingsBefore = structuredClone(readings);
  classifyReadings(readings, DEFAULT_BANDS);
  const tracker = createAlertTracker();
  const out = tracker.applyDelta(readings);
  tracker.breaches();
  assert.deepEqual(structuredClone(snap), snapBefore);
  assert.deepEqual(readings, readingsBefore);
  const breach = tracker.breaches()[0];
  out.classified.find((r) => r.state === 'warn' || r.state === 'critical').band.warnAt = -999;
  assert.equal(tracker.breaches().find((b) => b.id === breach.id).band.warnAt, breach.band.warnAt,
    'mutating a returned classified band cannot rewrite tracker state');
});

test('a missing snapshot is refused, missing collections read as empty', () => {
  assert.throws(() => readingsFromWorld(null), /snapshot/);
  assert.throws(() => readingsFromWorld(42), /snapshot/);
  assert.deepEqual(readingsFromWorld({ at: snap.at, sources: {} }), []);
});

// ---------- 7. phone-review fix (row t_261216074230626ae3): id-less fire records are skipped ----------

test('readingsFromFires skips fire records with no usable id', () => {
  // Regression for the phone-review defect: the old line pushed {id, field: 'fire.size', ...}
  // readings with id:null for an id-less fire, contradicting "records with no usable id are
  // skipped" (the piece's stated rule for machines, units and quests alike).
  assert.deepEqual(readingsFromFires([{ age_s: 7200, size: 9 }]), [], 'a fire with no id yields no readings');
  assert.deepEqual(readingsFromFires([{ id: null, age_s: 7200, size: 9 }, { id: '', size: 1 }]), []);
  assert.deepEqual(readingsFromFires([null, 'nope', {}]), []);
  const kept = readingsFromFires([{ age_s: 5 }, { id: 'meter:x', age_s: 7200, size: 9 }, { id: undefined }]);
  assert.deepEqual(kept.map((r) => [r.id, r.field, r.value]), [
    ['meter:x', 'fire.age_s', 7200],
    ['meter:x', 'fire.size', 9],
  ], 'only the fire with a usable id is read; the rest are skipped, never null-id readings');
});

test('a fire delta with an id-less fire no longer refuses the whole delta', () => {
  // The reported consequence: the two id:null readings made tracker.applyDelta refuse the WHOLE
  // delta with 'needs an id', so one unnamed fire silenced every real reading beside it.
  const tracker = createAlertTracker();
  const out = tracker.applyDelta(readingsFromFires([{ age_s: 7200, size: 9 }, { id: 'meter:x', age_s: 7200, size: 9 }]));
  assert.deepEqual(out.classified.map((r) => [r.id, r.field, r.state]), [
    ['meter:x', 'fire.age_s', 'warn'],
    ['meter:x', 'fire.size', 'critical'],
  ]);
  assert.deepEqual(out.crossings.map((c) => c.kind), ['enter-warn', 'enter-critical']);
  assert.deepEqual(tracker.counts(), { total: 2, ok: 0, warn: 1, critical: 1, noReader: 0 });
  // readingsFromWorld with caller-supplied fire states skips the id-less ones the same way
  const supplied = readingsFromWorld(snap, { fires: [{ age_s: 7200, size: 9 }, { id: 'meter:card_parity', age_s: 3600, size: 8 }] });
  const fireReadings = supplied.filter((r) => r.field.startsWith('fire.'));
  assert.deepEqual(fireReadings.map((r) => [r.id, r.field, r.value]), [
    ['meter:card_parity', 'fire.age_s', 3600],
    ['meter:card_parity', 'fire.size', 8],
  ]);
});
