// The inventory-r10 piece (world_lab/pieces/inventory-r10): the R10 HQ - ENGINE ITSELF inventory panel.
// panelData(snapshot, regionId) -> {region, readings, fires, moves}; renderText(panel) -> plain text.
// Real snapshot at module top, the repo's test convention (test/contract.test.mjs, test/fires.test.mjs).
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { COLLECTIONS, REGIONS, REGION_IDS, firesFrom } from '../src/feed/contract.js';
import { MISSING_NAME, MISSING_SOURCE, panelData, renderText } from '../pieces/inventory-r10/inventory-r10.mjs';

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

// A small synthetic snapshot: one R10 entity per collection plus foreign-region noise, with sources.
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
      { id: 'engine', region: 'R10', kind: 'lead', model: 'some-model-1', alive: 'working' },
      { id: 'unit_stopped', region: 'R10', kind: 'lead', model: 'other-model', alive: 'stopped' },
      { id: 'unit_other', region: 'R1', kind: 'lead', model: 'other-model', alive: 'working' },
    ],
    jobs: [
      { id: 'job_on', region: 'R10', owner: 'engine', every_s: 60, enabled: true },
      { id: 'job_off', region: 'R10', owner: 'engine', every_s: 3600, enabled: false },
      { id: 'job_other', region: 'R1', owner: 'engine', every_s: 60, enabled: true },
    ],
    meters: [
      { id: 'meter_x', region: 'R10', value: 42, level: 'GREEN', target: 't', why: 'w' },
      { id: 'meter_hot', region: 'R10', value: 7, level: 'RED', target: 't', why: 'hot' },
      { id: 'meter_other', region: 'R1', value: 1, level: 'RED', target: 't', why: 'hot' },
    ],
    machines: [
      { id: 'mach_x', region: 'R10', kind: 'server', state: 'ok' },
      { id: 'mach_other', region: 'R7', kind: 'laptop', state: 'ok' },
    ],
    quests: [
      { id: 'q_open', region: 'R10', title: 'open one', status: 'todo', lane: 'free', assignee: '', difficulty: 1, age_h: 1 },
      { id: 'q_blocked', region: 'R10', title: 'stuck one', status: 'blocked', lane: 'free', assignee: '', difficulty: 1, age_h: 2 },
      { id: 'q_other', region: 'R8', title: 'elsewhere', status: 'blocked', lane: 'free', assignee: '', difficulty: 1, age_h: 3 },
    ],
  };
}
const byName = (panel) => new Map(panel.readings.map((r) => [r.name, r]));

test('panelData lists every R10 entity in the snapshot and none from other regions', () => {
  const panel = panelData(snap, 'R10');
  assert.deepEqual(Object.keys(panel), ['region', 'readings', 'fires', 'moves']);
  assert.deepEqual(panel.region, { id: 'R10', key: 'hq', name: 'HQ: engine itself' });
  // Counts cross-checked against the snapshot itself, in contract collection order.
  assert.deepEqual(panel.readings.map((r) => r.name), expectedNames(snap, 'R10'));
  assert.equal(panel.readings.length, 7, 'the 12-15 cut carries 7 R10 entities: 1 unit, 3 jobs, 3 meters');
  const counts = {};
  for (const coll of COLLECTIONS) counts[coll] = snap[coll].filter((r) => r.region === 'R10').length;
  assert.deepEqual(counts, { units: 1, jobs: 3, meters: 3, machines: 0, quests: 0 });
  for (const r of panel.readings) {
    assert.ok(collOf(r.name), r.name);
    assert.equal(snap[collOf(r.name)].find((x) => x.id === r.name).region, 'R10', r.name);
  }
});

test('every reading carries source and at from snapshot.sources', () => {
  const panel = panelData(snap, 'R10');
  for (const r of panel.readings) {
    const src = snap.sources[collOf(r.name)];
    assert.equal(r.source, src.name, r.name);
    assert.equal(r.at, src.at === '' ? MISSING_SOURCE : src.at, r.name);
  }
  assert.equal(MISSING_SOURCE, 'missing-source');
  const readings = byName(panel);
  assert.deepEqual(
    { source: readings.get('engine').source, at: readings.get('engine').at },
    { source: 'agent table', at: '2026-12-15T19:31:27Z' },
  );
  assert.deepEqual(
    { source: readings.get('memory_use').source, at: readings.get('memory_use').at },
    { source: 'vitals', at: '2026-12-15T18:43:52Z' },
  );
});

