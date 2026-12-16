// Region-compare tests: every DONE-WHEN line of W-world-g23 against the real snapshot
// (hand-checked literals plus independent re-derivation from the raw collections and
// from the contract's firesFrom / the weather piece), plus synthetic snapshots for the
// missing-collection, direction and refusal edges.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { REGIONS, REGION_IDS, firesFrom } from '../src/feed/contract.js';
import { regionWeather } from '../pieces/weather/weather.mjs';
import {
  NO_READER, FIELDS, regionReadings, compare, compareAllPairs, renderText,
} from '../pieces/region-compare/region-compare.mjs';

const snap = JSON.parse(readFileSync(new URL('../data/snapshot/world.json', import.meta.url), 'utf8'));

const rowOf = (result, field) => result.rows.find((r) => r.field === field);
const isNum = (v) => typeof v === 'number' && Number.isFinite(v);

function synth(over = {}) {
  return {
    schema: 'b4l-world/1',
    at: '2026-12-15T19:34:26Z',
    sources: {},
    regions: REGIONS,
    units: [], jobs: [], meters: [], machines: [], quests: [],
    ...over,
  };
}
const unit = (id, region, over = {}) => ({
  id, region, kind: 'free_seat', harness: 'x', machine: 'm', model: 'x',
  rating: null, alive: 'waiting', full_power: null, why: '', held: '', row_now: '',
  score: null, fail_rate: null, done_7d: null, subagents: null, stealth: false, free: true,
  ...over,
});
const quest = (id, region, status, over = {}) => ({
  id, region, title: id, status, lane: 'free', assignee: '', difficulty: 1, age_h: 1, ...over,
});
const meter = (id, region, level) => ({ id, region, value: 1, level, target: 't', why: 'w' });
const machine = (id, region, over = {}) => ({
  id, region, kind: 'laptop', state: 'GREEN', cpu_pct: null, ram_free_gb: null,
  ram_total_gb: null, disk_free_gb: null, gpu_pct: null, why: 'ok', ...over,
});

test('field catalogue covers units quests fires machines and weather with stated directions', () => {
  assert.deepEqual(FIELDS.map((f) => f.field), [
    'units_total', 'units_working', 'units_waiting', 'units_stopped',
    'units_mean_rating', 'units_mean_score', 'units_mean_fail_rate', 'units_done_7d_mean',
    'quests_total', 'quests_todo', 'quests_claimed', 'quests_blocked', 'quests_done',
    'quests_void', 'quests_oldest_age_h',
    'fires_total', 'fires_red', 'fires_amber', 'fires_meter', 'fires_unit',
    'fires_machine', 'fires_quest',
    'machines_total', 'machines_ok', 'machines_not_ok',
    'weather_load_pct', 'weather_heat_c', 'weather_machines_reporting_load',
    'weather_machines_reporting_heat',
  ]);
  assert.deepEqual(FIELDS.map((f) => f.group), [
    ...Array(8).fill('units'), ...Array(7).fill('quests'), ...Array(7).fill('fires'),
    ...Array(3).fill('machines'), ...Array(4).fill('weather'),
  ]);
  assert.deepEqual(Object.keys(FIELDS[0]), ['field', 'group', 'direction']);
  const dir = Object.fromEntries(FIELDS.map((f) => [f.field, f.direction]));
  assert.equal(dir.units_working, 'higher');
  assert.equal(dir.units_mean_rating, 'higher');
  assert.equal(dir.units_mean_score, 'higher');
  assert.equal(dir.units_done_7d_mean, 'higher');
  assert.equal(dir.quests_done, 'higher');
  assert.equal(dir.machines_ok, 'higher');
  assert.equal(dir.units_stopped, 'lower');
  assert.equal(dir.units_mean_fail_rate, 'lower');
  assert.equal(dir.quests_todo, 'lower');
  assert.equal(dir.quests_blocked, 'lower');
  assert.equal(dir.quests_oldest_age_h, 'lower');
  assert.equal(dir.fires_total, 'lower');
  assert.equal(dir.fires_red, 'lower');
  assert.equal(dir.fires_amber, 'lower');
  assert.equal(dir.fires_meter, 'lower');
  assert.equal(dir.fires_unit, 'lower');
  assert.equal(dir.fires_machine, 'lower');
  assert.equal(dir.fires_quest, 'lower');
  assert.equal(dir.machines_not_ok, 'lower');
  assert.equal(dir.weather_heat_c, 'lower');
  for (const neutral of ['units_total', 'units_waiting', 'quests_total', 'quests_claimed',
    'quests_void', 'machines_total', 'weather_load_pct',
    'weather_machines_reporting_load', 'weather_machines_reporting_heat']) {
    assert.equal(dir[neutral], null, `${neutral} must be neutral`);
  }
  assert.equal(NO_READER, 'no reader yet');
  assert.ok(Object.isFrozen(FIELDS));
  assert.ok(FIELDS.every((f) => Object.isFrozen(f)));
});

