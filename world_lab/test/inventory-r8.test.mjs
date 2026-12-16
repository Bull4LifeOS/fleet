// The inventory-r8 piece (world_lab/pieces/inventory-r8): the R8 THE BOARD AND THE PLAN
// inventory panel — every reading of the region with its source and age, the region's fires,
// and its move names as data only. Real snapshot at module top, the repo's test convention.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { COLLECTIONS, REGION_IDS, firesFrom } from '../src/feed/contract.js';
import { MOVES_BY_REGION, panelData, renderText } from '../pieces/inventory-r8/panel.js';

const snap = JSON.parse(readFileSync(new URL('../data/snapshot/world.json', import.meta.url), 'utf8'));
const COLLS = [...COLLECTIONS];
// The primary field each collection's reading carries as its value (panel.js contract).
const VALUE_FIELD = { units: 'alive', jobs: 'enabled', meters: 'value', machines: 'state', quests: 'status' };

// A small synthetic snapshot: one decoy per collection besides the R8 records, distinct
// sources per collection so a wrong lookup cannot pass by coincidence.
function small() {
  return {
    schema: 'b4l-world/1', at: '2026-12-15T19:34:26Z',
    sources: {
      units: { name: 'unit-src', at: 'at-units' },
      jobs: { name: 'job-src', at: 'at-jobs' },
      meters: { name: 'meter-src', at: 'at-meters' },
      machines: { name: 'machine-src', at: 'at-machines' },
      quests: { name: 'quest-src', at: 'at-quests' },
    },
    regions: snap.regions,
    units: [
      { id: 'u_r8', region: 'R8', kind: 'lead', alive: 'stopped' },
      { id: 'u_r1', region: 'R1', kind: 'lead', alive: 'working' },
    ],
    jobs: [
      { id: 'j_r8', region: 'R8', owner: 'engine', every_s: 60, enabled: true },
      { id: 'j_r2', region: 'R2', owner: 'bot', every_s: 60, enabled: false },
    ],
    meters: [
      { id: 'm_r8', region: 'R8', value: 7, level: 'GREEN', target: '', why: '' },
      { id: 'm_r8red', region: 'R8', value: null, level: 'RED', target: '', why: 'bad' },
      { id: 'm_r1', region: 'R1', value: 1, level: 'RED', target: '', why: 'bad' },
    ],
    machines: [
      { id: 'mach_r8', region: 'R8', kind: 'laptop', state: 'down' },
      { id: 'mach_r7', region: 'R7', kind: 'laptop', state: 'down' },
    ],
    quests: [
      { id: 'q_r8', region: 'R8', title: 'board work', status: 'blocked', lane: 'free', assignee: '', difficulty: 2, age_h: 1 },
      { id: 'q_r1', region: 'R1', title: 'other work', status: 'blocked', lane: 'free', assignee: '', difficulty: 2, age_h: 1 },
    ],
  };
}

// ---------- shape + region ----------

test('panel shape is exactly {region, readings, fires, moves} and region is the id string', () => {
  const panel = panelData(snap, 'R8');
  assert.deepEqual(Object.keys(panel), ['region', 'readings', 'fires', 'moves']);
  assert.equal(panel.region, 'R8');
});

test('an unknown region id is refused, never silently answered', () => {
  assert.throws(() => panelData(snap, 'R11'), RangeError);
  assert.throws(() => panelData(snap, 'r8'), RangeError);
  assert.throws(() => panelData(snap, ''), RangeError);
  assert.throws(() => panelData(snap), RangeError);
});

test('a missing snapshot is refused', () => {
  assert.throws(() => panelData(null, 'R8'), TypeError);
  assert.throws(() => panelData(undefined, 'R8'), TypeError);
  assert.throws(() => panelData('snapshot', 'R8'), TypeError);
});

// ---------- rule 1: every R8 entity, none from other regions ----------

test('R8 readings: 170 total, per-collection counts cross-checked against the snapshot', () => {
  const panel = panelData(snap, 'R8');
  // Literal pins measured from the cut (2026-12-15T19:34:26Z): units 0/77, jobs 96/239,
  // meters 23/76, machines 0/5, quests 51/100.
  const pinned = { units: 0, jobs: 96, meters: 23, machines: 0, quests: 51 };
  assert.equal(panel.readings.length, 170);
  // Segments follow contract collection order; snapshot order within a collection.
  let at = 0;
  for (const coll of COLLS) {
    const own = snap[coll].filter((r) => r.region === 'R8');
    assert.equal(own.length, pinned[coll], `${coll} pinned count`);
    const seg = panel.readings.slice(at, at + own.length);
    at += own.length;
    assert.deepEqual(seg.map((r) => r.name), own.map((r) => r.id), `${coll} names in snapshot order`);
    assert.deepEqual(seg.map((r) => r.value), own.map((r) => r[VALUE_FIELD[coll]]), `${coll} values are the primary field`);
  }
  assert.equal(at, panel.readings.length);
});

