// The inventory-r9 piece (world_lab/pieces/inventory-r9): the R9 MODELS AND KEYS inventory panel.
// panelData(snapshot, regionId) -> {region, readings, fires, moves}; renderText(panel) -> plain text.
// Real snapshot at module top, the repo's test convention (test/contract.test.mjs, test/fires.test.mjs).
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { COLLECTIONS, REGIONS, REGION_IDS, firesFrom } from '../src/feed/contract.js';
import { panelData, renderText } from '../pieces/inventory-r9/inventory-r9.mjs';

const snap = JSON.parse(readFileSync(new URL('../data/snapshot/world.json', import.meta.url), 'utf8'));

// The names of one region's entities, cross-checked straight off the snapshot in contract order.
function expectedNames(snapshot, regionId) {
  const out = [];
  for (const coll of COLLECTIONS) {
    for (const rec of snapshot[coll] ?? []) if (rec.region === regionId) out.push(rec.id);
  }
  return out;
}

// Which collection a reading name came from, per the snapshot (ids are unique across collections here).
function collOf(name) {
  for (const coll of COLLECTIONS) if (snap[coll].some((r) => r.id === name)) return coll;
  return null;
}

// A small synthetic snapshot: one R9 entity per collection plus foreign-region noise, with sources.
function synth({ sources, regions } = {}) {
  return {
    schema: 'b4l-world/1',
    at: '2026-12-15T19:34:26Z',
    sources: sources ?? {
      units: { name: 'agent table', at: '2026-12-15T10:00:00Z' },
      jobs: { name: 'job table', at: '2026-12-15T11:00:00Z' },
      meters: { name: 'vitals', at: '2026-12-15T12:00:00Z' },
      machines: { name: 'machines feed', at: '2026-12-15T13:00:00Z' },
      quests: { name: 'board (open rows)', at: '2026-12-15T14:00:00Z' },
    },
    ...(regions === undefined ? {} : { regions }),
    units: [
      { id: 'seat_x', region: 'R9', kind: 'free_seat', model: 'some-model-1', alive: 'working' },
      { id: 'seat_y', region: 'R9', kind: 'phone_seat', model: '', alive: 'waiting' },
      { id: 'seat_other', region: 'R4', kind: 'free_seat', model: 'other-model', alive: 'working' },
    ],
    jobs: [
      { id: 'job_on', region: 'R9', owner: 'engine', every_s: 60, enabled: true },
      { id: 'job_off', region: 'R9', owner: 'engine', every_s: 3600, enabled: false },
      { id: 'job_other', region: 'R1', owner: 'engine', every_s: 60, enabled: true },
    ],
    meters: [
      { id: 'meter_x', region: 'R9', value: 42, level: 'GREEN', target: 't', why: 'w' },
      { id: 'meter_hot', region: 'R9', value: 7, level: 'RED', target: 't', why: 'hot' },
      { id: 'meter_other', region: 'R1', value: 1, level: 'RED', target: 't', why: 'hot' },
    ],
    machines: [
      { id: 'mach_x', region: 'R9', kind: 'server', state: 'ok' },
      { id: 'mach_other', region: 'R7', kind: 'laptop', state: 'ok' },
    ],
    quests: [
      { id: 'q_open', region: 'R9', title: 'open one', status: 'todo', lane: 'free', assignee: '', difficulty: 1, age_h: 1 },
      { id: 'q_blocked', region: 'R9', title: 'stuck one', status: 'blocked', lane: 'free', assignee: '', difficulty: 1, age_h: 2 },
      { id: 'q_other', region: 'R8', title: 'elsewhere', status: 'blocked', lane: 'free', assignee: '', difficulty: 1, age_h: 3 },
    ],
  };
}
const byName = (panel) => new Map(panel.readings.map((r) => [r.name, r]));

test('panelData lists every R9 entity in the snapshot and none from other regions', () => {
  const panel = panelData(snap, 'R9');
  assert.deepEqual(Object.keys(panel), ['region', 'readings', 'fires', 'moves']);
  assert.deepEqual(panel.region, { id: 'R9', key: 'models', name: 'Models and keys (names only)' });
  // Counts cross-checked against the snapshot itself, in contract collection order.
  assert.deepEqual(panel.readings.map((r) => r.name), expectedNames(snap, 'R9'));
  assert.equal(panel.readings.length, 8, 'the 12-15 cut carries 8 R9 entities: 5 jobs, 1 meter, 2 quests');
  const counts = {};
  for (const coll of COLLECTIONS) counts[coll] = snap[coll].filter((r) => r.region === 'R9').length;
  assert.deepEqual(counts, { units: 0, jobs: 5, meters: 1, machines: 0, quests: 2 });
  for (const r of panel.readings) {
    assert.ok(collOf(r.name), r.name);
    assert.equal(snap[collOf(r.name)].find((x) => x.id === r.name).region, 'R9', r.name);
  }
});