test('compare yields complete rows for all 45 unordered pairs (number or no reader yet per cell)', () => {
  const all = compareAllPairs(snap);
  assert.equal(all.pairs.length, 45);
  assert.equal(all.summary.pairs, 45);
  assert.equal(all.summary.fields_per_pair, FIELDS.length);
  const seen = new Set();
  let cells = 0;
  for (const pair of all.pairs) {
    assert.deepEqual(Object.keys(pair), ['a', 'b', 'rows', 'summary']);
    assert.notEqual(pair.a.id, pair.b.id);
    const key = [pair.a.id, pair.b.id]
      .sort((x, y) => REGION_IDS.indexOf(x) - REGION_IDS.indexOf(y)).join('|');
    assert.ok(!seen.has(key), `duplicate pair ${key}`);
    seen.add(key);
    assert.equal(pair.rows.length, FIELDS.length);
    assert.deepEqual(Object.keys(pair.rows[0]),
      ['field', 'group', 'direction', 'a', 'b', 'delta', 'winner']);
    let noReader = 0;
    let both = 0;
    for (const row of pair.rows) {
      const aMissing = row.a === NO_READER;
      const bMissing = row.b === NO_READER;
      assert.ok(aMissing || isNum(row.a), `${row.field}: A cell neither number nor marked`);
      assert.ok(bMissing || isNum(row.b), `${row.field}: B cell neither number nor marked`);
      if (aMissing) noReader += 1;
      if (bMissing) noReader += 1;
      if (aMissing && bMissing) both += 1;
      if (aMissing || bMissing) {
        assert.equal(row.delta, null, `${row.field}: delta against no-reader`);
        assert.equal(row.winner, null, `${row.field}: winner with a missing side`);
      } else {
        assert.equal(row.delta, row.b - row.a, `${row.field}: delta must be exactly B - A`);
      }
    }
    cells += noReader;
    assert.equal(pair.summary.fields, FIELDS.length);
    assert.equal(pair.summary.no_reader_cells, noReader);
    assert.equal(pair.summary.no_reader_both_fields, both);
    assert.equal(pair.summary.winners.A + pair.summary.winners.B + pair.summary.winners.none,
      FIELDS.length);
  }
  assert.equal(seen.size, 45);
  assert.equal(all.summary.no_reader_count, cells);
  // Contract order, first and last pairs pinned.
  assert.deepEqual([all.pairs[0].a.id, all.pairs[0].b.id], ['R1', 'R2']);
  assert.deepEqual([all.pairs[44].a.id, all.pairs[44].b.id], ['R9', 'R10']);
  // The 45 pairs are exactly the unordered REGION_IDS combinations.
  const expected = new Set();
  for (let i = 0; i < REGION_IDS.length; i += 1) {
    for (let j = i + 1; j < REGION_IDS.length; j += 1) {
      expected.add(`${REGION_IDS[i]}|${REGION_IDS[j]}`);
    }
  }
  assert.deepEqual([...seen].sort(), [...expected].sort());
});

