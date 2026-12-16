// Tests for world_lab/pieces/region-scoreboard (row t_261216044658eec10b, W-world-g18).
//
// The oracle is independent of the piece: expected counts are plain filters over
// the snapshot (plus the contract's own firesFrom for fires), cross-checked
// against literal totals for the 2026-12-15 cut (77 units, 100 quests,
// 24 fires, 5 machines). Synthetic snapshots pin the edge rules.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { execFileSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';

import {
  buildScoreboard, updateScoreboard, applyScoreboardDelta,
  sizeClassOf, baseSizeOf, renderText, SCOREBOARD_KINDS,
} from '../pieces/region-scoreboard/region-scoreboard.mjs';
import { REGIONS, REGION_IDS, firesFrom, SCHEMA } from '../src/feed/contract.js';
import { DeltaError } from '../src/feed/apply.js';

const snap = JSON.parse(readFileSync(new URL('../data/snapshot/world.json', import.meta.url), 'utf8'));
const AT = '2026-12-16T00:00:00Z';

const unit = (id, region, alive = 'working') => ({
  id, region, kind: 'free_seat', harness: 'opencode', machine: 'desktop', model: 'm',
  rating: 1, alive, full_power: true, why: '', held: '0/0', row_now: '',
  score: 1, fail_rate: 0, done_7d: 0, subagents: true, stealth: false, free: true,
});
const quest = (id, region, status = 'todo') => ({
  id, region, title: `row ${id}`, status, lane: 'free', assignee: '', difficulty: 2, age_h: 1,
});
const machine = (id, region = 'R7', state = 'GREEN') => ({
  id, region, kind: 'desktop', state, cpu_pct: 1, ram_free_gb: 1, ram_total_gb: 9,
  disk_free_gb: 9, gpu_pct: 0, why: '',
});
const meter = (id, region, level = 'GREEN') => ({
  id, region, value: 1, level, target: 't', why: 'w',
});

function synth(overrides = {}) {
  return {
    schema: SCHEMA,
    at: AT,
    regions: structuredClone(REGIONS),
    sources: {
      units: { name: 'agent table', at: AT },
      jobs: { name: 'job table', at: AT },
      meters: { name: 'vitals', at: AT },
      machines: { name: 'machines feed', at: AT },
      quests: { name: 'board (open rows)', at: AT },
    },
    units: [unit('u1', 'R4'), unit('u2', 'R1')],
    jobs: [],
    meters: [meter('mt1', 'R2')],
    machines: [machine('mc1')],
    quests: [quest('q1', 'R2')],
    ...overrides,
  };
}
const delta = (seq, ops, at = AT) => ({ schema: SCHEMA, at, seq, ops });
const byId = (sb) => Object.fromEntries(sb.regions.map((r) => [r.id, r]));

test('all ten regions appear exactly once, in contract order', () => {
  const sb = buildScoreboard(snap);
  assert.equal(sb.regions.length, 10);
  assert.deepEqual(sb.regions.map((r) => r.id), [...REGION_IDS]);
  assert.equal(new Set(sb.regions.map((r) => r.id)).size, 10);
  for (const row of sb.regions) {
    const reg = REGIONS.find((r) => r.id === row.id);
    assert.equal(row.key, reg.key, row.id);
    assert.equal(row.name, reg.name, row.id);
  }
});