test('every reading carries source and at from snapshot.sources', () => {
  const panel = panelData(snap, 'R9');
  for (const r of panel.readings) {
    const src = snap.sources[collOf(r.name)];
    assert.equal(r.source, src.name, r.name);
    assert.equal(r.at, src.at === '' ? 'missing-source' : src.at, r.name);
  }
  const readings = byName(panel);
  assert.deepEqual(
    { source: readings.get('model_rows').source, at: readings.get('model_rows').at },
    { source: 'vitals', at: '2026-12-15T18:43:52Z' },
  );
  assert.equal(readings.get('t_261215093326069a56').source, 'board (open rows)');
  assert.equal(readings.get('t_261215093326069a56').at, snap.at);
});

test('a collection with no source yields readings flagged missing-source, never a made-up one', () => {
  // The real snapshot's jobs feed names a source but no read time (at is "").
  const realJobs = panelData(snap, 'R9').readings.filter((r) => collOf(r.name) === 'jobs');
  assert.equal(realJobs.length, 5);
  for (const r of realJobs) {
    assert.equal(r.source, 'job table', r.name);
    assert.equal(r.at, 'missing-source', r.name);
  }
  // Synthetic: collections stripped of their source entry, name, or read time, one at a time.
  const stripped = synth({
    sources: {
      units: { name: 'agent table', at: '' },
      // jobs: no entry at all
      meters: { at: '2026-12-15T12:00:00Z' },
      machines: {},
      quests: { name: 'board (open rows)', at: '2026-12-15T14:00:00Z' },
    },
  });
  const readings = byName(panelData(stripped, 'R9'));
  assert.deepEqual(
    { source: readings.get('job_on').source, at: readings.get('job_on').at },
    { source: 'missing-source', at: 'missing-source' },
  );
  assert.deepEqual(
    { source: readings.get('meter_x').source, at: readings.get('meter_x').at },
    { source: 'missing-source', at: '2026-12-15T12:00:00Z' },
  );
  assert.deepEqual(
    { source: readings.get('seat_x').source, at: readings.get('seat_x').at },
    { source: 'agent table', at: 'missing-source' },
  );
  assert.deepEqual(
    { source: readings.get('mach_x').source, at: readings.get('mach_x').at },
    { source: 'missing-source', at: 'missing-source' },
  );
  assert.equal(readings.get('q_open').at, '2026-12-15T14:00:00Z', 'a sourced collection is untouched');
  // And with snapshot.sources absent entirely, nothing is invented for any reading.
  const noSources = synth({});
  delete noSources.sources;
  for (const r of panelData(noSources, 'R9').readings) {
    assert.equal(r.source, 'missing-source', r.name);
    assert.equal(r.at, 'missing-source', r.name);
  }
});

test('fires are exactly the region fires from firesFrom(snapshot)', () => {
  const panel = panelData(snap, 'R9');
  assert.deepEqual(panel.fires, firesFrom(snap).filter((f) => f.region === 'R9'));
  const s = synth({});
  const sp = panelData(s, 'R9');
  assert.deepEqual(sp.fires, firesFrom(s).filter((f) => f.region === 'R9'));
  assert.deepEqual(sp.fires.map((f) => f.id), ['meter:meter_hot', 'quest:q_blocked']);
  assert.ok(sp.fires.every((f) => f.region === 'R9'));
});

test('a machine not ok reads in its own region but its fire lands in the R7 panel', () => {
  // firesFrom hardcodes a machine fire's region to R7 (contract.js:112); the panel inherits that rule
  // for fires while the machine's own reading stays in its record's region (README CONTRACT ASK 3).
  const s = synth({});
  s.machines = [{ id: 'mach_bad', region: 'R9', kind: 'server', state: 'down' }];
  const r9 = panelData(s, 'R9');
  assert.deepEqual(byName(r9).get('mach_bad'), {
    name: 'mach_bad', value: 'down', source: 'machines feed', at: '2026-12-15T13:00:00Z',
  });
  assert.ok(!r9.fires.some((f) => f.id === 'machine:mach_bad'));
  assert.deepEqual(
    panelData(s, 'R7').fires.filter((f) => f.id === 'machine:mach_bad').map((f) => f.region),
    ['R7'],
  );
});

test('a meter with no value reads null, never an invented number', () => {
  const s = synth({});
  s.meters = [{ id: 'meter_null', region: 'R9', value: null, level: 'GREEN', target: 't', why: 'w' }];
  const panel = panelData(s, 'R9');
  assert.equal(byName(panel).get('meter_null').value, null);
  assert.ok(renderText(panel).split('\n').includes('meter_null = null [vitals @ 2026-12-15T12:00:00Z]'));
});

