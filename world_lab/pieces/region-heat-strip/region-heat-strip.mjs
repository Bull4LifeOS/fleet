// Per-region heat strip: load/heat samples over time, one strip per contract region.
//
// Pure aggregation over journal/machine-shaped input. Each machine reading (a machine record
// taken at a time) yields a load sample (value = load_pct) and/or a heat sample (value = heat_c),
// computed in the shape of the landed weather piece (machineWeather, pieces/weather). A sample is
// (time, value, source, kind): the time the reading was taken, the value it read, the machine it
// came from, and whether the value is load or heat. Every contract region gets exactly one strip,
// its samples in time order; a region with no samples is an empty strip counted 'no reader yet',
// never zeros and never an interpolated line. A cap keeps each strip bounded: past it the oldest
// samples are trimmed and the oldest trimmed sample is named.
//
// Reads only the contract region list and the weather piece's machineWeather; never mutates its
// input; no clock of its own, no DOM, no I/O. Unchanged strips keep their object references so a
// single new sample updates only its own region's strip (the rest stay byte-identical).

import { REGIONS, REGION_IDS } from '../../src/feed/contract.js';
import { machineWeather } from '../weather/weather.mjs';

/** A reading with no value is a gap: it produces no sample and is never a zero. */
export const NO_READER_YET = 'no reader yet';

/** Default cap on samples kept in one region's strip; past it the oldest samples are trimmed. */
export const DEFAULT_MAX_SAMPLES = 1000;

/** The kinds of sample a machine reading can yield. */
export const SAMPLE_KINDS = Object.freeze(['load', 'heat']);

const REGION_SET = new Set(REGION_IDS);
const META = new Map(REGIONS.map((r) => [r.id, { key: r.key, name: r.name }]));

/** Epoch ms for a time in any caller form, or null when it names no time. */
function timeMs(value) {
  const ms = typeof value === 'number' ? value
    : value instanceof Date ? value.getTime()
    : typeof value === 'string' && value ? Date.parse(value)
    : Number.NaN;
  return Number.isFinite(ms) ? ms : null;
}

/** A clean sample: {time, value, source, kind}. */
function clean(s) {
  return { time: s.time, value: s.value, source: s.source, kind: s.kind };
}

/** Attach the internal sort key to a clean sample. */
function withAtMs(s, atMs) { return { ...s, atMs }; }
const atMsOf = (s) => s.atMs;

/** One machine reading turned into its load and/or heat samples at time `at` (ISO string). */
export function machineSamples(machine, at, sourceId) {
  const reading = machineWeather(machine);
  const samples = [];
  const source = typeof sourceId === 'string' && sourceId !== '' ? sourceId : null;
  if (reading.load_pct !== null) samples.push({ time: at, value: reading.load_pct, source, kind: 'load' });
  if (reading.heat_c !== null) samples.push({ time: at, value: reading.heat_c, source, kind: 'heat' });
  return samples;
}

/** Provenance of the machines collection: {source, at, age_s} from snapshot.sources.machines,
 *  or 'missing-source' with a null age when it names neither. A time is never invented. */
function provenanceOf(snapshot) {
  const e = snapshot?.sources?.machines;
  const named = typeof e?.name === 'string' && e.name !== ''
    && typeof e?.at === 'string' && e.at !== '';
  const at = typeof e?.at === 'string' ? e.at : '';
  let age_s = null;
  const readMs = Date.parse(at);
  const snapMs = Date.parse(snapshot?.at ?? '');
  if (named && !Number.isNaN(readMs) && !Number.isNaN(snapMs)) age_s = Math.max(0, (snapMs - readMs) / 1000);
  return { source: named ? e.name : 'missing-source', at, age_s };
}

/** All machine readings in a snapshot plus a journal: [{atMs, at, machine}].
 *  Snapshot machines are readings at snapshot.at; a journal yields readings from direct
 *  `{seq, at, machine}` entries and from replay-delta `{seq, at, ops}` machine upserts.
 *  Entries without a parseable time are refused; entries with no machine contribute nothing. */
