// The inventory-r1 piece: panelData + renderText for R1 ENGINE AND HUNTS (and, generically, every
// region). Real snapshot at module top (the repo convention); counts below are cross-checked against an
// independent count over the snapshot's own region fields, never against the piece's own grouping.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { COLLECTIONS, REGION_IDS, firesFrom } from '../src/feed/contract.js';
import * as panelModule from '../pieces/inventory-r1/panel.js';
import { panelData, renderText, R1_MOVES } from '../pieces/inventory-r1/panel.js';

const snap = JSON.parse(readFileSync(new URL('../data/snapshot/world.json', import.meta.url), 'utf8'));

// Independent expectations, measured from the snapshot on 2026-12-16 and re-derived below from the raw
// records' region fields, so a drift in either the snapshot or the piece fails here.
const EXPECTED_R1 = { units: 0, jobs: 19, meters: 16, machines: 0, quests: 38 };
const EXPECTED_TOTALS = { units: 77, jobs: 239, meters: 76, machines: 5, quests: 100 };

const byRegion = (snapshot, regionId) => {
  const pick = (coll) => (snapshot[coll] ?? []).filter((r) => r.region === regionId);
  return { units: pick('units'), jobs: pick('jobs'), meters: pick('meters'), machines: pick('machines'), quests: pick('quests') };
};
const readingByName = (panel, name) => panel.readings.find((r) => r.name === name);

test('panelData lists every R1 entity and none from other regions (counts cross-checked against the snapshot)', () => {
  const panel = panelData(snap, 'R1');
  assert.deepEqual(Object.keys(panel), ['region', 'readings', 'fires', 'moves']);
  assert.equal(panel.region, 'R1');

  const independent = byRegion(snap, 'R1');
  for (const coll of COLLECTIONS) {
    assert.equal(snap[coll].length, EXPECTED_TOTALS[coll], `${coll} total`);
    assert.equal(independent[coll].length, EXPECTED_R1[coll], `${coll} R1 count`);
  }
  const expectedNames = COLLECTIONS.flatMap((c) => independent[c].map((r) => r.id));
  assert.equal(expectedNames.length, 73, 'R1 total measured from the snapshot');
  assert.equal(panel.readings.length, expectedNames.length);
  assert.deepEqual(new Set(panel.readings.map((r) => r.name)), new Set(expectedNames), 'R1 names, no more no fewer');
  assert.equal(new Set(panel.readings.map((r) => r.name)).size, panel.readings.length, 'one reading per entity, no duplicates');

  const otherNames = new Set(
    COLLECTIONS.flatMap((c) => snap[c].filter((r) => r.region !== 'R1').map((r) => r.id)),
  );
  for (const r of panel.readings) assert.ok(!otherNames.has(r.name), `${r.name} belongs to another region`);
});

test('every reading carries source and at from snapshot.sources', () => {
  const panel = panelData(snap, 'R1');
  const independent = byRegion(snap, 'R1');
  // The headline value field per collection, as the piece README documents it.
  const valueField = { units: 'alive', jobs: 'enabled', meters: 'value', machines: 'state', quests: 'status' };
  for (const coll of COLLECTIONS) {
    for (const rec of independent[coll]) {
      const reading = readingByName(panel, rec.id);
      assert.ok(reading, rec.id);
      assert.deepEqual(Object.keys(reading), ['name', 'value', 'source', 'at'], rec.id);
      assert.equal(reading.source, snap.sources[coll].name, `${rec.id} source from sources.${coll}`);
      assert.equal(reading.at, snap.sources[coll].at, `${rec.id} at from sources.${coll}`);
      assert.deepEqual(reading.value, rec[valueField[coll]], `${rec.id} value is its ${valueField[coll]}`);
    }
  }
  // Hand-written spots: a RED meter, a disabled hunt job (its source names no read time: at stays ""),
  // and a quest. Never an invented time for the job.
  assert.deepEqual(readingByName(panel, 'card_parity'), {
    name: 'card_parity', value: 64, source: 'vitals', at: '2026-12-15T18:43:52Z',
  });
  assert.deepEqual(readingByName(panel, 'live_loop_feed'), {
    name: 'live_loop_feed', value: false, source: 'job table', at: '',
  });
  assert.deepEqual(readingByName(panel, 't_261215173525c2b784'), {
    name: 't_261215173525c2b784', value: 'todo', source: 'board (open rows)', at: '2026-12-15T19:34:26Z',
  });
  // A null meter value stays null, never 0.
  assert.equal(readingByName(panel, 'confirm_twin_share').value, null);
  assert.equal(readingByName(panel, 'kernel_cache').value, null);
});

