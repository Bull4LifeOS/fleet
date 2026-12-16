// Bench for piece weather-line: one JSON line {"piece": "weather-line", ...}.
//
// Measures the ms to build all ten region weather lines from the real snapshot (77 units,
// 239 jobs, 76 meters, 5 machines, 100 open quests, cut 2026-12-15) at the pinned read time
// snapshot.at. The guard is the sibling convention: the regions lined, the R7 gap count recounted
// over every gap source the piece implements (load, heat, the age slot, one per no-reading
// machine) and every machine-less region's zero machine count are recounted independently before
// timing, so a wrong line cannot produce a lying rate. Guards throw rather than print.
//
// Run: node pieces/weather-line/bench.mjs   (from world_lab/)
import { readFileSync } from 'node:fs';
import { performance } from 'node:perf_hooks';
import { REGION_IDS } from '../../src/feed/contract.js';
import { regionWeather } from '../weather/weather.mjs';
import { MAX_LINE_CHARS, weatherLines } from './weather-line.mjs';

const snap = JSON.parse(readFileSync(new URL('../../data/snapshot/world.json', import.meta.url), 'utf8'));

// Epoch-ms bounds of a representable Date (outside them toISOString throws) — a time outside them
// is unresolvable, never a guessed one.
const DATE_MIN_MS = -8640000000000000;
const DATE_MAX_MS = 8640000000000000;

// One timestamp string as epoch ms, or null when it cannot represent a time: absent, unparseable
// or out of the Date range. The snapshot's times are the contract's ISO strings.
const timeMs = (v) => {
  if (typeof v !== 'string' || v === '') return null;
  const ms = Date.parse(v);
  return Number.isFinite(ms) && ms >= DATE_MIN_MS && ms <= DATE_MAX_MS ? ms : null;
};

// Guard: every region is lined, bounded and deterministic, and the counts reconcile with the
// weather piece's own breakdown, before any timing.
const all = weatherLines(snap);
const again = weatherLines(snap);
if (all.regions.length !== 10 || all.lines.length !== 10) {
  throw new Error(`bench broken: lined ${all.lines.length} regions, expected 10`);
}
if (all.lines.join('\n') !== again.lines.join('\n')) throw new Error('bench broken: lines are not deterministic');
if (all.lines.some((l) => l.length > MAX_LINE_CHARS)) throw new Error('bench broken: a line exceeds the length cap');
const r7 = all.regions.find((r) => r.region === 'R7');
if (!r7) throw new Error('bench broken: no R7 region line');
const r7w = regionWeather(snap, 'R7');
// Independent recount of R7's gaps, equivalent to the rule the piece implements: one gap per
// missing element — load, heat, and the age slot when the weather input is undated or the pinned
// read time (snapshot.at here: the bench passes no opts) does not resolve — plus one per machine
// with no load reading. Counting only heat and the no-reading machines would throw on a correct
// piece the moment a load or the read time goes missing.
const readMs = timeMs(r7w.at);
const pinMs = timeMs(snap.at);
const expectedR7Gaps = (r7w.load_pct === null ? 1 : 0)
  + (r7w.heat_c === null ? 1 : 0)
  + (readMs !== null && pinMs !== null ? 0 : 1)
  + r7w.no_reading_machines.length;
if (r7.gapCount !== expectedR7Gaps) {
  throw new Error(`bench broken: R7 gaps ${r7.gapCount} != weather recount ${expectedR7Gaps} `
    + `(load ${r7w.load_pct === null ? 1 : 0}, heat ${r7w.heat_c === null ? 1 : 0}, `
    + `age ${readMs !== null && pinMs !== null ? 0 : 1}, machines ${r7w.no_reading_machines.length})`);
}
if (all.gapCount !== all.regions.reduce((sum, r) => sum + r.gapCount, 0)) {
  throw new Error(`bench broken: gap count ${all.gapCount} does not add up over the regions`);
}
const machineRegions = new Set(snap.machines.map((m) => m.region));
for (const [i, r] of all.regions.entries()) {
  if (!machineRegions.has(REGION_IDS[i]) && r.slots.machines.text !== '0') {
    throw new Error(`bench broken: ${r.region} holds no machines but reads machines=${r.slots.machines.text}`);
  }
}

const REPS = 1000;
const start = performance.now();
for (let i = 0; i < REPS; i += 1) weatherLines(snap);
const msPerBuild = (performance.now() - start) / REPS;

const round3 = (x) => Math.round(x * 1000) / 1000;
console.log(JSON.stringify({
  piece: 'weather-line',
  regions: all.regions.length,
  regions_lined: all.lines.length,
  gap_count: all.gapCount,
  line: r7.line,
  max_line_chars: MAX_LINE_CHARS,
  max_line_len: Math.max(...all.lines.map((l) => l.length)),
  ms: round3(msPerBuild),
  ms_per_build: round3(msPerBuild),
  reps: REPS,
  snapshot: {
    units: snap.units.length,
    jobs: snap.jobs.length,
    meters: snap.meters.length,
    machines: snap.machines.length,
    quests: snap.quests.length,
  },
}));