test('deltas are exact signed differences and swapping negates deltas and mirrors winners', () => {
  for (const [a, b] of [['R4', 'R6'], ['R1', 'R7'], ['R10', 'R9'], ['R8', 'R3']]) {
    const fwd = compare(snap, a, b);
    const rev = compare(snap, b, a);
    assert.equal(rev.a.id, b);
    assert.equal(rev.b.id, a);
    for (let i = 0; i < fwd.rows.length; i += 1) {
      const f = fwd.rows[i];
      const r = rev.rows[i];
      assert.equal(r.field, f.field);
      assert.equal(r.a, f.b, `${f.field}: swapped A must be the old B`);
      assert.equal(r.b, f.a, `${f.field}: swapped B must be the old A`);
      if (f.delta === null) {
        assert.equal(r.delta, null, `${f.field}: missing delta must stay missing`);
      } else {
        assert.ok(r.delta === -f.delta, `${f.field}: swapped delta ${r.delta} !== ${-f.delta}`);
        assert.equal(f.delta, f.b - f.a);
      }
      const mirrored = f.winner === 'A' ? 'B' : f.winner === 'B' ? 'A' : null;
      assert.equal(r.winner, mirrored, `${f.field}: winner must mirror on swap`);
    }
  }
  // Hand-exact synthetic differences (integers and halves, no float fuzz).
  const s = synth({
    units: [
      unit('a1', 'R1', { alive: 'working', rating: 4, score: 2, fail_rate: 0.5, done_7d: 1 }),
      unit('a2', 'R1', { alive: 'working', rating: 6, score: 4, fail_rate: 0.25, done_7d: 3 }),
      unit('b1', 'R2', { alive: 'waiting', rating: 9, score: 3, fail_rate: 0.75, done_7d: 5 }),
      unit('b2', 'R2', { alive: 'waiting', rating: 9, score: 3, fail_rate: 0.75, done_7d: 5 }),
      unit('b3', 'R2', { alive: 'working', rating: 9, score: 3, fail_rate: 0.75, done_7d: 5 }),
    ],
  });
  const fwd = compare(s, 'R1', 'R2');
  assert.equal(rowOf(fwd, 'units_working').delta, -1); // B 1 - A 2
  assert.equal(rowOf(fwd, 'units_mean_rating').delta, 4); // 9 - 5
  assert.equal(rowOf(fwd, 'units_mean_fail_rate').delta, 0.375); // 0.75 - 0.375, exact binary
  assert.equal(rowOf(compare(s, 'R2', 'R1'), 'units_mean_rating').delta, -4);
});

test('a field missing on both sides reads no reader yet on both sides and is counted', () => {
  // Real cut: no machine carries a temperature field, so heat has no reader anywhere.
  const real = compare(snap, 'R1', 'R2');
  const heat = rowOf(real, 'weather_heat_c');
  assert.equal(heat.a, NO_READER);
  assert.equal(heat.b, NO_READER);
  assert.equal(heat.delta, null);
  assert.equal(heat.winner, null);
  const recount = real.rows.filter((r) => r.a === NO_READER && r.b === NO_READER).length;
  assert.ok(recount >= 1);
  assert.equal(real.summary.no_reader_both_fields, recount);
  // Synthetic: a missing collection makes its fields missing on both sides, and the
  // summary counts them (units absent also blocks the fires derivation).
  const noUnits = {
    schema: 'b4l-world/1', at: snap.at, sources: {}, regions: REGIONS,
    jobs: [], meters: [], machines: [], quests: [],
  };
  const missing = compare(noUnits, 'R1', 'R2');
  for (const field of ['units_total', 'units_mean_rating', 'fires_total', 'fires_red']) {
    const row = rowOf(missing, field);
    assert.equal(row.a, NO_READER, field);
    assert.equal(row.b, NO_READER, field);
    assert.equal(row.delta, null, field);
  }
  assert.equal(missing.summary.no_reader_both_fields,
    missing.rows.filter((r) => r.a === NO_READER && r.b === NO_READER).length);
  assert.ok(missing.summary.no_reader_both_fields >= 15);
  // Synthetic: units exist only in R1, so R2 vs R3 both lack every unit mean.
  const s = synth({ units: [unit('x1', 'R1', { rating: 8, score: 8, fail_rate: 0.5, done_7d: 2 })] });
  const neither = compare(s, 'R2', 'R3');
  assert.equal(rowOf(neither, 'units_mean_rating').a, NO_READER);
  assert.equal(rowOf(neither, 'units_mean_rating').b, NO_READER);
  assert.ok(neither.summary.no_reader_both_fields >= 1);
  // Absent machines: machine and weather fields (including the reporting counts, which
  // the weather piece alone would read as a real 0) are no-reader, and fires follow.
  const noMachines = {
    schema: 'b4l-world/1', at: snap.at, sources: {}, regions: REGIONS,
    units: [], jobs: [], meters: [], quests: [],
  };
  const noMach = compare(noMachines, 'R7', 'R1');
  for (const field of ['machines_total', 'machines_ok', 'weather_load_pct', 'weather_heat_c',
    'weather_machines_reporting_load', 'weather_machines_reporting_heat', 'fires_total']) {
    assert.equal(rowOf(noMach, field).a, NO_READER, field);
    assert.equal(rowOf(noMach, field).b, NO_READER, field);
  }
  assert.equal(rowOf(noMach, 'units_total').a, 0); // present-but-empty collection stays real
  // Absent quests: quest fields and fires are no-reader; units still read normally.
  const noQuests = {
    schema: 'b4l-world/1', at: snap.at, sources: {}, regions: REGIONS,
    units: [unit('x1', 'R1', { rating: 5 })], jobs: [], meters: [], machines: [],
  };
  const noQuest = compare(noQuests, 'R1', 'R2');
  assert.equal(rowOf(noQuest, 'quests_total').a, NO_READER);
  assert.equal(rowOf(noQuest, 'quests_oldest_age_h').a, NO_READER);
  assert.equal(rowOf(noQuest, 'fires_total').a, NO_READER);
  assert.equal(rowOf(noQuest, 'units_mean_rating').a, 5);
  // A malformed (non-object) entry in a fire collection: fires are no-reader, no crash,
  // and the other groups still read.
  const malformed = synth({ meters: [null], quests: [quest('q1', 'R1', 'todo')] });
  const mal = compare(malformed, 'R1', 'R2');
  assert.equal(rowOf(mal, 'fires_total').a, NO_READER);
  assert.equal(rowOf(mal, 'quests_total').a, 1);
});