test('every total reconciles exactly with the input counts', () => {
  const sb = buildScoreboard(snap);
  const rows = byId(sb);

  // Independent oracle: plain filters straight off the snapshot.
  for (const rid of REGION_IDS) {
    const us = snap.units.filter((u) => u.region === rid);
    assert.equal(rows[rid].units.total, us.length, `${rid} units`);
    assert.equal(rows[rid].units.working, us.filter((u) => u.alive === 'working').length, `${rid} working`);
    assert.equal(rows[rid].units.waiting, us.filter((u) => u.alive === 'waiting').length, `${rid} waiting`);
    assert.equal(rows[rid].units.stopped, us.filter((u) => u.alive === 'stopped').length, `${rid} stopped`);
    const qs = snap.quests.filter((q) => q.region === rid);
    assert.equal(rows[rid].quests.total, qs.length, `${rid} quests`);
    for (const st of ['todo', 'claimed', 'blocked', 'done', 'void']) {
      assert.equal(rows[rid].quests[st], qs.filter((q) => q.status === st).length, `${rid} ${st}`);
    }
    assert.equal(rows[rid].machines.total, snap.machines.filter((m) => m.region === rid).length, `${rid} machines`);
    assert.equal(rows[rid].fires.total, firesFrom(snap).filter((f) => f.region === rid).length, `${rid} fires`);
  }

  // Literal totals for the 2026-12-15 cut.
  assert.deepEqual(sb.totals.units, { total: 77, alive: 73, working: 17, waiting: 56, stopped: 4, unknown: 0 });
  assert.deepEqual(sb.totals.quests, {
    total: 100, open: 100, todo: 67, claimed: 33, blocked: 0, done: 0, void: 0, unknown: 0,
  });
  assert.deepEqual(sb.totals.machines, { total: 5, byState: { GREEN: 3, RED: 2 } });
  assert.deepEqual(sb.totals.fires, {
    total: 24, RED: 3, AMBER: 21, unknown: 0,
    bySizeClass: { large: 3, small: 21, unknown: 0 }, sizeAtAge0: 33,
  });
  assert.deepEqual(rows.R4.units, { total: 20, alive: 17, working: 12, waiting: 5, stopped: 3, unknown: 0 });
  assert.deepEqual(rows.R1.quests, {
    total: 38, open: 38, todo: 26, claimed: 12, blocked: 0, done: 0, void: 0, unknown: 0,
  });
  assert.deepEqual(rows.R4.fires, {
    total: 8, RED: 2, AMBER: 6, unknown: 0,
    bySizeClass: { large: 2, small: 6, unknown: 0 }, sizeAtAge0: 14,
  });

  // Sums + unmapped == input lengths, per kind.
  assert.equal(sb.regions.reduce((n, r) => n + r.units.total, 0) + sb.unmapped.units, snap.units.length);
  assert.equal(sb.regions.reduce((n, r) => n + r.quests.total, 0) + sb.unmapped.quests, snap.quests.length);
  assert.equal(sb.regions.reduce((n, r) => n + r.machines.total, 0) + sb.unmapped.machines, snap.machines.length);
  assert.equal(sb.regions.reduce((n, r) => n + r.fires.total, 0) + sb.unmapped.fires, firesFrom(snap).length);
  assert.deepEqual(sb.input, { units: 77, jobs: 239, meters: 76, machines: 5, quests: 100, fires: 24 });
  assert.equal(sb.at, snap.at);
});

test('a region with zero of a kind shows 0 with its source named', () => {
  const sb = buildScoreboard(snap);
  const rows = byId(sb);
  assert.deepEqual(rows.R1.units, { total: 0, alive: 0, working: 0, waiting: 0, stopped: 0, unknown: 0 });
  assert.deepEqual(rows.R1.sources.units, { name: 'agent table', at: '2026-12-15T19:31:27Z', status: 'measured' });
  assert.equal(rows.R2.quests.total, 0);
  assert.equal(rows.R2.sources.quests.name, 'board (open rows)');
  assert.equal(rows.R1.machines.total, 0);
  assert.equal(rows.R1.sources.machines.name, 'machines feed');
  assert.equal(rows.R5.fires.total, 0);
  assert.equal(rows.R5.sources.fires.status, 'measured');
  assert.match(rows.R5.sources.fires.name, /firesFrom/);
  // Fires have no reader/time of their own: at is the missing-source sentinel
  // and provenance is the four derived-from collection sources. (Snapshot.at
  // must not sit on rows: every live delta advances it, which would mark
  // every row changed.)
  assert.equal(rows.R5.sources.fires.at, 'missing-source');
  assert.equal(rows.R5.sources.fires.derivedSources.meters.name, 'vitals');
  assert.equal(rows.R5.sources.fires.derivedSources.units.name, 'agent table');
  assert.equal(rows.R5.sources.fires.derivedSources.machines.at, '2026-12-10T22:09:52Z');
  // An empty-but-present collection measures 0 (not absent) in every region.
  const emptyUnits = buildScoreboard(synth({ units: [] }));
  assert.equal(byId(emptyUnits).R4.units.total, 0);
  assert.equal(byId(emptyUnits).R4.sources.units.status, 'measured');
  for (const row of sb.regions) {
    for (const kind of SCOREBOARD_KINDS) {
      assert.deepEqual(row.sources[kind], sb.sources[kind], `${row.id}/${kind} source matches global`);
    }
  }
});

