// Tests for piece weather-line (world_lab/pieces/weather-line/weather-line.mjs): ONE bounded text
// line per region for HUD/label use, built from the landed weather piece's per-region output shape
// (imported, never edited). The line's slots are exactly the stated template's, a missing element
// renders the gap marker '?' and is counted in the region's gaps, ages compute from the weather
// input timestamps at a pinned read time, and a hard MAX_LINE_CHARS cap bounds every line whatever
// the data. Pinned to the real snapshot (cut 2026-12-15) plus planted fixtures; the snapshot is
// never mutated.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync, mkdtempSync, mkdirSync, copyFileSync, writeFileSync, rmSync } from 'node:fs';
import { join } from 'node:path';
import { tmpdir } from 'node:os';
import { fileURLToPath } from 'node:url';
import { spawnSync } from 'node:child_process';
import { REGION_IDS } from '../src/feed/contract.js';
import { ageLabel } from '../pieces/hud/format.js';
import { regionWeather } from '../pieces/weather/weather.mjs';
import {
  TEMPLATE, SLOTS, GAP, MAX_LINE_CHARS,
  regionWeatherData, regionWeatherLine, weatherLines, capLine,
} from '../pieces/weather-line/weather-line.mjs';

const snap = JSON.parse(readFileSync(new URL('../data/snapshot/world.json', import.meta.url), 'utf8'));
const lineSrc = readFileSync(new URL('../pieces/weather-line/weather-line.mjs', import.meta.url), 'utf8');

function machine(id, over = {}) {
  return {
    id, region: 'R7', kind: 'box', state: 'GREEN', cpu_pct: 60, ram_free_gb: 5,
    ram_total_gb: 10, disk_free_gb: 50, gpu_pct: 30, why: '', ...over,
  };
}
function fakeSnap(machines, over = {}) {
  return {
    schema: 'b4l-world/1', at: '2026-12-16T12:00:00Z',
    sources: { machines: { name: 'machines feed', at: '2026-12-16T11:00:00Z' } },
    regions: snap.regions, units: [], jobs: [], meters: [], quests: [], machines, ...over,
  };
}
const close = (got, want, msg) => assert.ok(Math.abs(got - want) < 1e-9, `${msg}: got ${got}, want ${want}`);
const trim1 = (x) => { const r = Math.round(x * 10) / 10; return Number.isInteger(r) ? String(r) : r.toFixed(1); };

// ---------- 1. the template (DONE-WHEN 1: exactly the stated slots) ----------

test('the line template names every slot and nothing else', () => {
  assert.equal(TEMPLATE, '{region} load={load} heat={heat} machines={machines} gaps={gaps} age={age}');
  assert.ok(Object.isFrozen(SLOTS));
  assert.deepEqual(SLOTS, ['region', 'load', 'heat', 'machines', 'gaps', 'age']);
  assert.equal(GAP, '?');
  assert.equal(MAX_LINE_CHARS, 96);
});

// ---------- 2. slots reconcile with the weather breakdown (DONE-WHEN 1) ----------

test("R7's line slots reconcile with the weather piece breakdown", () => {
  const w = regionWeather(snap, 'R7');
  const d = regionWeatherData(snap, 'R7');
  assert.equal(d.region, 'R7');
  // the whole line, pinned: same input, same read time, same line.
  assert.equal(d.line, 'R7 load=busy 54.5% heat=? machines=5/4 gaps=2 age=4d');
  // load slot reconciles with regionWeather's mean-of-reporting-machines load and band.
  assert.deepEqual(d.slots.load, { text: 'busy 54.5%', band: 'busy', pct: w.load_pct });
  close(d.slots.load.pct, 54.51989097585562, 'R7 load_pct (measured on the pinned cut)');
  assert.equal(d.slots.load.band, w.load_band);
  // heat slot: no temperature field exists in the cut, so heat is the gap marker.
  assert.equal(d.slots.heat.text, GAP);
  assert.equal(d.slots.heat.band, null);
  assert.equal(d.slots.heat.c, null);
  // machines slot: total / reporting-load, the weather piece's two machine counts.
  assert.equal(d.slots.machines.text, '5/4');
  assert.equal(d.slots.machines.total, 5);
  assert.equal(d.slots.machines.reporting, 4);
  // gaps slot: one missing heat + one no-reading machine (runners_5).
  assert.equal(d.slots.gaps.count, 2);
  assert.equal(d.slots.gaps.text, '2');
  assert.deepEqual(d.gaps, [{ slot: 'heat' }, { slot: 'machine', id: 'runners_5' }]);
  assert.equal(d.gapCount, 2);
  // the breakdown echo matches the weather piece's own region output, number for number.
  assert.deepEqual(d.weather, {
    machines_total: 5,
    machines_reporting_load: 4,
    machines_reporting_heat: 0,
    no_reading_machines: ['runners_5'],
    load_pct: w.load_pct,
    load_band: 'busy',
    heat_c: null,
    heat_band: 'no-reading',
    at: '2026-12-10T22:09:52Z',
    age_s: 422674,
  });
  assert.equal(d.source, 'machines feed');
  assert.equal(d.at, '2026-12-15T19:34:26.000Z');
});

