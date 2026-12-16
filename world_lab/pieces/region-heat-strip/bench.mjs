// Bench for piece region-heat-strip: one JSON line {"piece": "region-heat-strip", ...}.
//
// Measures buildStrips over a 10,000-sample journal (machine upserts spread over the ten regions,
// one region deliberately driven past the cap) and independently recounts every number the line
// prints so the rate cannot lie. Guards throw rather than print a lying rate.
//
// Run: node pieces/region-heat-strip/bench.mjs   (from world_lab/)
import { readFileSync } from 'node:fs';
import { performance } from 'node:perf_hooks';
import { REGION_IDS } from '../../src/feed/contract.js';
import { buildStrips, DEFAULT_MAX_SAMPLES, machineSamples } from './region-heat-strip.mjs';

const snap = JSON.parse(readFileSync(new URL('../../data/snapshot/world.json', import.meta.url), 'utf8'));

const JOURNAL = 10_000;
const R7_SAMPLES = 2_500; // R7 driven past the cap so the downsample rule is exercised
const OTHER_REGIONS = REGION_IDS.filter((id) => id !== 'R7');

// A 10,000-sample journal: machine upserts spread over time; R7 gets 2,500 (past the cap), the
// other nine regions share 7,500 (833-834 each, under the cap). Every region ends with samples.
const journal = [];
let seq = 0;
const baseMs = Date.parse(snap.at);
for (let i = 0; i < JOURNAL; i += 1) {
  seq += 1;
  const region = i < R7_SAMPLES ? 'R7' : OTHER_REGIONS[(i - R7_SAMPLES) % OTHER_REGIONS.length];
  const at = new Date(baseMs + i * 1000).toISOString();
  journal.push({
    seq, at,
    machine: {
      id: `bench-m${i}`, region, kind: 'box', state: 'GREEN',
      cpu_pct: (i % 90) + 1, ram_free_gb: 4, ram_total_gb: 16, gpu_pct: (i % 40), why: 'bench',
    },
  });
}

const t0 = performance.now();
const result = buildStrips(snap, journal, { maxSamples: DEFAULT_MAX_SAMPLES });
const ms = performance.now() - t0;

// --- Independent recount before anything is printed ---------------------------------------
// Count the samples each machine reading actually yields (via the weather piece's shape), per
// region, then apply the cap. This must match the piece's output exactly.
const expectedByRegion = {};
for (const id of REGION_IDS) expectedByRegion[id] = 0;
for (const entry of journal) {
  const region = entry.machine && typeof entry.machine.region === 'string' ? entry.machine.region : null;
  if (region === null || !REGION_IDS.includes(region)) continue;
  for (const s of machineSamples(entry.machine, entry.at, entry.machine.id)) expectedByRegion[region] += 1;
}
// Snapshot machines are readings at snapshot.at (only load-reporting machines yield a sample).
for (const m of snap.machines) {
  for (const s of machineSamples(m, snap.at, m.id)) expectedByRegion[m.region] += 1;
}

let expectedTotal = 0;
let expectedNoReader = 0;
for (const id of REGION_IDS) {
  const expected = Math.min(expectedByRegion[id], DEFAULT_MAX_SAMPLES);
  expectedTotal += expected;
  if (expected === 0) expectedNoReader += 1;
  const strip = result.regions.find((s) => s.region === id);
  if (!strip) throw new Error(`bench broken: no strip for ${id}`);
  if (strip.count !== expected) {
    throw new Error(`bench broken: ${id} count ${strip.count} != recount ${expected} ` +
      `(raw ${expectedByRegion[id]}, cap ${DEFAULT_MAX_SAMPLES})`);
  }
  if (strip.count > DEFAULT_MAX_SAMPLES) throw new Error(`bench broken: ${id} exceeds the cap`);
  if (strip.samples.length !== strip.count) throw new Error(`bench broken: ${id} samples array length != count`);
  if (expectedByRegion[id] > DEFAULT_MAX_SAMPLES) {
    // past the cap: the oldest trimmed sample is named and the drop counted
    if (!strip.trimmed) throw new Error(`bench broken: ${id} trimmed the oldest sample but named none`);
    if (strip.dropped !== expectedByRegion[id] - DEFAULT_MAX_SAMPLES) {
      throw new Error(`bench broken: ${id} dropped ${strip.dropped} != ${expectedByRegion[id] - DEFAULT_MAX_SAMPLES}`);
    }
  } else if (strip.trimmed !== null) {
    throw new Error(`bench broken: ${id} under the cap but a trimmed sample is named`);
  }
  for (const s of strip.samples) {
    if (typeof s.time !== 'string' || typeof s.value !== 'number' || typeof s.source !== 'string'
      || !['load', 'heat'].includes(s.kind)) {
      throw new Error(`bench broken: ${id} has a malformed sample ${JSON.stringify(s)}`);
    }
    if (!Number.isFinite(s.value)) throw new Error(`bench broken: ${id} has a non-finite sample`);
  }
}
// time order within each strip
for (const strip of result.regions) {
  for (let i = 1; i < strip.samples.length; i += 1) {
    if (Date.parse(strip.samples[i - 1].time) > Date.parse(strip.samples[i].time)) {
      throw new Error(`bench broken: ${strip.region} samples not in time order`);
    }
  }
}
// no region is no-reader here (every region has journal samples)
for (const strip of result.regions) {
  if (strip.noReader) throw new Error(`bench broken: ${strip.region} unexpectedly no-reader`);
}
if (result.totalSamples !== expectedTotal) {
  throw new Error(`bench broken: totalSamples ${result.totalSamples} != recount ${expectedTotal}`);
}
if (result.noReaderCount !== expectedNoReader) {
  throw new Error(`bench broken: noReaderCount ${result.noReaderCount} != recount ${expectedNoReader}`);
}
// determinism
const again = buildStrips(snap, journal, { maxSamples: DEFAULT_MAX_SAMPLES });
if (JSON.stringify(result) !== JSON.stringify(again)) throw new Error('bench broken: buildStrips is not deterministic');

const round = (x, digits) => Number(x.toFixed(digits));
const r7 = result.regions.find((s) => s.region === 'R7');
console.log(JSON.stringify({
  piece: 'region-heat-strip',
  regions: result.regions.length,
  samples: result.totalSamples,
  no_reader_count: result.noReaderCount,
  max_samples: DEFAULT_MAX_SAMPLES,
  r7_count: r7.count,
  r7_dropped: r7.dropped,
  r7_trimmed: r7.trimmed ? r7.trimmed.time : null,
  ms: round(ms, 3),
  journal: JOURNAL,
  snapshot: {
    units: snap.units.length,
    jobs: snap.jobs.length,
    meters: snap.meters.length,
    machines: snap.machines.length,
    quests: snap.quests.length,
  },
}));
