// The coverage piece (world_lab/pieces/coverage/): inventory-r10 (HQ) plus one coverage
// report joining inventory-r1..r10 — per region readings present / missing, units mapped /
// unmapped listed, and a single gap count that counts each gap once.
// Real snapshot at module top, the repo's test convention.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { COLLECTIONS, REGIONS, REGION_IDS, firesFrom } from '../src/feed/contract.js';
import { panelData, renderText, hqData } from '../pieces/coverage/inventory-r10.mjs';
import { coverageData, renderText as renderCoverage } from '../pieces/coverage/coverage.mjs';

const snap = JSON.parse(readFileSync(new URL('../data/snapshot/world.json', import.meta.url), 'utf8'));

const FULL_SOURCES = {
  units: { name: 'agent table', at: '2026-12-15T10:00:00Z' },
  jobs: { name: 'job table', at: '2026-12-15T11:00:00Z' },
  meters: { name: 'vitals', at: '2026-12-15T12:00:00Z' },
  machines: { name: 'machines feed', at: '2026-12-15T13:00:00Z' },
  quests: { name: 'board (open rows)', at: '2026-12-15T14:00:00Z' },
};

// A small synthetic snapshot: one mapped record per collection in R10 and R1, plus
// foreign-region noise. Overrides replace whole fields.
function synth(over = {}) {
  return {
    schema: 'b4l-world/1',
    at: '2026-12-15T19:34:26Z',
    sources: structuredClone(FULL_SOURCES),
    units: [
      { id: 'engine', region: 'R10', kind: 'lead', alive: 'working', model: 'm1', row_now: 'synthetic focus text' },
      { id: 'hunter', region: 'R1', kind: 'lead', alive: 'waiting', model: 'm2', row_now: '' },
    ],
    jobs: [
      { id: 'superleader', region: 'R10', owner: 'engine', every_s: 7200, enabled: true },
      { id: 'hunt_job', region: 'R1', owner: 'engine', every_s: 60, enabled: false },
    ],
    meters: [
      { id: 'retro_age', region: 'R10', value: 2, level: 'GREEN', target: 't', why: 'w' },
      { id: 'hot', region: 'R1', value: 9, level: 'RED', target: 't', why: 'hot' },
    ],
    machines: [
      { id: 'mach1', region: 'R7', kind: 'server', state: 'ok' },
    ],
    quests: [
      { id: 'q_r10', region: 'R10', title: 'hq ask', status: 'todo', lane: 'lead', assignee: 'engine', difficulty: 1, age_h: 1 },
      { id: 'q_r1', region: 'R1', title: 'hunt ask', status: 'blocked', lane: 'lead', assignee: 'engine', difficulty: 1, age_h: 2 },
    ],
    ...over,
  };
}

// ---- inventory-r10 ----

test('inventory-r10 lists every R10 entity in the snapshot and none from other regions', () => {
  const panel = panelData(snap, 'R10');
  assert.deepEqual(Object.keys(panel), ['region', 'readings', 'fires', 'moves']);
  assert.deepEqual(panel.region, { id: 'R10', key: 'hq', name: 'HQ: engine itself' });
  const expected = COLLECTIONS.flatMap((coll) => snap[coll].filter((r) => r.region === 'R10').map((r) => r.id));
  assert.deepEqual(panel.readings.map((r) => r.name), expected);
  assert.equal(panel.readings.length, 7, 'the 12-15 cut carries 7 R10 entities: 1 unit, 3 jobs, 3 meters');
  const counts = {};
  for (const coll of COLLECTIONS) counts[coll] = snap[coll].filter((r) => r.region === 'R10').length;
  assert.deepEqual(counts, { units: 1, jobs: 3, meters: 3, machines: 0, quests: 0 });
  // Default region is R10, and the panel is generic over the ten regions.
  assert.deepEqual(panelData(snap), panel);
  let total = 0;
  for (const id of REGION_IDS) {
    const p = panelData(snap, id);
    const exp = COLLECTIONS.flatMap((coll) => snap[coll].filter((r) => r.region === id).map((r) => r.id));
    assert.deepEqual(p.readings.map((r) => r.name), exp, id);
    total += p.readings.length;
  }
  assert.equal(total, 497, 'the ten panels partition the snapshot');
});

