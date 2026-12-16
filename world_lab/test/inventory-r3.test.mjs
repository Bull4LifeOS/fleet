// The inventory-r3 piece (world_lab/pieces/inventory-r3): the R3 THE SUITE AND THE SITE panel — every
// reading of the region with its source and age, as data only. Real snapshot at module top, the repo's
// test convention (test/contract.test.mjs); counts are cross-checked against the snapshot itself.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { COLLECTIONS, REGION_IDS, REGIONS, firesFrom } from '../src/feed/contract.js';
import { MISSING_SOURCE, REGION_MOVES, panelData, renderText } from '../pieces/inventory-r3/panel.mjs';

const snap = JSON.parse(readFileSync(new URL('../data/snapshot/world.json', import.meta.url), 'utf8'));

// The headline field each collection's reading carries (the piece's documented mapping).
const HEADLINE = { units: 'alive', jobs: 'enabled', meters: 'value', machines: 'state', quests: 'status' };

// Every entity of a region in the snapshot, with the collection that fed it.
function entitiesOf(snapshot, regionId) {
  const out = [];
  for (const coll of COLLECTIONS) {
    for (const rec of snapshot[coll] ?? []) {
      if (rec.region === regionId) out.push({ coll, rec });
    }
  }
  return out;
}

// A small synthetic snapshot: only the fields the panel reads.
function small(overrides = {}) {
  return {
    schema: 'b4l-world/1',
    at: '2026-12-15T19:34:26Z',
    regions: REGIONS.map((r) => ({ ...r })),
    sources: {
      units: { name: 'agent table', at: '2026-12-15T19:31:27Z' },
      jobs: { name: 'job table', at: '2026-12-15T19:00:00Z' },
      meters: { name: 'vitals', at: '2026-12-15T18:43:52Z' },
      machines: { name: 'machines feed', at: '2026-12-10T22:09:52Z' },
      quests: { name: 'board (open rows)', at: '2026-12-15T19:34:26Z' },
    },
    units: [], jobs: [], meters: [], machines: [], quests: [],
    ...overrides,
  };
}

test('the R3 panel lists every R3 entity of the snapshot and none from other regions', () => {
  const panel = panelData(snap, 'R3');
  const expected = entitiesOf(snap, 'R3');
  // Cross-checked counts: 2 units + 79 jobs + 4 meters + 0 machines + 1 quest = 86.
  assert.equal(expected.length, 86);
  assert.equal(panel.readings.length, expected.length);
  assert.deepEqual(panel.readings.map((r) => r.name), expected.map((e) => e.rec.id));
  // No id repeats across collections within R3, so each R3 name appears exactly once...
  for (const name of new Set(expected.map((e) => e.rec.id))) {
    assert.equal(panel.readings.filter((r) => r.name === name).length, 1, name);
  }
  // ...and no reading is present only because another region owns that id.
  const r3Names = new Set(expected.map((e) => e.rec.id));
  for (const coll of COLLECTIONS) {
    for (const rec of snap[coll].filter((r) => r.region !== 'R3')) {
      if (!r3Names.has(rec.id)) {
        assert.ok(!panel.readings.some((r) => r.name === rec.id), `${coll}/${rec.id} leaked into R3`);
      }
    }
  }
});

test('the panel counts cross-check for every region, not only R3', () => {
  for (const regionId of REGION_IDS) {
    const panel = panelData(snap, regionId);
    assert.equal(panel.region.id, regionId);
    assert.equal(panel.readings.length, entitiesOf(snap, regionId).length, regionId);
    assert.deepEqual(panel.readings.map((r) => r.name), entitiesOf(snap, regionId).map((e) => e.rec.id), regionId);
  }
});

test('the region is a copy of the canonical region record', () => {
  const panel = panelData(snap, 'R3');
  assert.deepEqual(panel.region, { id: 'R3', key: 'suite', name: 'The Suite and the site' });
  panel.region.name = 'changed by caller';
  assert.equal(panelData(snap, 'R3').region.name, 'The Suite and the site');
  assert.equal(snap.regions.find((r) => r.id === 'R3').name, 'The Suite and the site');
});

test('every reading is exactly {name, value, source, at} copied from its record and its source', () => {
  const panel = panelData(snap, 'R3');
  // No id repeats within R3 across collections (measured on the real snapshot).
  const byKey = new Map(entitiesOf(snap, 'R3').map((e) => [`${e.coll}/${e.rec.id}`, e]));
  assert.equal(byKey.size, 86);
  const seen = new Set();
  for (const coll of COLLECTIONS) {
    for (const rec of snap[coll].filter((r) => r.region === 'R3')) seen.add(`${coll}/${rec.id}`);
  }
  assert.equal(seen.size, 86);
  let i = 0;
  for (const { coll, rec } of entitiesOf(snap, 'R3')) {
    const r = panel.readings[i];
    i += 1;
    assert.deepEqual(Object.keys(r), ['name', 'value', 'source', 'at'], `${coll}/${rec.id}`);
    assert.equal(r.name, rec.id, `${coll}/${rec.id} name`);
    assert.deepEqual(r.value, rec[HEADLINE[coll]], `${coll}/${rec.id} headline value`);
    assert.equal(r.source, snap.sources[coll].name, `${coll}/${rec.id} source`);
    assert.equal(r.at, snap.sources[coll].at, `${coll}/${rec.id} at`);
  }
});

