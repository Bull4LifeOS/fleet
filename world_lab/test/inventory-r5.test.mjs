// The inventory-r5 piece (world_lab/pieces/inventory-r5): the R5 THE PHONES inventory panel — every
// reading of the region with its source and age. Real snapshot at module top, the repo's test convention
// (test/contract.test.mjs). Counts are cross-checked against the snapshot itself, never hard-coded alone.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { COLLECTIONS, REGION_IDS, firesFrom } from '../src/feed/contract.js';
import { MOVES_BY_REGION, panelData, renderText } from '../pieces/inventory-r5/panel.mjs';

const snap = JSON.parse(readFileSync(new URL('../data/snapshot/world.json', import.meta.url), 'utf8'));

const SINGULAR = { units: 'unit', jobs: 'job', meters: 'meter', machines: 'machine', quests: 'quest' };
const readingNamesFor = (s, regionId) =>
  COLLECTIONS.flatMap((coll) =>
    s[coll].filter((r) => r.region === regionId).map((r) => `${SINGULAR[coll]}:${r.id}`));
const byName = (panel) => new Map(panel.readings.map((r) => [r.name, r]));

test('panelData lists every R5 entity and none from other regions (counts cross-checked against the snapshot)', () => {
  const panel = panelData(snap, 'R5');
  assert.deepEqual(Object.keys(panel).sort(), ['fires', 'moves', 'readings', 'region']);
  assert.equal(panel.region, 'R5');
  // Cross-check: expected names computed straight from the snapshot, collection by collection.
  assert.deepEqual(panel.readings.map((r) => r.name), readingNamesFor(snap, 'R5'));
  // Pin the measured R5 inventory of the cut snapshot (2026-12-15): 3 units, 5 jobs, 2 meters, 0/0.
  assert.deepEqual(panel.readings.map((r) => r.name), [
    'unit:phone_honor', 'unit:phone_s23', 'unit:phone_s7',
    'job:phone_seats', 'job:phone_adb_keep', 'job:phone_keep', 'job:phone_idle_alarm', 'job:phone_fill',
    'meter:phone_seats', 'meter:phone_judge',
  ]);
  // None from other regions: every reading resolves to an R5 record of its own collection.
  for (const coll of COLLECTIONS) {
    const prefix = `${SINGULAR[coll]}:`;
    const ids = new Set(snap[coll].filter((r) => r.region === 'R5').map((r) => r.id));
    for (const r of panel.readings.filter((x) => x.name.startsWith(prefix))) {
      assert.ok(ids.has(r.name.slice(prefix.length)), r.name);
    }
  }
  // The phone_seats id exists as both a job and a meter; the prefixes keep them apart.
  assert.equal(panel.readings.filter((r) => r.name.endsWith(':phone_seats')).length, 2);
});

test('every reading carries source and at from snapshot.sources for its collection', () => {
  const panel = panelData(snap, 'R5');
  const collOf = (name) => COLLECTIONS.find((c) => name.startsWith(`${SINGULAR[c]}:`));
  for (const r of panel.readings) {
    const entry = snap.sources[collOf(r.name)];
    assert.equal(r.source, entry.name || 'missing-source', r.name);
    assert.equal(r.at, entry.at || null, r.name);
    if (!r.missingSource) assert.deepEqual(Object.keys(r).sort(), ['at', 'name', 'source', 'value'], r.name);
  }
  // The real cut's jobs source names no read time: copied name, null time, flagged — never invented.
  const jobs = panel.readings.filter((r) => r.name.startsWith('job:'));
  assert.equal(jobs.length, 5);
  for (const r of jobs) {
    assert.equal(r.source, 'job table');
    assert.equal(r.at, null);
    assert.equal(r.missingSource, true);
  }
  // Units and meters carry their recorded read times verbatim.
  assert.equal(byName(panel).get('unit:phone_honor').at, snap.sources.units.at);
  assert.equal(byName(panel).get('meter:phone_judge').source, 'vitals');
  assert.equal(byName(panel).get('meter:phone_judge').at, snap.sources.meters.at);
});