test('moves are strings only and nothing is executed', () => {
  for (const id of REGION_IDS) {
    const panel = panelData(snap, id);
    assert.ok(Array.isArray(panel.moves), id);
    for (const m of panel.moves) assert.equal(typeof m, 'string', `${id}: ${String(m)}`);
  }
  // No move list exists in this repo's contract yet (plan section 2 lives on the hub; see the piece
  // README's CONTRACT ASK), so the data-only list is empty here — never invented names.
  assert.deepEqual(panelData(snap, 'R9').moves, []);
});

test('every reading carries exactly the four fields name, value, source, at', () => {
  for (const r of panelData(snap, 'R9').readings) {
    assert.deepEqual(Object.keys(r), ['name', 'value', 'source', 'at'], r.name);
    assert.equal(typeof r.name, 'string');
    assert.ok(r.name.length > 0);
    assert.equal(typeof r.source, 'string', r.name);
    assert.equal(typeof r.at, 'string', r.name);
    assert.ok(['string', 'number', 'object'].includes(typeof r.value), r.name);
  }
});

test('each reading value is its record headline field (a model name for a unit)', () => {
  const readings = byName(panelData(synth({}), 'R9'));
  assert.equal(readings.get('seat_x').value, 'some-model-1', 'a unit shows its model name, nothing else');
  assert.equal(readings.get('seat_y').value, 'waiting', 'a unit with no model name falls back to its alive state');
  assert.equal(readings.get('job_on').value, 'enabled');
  assert.equal(readings.get('job_off').value, 'disabled');
  assert.equal(readings.get('meter_x').value, 42);
  assert.equal(readings.get('mach_x').value, 'ok');
  assert.equal(readings.get('q_open').value, 'todo');
  // On the real snapshot the R9 meter reading is its numeric value.
  assert.equal(byName(panelData(snap, 'R9')).get('model_rows').value, 0);
});

test('renderText emits one line per reading in the "<name> = <value> [<source> @ <at>]" shape', () => {
  const panel = panelData(snap, 'R9');
  const text = renderText(panel);
  const lines = text.split('\n');
  assert.equal(lines.length, panel.readings.length);
  for (let i = 0; i < lines.length; i += 1) {
    const r = panel.readings[i];
    assert.equal(lines[i], `${r.name} = ${r.value} [${r.source} @ ${r.at}]`);
    assert.match(lines[i], /^.+ = .+ \[.+ @ .+\]$/);
  }
  assert.ok(lines.includes('model_rows = 0 [vitals @ 2026-12-15T18:43:52Z]'));
  assert.ok(lines.includes('rate_count = disabled [job table @ missing-source]'));
  assert.equal(renderText({ readings: [{ name: 'a', value: 1, source: 's', at: 't' }] }), 'a = 1 [s @ t]');
  assert.equal(renderText({ readings: [] }), '');
  assert.equal(renderText({}), '');
  assert.equal(renderText(null), '');
});

test('panelData builds a panel for every region and defaults to R9', () => {
  assert.deepEqual(panelData(snap), panelData(snap, 'R9'));
  let total = 0;
  for (const id of REGION_IDS) {
    const panel = panelData(snap, id);
    assert.equal(panel.region.id, id);
    assert.deepEqual(panel.readings.map((r) => r.name), expectedNames(snap, id), id);
    assert.deepEqual(panel.fires, firesFrom(snap).filter((f) => f.region === id), id);
    total += panel.readings.length;
  }
  assert.equal(total, COLLECTIONS.reduce((a, c) => a + snap[c].length, 0), 'the ten panels partition the snapshot');
  assert.deepEqual(panelData(snap, 'R99'), { region: null, readings: [], fires: [], moves: [] });
});

test('the region object is the snapshot own region, falling back to the contract', () => {
  const custom = synth({ regions: [{ id: 'R9', key: 'models', name: 'Custom snapshot name' }] });
  assert.equal(panelData(custom, 'R9').region.name, 'Custom snapshot name');
  const bare = synth({}); // no regions list of its own
  assert.deepEqual(panelData(bare, 'R9').region, REGIONS.find((r) => r.id === 'R9'));
});

test('panelData never mutates the snapshot it reads', () => {
  const before = structuredClone(snap);
  const s = synth({});
  const sBefore = structuredClone(s);
  for (const id of REGION_IDS) panelData(snap, id);
  renderText(panelData(snap, 'R9'));
  panelData(s, 'R9');
  assert.deepEqual(snap, before);
  assert.deepEqual(s, sBefore);
});