test('the R3 readings carry the snapshot values (site working, site2 stopped, broadcast null)', () => {
  const panel = panelData(snap, 'R3');
  const byName = new Map(panel.readings.map((r) => [r.name, r]));
  assert.equal(byName.get('site').value, 'working');
  assert.equal(byName.get('site2').value, 'stopped');
  assert.equal(byName.get('broadcast').value, null);
  assert.equal(byName.get('guides_fresh').value, 433);
  assert.equal(byName.get('dead_links').value, 0);
  assert.equal(byName.get('burn_meter').value, true);
  assert.equal(byName.get('t_261215155733e37dfb').value, 'todo');
  for (const r of panel.readings.filter((x) => x.name.startsWith('t_'))) {
    assert.equal(r.source, 'board (open rows)');
  }
});

test("the jobs feed's empty at is kept faithful, never filled in", () => {
  assert.equal(snap.sources.jobs.at, '');
  const panel = panelData(snap, 'R3');
  const jobs = panel.readings.filter((r) => entitiesOf(snap, 'R3').some((e) => e.coll === 'jobs' && e.rec.id === r.name));
  assert.equal(jobs.length, 79);
  for (const r of jobs) {
    assert.equal(r.source, 'job table');
    assert.equal(r.at, '');
  }
});

test('a collection with no source is flagged missing-source, never given a made-up one', () => {
  const s = small({
    units: [{ id: 'site', region: 'R3', alive: 'working' }],
    jobs: [{ id: 'site_land', region: 'R3', enabled: true, every_s: 3600 }],
    meters: [{ id: 'broadcast', region: 'R3', value: null, level: 'AMBER' }],
  });
  delete s.sources.jobs;
  s.sources.meters = {}; // an entry with no name is no source either
  const panel = panelData(s, 'R3');
  const byName = new Map(panel.readings.map((r) => [r.name, r]));
  assert.deepEqual(byName.get('site_land'), { name: 'site_land', value: true, source: MISSING_SOURCE, at: null });
  assert.equal(byName.get('broadcast').source, 'missing-source');
  assert.equal(byName.get('broadcast').at, null);
  assert.equal(byName.get('site').source, 'agent table');
  assert.equal(byName.get('site').at, '2026-12-15T19:31:27Z');
});

test('a snapshot naming no sources at all flags every reading missing-source', () => {
  const s = small({ units: [{ id: 'site', region: 'R3', alive: 'stopped' }] });
  delete s.sources;
  const panel = panelData(s, 'R3');
  assert.deepEqual(panel.readings, [{ name: 'site', value: 'stopped', source: 'missing-source', at: null }]);
});

test('an entry with a name but no at keeps the name and reads at null, never snapped to the snapshot time', () => {
  const s = small({ meters: [{ id: 'broadcast', region: 'R3', value: 1, level: 'GREEN' }] });
  s.sources.meters = { name: 'vitals' };
  const panel = panelData(s, 'R3');
  assert.deepEqual(panel.readings, [{ name: 'broadcast', value: 1, source: 'vitals', at: null }]);
});

test('fires contains exactly the region fires from firesFrom', () => {
  const panel = panelData(snap, 'R3');
  assert.deepEqual(panel.fires, firesFrom(snap).filter((f) => f.region === 'R3'));
  assert.deepEqual(panel.fires.map((f) => f.id), ['meter:broadcast', 'unit:site2']);
  assert.equal(panel.fires[0].level, 'AMBER');
  for (const regionId of REGION_IDS) {
    assert.deepEqual(panelData(snap, regionId).fires, firesFrom(snap).filter((f) => f.region === regionId), regionId);
  }
});

test('moves are strings only — data, never executed — and are the frozen R3 names', () => {
  const panel = panelData(snap, 'R3');
  assert.ok(Array.isArray(panel.moves));
  for (const m of panel.moves) assert.equal(typeof m, 'string');
  assert.deepEqual(panel.moves, [...REGION_MOVES.R3]);
  assert.ok(panel.moves.length > 0);
  for (const regionId of REGION_IDS) {
    for (const m of panelData(snap, regionId).moves) assert.equal(typeof m, 'string', regionId);
  }
});

