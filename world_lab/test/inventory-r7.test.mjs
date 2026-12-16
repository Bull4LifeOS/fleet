// The inventory-r7 piece: one reading per entity of a region, each with its source and at from
// snapshot.sources. The real snapshot is loaded at module top (the repo convention, test/fires.test.mjs);
// expected name sets are computed from the snapshot itself, never copied from the piece.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { REGIONS, REGION_IDS, COLLECTIONS, firesFrom } from '../src/feed/contract.js';
import { panelData, renderText } from '../pieces/inventory-r7/inventory.mjs';

const snap = JSON.parse(readFileSync(new URL('../data/snapshot/world.json', import.meta.url), 'utf8'));

// The primary raw field a reading carries, per collection (README API table), re-derived here from the
// record alone so a drift in the piece shows as a mismatch, not a shared bug.
function expectedValue(coll, rec) {
  if (coll === 'units') return rec.alive;
  if (coll === 'jobs') return rec.enabled;
  if (coll === 'meters') return rec.value;
  if (coll === 'quests') return rec.status;
  return `${rec.state} cpu=${rec.cpu_pct} ram_free_gb=${rec.ram_free_gb} ram_total_gb=${rec.ram_total_gb} disk_free_gb=${rec.disk_free_gb} gpu_pct=${rec.gpu_pct}`;
}

// The provenance rule, re-derived: copy name/at only when both are non-empty strings, else flag.
function expectedProvenance(sources, coll) {
  const e = sources?.[coll];
  const ok = typeof e?.name === 'string' && e.name !== '' && typeof e?.at === 'string' && e.at !== '';
  return { source: ok ? e.name : 'missing-source', at: typeof e?.at === 'string' ? e.at : '' };
}

const expectedNames = (s, regionId) =>
  COLLECTIONS.flatMap((coll) => s[coll].filter((r) => r.region === regionId).map((r) => `${coll}:${r.id}`));

// A synthetic snapshot: all five collections present (firesFrom reads them), sources distinct per collection.
const SRC = {
  units: { name: 'units-src', at: '2026-01-01T00:00:00Z' },
  jobs: { name: 'jobs-src', at: '2026-01-02T00:00:00Z' },
  meters: { name: 'meters-src', at: '2026-01-03T00:00:00Z' },
  machines: { name: 'machines-src', at: '2026-01-04T00:00:00Z' },
  quests: { name: 'quests-src', at: '2026-01-05T00:00:00Z' },
};
const small = (over = {}) => ({
  schema: 'b4l-world/1', at: '2026-01-06T00:00:00Z', sources: structuredClone(SRC),
  units: [], jobs: [], meters: [], machines: [], quests: [], ...over,
});
const machine = (id, region, state = 'GREEN') => ({
  id, region, kind: 'laptop', state, cpu_pct: 1, ram_free_gb: 2, ram_total_gb: 3, disk_free_gb: 4, gpu_pct: 5, why: 'ok',
});

test('R7 panel lists exactly the R7 entities of the snapshot and none from other regions', () => {
  const panel = panelData(snap, 'R7');
  assert.deepEqual(panel.region, { ...REGIONS.find((r) => r.id === 'R7') });
  // Counts cross-checked against the snapshot itself, collection by collection.
  const byColl = {};
  for (const coll of COLLECTIONS) byColl[coll] = snap[coll].filter((r) => r.region === 'R7').length;
  assert.deepEqual(byColl, { units: 0, jobs: 12, meters: 14, machines: 5, quests: 3 });
  assert.equal(panel.readings.length, 34);
  assert.deepEqual(panel.readings.map((r) => r.name), expectedNames(snap, 'R7'));
  // No reading names an entity of another region: every name resolves to an R7 record.
  for (const reading of panel.readings) {
    const [coll, id] = reading.name.split(/:(.*)/s).filter((v) => v !== undefined);
    const rec = snap[coll].find((r) => r.id === id);
    assert.ok(rec, reading.name);
    assert.equal(rec.region, 'R7', reading.name);
  }
});

test('every R7 reading carries its collection source and at from snapshot.sources', () => {
  const panel = panelData(snap, 'R7');
  assert.ok(panel.readings.length > 0);
  for (const reading of panel.readings) {
    assert.deepEqual(Object.keys(reading), ['name', 'value', 'source', 'at'], reading.name);
    const coll = reading.name.slice(0, reading.name.indexOf(':'));
    assert.deepEqual(
      { source: reading.source, at: reading.at },
      expectedProvenance(snap.sources, coll),
      reading.name,
    );
  }
  // The real cut's jobs entry records no read time ("at": ""), so job readings are flagged, never timed by guess.
  const jobs = panel.readings.filter((r) => r.name.startsWith('jobs:'));
  assert.equal(jobs.length, 12);
  for (const r of jobs) assert.deepEqual({ source: r.source, at: r.at }, { source: 'missing-source', at: '' });
  const meters = panel.readings.filter((r) => r.name.startsWith('meters:'));
  for (const r of meters) assert.deepEqual({ source: r.source, at: r.at }, { source: 'vitals', at: '2026-12-15T18:43:52Z' });
});

