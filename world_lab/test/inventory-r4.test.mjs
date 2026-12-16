// The inventory-r4 piece: the R4 THE FREE FLEET SEATS inventory panel.
// Every reading of the region with its source and age: one entry per
// unit/job/meter/machine/quest of the region, source/at from snapshot.sources,
// fires exactly firesFrom filtered to the region, moves strings only.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { COLLECTIONS, REGION_IDS, firesFrom } from '../src/feed/contract.js';
import { REGION_MOVES, panelData, renderText } from '../pieces/inventory-r4/panel.mjs';

const snap = JSON.parse(readFileSync(new URL('../data/snapshot/world.json', import.meta.url), 'utf8'));
const R4_COUNTS = { units: 20, jobs: 13, meters: 11, machines: 0, quests: 3 };
const R4_TOTAL = 47;

// A small contract-shaped snapshot: only the fields the panel reads.
function mini(overrides = {}) {
  return {
    schema: 'b4l-world/1',
    at: '2026-01-01T00:00:00Z',
    sources: {
      units: { name: 'u-src', at: '2026-01-01T00:00:10Z' },
      jobs: { name: 'j-src', at: '2026-01-01T00:00:20Z' },
      meters: { name: 'm-src', at: '2026-01-01T00:00:30Z' },
      machines: { name: 'ma-src', at: '2026-01-01T00:00:40Z' },
      quests: { name: 'q-src', at: '2026-01-01T00:00:50Z' },
    },
    regions: [{ id: 'R4', key: 'seats', name: 'The free fleet seats' }],
    units: [], jobs: [], meters: [], machines: [], quests: [],
    ...overrides,
  };
}
const unit = (id, region, extra = {}) => ({
  id, region, kind: 'free_seat', harness: 'h', machine: 'm', model: 'model-x',
  rating: 5, alive: 'working', full_power: true, why: '', held: '', row_now: '',
  score: 1, fail_rate: 0, done_7d: 0, subagents: true, stealth: false, free: true, ...extra,
});
const readingOf = (panel, name) => panel.readings.find((r) => r.name === name);

test('every R4 entity of the snapshot is listed, and no other region\'s', () => {
  const panel = panelData(snap, 'R4');
  assert.deepEqual(Object.keys(panel), ['region', 'readings', 'fires', 'moves']);
  assert.deepEqual(panel.region, { id: 'R4', key: 'seats', name: 'The free fleet seats' });
  // Counts cross-checked entity-by-entity against the snapshot itself.
  let total = 0;
  for (const coll of COLLECTIONS) {
    const want = snap[coll].filter((r) => r.region === 'R4').map((r) => `${coll}/${r.id}`);
    assert.equal(want.length, R4_COUNTS[coll], coll);
    total += want.length;
    const got = panel.readings.filter((r) => r.name.startsWith(`${coll}/`)).map((r) => r.name);
    assert.deepEqual(got, want, coll);
  }
  assert.equal(panel.readings.length, R4_TOTAL);
  assert.equal(total, R4_TOTAL);
  // Nothing from another region: every reading names an R4 entity of the snapshot.
  const r4Names = new Set(COLLECTIONS.flatMap(
    (c) => snap[c].filter((r) => r.region === 'R4').map((r) => `${c}/${r.id}`)));
  for (const r of panel.readings) assert.ok(r4Names.has(r.name), r.name);
  // Collection order follows the contract; ids that repeat across collections
  // stay distinct readings (strength_gap is both an R4 job and an R4 meter).
  assert.ok(readingOf(panel, 'jobs/strength_gap'));
  assert.ok(readingOf(panel, 'meters/strength_gap'));
  assert.notEqual(readingOf(panel, 'jobs/strength_gap'), readingOf(panel, 'meters/strength_gap'));
});