test('every region gets exactly one line with the same six slots', () => {
  const all = weatherLines(snap);
  const gapLine = (id) => `${id} load=? heat=? machines=0 gaps=2 age=4d`;
  assert.deepEqual(all.lines, REGION_IDS.map((id) => (id === 'R7' ? 'R7 load=busy 54.5% heat=? machines=5/4 gaps=2 age=4d' : gapLine(id))));
  for (const [i, line] of all.lines.entries()) {
    const id = REGION_IDS[i];
    assert.ok(line.startsWith(`${id} load=`), `${id} line names its region and load slot: ${line}`);
    assert.ok(line.includes(' heat='), `${id} line has a heat slot: ${line}`);
    assert.ok(line.includes(' machines='), `${id} line has a machines slot: ${line}`);
    assert.ok(line.includes(` gaps=`), `${id} line has a gaps slot: ${line}`);
    assert.ok(line.includes(' age='), `${id} line has an age slot: ${line}`);
    assert.ok(line.length <= MAX_LINE_CHARS, `${id} line is bounded: ${line.length}`);
    // the single-region API renders the same line as the all-regions API.
    assert.equal(regionWeatherLine(snap, id), line);
  }
});

// ---------- 3. missing weather: the gap marker and the gap count (DONE-WHEN 2) ----------

test('a region with missing weather renders the gap marker and counts it', () => {
  const d = regionWeatherData(snap, 'R1'); // no machines in R1 on the pinned cut
  assert.equal(d.line, 'R1 load=? heat=? machines=0 gaps=2 age=4d');
  assert.equal(d.slots.load.text, GAP);
  assert.equal(d.slots.heat.text, GAP);
  assert.ok(d.line.includes('load=?'), 'the missing load renders the gap marker in its slot');
  assert.ok(d.line.includes('heat=?'), 'the missing heat renders the gap marker in its slot');
  assert.equal(d.slots.machines.text, '0');
  assert.equal(d.slots.machines.total, 0);
  assert.deepEqual(d.gaps, [{ slot: 'load' }, { slot: 'heat' }]);
  assert.equal(d.gapCount, 2);
  assert.equal(d.slots.gaps.text, '2');
  // the machine count is a real reading of the collection, never a made-up zero-day weather.
  assert.equal(d.weather.machines_total, 0);
});

test("removing one region's input flips only its line", () => {
  const withR6 = fakeSnap([machine('a'), machine('r6', { region: 'R6' })]);
  const before = weatherLines(withR6);
  assert.equal(REGION_IDS[5], 'R6');
  assert.equal(before.lines[5], 'R6 load=busy 46.7% heat=? machines=1/1 gaps=1 age=1h');
  assert.equal(before.lines[6], 'R7 load=busy 46.7% heat=? machines=1/1 gaps=1 age=1h');

  const withoutR6 = { ...withR6, machines: withR6.machines.filter((m) => m.region !== 'R6') };
  const after = weatherLines(withoutR6);
  assert.equal(after.lines[5], 'R6 load=? heat=? machines=0 gaps=2 age=1h');
  for (const i of [0, 1, 2, 3, 4, 6, 7, 8, 9]) {
    assert.equal(after.lines[i], before.lines[i], `line ${REGION_IDS[i]} is untouched`);
  }

  // the same isolation in the other direction: adding an R6 machine to the real cut flips R6 only.
  const grown = { ...snap, machines: [...snap.machines, machine('r6', { region: 'R6' })] };
  const grownLines = weatherLines(grown).lines;
  assert.equal(grownLines[5], 'R6 load=busy 46.7% heat=? machines=1/1 gaps=1 age=4d');
  for (const i of [0, 1, 2, 3, 4, 7, 8, 9]) {
    assert.equal(grownLines[i], weatherLines(snap).lines[i], `line ${REGION_IDS[i]} is untouched`);
  }
});