test('no reading comes from another region, for R8 and for every region', () => {
  for (const regionId of REGION_IDS) {
    const panel = panelData(snap, regionId);
    const expectedTotal = COLLS.reduce((n, coll) => n + snap[coll].filter((r) => r.region === regionId).length, 0);
    assert.equal(panel.readings.length, expectedTotal, regionId);
    // Names as a multiset equal exactly this region's ids across all collections.
    const expectedNames = COLLS.flatMap((coll) => snap[coll].filter((r) => r.region === regionId).map((r) => r.id));
    assert.deepEqual([...panel.readings.map((r) => r.name)].sort(), [...expectedNames].sort(), regionId);
  }
});

test('synthetic snapshot: exactly the R8 records, one per collection segment, decoys excluded', () => {
  const panel = panelData(small(), 'R8');
  assert.deepEqual(panel.readings, [
    { name: 'u_r8', value: 'stopped', source: 'unit-src', at: 'at-units' },
    { name: 'j_r8', value: true, source: 'job-src', at: 'at-jobs' },
    { name: 'm_r8', value: 7, source: 'meter-src', at: 'at-meters' },
    { name: 'm_r8red', value: null, source: 'meter-src', at: 'at-meters' },
    { name: 'mach_r8', value: 'down', source: 'machine-src', at: 'at-machines' },
    { name: 'q_r8', value: 'blocked', source: 'quest-src', at: 'at-quests' },
  ]);
});

// ---------- rule 2: source/at from snapshot.sources, missing-source flag ----------

test('every real reading carries the source and at of its collection, copied verbatim', () => {
  const panel = panelData(snap, 'R8');
  let at = 0;
  for (const coll of COLLS) {
    const own = snap[coll].filter((r) => r.region === 'R8');
    const seg = panel.readings.slice(at, at + own.length);
    at += own.length;
    for (const r of seg) {
      assert.deepEqual(Object.keys(r), ['name', 'value', 'source', 'at']);
      assert.equal(r.source, snap.sources[coll].name, `${coll}/${r.name}`);
      assert.equal(r.at, snap.sources[coll].at, `${coll}/${r.name}`);
    }
  }
  // The real jobs source names no read time: copied as '', never filled in.
  const job = panel.readings.find((r) => r.name === 'left_running_feed');
  assert.deepEqual(job, { name: 'left_running_feed', value: false, source: 'job table', at: '' });
  // Null meter values stay null (never 0, never invented).
  for (const id of ['round', 'closed_lanes', 'repo_identity', 'card_share']) {
    assert.equal(panel.readings.find((r) => r.name === id).value, null, id);
  }
});

test('a collection with no source yields missing-source readings, with no invented time', () => {
  const s = small();
  delete s.sources.jobs; // no entry at all
  s.sources.meters = { at: 'at-meters' }; // entry without a name
  s.sources.quests = { name: '', at: 'at-quests' }; // entry with an empty name
  const panel = panelData(s, 'R8');
  const byName = Object.fromEntries(panel.readings.map((r) => [r.name, r]));
  assert.deepEqual(
    (({ source, at }) => ({ source, at }))(byName.j_r8),
    { source: 'missing-source', at: null },
  );
  // A recorded time is still the snapshot's own; only the name is flagged missing.
  assert.equal(byName.m_r8.source, 'missing-source');
  assert.equal(byName.m_r8.at, 'at-meters');
  assert.equal(byName.q_r8.source, 'missing-source');
  assert.equal(byName.q_r8.at, 'at-quests');
  // Collections that do name a source are untouched.
  assert.equal(byName.u_r8.source, 'unit-src');
  assert.equal(byName.mach_r8.source, 'machine-src');
});

test('with no sources at all every reading is flagged missing-source at null', () => {
  const s = small();
  delete s.sources;
  for (const r of panelData(s, 'R8').readings) {
    assert.equal(r.source, 'missing-source', r.name);
    assert.equal(r.at, null, r.name);
  }
});

// ---------- rule 3: fires exactly, moves strings only ----------

test('R8 fires are exactly firesFrom(snapshot) filtered to R8 (5 meter fires)', () => {
  const panel = panelData(snap, 'R8');
  const expected = firesFrom(snap).filter((f) => f.region === 'R8');
  assert.deepEqual(panel.fires, expected);
  assert.deepEqual(panel.fires.map((f) => f.id), [
    'meter:bridges', 'meter:master_reds', 'meter:workflow_yield', 'meter:one_place', 'meter:blocked_orphans',
  ]);
  assert.ok(panel.fires.every((f) => f.level === 'AMBER'));
});

test('fires for every region are exactly the contract rule filtered to that region', () => {
  for (const regionId of REGION_IDS) {
    assert.deepEqual(
      panelData(snap, regionId).fires,
      firesFrom(snap).filter((f) => f.region === regionId),
      regionId,
    );
  }
});