test('a collection with no source yields a missing-source reading, never an invented one', () => {
  const small = {
    schema: 'b4l-world/1',
    at: '2026-12-15T19:34:26Z',
    // Only meters names a source. units/jobs/machines/quests name none.
    sources: { meters: { name: 'vitals', at: '2026-12-15T18:43:52Z' } },
    regions: snap.regions,
    units: [{ id: 'u1', region: 'R1', kind: 'lead', alive: 'working' }],
    jobs: [
      { id: 'j1', region: 'R1', owner: 'engine', every_s: 60, enabled: true },
      { id: 'j_other', region: 'R2', owner: 'bot', every_s: 60, enabled: true },
    ],
    meters: [
      { id: 'm1', region: 'R1', value: 3, level: 'GREEN', target: 't', why: 'w' },
      { id: 'm_null', region: 'R1', value: null, level: 'GREEN', target: 't', why: 'w' },
    ],
    machines: [{ id: 'box1', region: 'R1', kind: 'laptop', state: 'ok' }],
    quests: [{ id: 'q1', region: 'R1', title: 'a quest', status: 'claimed', lane: 'free', assignee: 'x', difficulty: 1, age_h: 1 }],
  };
  const panel = panelData(small, 'R1');
  assert.deepEqual(panel.readings.map((r) => r.name), ['u1', 'j1', 'm1', 'm_null', 'box1', 'q1']);
  for (const name of ['u1', 'j1', 'box1', 'q1']) {
    const reading = readingByName(panel, name);
    assert.equal(reading.source, 'missing-source', `${name} flagged, not invented`);
    assert.equal(reading.at, null, `${name} carries no invented time`);
  }
  assert.deepEqual(readingByName(panel, 'm1'), {
    name: 'm1', value: 3, source: 'vitals', at: '2026-12-15T18:43:52Z',
  });
  // Headline values for the collections R1 does not have in the real snapshot.
  assert.equal(readingByName(panel, 'u1').value, 'working');
  assert.equal(readingByName(panel, 'j1').value, true);
  assert.equal(readingByName(panel, 'm_null').value, null);
  assert.equal(readingByName(panel, 'box1').value, 'ok');
  assert.equal(readingByName(panel, 'q1').value, 'claimed');

  // A source entry that names nothing (empty name) is still no source.
  const unnamed = { ...small, sources: { meters: { name: '', at: '2026-12-15T18:43:52Z' } } };
  const unnamedPanel = panelData(unnamed, 'R1');
  assert.equal(readingByName(unnamedPanel, 'm1').source, 'missing-source');
  assert.equal(readingByName(unnamedPanel, 'm1').at, null);
  // And no sources object at all: every reading flagged, none invented.
  const sourceless = panelData({ ...small, sources: undefined }, 'R1');
  assert.ok(sourceless.readings.every((r) => r.source === 'missing-source' && r.at === null));
  assert.equal(sourceless.readings.length, 6);
});

