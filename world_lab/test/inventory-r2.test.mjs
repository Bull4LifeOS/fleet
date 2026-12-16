// The inventory-r2 piece (world_lab/pieces/inventory-r2): the R2 THE BOT AND THE FUND panel — every
// reading of the region with its source and age, as data only. Real snapshot at module top, the repo's
// test convention (test/contract.test.mjs); counts are cross-checked against the snapshot itself.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { COLLECTIONS, REGION_IDS, REGIONS, firesFrom } from '../src/feed/contract.js';
import { MISSING_SOURCE, panelData, renderText } from '../pieces/inventory-r2/panel.js';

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

test('the R2 panel lists every R2 entity of the snapshot and none from other regions', () => {
  const panel = panelData(snap, 'R2');
  const expected = entitiesOf(snap, 'R2');
  // Cross-checked counts: 1 unit + 4 jobs + 1 meter + 0 machines + 0 quests = 6.
  assert.equal(expected.length, 6);
  assert.equal(panel.readings.length, expected.length);
  assert.deepEqual(panel.readings.map((r) => r.name), expected.map((e) => e.rec.id));
  // The name set is exactly the R2 set: no id from another region, none duplicated, none lost.
  assert.deepEqual(new Set(panel.readings.map((r) => r.name)), new Set(expected.map((e) => e.rec.id)));
  assert.equal(new Set(panel.readings.map((r) => r.name)).size, panel.readings.length);
});

test('the panel counts cross-check for every region, not only R2', () => {
  for (const regionId of REGION_IDS) {
    const panel = panelData(snap, regionId);
    assert.equal(panel.region.id, regionId);
    assert.equal(panel.readings.length, entitiesOf(snap, regionId).length, regionId);
    assert.deepEqual(panel.readings.map((r) => r.name), entitiesOf(snap, regionId).map((e) => e.rec.id), regionId);
  }
});

test('the panel is exactly {region, readings, fires, moves}', () => {
  assert.deepEqual(Object.keys(panelData(snap, 'R2')), ['region', 'readings', 'fires', 'moves']);
});

test('machines and quests read their state/status headline with their collection source', () => {
  const s = small({
    machines: [{ id: 'box', region: 'R2', state: 'GREEN', cpu_pct: 1 }],
    quests: [{ id: 'q1', region: 'R2', status: 'claimed', title: 't' }],
  });
  const panel = panelData(s, 'R2');
  assert.deepEqual(panel.readings, [
    { name: 'box', value: 'GREEN', source: 'machines feed', at: '2026-12-10T22:09:52Z' },
    { name: 'q1', value: 'claimed', source: 'board (open rows)', at: '2026-12-15T19:34:26Z' },
  ]);
});

test('the region is the canonical region record', () => {
  assert.deepEqual(panelData(snap, 'R2').region, { id: 'R2', key: 'bot', name: 'The bot and the fund (read only)' });
});

test('every reading is exactly {name, value, source, at} copied from its record and its source', () => {
  const panel = panelData(snap, 'R2');
  const byName = new Map(entitiesOf(snap, 'R2').map((e) => [e.rec.id, e]));
  for (const r of panel.readings) {
    assert.deepEqual(Object.keys(r), ['name', 'value', 'source', 'at']);
    const { coll, rec } = byName.get(r.name);
    assert.equal(r.value, rec[HEADLINE[coll]], `${coll}/${rec.id} headline value`);
    assert.equal(r.source, snap.sources[coll].name, `${coll}/${rec.id} source`);
    assert.equal(r.at, snap.sources[coll].at, `${coll}/${rec.id} at`);
  }
});

test('the R2 readings carry the snapshot values (bot waiting, live_stale 0, four enabled jobs)', () => {
  const panel = panelData(snap, 'R2');
  const byName = new Map(panel.readings.map((r) => [r.name, r]));
  assert.equal(byName.get('bot').value, 'waiting');
  assert.equal(byName.get('live_stale').value, 0);
  for (const job of ['funding_daily', 'twin_weekly', 'bot_measures', 'sim_fidelity_daily']) {
    assert.equal(byName.get(job).value, true, job);
  }
});

test("the jobs feed's empty at is kept faithful, never filled in", () => {
  assert.equal(snap.sources.jobs.at, '');
  const panel = panelData(snap, 'R2');
  for (const r of panel.readings.filter((r) => ['funding_daily', 'twin_weekly', 'bot_measures', 'sim_fidelity_daily'].includes(r.name))) {
    assert.equal(r.source, 'job table');
    assert.equal(r.at, '');
  }
});