test('inventory-r10 readings carry source and at from snapshot.sources', () => {
  const panel = panelData(snap, 'R10');
  const byName = new Map(panel.readings.map((r) => [r.name, r]));
  assert.deepEqual(byName.get('engine'), {
    name: 'engine', value: 'working', source: 'agent table', at: '2026-12-15T19:31:27Z',
  });
  assert.deepEqual(byName.get('memory_use'), {
    name: 'memory_use', value: 71, source: 'vitals', at: '2026-12-15T18:43:52Z',
  });
  // The cut jobs feed names its source but no read time: carried verbatim, never filled in.
  assert.deepEqual(byName.get('superleader'), {
    name: 'superleader', value: true, source: 'job table', at: '',
  });
  assert.equal(byName.get('memory_lint_feed').value, false);
  assert.equal(byName.get('retro_age').value, 1.7);
  for (const r of panel.readings) {
    assert.deepEqual(Object.keys(r), ['name', 'value', 'source', 'at'], r.name);
  }
});

test('inventory-r10 flags a collection with no source as missing-source, never invented', () => {
  const s = synth({ sources: { units: { name: 'agent table', at: '2026-12-15T10:00:00Z' } } });
  const byName = new Map(panelData(s, 'R10').readings.map((r) => [r.name, r]));
  assert.deepEqual(
    { source: byName.get('superleader').source, at: byName.get('superleader').at },
    { source: 'missing-source', at: null },
  );
  assert.deepEqual(
    { source: byName.get('retro_age').source, at: byName.get('retro_age').at },
    { source: 'missing-source', at: null },
  );
  assert.equal(byName.get('engine').source, 'agent table', 'a sourced collection is untouched');
  // A named source with no read time keeps its name; the time reads null, never a guess.
  const timeless = synth({ sources: { ...FULL_SOURCES, meters: { name: 'vitals' } } });
  const meter = new Map(panelData(timeless, 'R10').readings.map((r) => [r.name, r])).get('retro_age');
  assert.deepEqual({ source: meter.source, at: meter.at }, { source: 'vitals', at: null });
});

test('inventory-r10 fires are exactly firesFrom filtered to R10', () => {
  const panel = panelData(snap, 'R10');
  assert.deepEqual(panel.fires, firesFrom(snap).filter((f) => f.region === 'R10'));
  assert.deepEqual(panel.fires.map((f) => f.id), ['meter:memory_use', 'meter:memory_health']);
  const s = synth({});
  assert.deepEqual(panelData(s, 'R10').fires, firesFrom(s).filter((f) => f.region === 'R10'));
  assert.deepEqual(panelData(s, 'R10').fires, [], 'synthetic R10 has no fire: engine working, meter GREEN');
  assert.deepEqual(panelData(s, 'R1').fires.map((f) => f.id), ['meter:hot', 'quest:q_r1']);
});

test('inventory-r10 moves are strings only and nothing is executed', () => {
  for (const id of REGION_IDS) {
    const panel = panelData(snap, id);
    assert.ok(Array.isArray(panel.moves), id);
    assert.ok(panel.moves.every((m) => typeof m === 'string'), id);
  }
  // No move list exists in this repo (plan section 2 lives on the hub): empty, never invented.
  assert.deepEqual(panelData(snap, 'R10').moves, []);
});