test('every reading value is the raw primary field of its record', () => {
  const panel = panelData(snap, 'R7');
  for (const reading of panel.readings) {
    const coll = reading.name.slice(0, reading.name.indexOf(':'));
    const id = reading.name.slice(coll.length + 1);
    const rec = snap[coll].find((r) => r.id === id);
    assert.deepEqual(reading.value, expectedValue(coll, rec), reading.name);
  }
  // Machines carry RAM/disk/CPU/GPU raw (null where the snapshot carries none), in this fixed field order.
  const laptop = panel.readings.find((r) => r.name === 'machines:laptop');
  assert.equal(laptop.value, 'GREEN cpu=86.7 ram_free_gb=9.2 ram_total_gb=31.7 disk_free_gb=175.3 gpu_pct=16.4');
  const runners = panel.readings.find((r) => r.name === 'machines:runners_5');
  assert.equal(runners.value, 'GREEN cpu=null ram_free_gb=null ram_total_gb=null disk_free_gb=null gpu_pct=null');
});

test('a collection with no source yields missing-source readings, never an invented time', () => {
  const s = small({
    units: [{ id: 'u1', region: 'R7', alive: 'working' }],
    jobs: [{ id: 'j1', region: 'R7', owner: 'o', every_s: 60, enabled: true }],
    meters: [{ id: 'm1', region: 'R7', value: 7, level: 'GREEN', target: 't', why: 'w' }],
    machines: [machine('mc1', 'R7')],
    quests: [{ id: 'q1', region: 'R7', title: 't', status: 'todo' }],
  });
  delete s.sources.meters; // no entry at all
  s.sources.units = { name: '', at: '2026-02-01T00:00:00Z' }; // at recorded, name missing
  s.sources.jobs = { name: 'jobs-src', at: '' }; // name recorded, no read time (the real cut's jobs case)
  const byName = Object.fromEntries(panelData(s, 'R7').readings.map((r) => [r.name, r]));
  assert.deepEqual({ source: byName['meters:m1'].source, at: byName['meters:m1'].at },
    { source: 'missing-source', at: '' });
  assert.deepEqual({ source: byName['units:u1'].source, at: byName['units:u1'].at },
    { source: 'missing-source', at: '2026-02-01T00:00:00Z' }, 'a recorded at is copied, never replaced by a guess');
  assert.deepEqual({ source: byName['jobs:j1'].source, at: byName['jobs:j1'].at },
    { source: 'missing-source', at: '' });
  assert.deepEqual({ source: byName['machines:mc1'].source, at: byName['machines:mc1'].at },
    { source: 'machines-src', at: '2026-01-04T00:00:00Z' }, 'a complete source passes through untouched');
  assert.deepEqual({ source: byName['quests:q1'].source, at: byName['quests:q1'].at },
    { source: 'quests-src', at: '2026-01-05T00:00:00Z' });
  // A non-string name or at is no provenance either: flagged, with only the string at copied through.
  const odd = small({ meters: [{ id: 'm1', region: 'R7', value: 1, level: 'GREEN', target: 't', why: 'w' }] });
  odd.sources.meters = { name: 42, at: '2026-03-01T00:00:00Z' };
  assert.deepEqual(panelData(odd, 'R7').readings,
    [{ name: 'meters:m1', value: 1, source: 'missing-source', at: '2026-03-01T00:00:00Z' }]);
  odd.sources.meters = { name: 'meters-src', at: 42 };
  assert.deepEqual(panelData(odd, 'R7').readings,
    [{ name: 'meters:m1', value: 1, source: 'missing-source', at: '' }]);
  // No sources object at all: every reading is flagged, none is given a made-up time.
  const bare = panelData(small({ meters: [{ id: 'm1', region: 'R7', value: 1, level: 'GREEN', target: 't', why: 'w' }], sources: undefined }), 'R7');
  assert.deepEqual(bare.readings, [{ name: 'meters:m1', value: 1, source: 'missing-source', at: '' }]);
});

test('fires are exactly the reference fires of this region', () => {
  const panel = panelData(snap, 'R7');
  const reference = firesFrom(snap).filter((f) => f.region === 'R7');
  assert.deepEqual(panel.fires, reference);
  assert.deepEqual(panel.fires.map((f) => f.id), ['meter:laptop_load', 'meter:census', 'machine:box', 'machine:phones_4']);
  for (const f of panel.fires) assert.equal(f.region, 'R7');
  // A machine fire is forced to R7 by the reference rule (contract.js:112) even when the record sits elsewhere:
  // the panel inherits that exactly, while the machine's own reading stays in its record's region.
  const s = small({ machines: [machine('far', 'R9', 'RED')] });
  assert.deepEqual(panelData(s, 'R7').fires.map((f) => f.id), ['machine:far']);
  assert.deepEqual(panelData(s, 'R9').fires, []);
  assert.deepEqual(panelData(s, 'R9').readings.map((r) => r.name), ['machines:far']);
});