test('a field missing on one side never fabricates a zero', () => {
  // R7 reports weather load; R1 has no machines at all.
  const wx = compare(snap, 'R7', 'R1');
  const load = rowOf(wx, 'weather_load_pct');
  assert.ok(isNum(load.a), 'R7 load must be a number');
  assert.equal(load.b, NO_READER);
  assert.equal(load.delta, null);
  assert.equal(load.winner, null);
  // R6's 50 runners report no rating; R4 reports it for all 20 units.
  const mean = compare(snap, 'R6', 'R4');
  assert.equal(rowOf(mean, 'units_mean_rating').a, NO_READER);
  assert.ok(isNum(rowOf(mean, 'units_mean_rating').b));
  assert.equal(rowOf(mean, 'units_mean_rating').delta, null);
  assert.equal(rowOf(mean, 'units_mean_rating').winner, null);
  // Nowhere in the 45 pairs may a missing cell sit next to a 0 delta.
  for (const pair of compareAllPairs(snap).pairs) {
    for (const row of pair.rows) {
      if (row.a === NO_READER || row.b === NO_READER) {
        assert.notEqual(row.delta, 0, `${row.field}: fabricated zero delta`);
        assert.equal(row.delta, null);
      }
    }
  }
  // Synthetic one-sided mean: B has no units, so no 0 is invented for B.
  const s = synth({ units: [unit('x1', 'R1', { rating: 7, score: 7, fail_rate: 0.5, done_7d: 4 })] });
  const one = compare(s, 'R1', 'R2');
  assert.equal(rowOf(one, 'units_mean_rating').a, 7);
  assert.equal(rowOf(one, 'units_mean_rating').b, NO_READER);
  assert.equal(rowOf(one, 'units_total').b, 0); // a count over a present collection is real
  // Non-finite reports are not reporters: NaN rating / Infinity score mean no reader.
  const nf = synth({
    units: [unit('x1', 'R1', {
      rating: Number.NaN, score: Infinity, fail_rate: 0.5, done_7d: 2,
    })],
  });
  const nfCmp = compare(nf, 'R1', 'R2');
  assert.equal(rowOf(nfCmp, 'units_mean_rating').a, NO_READER);
  assert.equal(rowOf(nfCmp, 'units_mean_score').a, NO_READER);
  assert.equal(rowOf(nfCmp, 'units_mean_fail_rate').a, 0.5);
});

