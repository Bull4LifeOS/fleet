import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { COLLECTIONS, REGIONS, firesFrom } from '../src/feed/contract.js';
import { panelData, renderText } from '../pieces/inventory-r6/panel.mjs';

const snap = JSON.parse(readFileSync(new URL('../data/snapshot/world.json', import.meta.url), 'utf8'));

// The documented headline field of one reading per collection (piece README, API).
const VALUE_FIELD = { units: 'alive', jobs: 'enabled', meters: 'value', machines: 'state', quests: 'status' };

const ofRegion = (s, regionId) =>
  COLLECTIONS.flatMap((coll) => s[coll].filter((rec) => rec.region === regionId).map((rec) => rec.id));

const collectionOf = (s, id) => COLLECTIONS.find((coll) => s[coll].some((rec) => rec.id === id));

test('lists every R6 entity and none from another region (counts cross-checked against the snapshot)', () => {
  const panel = panelData(snap, 'R6');
  assert.equal(panel.region, 'R6');
  // Counts cross-checked against the snapshot itself, per collection and in total.
  const expectedNames = ofRegion(snap, 'R6');
  assert.deepEqual(panel.readings.map((r) => r.name), expectedNames);
  assert.equal(panel.readings.length, 56); // 50 units + 3 jobs + 1 meter + 0 machines + 2 quests, as cut
  assert.deepEqual(
    COLLECTIONS.map((coll) => snap[coll].filter((rec) => rec.region === 'R6').length),
    [50, 3, 1, 0, 2],
  );
  // R6 ids are disjoint across collections in the cut, so the by-name lookups below are exact.
  assert.equal(new Set(expectedNames).size, expectedNames.length);
  // No reading names an entity of another region.
  const otherNames = new Set(REGIONS.filter((r) => r.id !== 'R6').flatMap((r) => ofRegion(snap, r.id)));
  assert.ok(panel.readings.every((r) => !otherNames.has(r.name)));
  // The exact R6 unit span of the cut snapshot.
  assert.equal(panel.readings[0].name, 'git1');
  assert.equal(panel.readings[49].name, 'git50');
});

test('every reading carries source and at from snapshot.sources', () => {
  const panel = panelData(snap, 'R6');
  for (const reading of panel.readings) {
    const coll = collectionOf(snap, reading.name);
    assert.ok(coll, `reading ${reading.name} names no snapshot record`);
    assert.equal(reading.source, snap.sources[coll].name, `${reading.name} source`);
    assert.equal(reading.at, snap.sources[coll].at, `${reading.name} at`);
  }
  // The cut jobs source carries an empty read time; readings carry it as cut, never a guessed time.
  const job = panel.readings.find((r) => r.name === 'burst_lander');
  assert.equal(job.source, 'job table');
  assert.equal(job.at, '');
});

test('a collection with no source is flagged missing-source, never an invented one', () => {
  const noJobs = structuredClone(snap);
  delete noJobs.sources.jobs;
  const panel = panelData(noJobs, 'R6');
  for (const id of ['screen_runner', 'burst_feeder', 'burst_lander']) {
    const reading = panel.readings.find((r) => r.name === id);
    assert.equal(reading.source, 'missing-source');
    assert.equal(reading.at, null);
  }
  // Other collections keep their real sources.
  assert.equal(panel.readings.find((r) => r.name === 'git1').source, 'agent table');

  const namelessMeters = structuredClone(snap);
  namelessMeters.sources.meters = { at: '2026-01-01T00:00:00Z' }; // a time with no named source
  const meterReading = panelData(namelessMeters, 'R6').readings.find((r) => r.name === 'runner_lane');
  assert.equal(meterReading.source, 'missing-source');
  assert.equal(meterReading.at, null);

  const timelessUnits = structuredClone(snap);
  timelessUnits.sources.units = { name: 'agent table' }; // a named source with no read time
  const unitReading = panelData(timelessUnits, 'R6').readings.find((r) => r.name === 'git1');
  assert.equal(unitReading.source, 'agent table');
  assert.equal(unitReading.at, null);

  const blankName = structuredClone(snap);
  blankName.sources.units = { name: '', at: '2026-01-01T00:00:00Z' }; // an empty source name names none
  const blankReading = panelData(blankName, 'R6').readings.find((r) => r.name === 'git1');
  assert.equal(blankReading.source, 'missing-source');
  assert.equal(blankReading.at, null);

  const noSourcesObject = {
    units: [{ id: 'gitX', region: 'R6', alive: 'working' }],
    jobs: [], meters: [], machines: [], quests: [],
  };
  assert.deepEqual(panelData(noSourcesObject, 'R6').readings, [
    { name: 'gitX', value: 'working', source: 'missing-source', at: null },
  ]);

  // A synthetic snapshot with no sources at all flags every reading and invents none.
  const bare = {
    sources: {},
    units: [{ id: 'gitX', region: 'R6', alive: 'working' }],
    jobs: [], meters: [], machines: [], quests: [],
  };
  assert.deepEqual(panelData(bare, 'R6').readings, [
    { name: 'gitX', value: 'working', source: 'missing-source', at: null },
  ]);
});