test('every reading carries its collection source and at verbatim from snapshot.sources', () => {
  const panel = panelData(snap, 'R4');
  for (const r of panel.readings) {
    assert.deepEqual(Object.keys(r), ['name', 'value', 'source', 'at'], r.name);
    const coll = r.name.split('/')[0];
    assert.equal(r.source, snap.sources[coll].name, r.name);
    assert.equal(r.at, snap.sources[coll].at, r.name);
    assert.equal(typeof r.value, 'string', r.name);
    assert.ok(r.value.length > 0, r.name);
  }
  // The jobs source names no read time in the cut: carried verbatim as '',
  // never replaced by the snapshot time or any other invention.
  const job = readingOf(panel, 'jobs/burn_modes');
  assert.equal(job.source, 'job table');
  assert.equal(job.at, '');
  // Value spot-checks, built only from each record's own fields.
  assert.equal(
    readingOf(panel, 'units/altair').value,
    'working | free_seat | muse-ember-1.1 | rating 8 | full_power false');
  assert.equal(readingOf(panel, 'meters/strength_gap').value, '13 RED');
  assert.equal(readingOf(panel, 'meters/free_power').value, '8 RED');
  assert.equal(readingOf(panel, 'jobs/burn_modes').value, 'enabled false | every_s 600 | owner engine');
  assert.ok(readingOf(panel, 'quests/t_26121518120775772a').value.startsWith('todo | '));
});

test('a collection with no source yields missing-source readings, never an invented one', () => {
  const noMeters = mini({
    meters: [{ id: 'm1', region: 'R4', value: 3, level: 'AMBER', target: 't', why: 'w' }],
  });
  delete noMeters.sources.meters;
  const panel = panelData(noMeters, 'R4');
  assert.deepEqual(panel.readings, [
    { name: 'meters/m1', value: '3 AMBER', source: 'missing-source', at: null },
  ]);
  // A nameless source entry is no source either: its at is not borrowed.
  const nameless = mini({
    units: [unit('u1', 'R4')],
    sources: {
      units: { name: '', at: '2026-01-01T00:00:10Z' },
      jobs: { name: 'j', at: '' }, meters: { name: 'm', at: '' },
      machines: { name: 'ma', at: '' }, quests: { name: 'q', at: '' },
    },
  });
  const panel2 = panelData(nameless, 'R4');
  assert.equal(panel2.readings[0].source, 'missing-source');
  assert.equal(panel2.readings[0].at, null);
  // The flag is visible in the rendered line, not hidden behind a guess.
  assert.equal(renderText(panel), 'meters/m1 = 3 AMBER [missing-source @ null]');
});

test('fires are exactly the region fires from firesFrom(snapshot)', () => {
  const panel = panelData(snap, 'R4');
  assert.deepEqual(panel.fires, firesFrom(snap).filter((f) => f.region === 'R4'));
  assert.equal(panel.fires.length, 8);
  assert.deepEqual(panel.fires.map((f) => f.id).sort(), [
    'meter:expert_skills', 'meter:free_power', 'meter:roster', 'meter:seat_effort',
    'meter:strength_gap', 'unit:engine_standin', 'unit:free_engine', 'unit:mira',
  ]);
  for (const f of panel.fires) assert.equal(f.region, 'R4');
  // A region with machines carries the machine fires (forced to R7 by the contract).
  const r7 = panelData(snap, 'R7');
  assert.deepEqual(r7.fires, firesFrom(snap).filter((f) => f.region === 'R7'));
  assert.ok(r7.fires.some((f) => f.id.startsWith('machine:')));
});

test('moves are strings only, copied per call, and nothing is executed', () => {
  const panel = panelData(snap, 'R4');
  assert.ok(Array.isArray(panel.moves));
  assert.ok(panel.moves.length > 0);
  for (const m of panel.moves) assert.equal(typeof m, 'string');
  assert.deepEqual(panel.moves, [...REGION_MOVES.R4]);
  assert.ok(Object.isFrozen(REGION_MOVES));
  assert.ok(Object.isFrozen(REGION_MOVES.R4));
  // Mutating a returned panel cannot poison the next call's moves.
  panel.moves.push('bogus move');
  panel.moves[0] = 'bogus move';
  assert.deepEqual(panelData(snap, 'R4').moves, [...REGION_MOVES.R4]);
  // Regions with no landed inventory piece name no moves yet (data only).
  assert.deepEqual(panelData(snap, 'R1').moves, []);
});