test('hqData reports focus, open asks and corrections by kind honestly', () => {
  const hq = hqData(snap);
  assert.deepEqual(Object.keys(hq), ['focus', 'openAsks', 'correctionsByKind']);
  // Focus: the engine unit's row_now text as cut (the snapshot's only such field).
  assert.equal(hq.focus, snap.units.find((u) => u.id === 'engine').row_now);
  // Open asks: snapshot quests are the open rows; none is R10 in the cut.
  assert.equal(hq.openAsks, 0);
  // No corrections collection exists in the contract: absent reads null, never {} or guesses.
  assert.equal(hq.correctionsByKind, null);

  const s = synth({});
  assert.equal(hqData(s).focus, 'synthetic focus text');
  assert.equal(hqData(s).openAsks, 1, 'the synthetic R10 quest is one open ask');
  const noEngine = synth({ units: [{ id: 'hunter', region: 'R1', kind: 'lead', alive: 'waiting', row_now: 'x' }] });
  assert.equal(hqData(noEngine).focus, null, 'no engine unit, no focus — never invented');
  assert.throws(() => hqData(null), TypeError);
});

test('inventory-r10 renderText emits one line per reading in shape', () => {
  const panel = panelData(snap, 'R10');
  const text = renderText(panel);
  const lines = text.split('\n');
  assert.equal(lines.length, panel.readings.length);
  assert.ok(lines.includes('engine = working [agent table @ 2026-12-15T19:31:27Z]'));
  assert.ok(lines.includes('superleader = true [job table @ ]'));
  assert.ok(lines.includes('memory_use = 71 [vitals @ 2026-12-15T18:43:52Z]'));
  assert.equal(renderText({ readings: [] }), '');
  assert.equal(renderText(null), '');
  assert.equal(renderText({}), '');
});

test('inventory-r10 rejects unknown regions and missing snapshots', () => {
  assert.throws(() => panelData(snap, 'R99'), RangeError);
  assert.throws(() => panelData(snap, 'r10'), RangeError);
  assert.throws(() => panelData(null, 'R10'), TypeError);
  assert.throws(() => panelData(undefined), TypeError);
});

test('inventory-r10 never mutates the snapshot it reads', () => {
  const before = structuredClone(snap);
  const s = synth({});
  const sBefore = structuredClone(s);
  for (const id of REGION_IDS) panelData(snap, id);
  renderText(panelData(snap, 'R10'));
  hqData(snap);
  panelData(s, 'R10');
  hqData(s);
  assert.deepEqual(snap, before);
  assert.deepEqual(s, sBefore);
});

// ---- coverage ----

test('coverage joins inventory-r1 to inventory-r10 with present and expected counts per region', () => {
  const report = coverageData(snap);
  assert.deepEqual(report.regions.map((r) => r.id), [...REGION_IDS]);
  const expectedByRegion = [73, 6, 86, 47, 10, 56, 34, 170, 8, 7];
  report.regions.forEach((entry, i) => {
    const id = REGION_IDS[i];
    const independent = COLLECTIONS.reduce(
      (n, coll) => n + snap[coll].filter((r) => r.region === id).length, 0,
    );
    assert.equal(entry.expected, expectedByRegion[i], `${id} expected`);
    assert.equal(entry.expected, independent, `${id} expected cross-checked off the snapshot`);
    assert.equal(entry.present, entry.expected, `${id} present equals expected`);
    assert.deepEqual(entry.missing, [], `${id} missing`);
    assert.deepEqual(entry.extra, [], `${id} extra`);
    assert.deepEqual(entry.region, REGIONS.find((r) => r.id === id), `${id} region object`);
  });
  assert.deepEqual(report.regions.find((r) => r.id === 'R10').counts,
    { units: 1, jobs: 3, meters: 3, machines: 0, quests: 0 });
  assert.equal(report.totals.records, 497);
  assert.equal(report.totals.readingsPresent, 497);
  assert.equal(report.totals.fires, firesFrom(snap).length);
  assert.equal(report.totals.fires, 24);
  // Moves total is the owning panels' data-only lists summed once each (r1 4 + r3 4 +
  // r4 6 + r5 5 + r6 3 job ids + r8 8 on the cut); R10 names none.
  assert.equal(report.totals.moves, report.regions.reduce((n, r) => n + r.moves, 0));
  assert.equal(report.totals.moves, 30);
  assert.equal(report.regions.find((r) => r.id === 'R10').moves, 0);
  assert.deepEqual(report.hq, hqData(snap));
  assert.equal(report.gapCount, 0, 'the cut snapshot is fully covered');
  assert.deepEqual(report.gaps, []);
  assert.deepEqual(report.unmappedUnits, []);
  // Region wording comes from the snapshot's own regions, else the contract's.
  const custom = coverageData(synth({ regions: [{ id: 'R10', key: 'hq', name: 'Custom HQ name' }] }));
  assert.equal(custom.regions.find((r) => r.id === 'R10').region.name, 'Custom HQ name');
  assert.equal(custom.regions.find((r) => r.id === 'R1').region.name, 'Engine and hunts');
});