test('a collection with no source yields readings flagged missing-source, never a made-up one', () => {
  // The real snapshot's jobs feed names a source but no read time (at is "").
  const realJobs = panelData(snap, 'R10').readings.filter((r) => collOf(r.name) === 'jobs');
  assert.equal(realJobs.length, 3);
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
  const readings = byName(panelData(stripped, 'R10'));
  assert.deepEqual(
    { source: readings.get('job_on').source, at: readings.get('job_on').at },
    { source: 'missing-source', at: 'missing-source' },
  );
  assert.deepEqual(
    { source: readings.get('meter_x').source, at: readings.get('meter_x').at },
    { source: 'missing-source', at: '2026-12-15T12:00:00Z' },
  );
  assert.deepEqual(
    { source: readings.get('engine').source, at: readings.get('engine').at },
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
  for (const r of panelData(noSources, 'R10').readings) {
    assert.equal(r.source, 'missing-source', r.name);
    assert.equal(r.at, 'missing-source', r.name);
  }
});

test('fires are exactly the region fires from firesFrom(snapshot)', () => {
  const panel = panelData(snap, 'R10');
  assert.deepEqual(panel.fires, firesFrom(snap).filter((f) => f.region === 'R10'));
  assert.deepEqual(panel.fires.map((f) => f.id), ['meter:memory_use', 'meter:memory_health']);
  const s = synth({});
  const sp = panelData(s, 'R10');
  assert.deepEqual(sp.fires, firesFrom(s).filter((f) => f.region === 'R10'));
  assert.deepEqual(sp.fires.map((f) => f.id), ['meter:meter_hot', 'unit:unit_stopped', 'quest:q_blocked']);
  assert.ok(sp.fires.every((f) => f.region === 'R10'));
});

test('a machine not ok reads in its own region but its fire lands in the R7 panel', () => {
  // firesFrom hardcodes a machine fire's region to R7 (contract.js:112); the panel inherits that rule
  // for fires while the machine's own reading stays in its record's region (README CONTRACT ASK 3).
  const s = synth({});
  s.machines = [{ id: 'mach_bad', region: 'R10', kind: 'server', state: 'down' }];
  const r10 = panelData(s, 'R10');
  assert.deepEqual(byName(r10).get('mach_bad'), {
    name: 'mach_bad', value: 'down', source: 'machines feed', at: '2026-12-15T13:00:00Z',
  });
  assert.ok(!r10.fires.some((f) => f.id === 'machine:mach_bad'));
  assert.deepEqual(
    panelData(s, 'R7').fires.filter((f) => f.id === 'machine:mach_bad').map((f) => f.region),
    ['R7'],
  );
});

test('a meter with no value reads null, never an invented number', () => {
  const s = synth({});
  s.meters = [{ id: 'meter_null', region: 'R10', value: null, level: 'GREEN', target: 't', why: 'w' }];
  const panel = panelData(s, 'R10');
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
  assert.deepEqual(panelData(snap, 'R10').moves, []);
  // The returned list is a copy: mutating it cannot plant a move in the panel.
  const first = panelData(snap, 'R10');
  first.moves.push('planted_move');
  assert.deepEqual(panelData(snap, 'R10').moves, []);
});

test('every reading carries exactly the four fields name, value, source, at', () => {
  for (const r of panelData(snap, 'R10').readings) {
    assert.deepEqual(Object.keys(r), ['name', 'value', 'source', 'at'], r.name);
    assert.equal(typeof r.name, 'string');
    assert.ok(r.name.length > 0);
    assert.equal(typeof r.source, 'string', r.name);
    assert.equal(typeof r.at, 'string', r.name);
    assert.ok(['string', 'number', 'boolean', 'object'].includes(typeof r.value), r.name);
  }
});

// A region-matching record whose id the snapshot does not carry: the reading still reads a string name
// (the {name: string} shape the test above pins), flagged MISSING_NAME so the hole stays visible next to
// the value — never undefined, null or an invented name (phone-review defect, row t_261216081234767eb8).
test('a region-matching record with no id reads a flagged string name, never undefined', () => {
  const s = synth({});
  s.meters = [
    { region: 'R10', value: 5, level: 'GREEN', target: 't', why: 'w' }, // no id key at all
    { id: null, region: 'R10', value: 6, level: 'GREEN', target: 't', why: 'w' },
    { id: '', region: 'R10', value: 8, level: 'GREEN', target: 't', why: 'w' },
    { id: 'meter_ok', region: 'R10', value: 9, level: 'GREEN', target: 't', why: 'w' },
  ];
  const panel = panelData(s, 'R10');
  for (const r of panel.readings) {
    assert.deepEqual(Object.keys(r), ['name', 'value', 'source', 'at'], String(r.name));
    assert.equal(typeof r.name, 'string', String(r.name));
    assert.ok(r.name.length > 0, String(r.name));
  }
  // The three id-less records read the one visible flag; their raw headline values are untouched.
  const flagged = panel.readings.filter((r) => r.name === MISSING_NAME);
  assert.deepEqual(flagged.map((r) => r.value), [5, 6, 8]);
  // A usable id passes through verbatim, and the flag reads in the plain-text rendering.
  assert.equal(byName(panel).get('meter_ok').value, 9);
  assert.match(renderText(panel), /^missing-name = 5 \[vitals @ 2026-12-15T12:00:00Z\]$/m);
});

// The same shape rule for a non-string id: a number or an object id reads the same flag, never a
// non-string name.
test('a non-string record id reads the flagged string name, never a number', () => {
  const s = synth({});
  s.jobs = [
    { id: 42, region: 'R10', owner: 'engine', every_s: 60, enabled: true },
    { id: { kind: 'job' }, region: 'R10', owner: 'engine', every_s: 60, enabled: true },
    { id: 'job_ok', region: 'R10', owner: 'engine', every_s: 60, enabled: true },
  ];
  const panel = panelData(s, 'R10');
  // Every reading keeps the string-name shape; the three jobs (the only boolean-valued readings here)
  // read the flag for the unusable ids and the verbatim id for the usable one.
  for (const r of panel.readings) assert.equal(typeof r.name, 'string', String(r.name));
  const jobs = panel.readings.filter((r) => typeof r.value === 'boolean');
  assert.deepEqual(jobs.map((r) => r.name), [MISSING_NAME, MISSING_NAME, 'job_ok']);
  assert.equal(jobs[0].value, true);
});

test('each reading value is its record raw headline field', () => {
  const readings = byName(panelData(synth({}), 'R10'));
  assert.equal(readings.get('engine').value, 'working', 'a unit shows its alive state, copied raw');
  assert.equal(readings.get('unit_stopped').value, 'stopped');
  assert.equal(readings.get('job_on').value, true, 'a job shows its enabled boolean, copied raw');
  assert.equal(readings.get('job_off').value, false);
  assert.equal(readings.get('meter_x').value, 42);
  assert.equal(readings.get('mach_x').value, 'ok');
  assert.equal(readings.get('q_open').value, 'todo');
  // On the real snapshot the R10 readings are their raw headline fields.
  const real = byName(panelData(snap, 'R10'));
  assert.equal(real.get('engine').value, 'working');
  assert.equal(real.get('superleader').value, true);
  assert.equal(real.get('memory_lint_feed').value, false);
  assert.equal(real.get('memory_use').value, 71);
  assert.equal(real.get('memory_health').value, 308);
  assert.equal(real.get('retro_age').value, 1.7);
});

test('renderText emits one line per reading in the "<name> = <value> [<source> @ <at>]" shape', () => {
  const panel = panelData(snap, 'R10');
  const text = renderText(panel);
  const lines = text.split('\n');
  assert.equal(lines.length, panel.readings.length);
  for (let i = 0; i < lines.length; i += 1) {
    const r = panel.readings[i];
    assert.equal(lines[i], `${r.name} = ${r.value} [${r.source} @ ${r.at}]`);
    assert.match(lines[i], /^.+ = .+ \[.+ @ .+\]$/);
  }
  assert.deepEqual(lines, [
    'engine = working [agent table @ 2026-12-15T19:31:27Z]',
    'superleader = true [job table @ missing-source]',
    'sl_measures = true [job table @ missing-source]',
    'memory_lint_feed = false [job table @ missing-source]',
    'memory_use = 71 [vitals @ 2026-12-15T18:43:52Z]',
    'memory_health = 308 [vitals @ 2026-12-15T18:43:52Z]',
    'retro_age = 1.7 [vitals @ 2026-12-15T18:43:52Z]',
  ]);
  assert.equal(renderText({ readings: [{ name: 'a', value: 1, source: 's', at: 't' }] }), 'a = 1 [s @ t]');
  assert.equal(renderText({ readings: [] }), '');
  assert.equal(renderText({}), '');
  assert.equal(renderText(null), '');
});

test('panelData builds a panel for every region and defaults to R10', () => {
  assert.deepEqual(panelData(snap), panelData(snap, 'R10'));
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
  const custom = synth({ regions: [{ id: 'R10', key: 'hq', name: 'Custom snapshot name' }] });
  assert.equal(panelData(custom, 'R10').region.name, 'Custom snapshot name');
  const bare = synth({}); // no regions list of its own
  assert.deepEqual(panelData(bare, 'R10').region, REGIONS.find((r) => r.id === 'R10'));
});

test('panelData never mutates the snapshot it reads', () => {
  const before = structuredClone(snap);
  const s = synth({});
  const sBefore = structuredClone(s);
  for (const id of REGION_IDS) panelData(snap, id);
  renderText(panelData(snap, 'R10'));
  panelData(s, 'R10');
  assert.deepEqual(snap, before);
  assert.deepEqual(s, sBefore);
});