test('a missing machines collection is no-reader, never 0-measured', () => {
  const s2 = synth();
  delete s2.machines;
  const sb = buildScoreboard(s2);
  assert.equal(sb.regions.length, 10);
  for (const row of sb.regions) {
    assert.equal(row.machines, null, row.id);
    assert.equal(row.sources.machines.status, 'no-reader', row.id);
    assert.ok(row.noReader.includes('machines'), row.id);
    // fires cannot be derived without machines either: also absent, not 0.
    assert.equal(row.fires, null, row.id);
  }
  assert.equal(sb.totals.machines, null);
  assert.equal(sb.totals.fires, null);
  assert.equal(sb.input.machines, null);
  assert.equal(sb.unmapped.machines, null);
  assert.deepEqual(sb.noReader, { kinds: ['machines', 'fires'], count: 2, cells: 20 });
  assert.equal(byId(sb).R6.units.total, 0); // units still measured (synth has none in R6)
  assert.equal(byId(sb).R4.units.total, 1);
  // A non-array collection value is absent the same way, never coerced to [].
  const badUnits = buildScoreboard(synth({ units: {} }));
  assert.equal(byId(badUnits).R4.units, null);
  assert.deepEqual(badUnits.noReader.kinds, ['units', 'fires']); // fires need units too
});

test('missing meters make fires no-reader while other kinds stay measured', () => {
  const s2 = synth();
  delete s2.meters;
  const sb = buildScoreboard(s2);
  for (const row of sb.regions) {
    assert.equal(row.fires, null, row.id);
    assert.notEqual(row.units, null, row.id);
    assert.notEqual(row.quests, null, row.id);
    assert.notEqual(row.machines, null, row.id);
  }
  assert.deepEqual(sb.noReader, { kinds: ['fires'], count: 1, cells: 10 });
  assert.equal(sb.input.fires, null);
  assert.equal(sb.input.meters, null);
});

test('a missing source is flagged missing-source but the measured count stands', () => {
  const s2 = synth();
  delete s2.sources.units;
  const sb = buildScoreboard(s2);
  assert.equal(byId(sb).R4.units.total, 1);
  assert.deepEqual(byId(sb).R4.sources.units, { name: 'missing-source', at: 'missing-source', status: 'measured' });
  assert.deepEqual(sb.noReader, { kinds: [], count: 0, cells: 0 });
  const blank = synth();
  blank.sources.units = { name: '   ', at: ' ' };
  assert.deepEqual(byId(buildScoreboard(blank)).R4.sources.units,
    { name: 'missing-source', at: 'missing-source', status: 'measured' });
});