test('comparing a region with itself yields zero deltas and no winner (missing fields keep null delta)', () => {
  for (const id of REGION_IDS) {
    const self = compare(snap, id, id);
    assert.equal(self.a.id, id);
    assert.equal(self.b.id, id);
    for (const row of self.rows) {
      assert.equal(row.a, row.b, `${id} ${row.field}: sides must be identical`);
      assert.equal(row.winner, null, `${id} ${row.field}: self-compare has no winner`);
      if (row.a === NO_READER) {
        assert.equal(row.delta, null, `${id} ${row.field}: no fabricated measured zero`);
      } else {
        assert.ok(row.delta === 0, `${id} ${row.field}: delta must be exactly 0`);
      }
    }
    assert.deepEqual(self.summary.winners, { A: 0, B: 0, none: FIELDS.length });
  }
});

test('region readings match hand-checked counts from the real snapshot', () => {
  const totals = (field) => Object.fromEntries(
    REGION_IDS.map((id) => [id, regionReadings(snap, id).values[field]]),
  );
  assert.deepEqual(totals('units_total'),
    { R1: 0, R2: 1, R3: 2, R4: 20, R5: 3, R6: 50, R7: 0, R8: 0, R9: 0, R10: 1 });
  assert.deepEqual(totals('quests_total'),
    { R1: 38, R2: 0, R3: 1, R4: 3, R5: 0, R6: 2, R7: 3, R8: 51, R9: 2, R10: 0 });
  assert.deepEqual(totals('quests_todo'),
    { R1: 26, R2: 0, R3: 1, R4: 3, R5: 0, R6: 2, R7: 2, R8: 32, R9: 1, R10: 0 });
  assert.deepEqual(totals('quests_claimed'),
    { R1: 12, R2: 0, R3: 0, R4: 0, R5: 0, R6: 0, R7: 1, R8: 19, R9: 1, R10: 0 });
  for (const id of REGION_IDS) {
    const v = regionReadings(snap, id).values;
    assert.equal(v.quests_blocked, 0, `${id} blocked`);
    assert.equal(v.quests_done, 0, `${id} done (open-rows cut)`);
    assert.equal(v.quests_void, 0, `${id} void`);
    assert.equal(v.quests_todo + v.quests_claimed + v.quests_blocked
      + v.quests_done + v.quests_void, v.quests_total, `${id} stages sum to total`);
  }
  assert.deepEqual(totals('fires_total'),
    { R1: 2, R2: 1, R3: 2, R4: 8, R5: 0, R6: 0, R7: 4, R8: 5, R9: 0, R10: 2 });
  // Fires by class, hand-pinned for R4 (5 meter = 2 RED + 3 AMBER, 3 stopped units)
  // and R7 (2 AMBER meters + 2 not-ok machines), cross-derived via contract firesFrom.
  const r4 = regionReadings(snap, 'R4').values;
  assert.deepEqual(
    [r4.fires_red, r4.fires_amber, r4.fires_meter, r4.fires_unit, r4.fires_machine, r4.fires_quest],
    [2, 6, 5, 3, 0, 0],
  );
  const r7 = regionReadings(snap, 'R7').values;
  assert.deepEqual(
    [r7.fires_red, r7.fires_amber, r7.fires_meter, r7.fires_unit, r7.fires_machine, r7.fires_quest],
    [0, 4, 2, 0, 2, 0],
  );
  const derived = firesFrom(snap);
  for (const id of REGION_IDS) {
    const own = derived.filter((f) => f.region === id);
    const v = regionReadings(snap, id).values;
    assert.equal(v.fires_total, own.length, `${id} fires vs firesFrom`);
    assert.equal(v.fires_red, own.filter((f) => f.level === 'RED').length, `${id} red`);
    assert.equal(v.fires_amber, own.filter((f) => f.level === 'AMBER').length, `${id} amber`);
    for (const source of ['meter', 'unit', 'machine', 'quest']) {
      assert.equal(v[`fires_${source}`], own.filter((f) => f.source === source).length,
        `${id} fires_${source}`);
    }
  }
  // Machines: all five live in R7, 3 ok (GREEN) and 2 not-ok (RED).
  assert.equal(r7.machines_total, 5);
  assert.equal(r7.machines_ok, 3);
  assert.equal(r7.machines_not_ok, 2);
  assert.equal(regionReadings(snap, 'R1').values.machines_total, 0);
  // Unit fields and no-reporter means, hand-pinned from the cut.
  const r6 = regionReadings(snap, 'R6').values;
  assert.equal(r6.units_total, 50);
  assert.equal(r6.units_waiting, 50);
  assert.equal(r6.units_mean_rating, null); // runners report no rating
  assert.equal(r6.units_mean_fail_rate, null); // runners report no fail_rate
  assert.ok(isNum(r6.units_mean_score)); // 49 of 50 report a score
  assert.equal(regionReadings(snap, 'R1').values.units_mean_rating, null); // no units
  assert.equal(regionReadings(snap, 'R2').values.units_mean_fail_rate, null); // none reported
  assert.equal(regionReadings(snap, 'R5').values.units_mean_fail_rate, null);
  // Means re-derived independently in the test from the raw units.
  for (const id of ['R3', 'R4', 'R6']) {
    const own = snap.units.filter((u) => u.region === id);
    const meanOf = (f) => {
      const xs = own.map((u) => u[f]).filter((x) => typeof x === 'number' && Number.isFinite(x));
      return xs.length ? xs.reduce((a, b) => a + b, 0) / xs.length : null;
    };
    const v = regionReadings(snap, id).values;
    for (const [field, src] of [['units_mean_rating', 'rating'], ['units_mean_score', 'score'],
      ['units_mean_fail_rate', 'fail_rate'], ['units_done_7d_mean', 'done_7d']]) {
      const expected = meanOf(src);
      if (expected === null) assert.equal(v[field], null, `${id} ${field}`);
      else assert.ok(Math.abs(v[field] - expected) < 1e-12, `${id} ${field}`);
    }
  }
  // Oldest quest age: max reporting age_h, null where no quests.
  const oldestR8 = Math.max(...snap.quests.filter((q) => q.region === 'R8')
    .map((q) => q.age_h).filter((x) => typeof x === 'number'));
  assert.equal(regionReadings(snap, 'R8').values.quests_oldest_age_h, oldestR8);
  assert.equal(regionReadings(snap, 'R2').values.quests_oldest_age_h, null);
  // Weather reuses the landed weather piece exactly.
  assert.equal(r7.weather_machines_reporting_load, 4);
  assert.equal(r7.weather_machines_reporting_heat, 0);
  assert.equal(r7.weather_heat_c, null); // no temperature field in the contract
  assert.equal(r7.weather_load_pct, regionWeather(snap, 'R7').load_pct);
  const r1 = regionReadings(snap, 'R1').values;
  assert.equal(r1.weather_load_pct, null);
  assert.equal(r1.weather_machines_reporting_load, 0);
  // Region object: copied from the snapshot, ids in contract order.
  assert.deepEqual(regionReadings(snap, 'R7').region,
    { id: 'R7', key: 'machines', name: 'The machines' });
  assert.deepEqual(Object.keys(regionReadings(snap, 'R7').values), FIELDS.map((f) => f.field));
  // Region object provenance: the snapshot's own entry wins when present; a snapshot
  // with no regions list (or no entry for the id) falls back to the contract REGIONS.
  const custom = synth({ regions: [{ id: 'R1', key: 'custom', name: 'Custom R1' }] });
  assert.deepEqual(regionReadings(custom, 'R1').region,
    { id: 'R1', key: 'custom', name: 'Custom R1' });
  assert.deepEqual(regionReadings(custom, 'R2').region,
    { id: 'R2', key: 'bot', name: 'The bot and the fund (read only)' });
  const noRegions = { ...snap, regions: undefined };
  assert.deepEqual(regionReadings(noRegions, 'R7').region,
    { id: 'R7', key: 'machines', name: 'The machines' });
});