test('coverage counts each gap once', () => {
  // One unmapped unit and one unmapped job: each is one gap, listed once, and the
  // unit is not double-counted via the unmappedUnits list or any region's missing list.
  const s = synth({
    units: [
      { id: 'engine', region: 'R10', kind: 'lead', alive: 'working', model: 'm1', row_now: 'f' },
      { id: 'lost_unit', region: 'R99', kind: 'free_seat', alive: 'waiting', model: 'm', row_now: '' },
      { id: 'no_region_unit', kind: 'free_seat', alive: 'waiting', model: 'm', row_now: '' },
    ],
    jobs: [
      { id: 'lost_job', region: 'R99', owner: 'engine', every_s: 60, enabled: true },
      { id: 'superleader', region: 'R10', owner: 'engine', every_s: 7200, enabled: true },
    ],
  });
  const report = coverageData(s);
  assert.equal(report.unmappedRecords.length, 3);
  assert.equal(report.gapCount, 3, 'three uncovered records, each counted once');
  assert.equal(report.gaps.filter((g) => g.id === 'lost_unit').length, 1);
  assert.equal(report.gaps.filter((g) => g.id === 'no_region_unit').length, 1);
  assert.equal(report.gaps.filter((g) => g.id === 'lost_job').length, 1);
  assert.ok(report.regions.every((r) => r.missing.length === 0),
    'unmapped records are not also counted as per-region missing readings');
  assert.equal(report.totals.records, 3 + 2 + 2 + 1 + 2); // malformed region records still count as records
  assert.equal(report.totals.recordsMapped, 7);
  assert.equal(report.totals.readingsPresent, 7);
});

test('coverage lists unmapped units', () => {
  const s = synth({
    units: [
      { id: 'engine', region: 'R10', kind: 'lead', alive: 'working', model: 'm1', row_now: 'f' },
      { id: 'lost_unit', region: 'R99', kind: 'free_seat', alive: 'waiting', model: 'm', row_now: '' },
      { id: 'no_region_unit', kind: 'free_seat', alive: 'waiting', model: 'm', row_now: '' },
    ],
  });
  const report = coverageData(s);
  assert.deepEqual(report.unmappedUnits.map((u) => u.id), ['lost_unit', 'no_region_unit']);
  assert.deepEqual(report.unmappedUnits[0], { id: 'lost_unit', region: 'R99' });
  assert.equal(report.unmappedUnits[1].region, undefined);
  assert.equal(report.totals.units, 3);
  assert.equal(report.totals.unitsMapped, 1);
  assert.equal(report.totals.unitsUnmapped, 2);
  const text = renderCoverage(report);
  assert.ok(text.includes('lost_unit'), 'renderText lists the unmapped units');
  assert.ok(text.includes('no_region_unit'), 'renderText lists the unmapped units');

  const clean = coverageData(snap);
  assert.deepEqual(clean.unmappedUnits, [], 'the real snapshot maps every unit');
  assert.equal(clean.totals.unitsMapped, 77);
});