function readingsOf(snapshot, journal) {
  const out = [];
  const snapAtMs = snapshot && typeof snapshot.at === 'string' ? timeMs(snapshot.at) : null;
  if (snapAtMs !== null && Array.isArray(snapshot?.machines)) {
    const at = new Date(snapAtMs).toISOString();
    for (const m of snapshot.machines) out.push({ atMs: snapAtMs, at, machine: m });
  }
  if (Array.isArray(journal)) {
    for (const entry of journal) {
      if (!entry || typeof entry !== 'object' || Array.isArray(entry)) {
        throw new TypeError('a journal entry is an object');
      }
      const atMs = timeMs(entry.at);
      if (atMs === null) throw new TypeError(`journal entry at is not a time (${entry.at})`);
      const at = new Date(atMs).toISOString();
      const machines = [];
      if (Array.isArray(entry.ops)) {
        for (const op of entry.ops) {
          if (op && op.op === 'upsert' && op.coll === 'machines' && op.value && typeof op.value === 'object' && !Array.isArray(op.value)) {
            machines.push(op.value);
          }
        }
      } else if (entry.machine && typeof entry.machine === 'object' && !Array.isArray(entry.machine)) {
        machines.push(entry.machine);
      }
      for (const m of machines) out.push({ atMs, at, machine: m });
    }
  }
  return out;
}

/** Build one region's samples from its readings: time order, capped, oldest trimmed first. */
function stripSamples(readings, maxSamples) {
  const samples = [];
  for (const r of readings) {
    const source = r.machine && typeof r.machine.id === 'string' && r.machine.id !== '' ? r.machine.id : null;
    for (const s of machineSamples(r.machine, r.at, source)) samples.push(withAtMs(s, r.atMs));
  }
  samples.sort((a, b) => atMsOf(a) - atMsOf(b));
  let trimmed = null;
  let dropped = 0;
  if (samples.length > maxSamples) {
    trimmed = clean(samples[0]); // the oldest sample, named before it is dropped
    dropped = samples.length - maxSamples;
    samples.splice(0, dropped);
  }
  return { samples: samples.map(clean), trimmed, dropped };
}

/** A strip for one region. */
function strip(regionId, readings, maxSamples, provenance) {
  const meta = META.get(regionId);
  const built = stripSamples(readings, maxSamples);
  const count = built.samples.length;
  return Object.freeze({
    region: regionId,
    key: meta ? meta.key : null,
    name: meta ? meta.name : null,
    samples: Object.freeze(built.samples.map(Object.freeze)),
    count,
    noReader: count === 0,
    trimmed: built.trimmed ? Object.freeze(built.trimmed) : null,
    dropped: built.dropped,
    source: provenance.source,
    at: provenance.at,
    age_s: provenance.age_s,
  });
}

/** Build the heat strips of every contract region from a snapshot and a journal.
 *
 * Returns `{regions, totalSamples, noReaderCount, maxSamples, source, at, age_s}`:
 *  - `regions`: exactly one strip per contract region, in contract order.
 *  - `totalSamples`: samples across all strips.
 *  - `noReaderCount`: strips with no samples (empty, counted 'no reader yet').
 *  Pure: snapshot and journal are never mutated; the same input always yields the same output.
 *
 * @param {object|null|undefined} snapshot a world snapshot (optional; without it only the journal
 *   contributes readings and provenance reads 'missing-source')
 * @param {Array<object>|null|undefined} journal machine readings in direct or replay-delta form
 * @param {object} [options]
 * @param {number} [options.maxSamples=1000] cap on samples per region strip
 * @returns {{regions: object[], totalSamples: number, noReaderCount: number,
 *   maxSamples: number, source: string, at: string, age_s: number|null}}
 * @throws {RangeError} when maxSamples is not an integer >= 1
 * @throws {TypeError} when a journal entry has no parseable time
 */
