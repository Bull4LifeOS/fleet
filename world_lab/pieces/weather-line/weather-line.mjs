// The per-region weather line (row t_26121607160905d118, W-world-g36): ONE bounded text line per
// region for HUD/label use, built from the landed weather piece's own per-region output shape —
// regionWeather (pieces/weather, imported, never edited) is the only reader of machines and load,
// so the same input at the same pinned read time always renders the identical line. The template
// is fixed: {region} load={load} heat={heat} machines={machines} gaps={gaps} age={age}; a missing
// element renders the gap marker '?' in its slot and is counted in the region's gaps (a machine
// with no load reading counts one), never a guessed number. Ages are computed from the weather
// input's own timestamps (regionWeather.at against the pinned read time), so undated weather reads
// '?' and is counted, never fresh. Every line is cut at MAX_LINE_CHARS with the ellipsis inside the
// cap, so no data can push a line past the bound.
//
// Reuse, never a redo: readings and the region breakdown come from the weather piece, the age word
// from the hud piece's ageLabel, and the region ids from the contract's REGION_IDS. Pure: reads the
// snapshot, never mutates it, no I/O, no DOM, no timers and no clock of its own — the read time is
// pinned by the caller (opts.at) or taken from snapshot.at.

import { REGION_IDS } from '../../src/feed/contract.js';
import { ageLabel } from '../hud/format.js';
import { regionWeather } from '../weather/weather.mjs';

/** The fixed line template: the region id, its load, heat, machine count, gap count and age word. */
export const TEMPLATE = '{region} load={load} heat={heat} machines={machines} gaps={gaps} age={age}';

/** The template's slots, in order (frozen: the Suite port renders the same line). */
export const SLOTS = Object.freeze(['region', 'load', 'heat', 'machines', 'gaps', 'age']);

/** The gap marker: a slot whose weather element is missing, never a guessed number. */
export const GAP = '?';

/** Hard cap on a rendered line; an over-long line is cut with the ellipsis inside the cap. */
export const MAX_LINE_CHARS = 96;

/** The region the single-region API reads when the caller names none (the machines region). */
const DEFAULT_REGION = 'R7';

/** Epoch-ms bounds of a representable Date (outside them toISOString throws). */
const DATE_MIN_MS = -8640000000000000;
const DATE_MAX_MS = 8640000000000000;

const inDateRange = (ms) => Number.isFinite(ms) && ms >= DATE_MIN_MS && ms <= DATE_MAX_MS;

/**
 * One timestamp value as epoch ms: an ISO string, a finite epoch-ms number, or a Date; anything
 * else (absent, unparseable, out of Date range) is null — never a guessed time.
 * @param {unknown} v
 * @returns {number|null}
 */
function timeMs(v) {
  if (typeof v === 'number') return inDateRange(v) ? Math.round(v) : null;
  if (v instanceof Date) {
    const ms = v.getTime();
    return inDateRange(ms) ? ms : null;
  }
  if (typeof v === 'string' && v !== '') {
    const ms = Date.parse(v);
    return inDateRange(ms) ? ms : null;
  }
  return null;
}

/**
 * The pinned read time in epoch ms: `opts.at` when given (even when invalid — an explicit pin that
 * does not parse is unresolvable, never a silent fallback to snapshot.at), else `snapshot.at`.
 * @param {object} snapshot
 * @param {object} opts
 * @returns {number|null}
 */
function pinnedMs(snapshot, opts) {
  if (opts && typeof opts === 'object' && opts.at !== undefined) return timeMs(opts.at);
  return timeMs(snapshot?.at);
}

/** One decimal at most, trailing '.0' dropped ('75', '54.5') — the hud trimNum shape. */
function trim1(x) {
  const r = Math.round(x * 10) / 10;
  return Number.isInteger(r) ? String(r) : r.toFixed(1);
}

/**
 * A line cut at the hard cap: at most MAX_LINE_CHARS characters, the ellipsis as the last one when
 * anything was cut (asks-lane's cap rule). A line already inside the cap is returned untouched.
 * @param {string} line
 * @returns {string}
 */
export function capLine(line) {
  const s = String(line);
  if (s.length <= MAX_LINE_CHARS) return s;
  return `${s.slice(0, MAX_LINE_CHARS - 1)}…`;
}

/**
 * One region's weather line plus the structured breakdown behind it. The weather reading is
 * regionWeather's own output (imported, never re-derived): load is the region's mean-of-reporting
 * load, heat its hottest reporting machine, the machine counts and the no-reading machine ids its
 * breakdown, and the source/at their collection provenance. Every slot of the line reconciles with
 * that breakdown; each missing element (load, heat, age, or a machine with no load reading) renders
 * the gap marker where the template names it and counts one gap. The age is computed from the
 * weather input's timestamp (regionWeather.at) against the pinned read time, clamped at 0 for a
 * future read; an undated weather input or an unresolvable pin is a counted gap, never 'now'.
 * Pure: no I/O, no DOM, no timers, no clock of its own; the snapshot is never mutated.
 * @param {import('../../src/feed/contract.js').Snapshot} snapshot a feed-shaped read (absent sections are gaps; a missing/non-object snapshot throws)
 * @param {string} [regionId='R7'] a contract region id; an id outside the contract's ten throws
 * @param {{at?: string|number|Date}} [opts] `at` pins the read time (ISO string, epoch ms or Date); default is `snapshot.at`
 * @returns {{
 *   region: string, line: string, at: string|null, source: string, dated: boolean, age_s: number|null,
 *   slots: {
 *     load: {text: string, band: string|null, pct: number|null},
 *     heat: {text: string, band: string|null, c: number|null},
 *     machines: {text: string, total: number, reporting: number},
 *     gaps: {text: string, count: number},
 *     age: {text: string, age_s: number|null, dated: boolean}},
 *   weather: {
 *     machines_total: number, machines_reporting_load: number, machines_reporting_heat: number,
 *     no_reading_machines: string[], load_pct: number|null, load_band: string,
 *     heat_c: number|null, heat_band: string, at: string, age_s: number|null},
 *   gaps: ({slot: 'load'|'heat'|'age'}|{slot: 'machine', id: string})[], gapCount: number}}
 * @throws {TypeError} when the snapshot is missing or not an object
 * @throws {RangeError} when the region id is not one of the contract's ten
 */