test('moves are strings only and nothing is executed', () => {
  for (const id of REGION_IDS) {
    const { moves } = panelData(snap, id);
    assert.ok(Array.isArray(moves), id);
    for (const m of moves) assert.equal(typeof m, 'string', `${id}: ${String(m)}`);
  }
  // DECIDED in the piece README: the plan section 2 list is not in this repo, so no names are invented.
  assert.deepEqual(panelData(snap, 'R7').moves, []);
  // A returned moves array is a copy: pushing into it cannot poison the next panel.
  const first = panelData(snap, 'R7');
  first.moves.push('planted');
  assert.deepEqual(panelData(snap, 'R7').moves, []);
});

test('renderText emits one line per reading in the required shape', () => {
  const panel = panelData(snap, 'R7');
  const text = renderText(panel);
  const lines = text.split('\n');
  assert.equal(lines.length, panel.readings.length);
  assert.ok(!text.endsWith('\n'), 'no trailing newline');
  const shape = /^[^ ]+ = .* \[.* @ .*]$/;
  for (let i = 0; i < lines.length; i += 1) {
    const r = panel.readings[i];
    assert.equal(lines[i], `${r.name} = ${r.value} [${r.source} @ ${r.at}]`, r.name);
    assert.match(lines[i], shape, r.name);
  }
  assert.ok(lines.some((l) => l.startsWith('jobs:load_shed = false [missing-source @ ]')), 'jobs flag renders');
  assert.ok(lines.some((l) => l.startsWith('meters:ram_free = 3.5 [vitals @ 2026-12-15T18:43:52Z]')), 'meter line renders');
  assert.equal(renderText({ readings: [] }), '');
});

test('readings keep collection order and snapshot order, other regions excluded', () => {
  const s = small({
    quests: [
      { id: 'q_other', region: 'R1', title: 't', status: 'todo' },
      { id: 'q1', region: 'R7', title: 't', status: 'claimed' },
    ],
    units: [
      { id: 'u_other', region: 'R4', alive: 'stopped' },
      { id: 'u1', region: 'R7', alive: 'working' },
      { id: 'u2', region: 'R7', alive: 'waiting' },
    ],
    meters: [{ id: 'm1', region: 'R7', value: null, level: 'GREEN', target: 't', why: 'w' }],
  });
  const panel = panelData(s, 'R7');
  assert.deepEqual(panel.readings.map((r) => r.name), ['units:u1', 'units:u2', 'meters:m1', 'quests:q1']);
  assert.equal(panel.readings[0].value, 'working');
  assert.equal(panel.readings[2].value, null, 'a null meter value stays null in the data');
  assert.ok(renderText(panel).includes('meters:m1 = null [meters-src @ 2026-01-03T00:00:00Z]'));
});

test('panels for all ten regions partition the snapshot', () => {
  let total = 0;
  const seen = new Set();
  for (const id of REGION_IDS) {
    const panel = panelData(snap, id);
    assert.equal(panel.region.id, id);
    assert.deepEqual(panel.readings.map((r) => r.name), expectedNames(snap, id), id);
    assert.deepEqual(panel.fires, firesFrom(snap).filter((f) => f.region === id), id);
    for (const r of panel.readings) {
      assert.ok(!seen.has(r.name), `duplicate reading ${r.name}`);
      seen.add(r.name);
    }
    total += panel.readings.length;
  }
  const entities = COLLECTIONS.reduce((n, coll) => n + snap[coll].length, 0);
  assert.equal(total, entities);
  assert.equal(entities, 497);
});

test('an unknown region is refused, never invented', () => {
  assert.throws(() => panelData(snap, 'R99'), /unknown region R99/);
  assert.throws(() => panelData(snap, ''), /unknown region/);
  assert.throws(() => panelData(snap, undefined), /unknown region/);
});

test('panelData and renderText never mutate the snapshot and return fresh objects', () => {
  const before = structuredClone(snap);
  const a = panelData(snap, 'R7');
  renderText(a);
  panelData(snap, 'R4');
  assert.deepEqual(snap, before);
  const b = panelData(snap, 'R7');
  assert.deepEqual(a, b);
  assert.notEqual(a, b);
  assert.notEqual(a.region, b.region);
  assert.notEqual(a.readings, b.readings);
  assert.notEqual(a.readings[0], b.readings[0]);
  assert.notEqual(a.fires, b.fires);
  a.readings[0].source = 'planted';
  a.region.name = 'planted';
  assert.notEqual(panelData(snap, 'R7').readings[0].source, 'planted');
  assert.equal(panelData(snap, 'R7').region.name, 'The machines');
});