test('renderText emits one line per reading in the "<name> = <value> [<source> @ <at>]" shape', () => {
  const panel = panelData(snap, 'R4');
  const text = renderText(panel);
  const lines = text.split('\n');
  assert.equal(lines.length, panel.readings.length);
  assert.equal(lines.length, R4_TOTAL);
  for (const [i, r] of panel.readings.entries()) {
    assert.equal(lines[i], `${r.name} = ${r.value} [${r.source} @ ${r.at}]`, r.name);
    assert.match(lines[i], /^.+ = .+ \[.+ @ .*\]$/);
  }
  assert.equal(
    lines[0],
    'units/altair = working | free_seat | muse-ember-1.1 | rating 8 | full_power false [agent table @ 2026-12-15T19:31:27Z]');
  // The empty read time of the jobs source shows honestly, as an empty @.
  assert.ok(lines.some((l) => l === 'jobs/burn_modes = enabled false | every_s 600 | owner engine [job table @ ]'));
  assert.ok(!text.endsWith('\n'));
  // No readings, no lines.
  assert.equal(renderText(panelData(mini(), 'R4')), '');
  assert.equal(renderText({ readings: [] }), '');
});

test('an unknown region id throws RangeError, never a fabricated region', () => {
  assert.throws(() => panelData(snap, 'R99'), RangeError);
  assert.throws(() => panelData(snap, undefined), RangeError);
  assert.throws(() => panelData(snap, 'seats'), RangeError);
});

test('null fields print as - and a region absent from snapshot.regions falls back to the contract', () => {
  const s = mini({
    units: [unit('u1', 'R4', { rating: null, full_power: null, alive: 'waiting' })],
    meters: [{ id: 'm1', region: 'R4', value: null, level: 'GREEN', target: 't', why: 'w' }],
    machines: [{ id: 'ma1', region: 'R4', kind: 'k', state: 'ok', cpu_pct: null, ram_free_gb: 2, ram_total_gb: 9, disk_free_gb: null, gpu_pct: 0, why: '' }],
    quests: [{ id: 'q1', region: 'R4', title: 'a quest', status: 'todo', lane: 'free', assignee: '', difficulty: null, age_h: null }],
  });
  delete s.regions; // the contract's REGIONS still names R4
  const panel = panelData(s, 'R4');
  assert.deepEqual(panel.region, { id: 'R4', key: 'seats', name: 'The free fleet seats' });
  assert.equal(readingOf(panel, 'units/u1').value, 'waiting | free_seat | model-x | rating - | full_power -');
  assert.equal(readingOf(panel, 'meters/m1').value, '- GREEN');
  assert.equal(readingOf(panel, 'machines/ma1').value, 'ok | cpu - | ram_free 2 | disk_free - | gpu 0');
  assert.equal(readingOf(panel, 'quests/q1').value, 'todo | a quest');
});

test('a present false or 0 model prints verbatim, not as -', () => {
  // Regression (fix row t_2612160713043ce4b6): the units line used
  // `rec.model || '-'`, collapsing a present false/0 model to '-' while every
  // field around it goes through dash(), which only dashes null/undefined/''.
  const panel = panelData(mini({
    units: [
      unit('u-false', 'R4', { model: false }),
      unit('u-zero', 'R4', { model: 0 }),
      unit('u-null', 'R4', { model: null }),
      unit('u-empty', 'R4', { model: '' }),
      unit('u-missing', 'R4', { model: undefined }),
    ],
  }), 'R4');
  assert.equal(readingOf(panel, 'units/u-false').value,
    'working | free_seat | false | rating 5 | full_power true');
  assert.equal(readingOf(panel, 'units/u-zero').value,
    'working | free_seat | 0 | rating 5 | full_power true');
  // Controls: absent models still print '-', never a blank hole.
  assert.equal(readingOf(panel, 'units/u-null').value,
    'working | free_seat | - | rating 5 | full_power true');
  assert.equal(readingOf(panel, 'units/u-empty').value,
    'working | free_seat | - | rating 5 | full_power true');
  assert.equal(readingOf(panel, 'units/u-missing').value,
    'working | free_seat | - | rating 5 | full_power true');
});

