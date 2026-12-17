// The fire history curve piece (row W-world-g33) — size-class evolution curve for a single fire.
//
// The journal history of a fire (opened/resized/cleared/reopened events) becomes a curve
// of size-class changes over time. Each event in the normalized journal is mapped to a point
// on the curve, with the size class determined by the fire's age at that event.
//
// The curve is sampled: when there are many events, the oldest points are dropped to keep
// the curve under a maximum of MAX_POINTS (default 100) points. The newest point is always
// kept (named). An empty or null journal yields a "no reader yet" curve: null with count 0,
// never an invented timeline.
//
// Events: `opened`, `resized`, `cleared`, `reopened`.
// Size classes: `<1h`, `<6h`, `<24h`, `older` (boundaries at 1h/6h/24ms).
//
// The piece reads normalizeJournal from fire-card (same dialect, same normalization).

import { normalizeJournal } from '../fire-card/fire-card.mjs';

/** One hour in ms: the first size-class edge. */
const HOUR_MS = 3_600_000;
/** The size-class edges in ms (1h, 6h, 24h): an age below an edge takes that edge's class. */
const SIZE_EDGES_MS = Object.freeze([HOUR_MS, 6 * HOUR_MS, 24 * HOUR_MS]);

/**
 * The size-class label for an age in milliseconds.
 * @param {number|null|undefined} ageMs age in milliseconds, or unknown
 * @returns {'<1h'|'<6h'|'<24h'|'older'|null}
 */
function sizeClassForAge(ageMs) {
  if (typeof ageMs !== 'number' || !Number.isFinite(ageMs)) return null;
  if (ageMs < HOUR_MS) return '<1h';
  if (ageMs < 6 * HOUR_MS) return '<6h';
  if (ageMs < 24 * HOUR_MS) return '<24h';
  return 'older';
}

/**
 * One point on a fire history curve. An unpinned read time leaves `ageMs` and `sizeClass` null
 * (undated, never a fabricated zero age).
 * @typedef {{seq: number, at: string, ageMs: number|null, sizeClass: string|null}} CurvePoint
 */

/**
 * A curve for one fire: list of points with size-class evolution, plus counts.
 * @typedef {{fireId: string, points: readonly CurvePoint[], count: number, noReader: boolean}}
 */

/** Default max points per fire curve. */
export const DEFAULT_MAX_POINTS = 100;

/**
 * The history curve for one fire, sampled to maxPoints.
 *
 * Reads events from the journal (normalized), computes age at each event time
 * relative to the pinned read time, and produces a downsampled curve of
 * size-class evolution. The newest point is always named (seq retained).
 * When there are no events for this fire, returns a null curve with noReader: true.
 *
 * @param {Array|undefined|null} journal journal entries in delta or direct format
 * @param {string} fireId the fire's contract id (e.g., 'meter:strength_gap')
 * @param {object} [options]
 * @param {string|number|Date|null} [options.at] the pinned read time (ISO/epoch/Date); absent or
 *   null means undated: points keep their events but ageMs and sizeClass are null, never 0
 * @param {number} [options.maxPoints=100] maximum points to retain (oldest dropped)
 * @returns {{fireId: string, points: readonly CurvePoint[], count: number, noReader: boolean}}
 *   the frozen curve: points in seq order, newest first (named), with size-class by age at each event
 */
export function curveForFire(journal, fireId, options = {}) {
  if (typeof fireId !== 'string' || !fireId) {
    throw new TypeError(`curveForFire needs a fire id (${fireId})`);
  }

  const normalized = normalizeJournal(journal);
  const events = normalized.filter(e => e.fireId === fireId);
  const isNoReader = events.length === 0;

  // Parse the read time
  let readMs = null;
  const at = options.at;
  if (at !== undefined && at !== null) {
    const ms = typeof at === 'number'
      ? at
      : at instanceof Date ? at.getTime()
      : typeof at === 'string' ? Date.parse(at)
      : NaN;
    if (!Number.isFinite(ms)) {
      throw new TypeError(`curveForFire: read time is not a time (${at})`);
    }
    readMs = ms;
  }

  const maxPoints = options.maxPoints === undefined ? DEFAULT_MAX_POINTS : options.maxPoints;
  if (!Number.isInteger(maxPoints) || maxPoints < 1) {
    throw new TypeError(`curveForFire: maxPoints must be an integer >= 1 (${maxPoints})`);
  }

  // Build the curve points
  // Age at each event = readMs - event.atMs (clamped to >= 0 for future events)
  // Without a pinned read time no age is known: null, never a fabricated 0 (undated-never-0).
  // Size class = sizeClassForAge(age at event time), null when the age is unknown.
  const points = events.map(e => {
    const ageMs = readMs !== null ? Math.max(0, readMs - e.atMs) : null;
    return {
      seq: e.seq,
      at: e.at,
      ageMs,
      sizeClass: sizeClassForAge(ageMs),
    };
  });

  // Downsample: keep newest points (highest seq) up to maxPoints
  // The newest point is always kept (it's the "named" retained seq)
  let retained = points;
  let dropped = 0;

  if (points.length > maxPoints) {
    // Sort by seq descending to get newest first, drop oldest
    const sorted = [...points].sort((a, b) => b.seq - a.seq);
    retained = sorted.slice(0, maxPoints);
    dropped = points.length - maxPoints;

    // Restore to seq order for the output
    retained = [...retained].sort((a, b) => a.seq - b.seq);
  }

  // Freeze the output
  return Object.freeze({
    fireId,
    points: Object.freeze(retained.map(p => Object.freeze(p))),
    count: events.length,
    noReader: isNoReader,
    dropped,
  });
}

/**
 * Build curves for all fires from a snapshot's fires list.
 *
 * Takes the list of fires (from firesFrom or enriched) and a journal, returns
 * an object mapping fireId -> curve, plus aggregate stats.
 *
 * @param {Array<{id: string}>} fires list of fires with id field
 * @param {Array|undefined|null} journal journal entries
 * @param {object} [options]
 * @param {string|number|Date|null} [options.at] the pinned read time; absent or null leaves
 *   every point undated (ageMs and sizeClass null), never a fabricated age 0
 * @param {number} [options.maxPoints=100] max points per curve
 * @returns {{curves: Map<string, ReturnType<curveForFire>>, eventsRead: number, noReaderCount: number}}
 */
export function buildFireCurves(fires, journal, options = {}) {
  const curves = new Map();
  let eventsRead = 0;
  let noReaderCount = 0;

  for (const fire of fires) {
    if (!fire || typeof fire.id !== 'string') continue;
    const curve = curveForFire(journal, fire.id, options);
    curves.set(fire.id, curve);
    eventsRead += curve.count;
    if (curve.noReader) noReaderCount++;
  }

  return Object.freeze({
    curves,
    eventsRead,
    noReaderCount,
  });
}