export function buildStrips(snapshot, journal, options = {}) {
  const opts = options && typeof options === 'object' ? options : {};
  const maxSamples = opts.maxSamples === undefined ? DEFAULT_MAX_SAMPLES : opts.maxSamples;
  if (!Number.isInteger(maxSamples) || maxSamples < 1) {
    throw new RangeError(`maxSamples must be an integer >= 1 (${maxSamples})`);
  }
  const provenance = provenanceOf(snapshot);
  const readings = readingsOf(snapshot, journal);
  const byRegion = new Map(REGION_IDS.map((id) => [id, []]));
  for (const reading of readings) {
    const region = reading.machine && typeof reading.machine.region === 'string' ? reading.machine.region : null;
    if (region !== null && REGION_SET.has(region)) byRegion.get(region).push(reading);
  }
  const strips = [];
  let totalSamples = 0;
  let noReaderCount = 0;
  for (const id of REGION_IDS) {
    const s = strip(id, byRegion.get(id), maxSamples, provenance);
    strips.push(s);
    totalSamples += s.count;
    if (s.noReader) noReaderCount += 1;
  }
  return {
    regions: strips,
    totalSamples,
    noReaderCount,
    maxSamples,
    source: provenance.source,
    at: provenance.at,
    age_s: provenance.age_s,
  };
}

/** Apply one new machine reading to a strips state: only that region's strip is replaced, every
 *  other region's strip stays the same object reference (byte-identical). The reading's samples
 *  are merged into the strip in time order and the cap re-applied.
 *
 * @param {object} state a state from buildStrips or a previous addSample
 * @param {{at: string, machine: object}} reading a machine record taken at a time
 * @returns {{regions: object[], totalSamples: number, noReaderCount: number,
 *   maxSamples: number, source: string, at: string, age_s: number|null}} the new state
 * @throws {TypeError} when state is not a strips state or the reading's time is not a time
 */
export function addSample(state, reading) {
  if (!state || typeof state !== 'object' || !Array.isArray(state.regions)
    || typeof state.maxSamples !== 'number') {
    throw new TypeError('addSample needs a strips state from buildStrips');
  }
  const { at, machine } = reading;
  const atMs = timeMs(at);
  if (atMs === null) throw new TypeError(`addSample: reading time is not a time (${at})`);
  const region = machine && typeof machine.region === 'string' ? machine.region : null;
  if (region === null || !REGION_SET.has(region)) return state;
  const atISO = new Date(atMs).toISOString();
  const idx = REGION_IDS.indexOf(region);
  const oldStrip = state.regions[idx];
  const source = machine && typeof machine.id === 'string' && machine.id !== '' ? machine.id : null;
  const added = machineSamples(machine, atISO, source).map((s) => ({ ...s, atMs }));
  // merged already holds samples (old ones re-keyed with their sort time, plus the new ones);
  // sort into time order and re-apply the cap, trimming the oldest first.
  const merged = [...oldStrip.samples.map((s) => ({ ...s, atMs: Date.parse(s.time) })), ...added];
  merged.sort((a, b) => a.atMs - b.atMs);
  let trimmed = null;
  let dropped = 0;
  if (merged.length > state.maxSamples) {
    trimmed = clean(merged[0]); // the oldest sample, named before it is dropped
    dropped = merged.length - state.maxSamples;
    merged.splice(0, dropped);
  }
  const samples = merged.map(clean);
  const count = samples.length;
  const next = Object.freeze({
    region,
    key: oldStrip.key,
    name: oldStrip.name,
    samples: Object.freeze(samples.map(Object.freeze)),
    count,
    noReader: count === 0,
    trimmed: trimmed ? Object.freeze(trimmed) : null,
    dropped,
    source: oldStrip.source,
    at: oldStrip.at,
    age_s: oldStrip.age_s,
  });
  const nextRegions = state.regions.slice();
  nextRegions[idx] = next;
  return {
    regions: nextRegions,
    totalSamples: state.totalSamples - oldStrip.count + count,
    noReaderCount: state.noReaderCount - (oldStrip.noReader ? 1 : 0) + (count === 0 ? 1 : 0),
    maxSamples: state.maxSamples,
    source: state.source,
    at: state.at,
    age_s: state.age_s,
  };
}