test('a collection with no source yields a reading flagged missing-source, never a made-up one', () => {
  const noMeters = structuredClone(snap);
  delete noMeters.sources.meters;
  const panel = panelData(noMeters, 'R5');
  for (const r of panel.readings.filter((x) => x.name.startsWith('meter:'))) {
    assert.equal(r.source, 'missing-source', r.name);
    assert.equal(r.at, null, r.name);
    assert.equal(r.missingSource, true, r.name);
    assert.deepEqual(Object.keys(r).sort(), ['at', 'missingSource', 'name', 'source', 'value'], r.name);
  }
  // The value still comes from the record; only the provenance is flagged unknown.
  assert.equal(byName(panel).get('meter:phone_judge').value, 0.813);
  // A source with an empty name is no source either, even with a time attached: the time goes
  // with the name (the hud sourceOf rule), so nothing half-copied survives.
  const blankUnits = structuredClone(snap);
  blankUnits.sources.units = { name: '', at: '2026-12-15T00:00:00Z' };
  for (const r of panelData(blankUnits, 'R5').readings.filter((x) => x.name.startsWith('unit:'))) {
    assert.equal(r.source, 'missing-source', r.name);
    assert.equal(r.at, null, r.name);
    assert.equal(r.missingSource, true, r.name);
  }
});

test('fires contains exactly the region fires from firesFrom', () => {
  const panel = panelData(snap, 'R5');
  assert.deepEqual(panel.fires, firesFrom(snap).filter((f) => f.region === 'R5'));
  assert.deepEqual(panel.fires, []); // measured on the cut snapshot: no R5 fire burns
  // Synthetic: a RED R5 meter, a stopped R5 unit and a blocked R5 quest burn; an R1 RED meter and a
  // not-ok machine do not (contract firesFrom forces machine fires to R7 — see the piece README).
  const s = structuredClone(snap);
  s.meters = [
    { id: 'phone_judge', region: 'R5', value: 0.1, level: 'RED', target: '', why: 'low' },
    { id: 'other', region: 'R1', value: 0.1, level: 'RED', target: '', why: 'low' },
  ];
  s.units = [{ ...snap.units.find((u) => u.id === 'phone_s7'), alive: 'stopped' }];
  s.quests = [{
    id: 'q_r5', region: 'R5', title: 'blocked phone quest', status: 'blocked',
    lane: 'phone', assignee: 'phone_s7', difficulty: null, age_h: null,
  }];
  s.machines = [{ ...snap.machines[0], id: 'phones_4', region: 'R5', state: 'RED' }];
  const panel2 = panelData(s, 'R5');
  assert.deepEqual(panel2.fires, firesFrom(s).filter((f) => f.region === 'R5'));
  assert.deepEqual(panel2.fires.map((f) => f.id), ['meter:phone_judge', 'unit:phone_s7', 'quest:q_r5']);
});

test('moves are strings only, data only, and a fresh copy each call', () => {
  const panel = panelData(snap, 'R5');
  assert.ok(panel.moves.length > 0);
  for (const m of panel.moves) assert.equal(typeof m, 'string', String(m));
  assert.deepEqual(panel.moves, [...MOVES_BY_REGION.R5]);
  // Nothing is executed and callers cannot poison the table: mutate the copy, rebuild, compare.
  panel.moves.push('injected_move');
  assert.deepEqual(panelData(snap, 'R5').moves, [...MOVES_BY_REGION.R5]);
  assert.ok(Object.isFrozen(MOVES_BY_REGION));
  assert.ok(Object.isFrozen(MOVES_BY_REGION.R5));
  // This piece owns R5's moves; other regions' panels carry none until their own pieces land.
  assert.deepEqual(panelData(snap, 'R1').moves, []);
});