test('unmapped and malformed records reconcile to the input length', () => {
  const s2 = synth({
    units: [unit('u1', 'R1'), unit('uX', 'R99'), null, 'junk'],
    quests: [quest('q1', 'R2'), quest('qX', '')],
    machines: [machine('mc1'), machine('mcX', 'R99', 'RED')],
  });
  const sb = buildScoreboard(s2);
  const rows = byId(sb);
  assert.equal(sb.input.units, 4);
  assert.equal(rows.R1.units.total, 1);
  assert.equal(sb.unmapped.units, 3);
  assert.equal(sb.totals.units.total, 1);
  assert.equal(sb.input.quests, 2);
  assert.equal(rows.R2.quests.total, 1);
  assert.equal(sb.unmapped.quests, 1);
  assert.equal(sb.input.machines, 2);
  assert.equal(rows.R7.machines.total, 1);
  assert.equal(sb.unmapped.machines, 1);
  // The R99 machine still burns as a contract fire in R7 (contract.js:112);
  // the GREEN R7 machine does not.
  assert.equal(rows.R7.fires.total, 1);
  assert.equal(sb.unmapped.fires, 0);
  for (const kind of ['units', 'quests', 'machines']) {
    const sum = sb.regions.reduce((n, r) => n + r[kind].total, 0);
    assert.equal(sum + sb.unmapped[kind], sb.input[kind], kind);
  }
  // Duplicate ids count per array entry, so lengths still reconcile.
  const dup = buildScoreboard(synth({ units: [unit('u1', 'R1'), unit('u1', 'R1')] }));
  assert.equal(byId(dup).R1.units.total, 2);
  assert.equal(dup.input.units, 2);
  // Non-record meters are excluded from fire derivation and counted, not
  // dropped silently: firesFrom dereferences entries and would mint phantom
  // undefined-region fires from primitives.
  const badMeters = buildScoreboard(synth({ meters: [null, 'junk', meter('mt1', 'R2', 'RED')] }));
  assert.equal(badMeters.input.meters, 3);
  assert.equal(badMeters.unmapped.meters, 2);
  assert.equal(badMeters.totals.unmapped.meters, 2);
  assert.equal(byId(badMeters).R2.fires.total, 1);
  assert.equal(badMeters.input.fires, 1);
});

test('unknown vocabularies are counted as unknown, never dropped', () => {
  const mNoState = machine('mc9');
  delete mNoState.state;
  const s2 = synth({
    units: [unit('u9', 'R1', 'sleeping'), unit('u8', 'R1', 'working')],
    quests: [quest('q9', 'R1', 'review'), quest('q8', 'R2', 'done'), quest('q7', 'R2', 'void')],
    machines: [mNoState],
    meters: [meter('mt9', 'R1', 'PURPLE'), meter('mt8', 'R2', 'GREEN')],
  });
  const sb = buildScoreboard(s2);
  const rows = byId(sb);
  assert.deepEqual(rows.R1.units, { total: 2, alive: 1, working: 1, waiting: 0, stopped: 0, unknown: 1 });
  assert.deepEqual(rows.R1.quests, {
    total: 1, open: 0, todo: 0, claimed: 0, blocked: 0, done: 0, void: 0, unknown: 1,
  });
  assert.deepEqual(rows.R2.quests, {
    total: 2, open: 0, todo: 0, claimed: 0, blocked: 0, done: 1, void: 1, unknown: 0,
  });
  assert.deepEqual(rows.R7.machines.byState, { '(missing)': 1 });
  assert.deepEqual(rows.R1.fires, {
    total: 1, RED: 0, AMBER: 0, unknown: 1,
    bySizeClass: { large: 0, small: 0, unknown: 1 }, sizeAtAge0: 0,
  });
});

test('applying a delta updates only the affected region row plus totals', () => {
  const before = synth();
  const sb0 = buildScoreboard(before);
  const res = applyScoreboardDelta(sb0, before, delta(1, [
    { op: 'upsert', coll: 'units', id: 'u1', value: { alive: 'waiting' } },
  ]));
  assert.deepEqual(res.changedRegions, ['R4']);
  assert.equal(res.totalsChanged, true);
  assert.notEqual(res.scoreboard, sb0);
  assert.equal(res.snapshot.seq, 1);
  for (const row of sb0.regions) {
    const next = byId(res.scoreboard)[row.id];
    if (row.id === 'R4') assert.notEqual(next, row);
    else assert.equal(next, row, `${row.id} row object reused`);
  }
  assert.equal(res.scoreboard.totals.units.working, 1);
  assert.equal(res.scoreboard.totals.units.waiting, 1);
  assert.deepEqual(res.scoreboard, buildScoreboard(res.snapshot));
  assert.deepEqual(sb0, buildScoreboard(before)); // prev never mutated
});

test('a delta that moves a unit changes exactly the two region rows', () => {
  const before = synth();
  const sb0 = buildScoreboard(before);
  const res = applyScoreboardDelta(sb0, before, delta(1, [
    { op: 'upsert', coll: 'units', id: 'u1', value: { region: 'R5' } },
  ]));
  assert.deepEqual(res.changedRegions, ['R4', 'R5']);
  assert.equal(res.totalsChanged, false);
  assert.equal(res.scoreboard.totals, sb0.totals);
  assert.deepEqual(res.scoreboard, buildScoreboard(res.snapshot));
});