test('fires contains exactly the R1 fires from firesFrom(snapshot)', () => {
  const panel = panelData(snap, 'R1');
  const reference = firesFrom(snap).filter((f) => f.region === 'R1');
  assert.deepEqual(panel.fires, reference);
  assert.deepEqual(panel.fires.map((f) => f.id), ['meter:card_parity', 'meter:hlev_swap']);
  assert.deepEqual(panel.fires.map((f) => f.level), ['RED', 'AMBER']);
  for (const f of panel.fires) assert.equal(f.region, 'R1');
  // A fire of another region never leaks in, on the real snapshot or a synthetic one.
  const other = panelData(snap, 'R4');
  assert.ok(other.fires.length > 0 && other.fires.every((f) => f.region === 'R4'));
  assert.deepEqual(other.fires, firesFrom(snap).filter((f) => f.region === 'R4'));
});

test('moves are strings only for R1 and nothing is executed', () => {
  const panel = panelData(snap, 'R1');
  assert.ok(Array.isArray(R1_MOVES) && R1_MOVES.length > 0);
  assert.ok(Object.isFrozen(R1_MOVES), 'the move list is data, frozen');
  // Hand-pinned literals: renaming the constant's contents must fail here, not pass by self-reference.
  assert.deepEqual(R1_MOVES, ['start_hunt', 'pause_hunt', 'resume_hunt', 'stop_hunt']);
  assert.deepEqual(panel.moves, ['start_hunt', 'pause_hunt', 'resume_hunt', 'stop_hunt']);
  for (const m of panel.moves) {
    assert.equal(typeof m, 'string', 'a move is a name, not a callable');
    assert.ok(m.length > 0);
  }
  // Copy isolation: mutating a panel's moves touches neither the constant nor the next panel.
  panel.moves.push('evil_move');
  assert.deepEqual(panelData(snap, 'R1').moves, [...R1_MOVES]);
  assert.ok(!R1_MOVES.includes('evil_move'));
  // This piece names moves only for R1; another region gets an honest empty list, nothing invented.
  assert.deepEqual(panelData(snap, 'R2').moves, []);
  // The module exports data and pure readers only: there is no executor to call.
  assert.deepEqual(Object.keys(panelModule).sort(), ['R1_MOVES', 'panelData', 'renderText']);
});

test('renderText emits one line per reading in the required shape', () => {
  const panel = panelData(snap, 'R1');
  const text = renderText(panel);
  assert.equal(typeof text, 'string');
  const lines = text.split('\n');
  assert.equal(lines.length, panel.readings.length, 'one line per reading');
  assert.equal(lines.length, 73);
  assert.ok(!text.endsWith('\n'), 'no trailing newline');
  const shape = /^.+ = .+ \[.+ @ .*\]$/;
  for (const line of lines) assert.match(line, shape, line);
  // Exact hand-written lines, in collection order (units, jobs, meters, machines, quests):
  // first R1 job, the RED meter, a null-valued meter, first R1 quest.
  assert.equal(lines[0], 'live_loop_feed = false [job table @ ]');
  assert.ok(lines.includes('card_parity = 64 [vitals @ 2026-12-15T18:43:52Z]'));
  assert.ok(lines.includes('confirm_twin_share = null [vitals @ 2026-12-15T18:43:52Z]'));
  assert.ok(lines.includes('t_261215173525c2b784 = todo [board (open rows) @ 2026-12-15T19:34:26Z]'));
  // The whole text is exactly the per-reading template over the readings.
  const rebuilt = panel.readings
    .map((r) => `${r.name} = ${r.value} [${r.source} @ ${r.at ?? ''}]`)
    .join('\n');
  assert.equal(text, rebuilt);
  // No readings, no lines.
  assert.equal(renderText({ region: 'R1', readings: [], fires: [], moves: [] }), '');
  assert.equal(renderText(panelData({ sources: {} }, 'R1')), '');
});

test('an unknown region id throws RangeError', () => {
  for (const bad of ['R99', 'r1', 'engine', '', undefined, null, 1]) {
    assert.throws(() => panelData(snap, bad), RangeError, String(bad));
  }
});