test('coverage treats malformed records as single unmapped gaps', () => {
  const s = synth({
    regions: 'not-an-array', // a stray regions value must not crash a sibling panel
    units: [
      { id: 'engine', region: 'R10', kind: 'lead', alive: 'working', model: 'm1', row_now: 'f' },
      null,
      { region: 'R1', kind: 'free_seat', alive: 'waiting' },
      { id: '', region: 'R1', kind: 'free_seat', alive: 'waiting' },
    ],
    jobs: [
      { id: 5, region: 'R1', owner: 'engine', every_s: 60, enabled: true },
      { id: 'superleader', region: 'R10', owner: 'engine', every_s: 7200, enabled: true },
    ],
  });
  const report = coverageData(s);
  assert.equal(report.unmappedRecords.length, 4, 'null, id-less, empty-id and numeric-id records');
  assert.equal(report.gapCount, 4, 'each malformed record is one gap, never missing-plus-extra');
  assert.ok(report.regions.every((r) => r.missing.length === 0 && r.extra.length === 0));
  assert.equal(report.totals.present ?? report.totals.readingsPresent,
    COLLECTIONS.reduce((n, c) => n + (c === 'units' ? 1 : c === 'jobs' ? 1 : s[c].length), 0));
});

test('coverage reports missing-source readings without counting them as entity gaps', () => {
  const report = coverageData(snap);
  // Every jobs reading (239) carries the cut's empty jobs read time: present in the
  // world with a visible hole, reported here, not an entity gap.
  assert.equal(report.totals.missingSourceReadings, 239);
  assert.equal(report.regions.find((r) => r.id === 'R10').missingSourceReadings, 3);
  assert.equal(report.gapCount, 0);
  // A synthetic snapshot with complete sources reports zero.
  const clean = coverageData(synth({}));
  assert.equal(clean.totals.missingSourceReadings, 0);
  assert.equal(clean.gapCount, 0);
});

test('coverage renderText emits one line per region plus TOTAL and HQ lines', () => {
  const report = coverageData(snap);
  const text = renderCoverage(report);
  const lines = text.split('\n');
  assert.equal(lines.length, 12, 'ten region lines, one TOTAL, one HQ');
  assert.ok(lines[0].startsWith('R1 present=73 expected=73 missing=0 extra=0'));
  assert.ok(lines[9].startsWith('R10 present=7 expected=7 missing=0 extra=0'));
  const total = lines.find((l) => l.startsWith('TOTAL'));
  assert.ok(total.includes('gaps=0'), total);
  assert.ok(total.includes('present=497'), total);
  const hq = lines.find((l) => l.startsWith('HQ'));
  assert.ok(hq.includes('open_asks=0'), hq);
  assert.ok(hq.includes('corrections=missing'), hq);
  assert.equal(renderCoverage(null), '');
  assert.equal(renderCoverage({}), '');
});

test('coverage never mutates the snapshot and repeat calls agree', () => {
  const before = structuredClone(snap);
  const s = synth({});
  const sBefore = structuredClone(s);
  const first = coverageData(snap);
  renderCoverage(first);
  assert.deepEqual(coverageData(snap), first);
  coverageData(s);
  assert.deepEqual(snap, before);
  assert.deepEqual(s, sBefore);
  assert.throws(() => coverageData(null), TypeError);
  assert.throws(() => coverageData(undefined), TypeError);
});