test('a no-change delta changes nothing: the same scoreboard object', () => {
  const before = synth();
  const sb0 = buildScoreboard(before);
  const empty = applyScoreboardDelta(sb0, before, delta(1, []));
  assert.equal(empty.scoreboard, sb0);
  assert.deepEqual(empty.changedRegions, []);
  assert.equal(empty.totalsChanged, false);
  assert.equal(empty.snapshot.seq, 1);
  const same = applyScoreboardDelta(sb0, before, delta(1, [
    { op: 'upsert', coll: 'units', id: 'u1', value: { alive: 'working', region: 'R4' } },
  ]));
  assert.equal(same.scoreboard, sb0);
  assert.deepEqual(same.changedRegions, []);
  // A count-noop delta at a later time still touches no row or totals; only
  // the board's own `at` (the snapshot time) advances.
  const later = applyScoreboardDelta(sb0, before, delta(1, [], '2026-12-16T01:00:00Z'));
  assert.deepEqual(later.changedRegions, []);
  assert.equal(later.totalsChanged, false);
  assert.equal(later.scoreboard.at, '2026-12-16T01:00:00Z');
  assert.equal(later.scoreboard.totals, sb0.totals);
  for (const row of sb0.regions) assert.equal(byId(later.scoreboard)[row.id], row, row.id);
  // A jobs-only delta (jobs are not a scoreboard kind) touches no row either.
  const jobOnly = applyScoreboardDelta(sb0, before, delta(1, [
    { op: 'upsert', coll: 'jobs', id: 'j1', value: { region: 'R1', owner: 'engine', every_s: 60, enabled: true } },
  ]));
  assert.deepEqual(jobOnly.changedRegions, []);
  assert.equal(jobOnly.scoreboard.input.jobs, 1);
  for (const row of sb0.regions) assert.equal(byId(jobOnly.scoreboard)[row.id], row, row.id);
});

test('a delta that creates a fire through a meter changes only its region', () => {
  const before = synth();
  const sb0 = buildScoreboard(before);
  assert.equal(byId(sb0).R2.fires.total, 0);
  const res = applyScoreboardDelta(sb0, before, delta(1, [
    { op: 'upsert', coll: 'meters', id: 'mt1', value: { level: 'RED' } },
  ]));
  assert.deepEqual(res.changedRegions, ['R2']);
  assert.deepEqual(byId(res.scoreboard).R2.fires, {
    total: 1, RED: 1, AMBER: 0, unknown: 0,
    bySizeClass: { large: 1, small: 0, unknown: 0 }, sizeAtAge0: 4,
  });
  assert.equal(res.scoreboard.totals.fires.total, 1);
  assert.deepEqual(res.scoreboard, buildScoreboard(res.snapshot));
});

test('a refused delta leaves the scoreboard untouched', () => {
  const before = synth();
  const sb0 = buildScoreboard(before);
  assert.throws(() => applyScoreboardDelta(sb0, before, delta(99, [
    { op: 'upsert', coll: 'units', id: 'u1', value: { alive: 'waiting' } },
  ])), DeltaError);
  assert.deepEqual(sb0, buildScoreboard(before));
});

test('buildScoreboard is a pure function: twice same, input unmutated, order-free', () => {
  const before = structuredClone(snap);
  const a = buildScoreboard(snap);
  const b = buildScoreboard(snap);
  assert.deepEqual(a, b);
  assert.deepEqual(snap, before);
  const shuffled = structuredClone(snap);
  for (const coll of ['units', 'jobs', 'meters', 'machines', 'quests']) shuffled[coll].reverse();
  shuffled.regions.reverse();
  assert.deepEqual(buildScoreboard(shuffled), a);
});

test('buildScoreboard throws TypeError without a snapshot object', () => {
  assert.throws(() => buildScoreboard(null), TypeError);
  assert.throws(() => buildScoreboard(undefined), TypeError);
  assert.throws(() => buildScoreboard('x'), TypeError);
  assert.throws(() => buildScoreboard(42), TypeError);
});