test('a collection with no source is flagged missing-source, never given a made-up one', () => {
  const s = small({
    units: [{ id: 'bot', region: 'R2', alive: 'working' }],
    jobs: [{ id: 'bot_measures', region: 'R2', enabled: true, every_s: 3600 }],
    meters: [{ id: 'live_stale', region: 'R2', value: 0, level: 'AMBER' }],
  });
  delete s.sources.jobs;
  s.sources.meters = {}; // an entry with no name is no source either
  const panel = panelData(s, 'R2');
  const byName = new Map(panel.readings.map((r) => [r.name, r]));
  assert.deepEqual(byName.get('bot_measures'), { name: 'bot_measures', value: true, source: MISSING_SOURCE, at: null });
  assert.equal(byName.get('live_stale').source, 'missing-source');
  assert.equal(byName.get('live_stale').at, null);
  assert.equal(byName.get('bot').source, 'agent table');
  assert.equal(byName.get('bot').at, '2026-12-15T19:31:27Z');
});

test('a snapshot naming no sources at all flags every reading missing-source', () => {
  const s = small({ units: [{ id: 'bot', region: 'R2', alive: 'stopped' }] });
  delete s.sources;
  const panel = panelData(s, 'R2');
  assert.deepEqual(panel.readings, [{ name: 'bot', value: 'stopped', source: 'missing-source', at: null }]);
});

test('fires contains exactly the region fires from firesFrom', () => {
  const panel = panelData(snap, 'R2');
  assert.deepEqual(panel.fires, firesFrom(snap).filter((f) => f.region === 'R2'));
  assert.deepEqual(panel.fires.map((f) => f.id), ['meter:live_stale']);
  assert.equal(panel.fires[0].level, 'AMBER');
  for (const regionId of REGION_IDS) {
    assert.deepEqual(panelData(snap, regionId).fires, firesFrom(snap).filter((f) => f.region === regionId), regionId);
  }
});

test('moves are strings only — data, never executed — and R2 (read only) lists none', () => {
  const panel = panelData(snap, 'R2');
  assert.ok(Array.isArray(panel.moves));
  for (const m of panel.moves) assert.equal(typeof m, 'string');
  assert.deepEqual(panel.moves, []);
  for (const regionId of REGION_IDS) {
    for (const m of panelData(snap, regionId).moves) assert.equal(typeof m, 'string', regionId);
  }
});

test('moves is a fresh array per call (a caller cannot poison the next panel)', () => {
  const first = panelData(snap, 'R2');
  first.moves.push('injected');
  assert.deepEqual(panelData(snap, 'R2').moves, []);
});

test('renderText emits one "<name> = <value> [<source> @ <at>]" line per reading', () => {
  const panel = panelData(snap, 'R2');
  const text = renderText(panel);
  const lines = text.split('\n');
  assert.equal(lines.length, panel.readings.length);
  assert.equal(lines[0], 'bot = waiting [agent table @ 2026-12-15T19:31:27Z]');
  assert.ok(lines.includes('live_stale = 0 [vitals @ 2026-12-15T18:43:52Z]'));
  assert.ok(lines.includes('bot_measures = true [job table @ ]'));
  for (const [i, line] of lines.entries()) {
    const r = panel.readings[i];
    assert.match(line, /^.+ = .* \[.+ @ .*]$/);
    assert.equal(line, `${r.name} = ${r.value} [${r.source} @ ${r.at}]`);
  }
});

test('renderText of an empty panel is empty, and a null value/at print as null', () => {
  assert.equal(renderText({ readings: [] }), '');
  const s = small({ meters: [{ id: 'm1', region: 'R2', value: null, level: 'GREEN' }] });
  delete s.sources.meters;
  assert.equal(renderText(panelData(s, 'R2')), 'm1 = null [missing-source @ null]');
});

test('an unknown region id is refused, a missing snapshot is refused', () => {
  assert.throws(() => panelData(snap, 'R99'), RangeError);
  assert.throws(() => panelData(snap, ''), RangeError);
  assert.throws(() => panelData(null, 'R2'), TypeError);
  assert.throws(() => panelData(undefined, 'R2'), TypeError);
  assert.throws(() => renderText(null), TypeError);
  assert.throws(() => renderText({}), TypeError);
});

test('panelData never mutates the snapshot it reads', () => {
  const before = structuredClone(snap);
  const panel = panelData(snap, 'R2');
  renderText(panel);
  panel.region.name = 'changed by caller';
  panel.readings[0].name = 'changed by caller';
  assert.deepEqual(snap, before);
});

test('a region with no entities in the snapshot has an empty panel', () => {
  const s = small({});
  const panel = panelData(s, 'R5');
  assert.deepEqual(panel.readings, []);
  assert.deepEqual(panel.fires, []);
  assert.deepEqual(panel.moves, []);
  assert.equal(renderText(panel), '');
});