test('renderText emits one line per reading in the "<name> = <value> [<source> @ <at>]" shape', () => {
  const panel = panelData(snap, 'R5');
  const lines = renderText(panel).split('\n');
  assert.equal(lines.length, panel.readings.length);
  const shape = /^.+ = .* \[.+ @ .*\]$/;
  for (const [i, line] of lines.entries()) {
    assert.match(line, shape, line);
    const r = panel.readings[i];
    assert.equal(line, `${r.name} = ${r.value} [${r.source} @ ${r.at}]`, line);
  }
  // Exact lines on the real cut, including the dateless jobs source and the null meter value.
  assert.equal(lines[0], `unit:phone_honor = working [agent table @ ${snap.sources.units.at}]`);
  assert.equal(lines[3], 'job:phone_seats = false [job table @ null]');
  assert.equal(lines[8], `meter:phone_seats = null [vitals @ ${snap.sources.meters.at}]`);
  // Hand-built panel: the shape is pure text over readings, no snapshot needed.
  assert.equal(renderText({ readings: [
    { name: 'meter:x', value: 0.5, source: 'vitals', at: '2026-01-01T00:00:00Z' },
    { name: 'meter:y', value: null, source: 'missing-source', at: null },
  ] }), 'meter:x = 0.5 [vitals @ 2026-01-01T00:00:00Z]\nmeter:y = null [missing-source @ null]');
  assert.equal(renderText({ readings: [] }), '');
});

test('reading values name the state of each collection (alive, enabled, value, state, status)', () => {
  const panel = byName(panelData(snap, 'R5'));
  assert.equal(panel.get('unit:phone_honor').value, 'working');
  assert.equal(panel.get('job:phone_keep').value, true);
  assert.equal(panel.get('job:phone_fill').value, false);
  assert.equal(panel.get('meter:phone_judge').value, 0.813);
  assert.equal(panel.get('meter:phone_seats').value, null); // a null reading stays null, never 0
  // Machines and quests have no R5 record in the cut; synthetic records read state/status.
  const s = structuredClone(snap);
  s.machines = [{ id: 'phones_4', region: 'R5', kind: 'phones', state: 'RED', cpu_pct: null, ram_free_gb: null, ram_total_gb: null, disk_free_gb: null, why: '' }];
  s.quests = [{ id: 'q_r5', region: 'R5', title: 't', status: 'claimed', lane: 'phone', assignee: 'phone_s7', difficulty: null, age_h: 2 }];
  const sPanel = byName(panelData(s, 'R5'));
  assert.equal(sPanel.get('machine:phones_4').value, 'RED');
  assert.equal(sPanel.get('quest:q_r5').value, 'claimed');
  assert.equal(sPanel.get('machine:phones_4').source, 'machines feed');
});

test('panelData rejects an unknown region and a missing snapshot', () => {
  assert.throws(() => panelData(snap, 'R99'), RangeError);
  assert.throws(() => panelData(snap, 'phones'), RangeError);
  assert.throws(() => panelData(null, 'R5'), TypeError);
  assert.throws(() => panelData(undefined, 'R5'), TypeError);
});

test('panelData builds all ten regions and the panels partition the snapshot', () => {
  let readings = 0;
  let fires = 0;
  for (const id of REGION_IDS) {
    const panel = panelData(snap, id);
    assert.equal(panel.region, id);
    assert.deepEqual(panel.readings.map((r) => r.name), readingNamesFor(snap, id), id);
    readings += panel.readings.length;
    fires += panel.fires.length;
  }
  const total = COLLECTIONS.reduce((a, c) => a + snap[c].length, 0);
  assert.equal(readings, total);
  assert.equal(fires, firesFrom(snap).length);
});

test('panelData skips malformed records in a partial snapshot instead of throwing', () => {
  const s = structuredClone(snap);
  s.units.push(null, 42, { id: 'no_region' });
  s.meters.push(null);
  const panel = panelData(s, 'R5');
  assert.deepEqual(panel.readings.map((r) => r.name), readingNamesFor(snap, 'R5'));
});

test('panelData does not mutate the snapshot', () => {
  const before = JSON.stringify(snap);
  panelData(snap, 'R5');
  renderText(panelData(snap, 'R5'));
  assert.equal(JSON.stringify(snap), before);
});