export function regionWeatherData(snapshot, regionId = DEFAULT_REGION, opts = {}) {
  if (!snapshot || typeof snapshot !== 'object' || Array.isArray(snapshot)) {
    throw new TypeError('regionWeatherData: snapshot required');
  }
  if (typeof regionId !== 'string' || !REGION_IDS.includes(regionId)) {
    throw new RangeError(`unknown region ${regionId}`);
  }
  const options = opts && typeof opts === 'object' ? opts : {};
  const pin = pinnedMs(snapshot, options);
  const w = regionWeather(snapshot, regionId);

  // The age comes from the weather input's own timestamp, never from a clock: regionWeather.at is
  // the machines collection provenance the weather piece carries; a pin resolves it against now.
  const atText = typeof w.at === 'string' ? w.at : '';
  const readMs = atText === '' ? null : timeMs(atText);
  const dated = readMs !== null;
  const age_s = dated && pin !== null ? Math.max(0, (pin - readMs) / 1000) : null;
  const ageText = dated && pin !== null ? ageLabel(atText, pin) : GAP;

  const loadSlot = w.load_pct === null
    ? { text: GAP, band: null, pct: null }
    : { text: `${w.load_band} ${trim1(w.load_pct)}%`, band: w.load_band, pct: w.load_pct };
  const heatSlot = w.heat_c === null
    ? { text: GAP, band: null, c: null }
    : { text: `${w.heat_band} ${trim1(w.heat_c)}C`, band: w.heat_band, c: w.heat_c };
  const machinesSlot = w.machines_total === 0
    ? { text: '0', total: 0, reporting: 0 }
    : { text: `${w.machines_total}/${w.machines_reporting_load}`, total: w.machines_total, reporting: w.machines_reporting_load };

  const gaps = [];
  if (w.load_pct === null) gaps.push({ slot: 'load' });
  if (w.heat_c === null) gaps.push({ slot: 'heat' });
  if (ageText === GAP) gaps.push({ slot: 'age' });
  for (const id of w.no_reading_machines) gaps.push({ slot: 'machine', id });

  const line = capLine(TEMPLATE
    .replace('{region}', regionId)
    .replace('{load}', loadSlot.text)
    .replace('{heat}', heatSlot.text)
    .replace('{machines}', machinesSlot.text)
    .replace('{gaps}', String(gaps.length))
    .replace('{age}', ageText));

  return {
    region: regionId,
    line,
    at: pin === null ? null : new Date(pin).toISOString(),
    source: w.source,
    dated,
    age_s,
    slots: {
      load: loadSlot,
      heat: heatSlot,
      machines: machinesSlot,
      gaps: { text: String(gaps.length), count: gaps.length },
      age: { text: ageText, age_s, dated },
    },
    weather: {
      machines_total: w.machines_total,
      machines_reporting_load: w.machines_reporting_load,
      machines_reporting_heat: w.machines_reporting_heat,
      no_reading_machines: [...w.no_reading_machines],
      load_pct: w.load_pct,
      load_band: w.load_band,
      heat_c: w.heat_c,
      heat_band: w.heat_band,
      at: w.at,
      age_s: w.age_s,
    },
    gaps,
    gapCount: gaps.length,
  };
}

/**
 * One region's weather line alone (see `regionWeatherData` for the breakdown it reconciles with).
 * @param {import('../../src/feed/contract.js').Snapshot} snapshot
 * @param {string} [regionId='R7']
 * @param {{at?: string|number|Date}} [opts] `at` pins the read time; default is `snapshot.at`
 * @returns {string} the bounded one-line weather for that region
 */
export function regionWeatherLine(snapshot, regionId = DEFAULT_REGION, opts = {}) {
  return regionWeatherData(snapshot, regionId, opts).line;
}

/**
 * The weather lines of all ten contract regions: one line per region in REGION_IDS order, the
 * structured data behind each, and the total gap count that adds up across them (a region with no
 * machines counts its missing load and heat). Pure and deterministic at the pinned read time.
 * @param {import('../../src/feed/contract.js').Snapshot} snapshot
 * @param {{at?: string|number|Date}} [opts] `at` pins the read time for every region; default is `snapshot.at`
 * @returns {{at: string|null, regions: object[], lines: string[], gapCount: number}}
 * @throws {TypeError} when the snapshot is missing or not an object
 */
export function weatherLines(snapshot, opts = {}) {
  if (!snapshot || typeof snapshot !== 'object' || Array.isArray(snapshot)) {
    throw new TypeError('weatherLines: snapshot required');
  }
  const regions = REGION_IDS.map((id) => regionWeatherData(snapshot, id, opts));
  return {
    at: regions[0].at,
    regions,
    lines: regions.map((r) => r.line),
    gapCount: regions.reduce((sum, r) => sum + r.gapCount, 0),
  };
}