test('winner follows the stated direction per field', () => {
  const s = synth({
    units: [
      unit('a1', 'R1', { alive: 'working', rating: 4, score: 2, fail_rate: 0.5, done_7d: 1 }),
      unit('a2', 'R1', { alive: 'working', rating: 6, score: 4, fail_rate: 0.5, done_7d: 3 }),
      unit('b1', 'R2', {
        alive: 'stopped', rating: 10, score: 3, fail_rate: 0.25, done_7d: 9,
      }),
    ],
    quests: [
      quest('qa1', 'R1', 'todo'), quest('qa2', 'R1', 'claimed'), quest('qa3', 'R1', 'claimed'),
      quest('qa4', 'R1', 'done', { age_h: 40 }), quest('qa5', 'R1', 'done', { age_h: 5 }),
      quest('qa6', 'R1', 'done', { age_h: 9 }),
      quest('qb1', 'R2', 'todo'), quest('qb2', 'R2', 'todo'), quest('qb3', 'R2', 'todo'),
      quest('qb4', 'R2', 'done', { age_h: 12 }),
    ],
    meters: [meter('ma', 'R1', 'RED'), meter('mb', 'R2', 'GREEN')],
    machines: [
      machine('ma1', 'R1', { cpu_pct: 80 }),
      machine('mb1', 'R2', { state: 'RED', cpu_pct: 10, heat_c: 40 }),
    ],
  });
  // Give the R1 machine a heat reading too (contract machines carry none on the cut).
  s.machines[0].heat_c = 90;
  const r = compare(s, 'R1', 'R2');
  const winner = (field) => rowOf(r, field).winner;
  assert.equal(winner('units_working'), 'A'); // higher: 2 > 0
  assert.equal(winner('units_stopped'), 'A'); // lower: 0 < 1
  assert.equal(winner('units_mean_rating'), 'B'); // higher: 5 < 10
  assert.equal(winner('units_mean_score'), null); // tie 3 = 3, directional field
  assert.equal(winner('units_mean_fail_rate'), 'B'); // lower: 0.5 > 0.25
  assert.equal(winner('units_done_7d_mean'), 'B'); // higher: 2 < 9
  assert.equal(winner('units_total'), null); // neutral: 2 vs 1
  assert.equal(winner('units_waiting'), null); // neutral tie 0 = 0
  assert.equal(winner('quests_todo'), 'A'); // lower backlog: 1 < 3
  assert.equal(winner('quests_done'), 'A'); // higher: 3 > 1
  assert.equal(winner('quests_claimed'), null); // neutral: 2 vs 0
  assert.equal(winner('quests_oldest_age_h'), 'B'); // lower: 40 > 12
  assert.equal(winner('fires_red'), 'B'); // lower: 1 > 0
  assert.equal(winner('fires_meter'), 'B'); // lower: 1 > 0
  assert.equal(winner('machines_ok'), 'A'); // higher: 1 > 0
  assert.equal(winner('machines_not_ok'), 'A'); // lower: 0 < 1
  assert.equal(rowOf(r, 'weather_load_pct').a, 80); // cpu-only machine load
  assert.equal(rowOf(r, 'weather_load_pct').b, 10);
  assert.equal(winner('weather_load_pct'), null); // neutral: busy is not bad
  assert.equal(winner('weather_heat_c'), 'B'); // lower heat: 90 > 40
  assert.equal(winner('weather_machines_reporting_load'), null); // neutral count 1 = 1
  // R1 fires: the RED meter (1) — the stopped unit is R2's, machine fires land in R7
  // by the contract rule, so R1 vs R2 machine-fire counts are both 0 here.
  assert.equal(rowOf(r, 'fires_total').a, 1);
  assert.equal(rowOf(r, 'fires_total').b, 1); // R2's stopped unit
  assert.equal(winner('fires_total'), null); // tie 1 = 1
});