// ---------- 4. determinism and the length bound (DONE-WHEN 3) ----------

test('the line is deterministic at a pinned read time', () => {
  const a = regionWeatherData(snap, 'R7');
  const b = regionWeatherData(snap, 'R7');
  assert.deepEqual(a, b);
  assert.deepEqual(weatherLines(snap), weatherLines(snap));
  // an explicit pin moves only the age word; every other slot stays.
  const pin = { at: '2026-12-25T19:34:26Z' };
  assert.equal(regionWeatherLine(snap, 'R7', pin), 'R7 load=busy 54.5% heat=? machines=5/4 gaps=2 age=14d');
  assert.equal(regionWeatherLine(snap, 'R7', { at: Date.parse('2026-12-25T19:34:26Z') }), 'R7 load=busy 54.5% heat=? machines=5/4 gaps=2 age=14d');
  assert.equal(regionWeatherLine(snap, 'R7', { at: new Date('2026-12-25T19:34:26Z') }), 'R7 load=busy 54.5% heat=? machines=5/4 gaps=2 age=14d');
  // an unresolvable pin is never a silent fallback: the age becomes a counted gap.
  const unpinned = regionWeatherData(snap, 'R7', { at: 'not-a-time' });
  assert.equal(unpinned.line, 'R7 load=busy 54.5% heat=? machines=5/4 gaps=3 age=?');
  assert.equal(unpinned.slots.age.text, GAP);
  assert.equal(unpinned.at, null);
  assert.equal(unpinned.age_s, null);
  // the same pinned input always renders the identical string, rep after rep.
  const reps = new Set(Array.from({ length: 25 }, () => weatherLines(snap, pin).lines.join('\n')));
  assert.equal(reps.size, 1);
});

test('planted extremes stay inside the length bound', () => {
  const extreme = fakeSnap(
    [
      machine('hot', { temp_c: 12345678901234567890, cpu_pct: 100, gpu_pct: 100, ram_free_gb: 0, ram_total_gb: 10 }),
      ...Array.from({ length: 9999 }, (_, i) => machine(`n${i}`, { cpu_pct: null, gpu_pct: null, ram_free_gb: null, ram_total_gb: null })),
    ],
    { sources: { machines: { name: 'machines feed', at: '2026-12-10T22:09:52Z' } } },
  );
  // a 99-char natural line is cut at the cap with the ellipsis inside it (hand-derived expected).
  const d7 = regionWeatherData(extreme, 'R7', { at: 8640000000000000 });
  assert.equal(d7.line, 'R7 load=saturated 100% heat=critical 12345678901234567000C machines=10000/1 gaps=9999 age=99979…');
  assert.equal(d7.line.length, MAX_LINE_CHARS);
  for (const line of weatherLines(extreme, { at: 8640000000000000 }).lines) {
    assert.ok(line.length <= MAX_LINE_CHARS, `extreme line bounded: ${line.length}`);
  }
  // more extremes: a huge free-text source name never enters the line; ancient and future pins stay short.
  const noisy = fakeSnap([machine('a', { temp_c: -1e21 })], { sources: { machines: { name: 'x'.repeat(500), at: '0001-01-01T00:00:00Z' } } });
  const r7 = regionWeatherData(noisy, 'R7');
  assert.equal(r7.line, 'R7 load=busy 46.7% heat=cool -1e+21C machines=1/1 gaps=0 age=739965d');
  assert.ok(r7.line.length <= MAX_LINE_CHARS);
  // a snapshot with no collections at all still renders ten bounded gap lines.
  const empty = { schema: 'b4l-world/1', at: '2026-12-16T12:00:00Z', sources: {}, regions: snap.regions };
  for (const line of weatherLines(empty).lines) {
    assert.ok(line.length <= MAX_LINE_CHARS);
    assert.ok(line.endsWith('age=?'), `undated on a source-less snapshot: ${line}`);
  }
});