test('fires are exactly the region fires from firesFrom(snapshot)', () => {
  // The cut snapshot burns elsewhere but not in R6; the filter must not shrink or grow that.
  assert.ok(firesFrom(snap).length > 0);
  assert.deepEqual(panelData(snap, 'R6').fires, firesFrom(snap).filter((f) => f.region === 'R6'));

  const burning = structuredClone(snap);
  burning.units.find((u) => u.id === 'git1').alive = 'stopped';
  burning.meters.find((m) => m.id === 'runner_lane').level = 'AMBER';
  const quest = burning.quests.find((q) => q.region === 'R6');
  quest.status = 'blocked';
  const otherRegionUnit = burning.units.find((u) => u.region === 'R4');
  otherRegionUnit.alive = 'stopped'; // an R4 fire must never leak into the R6 panel

  const panel = panelData(burning, 'R6');
  assert.deepEqual(panel.fires, firesFrom(burning).filter((f) => f.region === 'R6'));
  assert.deepEqual(
    panel.fires.map((f) => f.id).sort(),
    [`meter:runner_lane`, `quest:${quest.id}`, `unit:git1`].sort(),
  );
  assert.ok(panel.fires.every((f) => f.region === 'R6'));
});

test('moves are strings only and name the region jobs', () => {
  const panel = panelData(snap, 'R6');
  assert.deepEqual(panel.moves, ['screen_runner', 'burst_feeder', 'burst_lander']);
  assert.ok(panel.moves.every((m) => typeof m === 'string'));
  // Cross-checked against the snapshot: exactly the R6 job ids, in snapshot order.
  assert.deepEqual(panel.moves, snap.jobs.filter((j) => j.region === 'R6').map((j) => j.id));
  // Data only: moves execute nothing, and a repeated call is unaffected by mutating the first result.
  panel.moves.push('bogus-move');
  assert.deepEqual(panelData(snap, 'R6').moves, ['screen_runner', 'burst_feeder', 'burst_lander']);
});

test('renderText emits one line per reading in the "<name> = <value> [<source> @ <at>]" shape', () => {
  const panel = panelData(snap, 'R6');
  const text = renderText(panel);
  const lines = text.split('\n');
  assert.equal(lines.length, panel.readings.length);
  for (const line of lines) assert.match(line, /^[^=]+ = .* \[.* @ .*]$/);
  assert.equal(text.endsWith('\n'), false);
  // Exact lines, as cut in the snapshot (null meter value and empty job read time print as cut).
  assert.equal(lines[0], 'git1 = waiting [agent table @ 2026-12-15T19:31:27Z]');
  assert.ok(lines.includes('burst_lander = true [job table @ ]'));
  assert.ok(lines.includes('runner_lane = null [vitals @ 2026-12-15T18:43:52Z]'));
  // Every line is its reading, formatted: no reading is dropped, added or reworded.
  panel.readings.forEach((reading, i) => {
    assert.equal(lines[i], `${reading.name} = ${reading.value ?? 'null'} [${reading.source} @ ${reading.at ?? 'null'}]`);
  });
  // A flagged missing-source reading renders its flag, never a source that was not named.
  const bare = { readings: [{ name: 'gitX', value: 'working', source: 'missing-source', at: null }] };
  assert.equal(renderText(bare), 'gitX = working [missing-source @ null]');
});

test('reading values are the record headline field per collection', () => {
  const panel = panelData(snap, 'R6');
  for (const reading of panel.readings) {
    const coll = collectionOf(snap, reading.name);
    const rec = snap[coll].find((r) => r.id === reading.name);
    assert.deepEqual(reading.value, rec[VALUE_FIELD[coll]] ?? null, `${reading.name} value`);
  }
  // Machines never occur in R6 in the cut; the R7 panel proves the machines rule on real records.
  const machinesPanel = panelData(snap, 'R7');
  for (const reading of machinesPanel.readings.filter((r) => collectionOf(snap, r.name) === 'machines')) {
    const rec = snap.machines.find((m) => m.id === reading.name);
    assert.equal(reading.value, rec.state);
  }
});

test('panels partition every entity across the ten regions and unknown regions throw', () => {
  const allNames = REGIONS.flatMap((r) => panelData(snap, r.id).readings.map((x) => x.name));
  const entityNames = COLLECTIONS.flatMap((coll) => snap[coll].map((rec) => rec.id));
  assert.equal(allNames.length, 497);
  assert.deepEqual([...allNames].sort(), [...entityNames].sort());
  assert.throws(() => panelData(snap, 'R99'), RangeError);
  assert.throws(() => panelData(snap, 'r6'), RangeError);
});

test('panelData does not mutate the snapshot and returns fresh moves arrays', () => {
  const before = structuredClone(snap);
  const panel = panelData(snap, 'R6');
  renderText(panel);
  assert.deepEqual(snap, before);
  const again = panelData(snap, 'R6');
  assert.notEqual(again.moves, panel.moves);
  assert.notEqual(again.readings, panel.readings);
  assert.deepEqual(again, panel);
});

test('reading shape is exactly {name, value, source, at} and panel shape is {region, readings, fires, moves}', () => {
  const panel = panelData(snap, 'R6');
  assert.deepEqual(Object.keys(panel).sort(), ['fires', 'moves', 'readings', 'region']);
  for (const reading of panel.readings) {
    assert.deepEqual(Object.keys(reading).sort(), ['at', 'name', 'source', 'value']);
  }
});

test('an empty snapshot yields an empty panel and empty renderText', () => {
  const empty = { sources: {}, units: [], jobs: [], meters: [], machines: [], quests: [] };
  const panel = panelData(empty, 'R6');
  assert.deepEqual(panel, { region: 'R6', readings: [], fires: [], moves: [] });
  assert.equal(renderText(panel), '');
});