test('each R3 move name is grounded in an operation the snapshot itself lists for R3', () => {
  // The plan's verbatim names are not in this repo (CONTRACT ASK 1), so the shipped list must
  // at least trace to real R3 jobs: suite_mirror, suite_walk, site_land, a *_publish job.
  const r3Jobs = new Set(snap.jobs.filter((j) => j.region === 'R3').map((j) => j.id));
  assert.ok(r3Jobs.has('suite_mirror'));
  assert.ok(r3Jobs.has('suite_walk'));
  assert.ok(r3Jobs.has('site_land'));
  assert.ok([...r3Jobs].some((id) => id.endsWith('_publish')));
  assert.deepEqual([...REGION_MOVES.R3], ['publish site', 'land site change', 'mirror suite', 'walk suite']);
});

test('a machine reading carries its state (R3 has no real machines, so this is synthetic)', () => {
  const s = small({ machines: [{ id: 'box', region: 'R3', kind: 'server', state: 'ok', cpu_pct: 3 }] });
  const panel = panelData(s, 'R3');
  assert.deepEqual(panel.readings, [
    { name: 'box', value: 'ok', source: 'machines feed', at: '2026-12-10T22:09:52Z' },
  ]);
  assert.equal(renderText(panel), 'box = ok [machines feed @ 2026-12-10T22:09:52Z]');
});

test('moves is a fresh array per call (a caller cannot poison the next panel) and REGION_MOVES is frozen', () => {
  const first = panelData(snap, 'R3');
  first.moves.push('injected');
  assert.deepEqual(panelData(snap, 'R3').moves, [...REGION_MOVES.R3]);
  assert.ok(Object.isFrozen(REGION_MOVES));
  assert.ok(Object.isFrozen(REGION_MOVES.R3));
});

test('renderText emits one "<name> = <value> [<source> @ <at>]" line per reading', () => {
  const panel = panelData(snap, 'R3');
  const text = renderText(panel);
  const lines = text.split('\n');
  assert.equal(lines.length, panel.readings.length);
  assert.equal(lines[0], 'site = working [agent table @ 2026-12-15T19:31:27Z]');
  assert.ok(lines.includes('site2 = stopped [agent table @ 2026-12-15T19:31:27Z]'));
  assert.ok(lines.includes('broadcast = null [vitals @ 2026-12-15T18:43:52Z]'));
  assert.ok(lines.includes('dead_links = 0 [vitals @ 2026-12-15T18:43:52Z]'));
  assert.ok(lines.includes('burn_meter = true [job table @ ]'));
  assert.ok(lines.includes('t_261215155733e37dfb = todo [board (open rows) @ 2026-12-15T19:34:26Z]'));
  for (const [i, line] of lines.entries()) {
    const r = panel.readings[i];
    assert.match(line, /^.+ = .* \[.+ @ .*]$/);
    assert.equal(line, `${r.name} = ${r.value} [${r.source} @ ${r.at}]`);
  }
});

test('renderText of an empty panel is empty, and a null value/at print as null', () => {
  assert.equal(renderText({ readings: [] }), '');
  const s = small({ meters: [{ id: 'm1', region: 'R3', value: null, level: 'GREEN' }] });
  delete s.sources.meters;
  assert.equal(renderText(panelData(s, 'R3')), 'm1 = null [missing-source @ null]');
});

test('an unknown region id is refused, a missing snapshot is refused', () => {
  assert.throws(() => panelData(snap, 'R99'), RangeError);
  assert.throws(() => panelData(snap, ''), RangeError);
  assert.throws(() => panelData(snap, undefined), RangeError);
  assert.throws(() => panelData(null, 'R3'), TypeError);
  assert.throws(() => panelData(undefined, 'R3'), TypeError);
  assert.throws(() => renderText(null), TypeError);
  assert.throws(() => renderText({}), TypeError);
});

test('panelData never mutates the snapshot it reads', () => {
  const before = structuredClone(snap);
  const panel = panelData(snap, 'R3');
  renderText(panel);
  panel.region.name = 'changed by caller';
  panel.readings[0].name = 'changed by caller';
  panel.moves.push('changed by caller');
  assert.deepEqual(snap, before);
});

test('a region with no entities in the snapshot has an empty panel', () => {
  const s = small({});
  const panel = panelData(s, 'R7');
  assert.deepEqual(panel.readings, []);
  assert.deepEqual(panel.fires, []);
  assert.deepEqual(panel.moves, []);
  assert.equal(renderText(panel), '');
});

test('a snapshot without a regions array still resolves the region from the contract', () => {
  const s = small({ units: [{ id: 'site', region: 'R3', alive: 'working' }] });
  delete s.regions;
  const panel = panelData(s, 'R3');
  assert.deepEqual(panel.region, { id: 'R3', key: 'suite', name: 'The Suite and the site' });
  assert.equal(panel.readings.length, 1);
});