test('capLine cuts an over-long line at the cap with the ellipsis inside it', () => {
  assert.equal(capLine('x'.repeat(300)).length, MAX_LINE_CHARS);
  assert.equal(capLine('x'.repeat(300)), `${'x'.repeat(MAX_LINE_CHARS - 1)}…`);
  assert.equal(capLine('x'.repeat(MAX_LINE_CHARS)), 'x'.repeat(MAX_LINE_CHARS));
  assert.equal(capLine('R7 load=busy 54.5% heat=? machines=5/4 gaps=2 age=4d'), 'R7 load=busy 54.5% heat=? machines=5/4 gaps=2 age=4d');
  assert.equal(capLine(''), '');
});

// ---------- 5. ages from the weather input timestamps (DONE-WHEN 4) ----------

test('ages in the line compute from the weather input timestamps', () => {
  const d = regionWeatherData(snap, 'R7');
  // recomputed from the input strings, exactly as the line's word.
  assert.equal(d.slots.age.text, ageLabel(snap.sources.machines.at, snap.at));
  assert.equal(d.slots.age.age_s, (Date.parse(snap.at) - Date.parse(snap.sources.machines.at)) / 1000);
  assert.equal(d.slots.age.age_s, 422674);
  assert.equal(d.slots.age.dated, true);
  assert.equal(d.age_s, 422674);
  assert.equal(d.dated, true);
  // the same collection-level weather input feeds every region's age, machine-holder or not.
  assert.equal(regionWeatherData(snap, 'R1').slots.age.text, '4d');
  // one hour old reads 1h; a future read clamps at 0 and reads fresh, never negative.
  const hourOld = regionWeatherData(fakeSnap([machine('a')]), 'R7');
  assert.equal(hourOld.slots.age.text, '1h');
  assert.equal(hourOld.slots.age.age_s, 3600);
  const future = regionWeatherData(fakeSnap([], { sources: { machines: { name: 'machines feed', at: '2026-12-16T13:00:00Z' } } }), 'R7');
  assert.equal(future.slots.age.text, 'now');
  assert.equal(future.slots.age.age_s, 0);
  assert.equal(future.dated, true);
  // heat present with no load: the heat slot shows its reading, the load slot and the no-reading machine are gaps.
  const heatOnly = regionWeatherData(fakeSnap([machine('c', { cpu_pct: null, gpu_pct: null, ram_free_gb: null, ram_total_gb: null, temp_c: 72 })]));
  assert.equal(heatOnly.line, 'R7 load=? heat=hot 72C machines=1/0 gaps=2 age=1h');
  assert.deepEqual(heatOnly.gaps, [{ slot: 'load' }, { slot: 'machine', id: 'c' }]);
});

test('undated weather is counted, never shown as fresh', () => {
  for (const at of ['', 'not-a-time']) {
    const d = regionWeatherData(fakeSnap([], { sources: { machines: { name: 'machines feed', at } } }), 'R7');
    assert.equal(d.line, 'R7 load=? heat=? machines=0 gaps=3 age=?');
    assert.equal(d.slots.age.text, GAP);
    assert.equal(d.slots.age.age_s, null);
    assert.equal(d.slots.age.dated, false);
    assert.equal(d.dated, false);
    assert.ok(d.gaps.some((g) => g.slot === 'age'), 'the undated weather is counted in gaps');
    assert.notEqual(d.slots.age.text, 'now', 'undated weather never reads as fresh');
  }
  // an unnamed machines source is still undated: source 'missing-source', age a counted gap.
  const noSource = regionWeatherData(fakeSnap([machine('a')], { sources: {} }), 'R7');
  assert.equal(noSource.source, 'missing-source');
  assert.equal(noSource.slots.age.text, GAP);
  assert.ok(noSource.gaps.some((g) => g.slot === 'age'));
  // a snapshot with no read time of its own leaves every age unknowable, never guessed.
  const noAt = regionWeatherData(fakeSnap([machine('a')], { at: '' }));
  assert.equal(noAt.line, 'R7 load=busy 46.7% heat=? machines=1/1 gaps=2 age=?');
  assert.equal(noAt.at, null);
  assert.equal(noAt.age_s, null);
  assert.equal(noAt.dated, true, 'the weather input is dated; only the read time is missing');
});