test('panelData builds all ten regions and the readings partition the whole snapshot', () => {
  assert.deepEqual([...REGION_IDS].length, 10);
  let total = 0;
  for (const regionId of REGION_IDS) {
    const panel = panelData(snap, regionId);
    assert.equal(panel.region, regionId);
    const expected = COLLECTIONS.reduce((a, c) => a + byRegion(snap, regionId)[c].length, 0);
    assert.equal(panel.readings.length, expected, regionId);
    assert.deepEqual(panel.fires, firesFrom(snap).filter((f) => f.region === regionId), regionId);
    total += panel.readings.length;
  }
  const allEntities = COLLECTIONS.reduce((a, c) => a + snap[c].length, 0);
  assert.equal(allEntities, 497);
  assert.equal(total, allEntities, 'every entity read exactly once across the ten panels');
});

test('missing collections and sources yield an empty panel for the region, not a crash', () => {
  const panel = panelData({ sources: {} }, 'R1');
  assert.equal(panel.region, 'R1');
  assert.deepEqual(panel.readings, []);
  assert.deepEqual(panel.fires, []);
  assert.deepEqual(panel.moves, [...R1_MOVES]);
  const bare = panelData({}, 'R1');
  assert.deepEqual(bare.readings, []);
  assert.deepEqual(bare.fires, []);
});

test('malformed entries and source edges stay total, never invented or crashing', () => {
  const weird = {
    schema: 'b4l-world/1',
    at: '2026-12-15T19:34:26Z',
    // meters names a source but its at is not a string; quests names only whitespace.
    sources: {
      meters: { name: 'vitals', at: 123 },
      quests: { name: '   ', at: '2026-12-15T19:34:26Z' },
    },
    regions: snap.regions,
    units: [null],
    jobs: [null],
    meters: [
      null,
      { id: 'm0', region: 'R1', value: 0, level: 'GREEN', target: 't', why: 'w' },
      { id: 'm_nofield', region: 'R1', level: 'GREEN', target: 't', why: 'w' },
    ],
    machines: [null],
    quests: [{ id: 'q_nofield', region: 'R1', title: 'no status field' }],
  };
  const panel = panelData(weird, 'R1');
  assert.deepEqual(panel.readings.map((r) => r.name), ['m0', 'm_nofield', 'q_nofield']);
  assert.deepEqual(panel.fires, []);
  // A named source with a non-string at keeps its name and carries no invented time; value 0 stays 0.
  assert.deepEqual(readingByName(panel, 'm0'), { name: 'm0', value: 0, source: 'vitals', at: null });
  // A missing headline field reads as null on a malformed record.
  assert.equal(readingByName(panel, 'm_nofield').value, null);
  // A whitespace-only source name names nothing: flagged, with no time borrowed from the entry.
  assert.deepEqual(readingByName(panel, 'q_nofield'), {
    name: 'q_nofield', value: null, source: 'missing-source', at: null,
  });
  assert.ok(renderText(panel).split('\n').includes('m0 = 0 [vitals @ ]'));
});

test('panelData and renderText never mutate the snapshot', () => {
  const before = structuredClone(snap);
  const panel = panelData(snap, 'R1');
  panelData(snap, 'R7');
  renderText(panel);
  assert.deepEqual(snap, before);
  // Readings are fresh objects: scribbling on one touches no record.
  panel.readings[0].value = 'scribbled';
  panel.moves.push('scribbled');
  assert.deepEqual(snap, before);
  // Two calls, equal panels, distinct containers.
  const a = panelData(snap, 'R1');
  const b = panelData(snap, 'R1');
  assert.deepEqual(a, b);
  assert.notEqual(a.readings, b.readings);
  assert.notEqual(a.moves, b.moves);
  assert.notEqual(a.readings[0], b.readings[0]);
});