test('unknown region throws RangeError and missing snapshot throws TypeError', () => {
  assert.throws(() => compare(snap, 'R99', 'R1'), RangeError);
  assert.throws(() => compare(snap, 'R1', ''), RangeError);
  assert.throws(() => compare(snap, 'R1', 'engine'), RangeError);
  assert.throws(() => regionReadings(snap, 'XX'), RangeError);
  assert.throws(() => compare(null, 'R1', 'R2'), TypeError);
  assert.throws(() => compare(undefined, 'R1', 'R2'), TypeError);
  assert.throws(() => regionReadings(null, 'R1'), TypeError);
  assert.throws(() => compareAllPairs('nope'), TypeError);
});

test('renderText shows both sides delta winner and marks no reader yet', () => {
  const text = renderText(compare(snap, 'R7', 'R1'));
  const lines = text.split('\n');
  assert.equal(lines.length, 1 + FIELDS.length);
  assert.match(lines[0], /^R7 \(machines\) vs R1 \(engine\)$/);
  assert.ok(lines.some((l) => l.startsWith('weather_heat_c A=no reader yet B=no reader yet '
    + 'delta=no reader yet winner=-')));
  assert.ok(lines.some((l) => /weather_load_pct A=[0-9.]+ B=no reader yet/.test(l)));
  const s = synth({
    units: [unit('a1', 'R1', { alive: 'working' }), unit('b1', 'R2', { alive: 'waiting' })],
  });
  const synthText = renderText(compare(s, 'R1', 'R2'));
  assert.ok(synthText.split('\n').some((l) => l.startsWith('units_working A=1 B=0 delta=-1 winner=A')));
  assert.equal(renderText(null), '');
  assert.equal(renderText(undefined), '');
  assert.equal(renderText({}), '');
  assert.equal(renderText({
    a: { id: 'R1', key: 'engine' }, b: { id: 'R2', key: 'bot' }, rows: null,
  }), '');
});