// ---------- 6. refusal, purity, and the composition rule ----------

test('an unknown region id is refused naming the id', () => {
  assert.throws(() => regionWeatherLine(snap, 'R99'), /unknown region R99/);
  assert.throws(() => regionWeatherData(snap, 'R99'), /unknown region R99/);
  assert.throws(() => regionWeatherLine(snap, 7), /unknown region 7/);
  assert.throws(() => regionWeatherData(null), /snapshot required/);
  // the all-regions entry only ever names contract regions, so it cannot throw on one.
  assert.equal(weatherLines(snap).regions.length, 10);
});

test('the snapshot is never mutated by any call', () => {
  const fixtures = [snap, fakeSnap([machine('a', { temp_c: 88 }), machine('b', { region: 'R6', cpu_pct: null, gpu_pct: null, ram_free_gb: null, ram_total_gb: null })])];
  for (const f of fixtures) {
    const before = JSON.stringify(f);
    weatherLines(f);
    regionWeatherData(f, 'R7');
    regionWeatherLine(f, 'R6');
    assert.equal(JSON.stringify(f), before);
  }
});

test('the piece composes the weather piece and re-derives nothing', () => {
  assert.ok(lineSrc.includes("import { regionWeather } from '../weather/weather.mjs';"), 'the line reads the weather piece own output shape');
  assert.ok(lineSrc.includes("import { ageLabel } from '../hud/format.js';"), 'age words come from the hud piece');
  assert.ok(!lineSrc.includes('Date.now'), 'no clock of its own: the read time is pinned');
  assert.ok(!lineSrc.includes('Math.random'), 'deterministic');
});

// ---------- 7. the all-regions entry (bench surface) ----------

test('weatherLines builds all ten regions with counts that add up', () => {
  const all = weatherLines(snap);
  assert.deepEqual(all.regions.map((r) => r.region), REGION_IDS);
  assert.equal(all.lines.length, 10);
  assert.equal(all.gapCount, all.regions.reduce((a, r) => a + r.gapCount, 0));
  assert.equal(all.gapCount, 20, '9 machine-less regions (2 gaps each) + R7 (heat + runners_5)');
  assert.equal(all.at, '2026-12-15T19:34:26.000Z');
  for (const line of all.lines) assert.ok(line.length <= MAX_LINE_CHARS);
  // a pin propagates to every region's age word.
  const pinned = weatherLines(snap, { at: '2026-12-25T19:34:26Z' });
  for (const line of pinned.lines) assert.ok(line.endsWith('age=14d'), line);
  assert.equal(pinned.at, '2026-12-25T19:34:26.000Z');
});

// ---------- 8. the bench's independent recount (phone-review fix, row t_261216112552da5f32) ----------
// The bench hardcodes ../../data/snapshot/world.json relative to its own location and takes no input
// injection, so a planted cut reaches it only through a temp mirror of that layout (bench + piece +
// the three modules it imports + the contract). The bench must stay green on a correct piece on every
// cut: its recount of R7's gaps has to cover the same gap rule the piece implements.
function benchOn(planted) {
  const dir = mkdtempSync(join(tmpdir(), 'weather-line-bench-'));
  try {
    mkdirSync(join(dir, 'pieces/weather-line'), { recursive: true });
    mkdirSync(join(dir, 'pieces/weather'), { recursive: true });
    mkdirSync(join(dir, 'pieces/hud'), { recursive: true });
    mkdirSync(join(dir, 'src/feed'), { recursive: true });
    mkdirSync(join(dir, 'data/snapshot'), { recursive: true });
    copyFileSync(fileURLToPath(new URL('../pieces/weather-line/bench.mjs', import.meta.url)), join(dir, 'pieces/weather-line/bench.mjs'));
    copyFileSync(fileURLToPath(new URL('../pieces/weather-line/weather-line.mjs', import.meta.url)), join(dir, 'pieces/weather-line/weather-line.mjs'));
    copyFileSync(fileURLToPath(new URL('../pieces/weather/weather.mjs', import.meta.url)), join(dir, 'pieces/weather/weather.mjs'));
    copyFileSync(fileURLToPath(new URL('../pieces/hud/format.js', import.meta.url)), join(dir, 'pieces/hud/format.js'));
    copyFileSync(fileURLToPath(new URL('../src/feed/contract.js', import.meta.url)), join(dir, 'src/feed/contract.js'));
    writeFileSync(join(dir, 'data/snapshot/world.json'), JSON.stringify(planted));
    const res = spawnSync(process.execPath, [join(dir, 'pieces/weather-line/bench.mjs')], { encoding: 'utf8' });
    return {
      status: res.status,
      lines: res.stdout.trim().split('\n'),
      json: res.status === 0 ? JSON.parse(res.stdout.trim()) : null,
      stderr: res.stderr,
    };
  } finally {
    rmSync(dir, { recursive: true, force: true });
  }
}