test('synthetic fires: meter, unit and blocked-quest fires of R8; the machine fire stays R7 (contract)', () => {
  const panel = panelData(small(), 'R8');
  assert.deepEqual(panel.fires.map((f) => f.id), ['meter:m_r8red', 'unit:u_r8', 'quest:q_r8']);
});

test('moves are strings only, data only, and copy-isolated from the frozen table', () => {
  const panel = panelData(snap, 'R8');
  assert.ok(panel.moves.length > 0);
  for (const m of panel.moves) assert.equal(typeof m, 'string', JSON.stringify(m));
  assert.deepEqual(panel.moves, [...MOVES_BY_REGION.R8]);
  assert.ok(Object.isFrozen(MOVES_BY_REGION));
  assert.ok(Object.isFrozen(MOVES_BY_REGION.R8));
  panel.moves.push('hacked_move');
  const again = panelData(snap, 'R8');
  assert.ok(!again.moves.includes('hacked_move'), 'mutating a returned moves array must not poison later panels');
  // Other regions name no moves in this piece (see README CONTRACT ASK).
  assert.deepEqual(panelData(snap, 'R1').moves, []);
});

test('a partial snapshot (missing collections) reads as empty segments, never a crash', () => {
  const panel = panelData({ schema: 'b4l-world/1', at: 'x', sources: {} }, 'R8');
  assert.deepEqual(panel.readings, []);
  assert.deepEqual(panel.fires, []);
});

test('a partial snapshot with explicitly null/undefined collections reads them as empty for fires', () => {
  const empty = panelData({
    schema: 'b4l-world/1', at: 'x', sources: {},
    units: null, jobs: undefined, meters: null, machines: undefined, quests: null,
  }, 'R8');
  assert.deepEqual(empty.readings, []);
  assert.deepEqual(empty.fires, []);
  // A valid sibling collection still contributes its fires while null siblings read as empty.
  const s = small();
  s.units = null;
  s.jobs = undefined;
  s.machines = undefined;
  s.quests = null;
  assert.deepEqual(panelData(s, 'R8').fires.map((f) => f.id), ['meter:m_r8red']);
});

// ---------- rule 4: renderText ----------

test('renderText: one line per reading, literal "<name> = <value> [<source> @ <at>]" shape', () => {
  const panel = panelData(snap, 'R8');
  const text = renderText(panel);
  const lines = text.split('\n');
  assert.equal(lines.length, panel.readings.length);
  for (let i = 0; i < lines.length; i += 1) {
    const r = panel.readings[i];
    assert.equal(lines[i], `${r.name} = ${r.value} [${r.source} @ ${r.at}]`, r.name);
    assert.match(lines[i], /^.+ = .* \[.* @ .*]$/);
  }
  assert.ok(!text.endsWith('\n'), 'no trailing newline');
});

test('renderText: pinned first and last real R8 lines', () => {
  const lines = renderText(panelData(snap, 'R8')).split('\n');
  // First R8 reading: first R8 job (units segment is empty), jobs source at '' copied raw.
  assert.equal(lines[0], 'left_running_feed = false [job table @ ]');
  // Last R8 reading: last R8 quest in snapshot order.
  assert.equal(lines.at(-1), 't_2612151857098bc1e3 = todo [board (open rows) @ 2026-12-15T19:34:26Z]');
  // First meter line (after the 96 jobs): bridges value 0, vitals source.
  assert.equal(lines[96], 'bridges = 0 [vitals @ 2026-12-15T18:43:52Z]');
});

test('renderText on synthetic readings: null, missing-source and empty at print literally', () => {
  const panel = {
    readings: [
      { name: 'a', value: 1, source: 's', at: 'T' },
      { name: 'b', value: null, source: 'missing-source', at: null },
      { name: 'c', value: false, source: 'job table', at: '' },
    ],
  };
  assert.equal(
    renderText(panel),
    'a = 1 [s @ T]\nb = null [missing-source @ null]\nc = false [job table @ ]',
  );
  assert.equal(renderText({ readings: [] }), '');
});

test('renderText refuses a panel without a readings array', () => {
  assert.throws(() => renderText(null), TypeError);
  assert.throws(() => renderText({}), TypeError);
  assert.throws(() => renderText({ readings: 'x' }), TypeError);
});

// ---------- purity ----------

test('panelData and renderText never mutate the snapshot and return fresh objects', () => {
  const before = structuredClone(snap);
  const a = panelData(snap, 'R8');
  renderText(a);
  const b = panelData(snap, 'R8');
  assert.deepEqual(snap, before);
  assert.deepEqual(a, b);
  assert.notEqual(a.readings, b.readings);
  assert.notEqual(a.fires, b.fires);
  assert.notEqual(a.moves, b.moves);
  assert.notEqual(a.readings[0], b.readings[0]);
});