test('region readings handle two million finite quest ages without spreading into a call', () => {
  // Regression for the phone-review defect: Math.max(...xs) over ~2,000,000 finite
  // age_h values throws RangeError (engine argument limit) instead of returning
  // quests_oldest_age_h. The planted max sits mid-array (not first/last), so a
  // truncated or last-element scan fails too; the oracle is the planted literal,
  // never a spread in the test itself.
  const quests = new Array(2_000_000);
  for (let i = 0; i < quests.length; i += 1) {
    quests[i] = quest(`q${i}`, 'R1', 'todo', { age_h: i % 1000 });
  }
  quests[1_234_567] = quest('q1234567', 'R1', 'todo', { age_h: 424242.5 });
  const { values } = regionReadings(synth({ quests }), 'R1');
  assert.equal(values.quests_total, 2_000_000);
  assert.equal(values.quests_oldest_age_h, 424242.5);
  // Semantics the loop must keep: non-finite reports are not reporters, and an
  // all-negative finite set maxes to its largest (least negative) value, not 0.
  const neg = synth({
    quests: [
      quest('n1', 'R2', 'todo', { age_h: -5 }),
      quest('n2', 'R2', 'todo', { age_h: -2 }),
      quest('n3', 'R2', 'todo', { age_h: Number.NaN }),
      quest('n4', 'R2', 'todo', { age_h: Infinity }),
      quest('n5', 'R2', 'todo', { age_h: null }),
      quest('n6', 'R2', 'todo', { age_h: '9' }),
    ],
  });
  assert.equal(regionReadings(neg, 'R2').values.quests_oldest_age_h, -2);
  // Signed zero: Math.max(-0, +0) is +0 under both the old spread and the loop.
  const zeros = synth({
    quests: [
      quest('z0a', 'R2', 'todo', { age_h: -0 }),
      quest('z0b', 'R2', 'todo', { age_h: 0 }),
    ],
  });
  assert.ok(Object.is(regionReadings(zeros, 'R2').values.quests_oldest_age_h, 0));
  const noFinite = synth({ quests: [quest('z1', 'R2', 'todo', { age_h: null })] });
  assert.equal(regionReadings(noFinite, 'R2').values.quests_oldest_age_h, null);
});

test('compare never mutates the snapshot and repeat calls agree', () => {
  const before = structuredClone(snap);
  const first = compare(snap, 'R4', 'R7');
  compareAllPairs(snap);
  regionReadings(snap, 'R6');
  assert.deepEqual(snap, before);
  // Scribbling on an output must not leak into the next call.
  first.rows[0].a = 999;
  first.rows[0].winner = 'A';
  first.a.id = 'XX';
  const second = compare(snap, 'R4', 'R7');
  assert.notEqual(second.rows[0].a, 999);
  assert.deepEqual(second, compare(snap, 'R4', 'R7'));
  const readings = regionReadings(snap, 'R4');
  readings.values.units_total = 999;
  assert.equal(regionReadings(snap, 'R4').values.units_total, 20);
});