test("the bench's R7 gap recount covers the load gap the piece implements", () => {
  // A cut in which no R7 machine reports load: the piece counts load + heat + one gap per no-reading
  // machine (7 here); a recount of only heat + machines (6) throws on a correct piece.
  const noLoad = { ...snap, machines: snap.machines.map((m) => ({ ...m, cpu_pct: null, gpu_pct: null, ram_free_gb: null, ram_total_gb: null })) };
  const pieceSays = regionWeatherData(noLoad, 'R7');
  assert.deepEqual(pieceSays.gaps.map((g) => g.slot), ['load', 'heat', 'machine', 'machine', 'machine', 'machine', 'machine']);
  assert.equal(pieceSays.gapCount, 7);
  const run = benchOn(noLoad);
  assert.equal(run.status, 0, `the bench must stay green on a correct piece: ${run.stderr}`);
  assert.equal(run.lines.length, 1, 'the bench prints one JSON line and nothing else');
  assert.equal(run.json.piece, 'weather-line');
  assert.equal(run.json.gap_count, 25, "R7's 7 gaps + 9 machine-less regions at 2 each");
});

test("the bench's R7 gap recount covers the age gap the piece implements", () => {
  // A cut whose read time cannot be resolved: the bench calls weatherLines(snap) with no opts, so the
  // pin falls through to snapshot.at and every age is a counted gap; a recount without the age gap
  // throws on a correct piece.
  const noPin = { ...snap, at: 'not-a-time' };
  const pieceSays = regionWeatherData(noPin, 'R7');
  assert.deepEqual(pieceSays.gaps.map((g) => g.slot), ['heat', 'age', 'machine']);
  assert.equal(pieceSays.gapCount, 3);
  const run = benchOn(noPin);
  assert.equal(run.status, 0, `the bench must stay green on a correct piece: ${run.stderr}`);
  assert.equal(run.lines.length, 1, 'the bench prints one JSON line and nothing else');
  assert.equal(run.json.gap_count, 30, "R7's 3 gaps (heat, age, runners_5) + 9 machine-less regions at 3 each");
});

test('the bench stays green on the real pinned cut and prints its one JSON line', () => {
  // Locks the real-cut output the recount change must preserve: a term added or dropped in the
  // recount turns this red, so the guard cannot be loosened into a lying rate.
  const benchPath = fileURLToPath(new URL('../pieces/weather-line/bench.mjs', import.meta.url));
  const res = spawnSync(process.execPath, [benchPath], { encoding: 'utf8' });
  assert.equal(res.status, 0, res.stderr);
  const lines = res.stdout.trim().split('\n');
  assert.equal(lines.length, 1, 'the bench prints one JSON line and nothing else');
  const j = JSON.parse(lines[0]);
  assert.equal(j.piece, 'weather-line');
  assert.equal(j.regions, 10);
  assert.equal(j.regions_lined, 10);
  assert.equal(j.gap_count, 20);
  assert.equal(j.line, 'R7 load=busy 54.5% heat=? machines=5/4 gaps=2 age=4d');
  assert.equal(j.max_line_chars, MAX_LINE_CHARS);
});