test('empty snapshot object yields ten rows with every kind absent', () => {
  const sb = buildScoreboard({});
  assert.deepEqual(SCOREBOARD_KINDS, ['units', 'quests', 'machines', 'fires']);
  assert.equal(sb.regions.length, 10);
  for (const row of sb.regions) {
    for (const kind of SCOREBOARD_KINDS) {
      assert.equal(row[kind], null, row.id);
      assert.equal(row.sources[kind].status, 'no-reader', row.id);
      if (kind === 'fires') assert.match(row.sources.fires.name, /firesFrom/, row.id);
      else assert.equal(row.sources[kind].name, 'missing-source', row.id);
    }
  }
  assert.deepEqual(sb.noReader, { kinds: ['units', 'quests', 'machines', 'fires'], count: 4, cells: 40 });
  assert.deepEqual(sb.input, { units: null, jobs: null, meters: null, machines: null, quests: null, fires: null });
  assert.equal(sb.totals.units, null);
  assert.equal(sb.at, null);
});

test('fire size classes: RED large base 4, AMBER small base 1, else none', () => {
  assert.equal(sizeClassOf('RED'), 'large');
  assert.equal(sizeClassOf('AMBER'), 'small');
  assert.equal(sizeClassOf('GREEN'), null);
  assert.equal(sizeClassOf('PURPLE'), null);
  assert.equal(sizeClassOf(undefined), null);
  assert.equal(baseSizeOf('RED'), 4);
  assert.equal(baseSizeOf('AMBER'), 1);
  assert.equal(baseSizeOf('GREEN'), 0);
  assert.equal(baseSizeOf(undefined), 0);
});

test('baseSizeOf rejects non-string levels that coerce to RED or AMBER', () => {
  // Property-key lookup coerces ['RED'] and new String('RED') to 'RED'; the
  // strict sizeClassOf/bucket paths never do, so a non-string level is unknown
  // (class null, base 0) on every path, never a known fire.
  assert.equal(sizeClassOf(['RED']), null);
  assert.equal(sizeClassOf(['AMBER']), null);
  assert.equal(baseSizeOf(['RED']), 0);
  assert.equal(baseSizeOf(['AMBER']), 0);
  assert.equal(baseSizeOf(new String('RED')), 0);
  assert.equal(baseSizeOf(new String('AMBER')), 0);
  assert.equal(baseSizeOf({ toString: () => 'RED' }), 0);
  assert.equal(baseSizeOf(Symbol('RED')), 0);
  // Inherited property names are not own bases either.
  assert.equal(baseSizeOf('toString'), 0);
  assert.equal(baseSizeOf('constructor'), 0);
  // Primitive strings are unchanged.
  assert.equal(baseSizeOf('RED'), 4);
  assert.equal(baseSizeOf('AMBER'), 1);
  // End to end: a meter at level ['RED'] is an unknown fire in its region,
  // and the size total reconciles with the size classes (large*4 + small*1).
  const sb = buildScoreboard(synth({ meters: [meter('mtC', 'R1', ['RED'])] }));
  const fires = byId(sb).R1.fires;
  assert.deepEqual(fires, {
    total: 1, RED: 0, AMBER: 0, unknown: 1,
    bySizeClass: { large: 0, small: 0, unknown: 1 }, sizeAtAge0: 0,
  });
  assert.equal(fires.sizeAtAge0, fires.bySizeClass.large * 4 + fires.bySizeClass.small * 1);
});

test('updateScoreboard reuses unchanged rows and returns prev for an equal snapshot', () => {
  const before = synth();
  const sb0 = buildScoreboard(before);
  const equal = updateScoreboard(sb0, structuredClone(before));
  assert.equal(equal.scoreboard, sb0);
  const nextSnap = structuredClone(before);
  nextSnap.units[0].alive = 'stopped'; // u1 in R4: also a new AMBER fire there
  const res = updateScoreboard(sb0, nextSnap);
  assert.deepEqual(res.changedRegions, ['R4']);
  assert.equal(byId(res.scoreboard).R4.fires.total, 1);
  assert.equal(byId(res.scoreboard).R1, byId(sb0).R1);
  assert.deepEqual(res.scoreboard, buildScoreboard(nextSnap));
  assert.throws(() => updateScoreboard(null, nextSnap), TypeError);
});