test('coverage matches a bare prefixed-looking id whole, never a missing plus an extra pair', () => {
  // The phone seat's defect (row t_261216081229e9207d): R10 units ['unit:5','5'], both
  // present in the region and both emitted by the r10 panel under their bare ids. The
  // name 'unit:5' reads as a prefixed form (id '5', collection 'units'), so hint-first
  // matching spent the unit '5' record on the reading 'unit:5' and left the unit
  // 'unit:5' record unpaired (one missing) beside the bare reading '5' (one extra).
  // A reading names the record whose id is its whole name; that record is present and
  // emitted, so it is neither missing nor extra.
  const s = synth({
    units: [
      { id: 'engine', region: 'R10', kind: 'lead', alive: 'working', model: 'm1', row_now: 'f' },
      { id: 'unit:5', region: 'R10', kind: 'worker', alive: 'working', model: 'm', row_now: '' },
      { id: '5', region: 'R10', kind: 'worker', alive: 'waiting', model: 'm', row_now: '' },
    ],
  });
  // The panel really emits both, under those names: the defect is the join, not the panel.
  const names = panelData(s, 'R10').readings.map((r) => r.name);
  assert.ok(names.includes('unit:5'), 'the panel emits the prefixed-looking id whole');
  assert.ok(names.includes('5'), 'and it emits the short id beside it');
  const report = coverageData(s);
  const r10 = report.regions.find((r) => r.id === 'R10');
  assert.deepEqual(r10.missing, [], 'the unit unit:5 is present and emitted, so not missing');
  assert.deepEqual(r10.extra, [], 'the reading 5 is emitted and present, so not extra');
  assert.equal(r10.present, r10.expected, 'both units are read, so neither is a gap');
  assert.equal(report.gapCount, 0, 'the two units are paired, no gap entry either way');
});

test('coverage pairs a prefixed-looking id in every region, hinting only where the owner prefixes', () => {
  // The same two ids in all ten regions: r4 (<collection>/), r5 (<singular>:), r7
  // (<collection>:') prefix a name, the seven other panels emit the record id verbatim.
  // A prefixed panel must still strip its prefix (the hint keeps a repeated id in the
  // right collection); a bare panel must not strip at all, or the id that looks prefixed
  // steals the shorter record's row and both become gaps.
  const s = synth({
    units: REGION_IDS.flatMap((id) => [
      { id: 'unit:5', region: id, kind: 'worker', alive: 'working', model: 'm', row_now: '' },
      { id: '5', region: id, kind: 'worker', alive: 'waiting', model: 'm', row_now: '' },
    ]),
    jobs: [],
    meters: [],
    machines: [],
    quests: [],
  });
  const report = coverageData(s);
  assert.deepEqual(report.regions.map((r) => r.id), [...REGION_IDS]);
  assert.deepEqual(report.regions.map((r) => r.missing), REGION_IDS.map(() => []),
    'every region pairs both units: no missing reading anywhere');
  assert.deepEqual(report.regions.map((r) => r.extra), REGION_IDS.map(() => []),
    'every region pairs both units: no extra reading anywhere');
  assert.equal(report.totals.readingsPresent, 20, 'ten regions, two units each');
  assert.equal(report.totals.units, 20);
  assert.equal(report.gapCount, 0);
});

test('coverage keeps a prefixed reading naming its own collection beside a repeated id', () => {
  // The fix must not swing the other way: r5 writes names as the fire ids do (unit:<id>,
  // meter:<id>), so a repeated id stays two readings only when the hint still resolves
  // the collection. Stopping the strip for a prefixed panel would pair the first reading
  // and report the second as missing-plus-extra.
  const s = synth({
    units: [{ id: '5', region: 'R5', kind: 'worker', alive: 'working', model: 'm', row_now: '' }],
    jobs: [],
    meters: [{ id: '5', region: 'R5', value: 1, level: 'GREEN', target: 't', why: 'w' }],
    machines: [],
    quests: [],
  });
  const report = coverageData(s);
  const r5 = report.regions.find((r) => r.id === 'R5');
  assert.deepEqual(r5.missing, [], 'the unit and the meter sharing id 5 are both present');
  assert.deepEqual(r5.extra, [], 'unit:5 and meter:5 are both emitted and paired');
  assert.equal(r5.present, r5.expected, 'two readings, two records');
  assert.equal(report.gapCount, 0);
});