test('all ten regions build, and their readings partition the snapshot entities', () => {
  let total = 0;
  for (const rid of REGION_IDS) {
    const panel = panelData(snap, rid);
    const want = COLLECTIONS.reduce(
      (n, c) => n + snap[c].filter((r) => r.region === rid).length, 0);
    assert.equal(panel.readings.length, want, rid);
    total += panel.readings.length;
    assert.deepEqual(panel.fires, firesFrom(snap).filter((f) => f.region === rid), rid);
    assert.equal(renderText(panel).split('\n').length, panel.readings.length === 0 ? 1 : panel.readings.length, rid);
  }
  const entities = COLLECTIONS.reduce((n, c) => n + snap[c].length, 0);
  assert.equal(total, entities);
});

test('a whitespace-only source name is no source, and a named source with no at reads null', () => {
  const s = mini({
    units: [unit('u1', 'R4')],
    meters: [{ id: 'm1', region: 'R4', value: 1, level: 'GREEN', target: 't', why: 'w' }],
  });
  s.sources.units = { name: '   ', at: '2026-01-01T00:00:10Z' };
  s.sources.meters = { name: 'm-src' }; // no at field at all
  const panel = panelData(s, 'R4');
  assert.deepEqual(readingOf(panel, 'units/u1'),
    { name: 'units/u1', value: 'working | free_seat | model-x | rating 5 | full_power true', source: 'missing-source', at: null });
  assert.equal(readingOf(panel, 'meters/m1').source, 'm-src');
  assert.equal(readingOf(panel, 'meters/m1').at, null);
});

test('renderText folds a line break carried in a value back to one line per reading', () => {
  const s = mini({
    quests: [{ id: 'q1', region: 'R4', title: 'first\nsecond\r\nthird', status: 'todo', lane: 'free', assignee: '', difficulty: 1, age_h: 1 }],
    units: [unit('u1', 'R4', { alive: '' })],
  });
  const panel = panelData(s, 'R4');
  // panelData keeps the title verbatim; only the rendering folds the break.
  assert.equal(readingOf(panel, 'quests/q1').value, 'todo | first\nsecond\r\nthird');
  const lines = renderText(panel).split('\n');
  assert.equal(lines.length, panel.readings.length);
  assert.ok(lines.some((l) => l.startsWith('quests/q1 = todo | first second third [q-src @ ')));
  // An empty-string field prints '-' like a null one, never a blank hole.
  assert.ok(readingOf(panel, 'units/u1').value.startsWith('- | free_seat'));
});

test('panelData never mutates the snapshot it reads', () => {
  const before = structuredClone(snap);
  const panel = panelData(snap, 'R4');
  renderText(panel);
  panel.region.name = 'vandalised';
  panel.readings[0].value = 'vandalised';
  assert.deepEqual(snap, before);
});

test('a snapshot with no collections at all yields an empty panel for a known region', () => {
  const panel = panelData({}, 'R4');
  assert.deepEqual(panel.region, { id: 'R4', key: 'seats', name: 'The free fleet seats' });
  assert.deepEqual(panel.readings, []);
  assert.deepEqual(panel.fires, []);
  assert.deepEqual(panel.moves, [...REGION_MOVES.R4]);
  assert.equal(renderText(panel), '');
});