test('a remove delta drops the record from its region and totals', () => {
  const before = synth();
  const sb0 = buildScoreboard(before);
  const res = applyScoreboardDelta(sb0, before, delta(1, [
    { op: 'remove', coll: 'quests', id: 'q1' },
  ]));
  assert.deepEqual(res.changedRegions, ['R2']);
  assert.equal(res.scoreboard.totals.quests.total, 0);
  assert.equal(byId(res.scoreboard).R2.quests.total, 0);
  assert.deepEqual(res.scoreboard, buildScoreboard(res.snapshot));
});

test('region wording comes from the snapshot when present, else the contract', () => {
  const s2 = synth({
    regions: [
      { id: 'R1', key: 'custom', name: 'Custom one' },
      { id: 'R1', key: 'second', name: 'Second entry ignored' },
    ],
  });
  const rows = byId(buildScoreboard(s2));
  assert.equal(rows.R1.name, 'Custom one');
  assert.equal(rows.R1.key, 'custom');
  assert.equal(rows.R2.name, REGIONS[1].name);
  const s3 = synth();
  delete s3.regions;
  assert.equal(byId(buildScoreboard(s3)).R3.name, REGIONS[2].name);
});

test('renderText emits one line per region plus TOTAL and flags absent kinds', () => {
  const text = renderText(buildScoreboard(snap));
  const lines = text.split('\n');
  assert.equal(lines.length, 11);
  assert.match(lines[0], /^R1 /);
  assert.match(lines[3], /^R4 units=20 /);
  assert.match(lines[10], /^TOTAL units=77 /);
  assert.match(lines[10], /quests=100/);
  assert.match(lines[10], /fires=24/);
  assert.match(lines[10], /machines=5/);
  assert.doesNotMatch(text, /  /, 'no double spaces in renderText output');
  const s2 = synth();
  delete s2.machines;
  assert.match(renderText(buildScoreboard(s2)), /machines=no-reader/);
  assert.equal(renderText(null), '');
  assert.equal(renderText({}), '');
  assert.match(renderText({ regions: [{ id: 'R1', fires: { total: 1 } }], totals: {} }), /^R1 /);
  assert.match(renderText({ regions: [null], totals: null }), /TOTAL units=no-reader/);
});

test('a machine state named __proto__ counts in byState without polluting prototypes', () => {
  const s2 = synth({
    machines: [machine('mcP', 'R7', '__proto__'), machine('mcQ', 'R7', 'GREEN'), machine('mcR', 'R7', '')],
  });
  const sb = buildScoreboard(s2);
  const byState = byId(sb).R7.machines.byState;
  assert.equal(Object.hasOwn(byState, '__proto__'), true);
  assert.equal(byState['__proto__'], 1);
  assert.equal(byState.GREEN, 1);
  assert.equal(byState['(missing)'], 1);
  assert.equal({}.polluted, undefined);
  assert.equal(sb.totals.machines.byState['__proto__'], 1);
  assert.equal(sb.totals.machines.total, 3);
});

test('bench prints one JSON line with regions, totals, no-reader count and ms', () => {
  const worldDir = fileURLToPath(new URL('..', import.meta.url));
  const out = execFileSync(process.execPath, ['pieces/region-scoreboard/bench.mjs'], {
    cwd: worldDir, encoding: 'utf8',
  });
  const lines = out.trim().split('\n');
  assert.equal(lines.length, 1);
  const j = JSON.parse(lines[0]);
  assert.equal(j.piece, 'region-scoreboard');
  assert.equal(j.regions, 10);
  assert.equal(j.units, 77);
  assert.equal(j.quests, 100);
  assert.equal(j.fires, 24);
  assert.equal(j.machines, 5);
  assert.equal(j.no_reader, 0);
  assert.equal(j.no_reader_cells, 0);
  assert.equal(typeof j.ms, 'number');
  assert.ok(j.ms >= 0);
  assert.ok(j.reps > 0);
  assert.deepEqual(j.snapshot, { units: 77, jobs: 239, meters: 76, machines: 5, quests: 100 });
});
