// Piece unit-trails: each unit's recent path across regions, read from journal deltas.
//
// The landed replay journal is a sequence of contract Deltas ({schema, at, seq, ops},
// src/feed/contract.js) applied in seq order; the replay piece keeps its deltas private, so
// this piece ingests Delta objects itself, push-style, and derives each unit's trail from the
// region-change events among them. A trail is pure data for the scene — ordered frozen points
// {region, seq, atMs} — plus pure aging at a pinned read time {ageMs, opacity}. No renderer,
// no positions (region geometry belongs to layout), no timers and no wall clock: the caller
// pins every read time.
//
// Semantics (the design decisions the tests pin):
// - The seed snapshot registers each unit's current region as last-observed at
//   (snapshot.seq ?? 0, snapshot.at) with an EMPTY trail: a snapshot is not journal history.
// - A region-changing upsert appends the destination point at the delta's seq/at. The first
//   move also prepends the origin point stamped with the unit's last-observed seq/at, so the
//   trail always reads as a path ending at the unit's current region. Same-region upserts
//   append nothing but re-stamp the last-observed marker. Sequential ops on one unit in a
//   single delta evolve the region step by step (the roadflow rule), each step a point.
// - An insert is not a region change: it registers the unit with an empty trail. A remove
//   deregisters the unit and clears its trail (absent units are forgotten, as in fires).
//   Non-unit ops never touch trails but still advance seq through the reference apply.
// - Every delta passes the reference applyDelta first (seq chain, field validity); a refused
//   delta, an unparseable or backwards delta time, changes nothing — trails keep their
//   references. Applying a delta replaces only the changed units' trail arrays; every other
//   unit's trail keeps === identity, and a delta with no region change changes no trail.
// - Trails are capped per unit at maxPoints: oldest points drop and are counted (per unit in
//   trailInfo, summed in stats). Aging is a pure function: opacity = clamp(1 - age/fadeMs)
//   with age clamped at >= 0, so reads at any pinned time never mutate the store.
import { REGION_IDS, SCHEMA } from '../../src/feed/contract.js';
import { applyDelta as applyReferenceDelta } from '../../src/feed/apply.js';

/** Default per-unit trail cap: the stated maximum length of one unit's trail. */
export const DEFAULT_MAX_POINTS = 16;
/** Default aging window, ms: a point fades from opacity 1 to 0 over this age. */
export const DEFAULT_FADE_MS = 300_000;

const EMPTY_TRAIL = Object.freeze([]);
const isFiniteNumber = (v) => typeof v === 'number' && Number.isFinite(v);

/**
 * Parse a caller time (epoch ms, Date, or ISO string) to epoch ms. Pure; throws TypeError on
 * anything unparseable, so a pinned read time is never silently guessed.
 */
function parseTime(value, label) {
  if (isFiniteNumber(value)) return value;
  if (value instanceof Date && Number.isFinite(value.getTime())) return value.getTime();
  if (typeof value === 'string' && value !== '') {
    const ms = Date.parse(value);
    if (Number.isFinite(ms)) return ms;
  }
  throw new TypeError(`unit-trails: ${label} must be epoch ms, a Date, or a time string`);
}

/** Validate a fade window: finite and > 0, else TypeError. Returns it unchanged. */
function checkFadeMs(fadeMs) {
  if (!isFiniteNumber(fadeMs) || fadeMs <= 0) {
    throw new TypeError('unit-trails: fadeMs must be a finite number > 0');
  }
  return fadeMs;
}

/** Validate one stored point's shape for the pure aging helpers. */
function checkPoint(point, where) {
  if (!point || typeof point !== 'object' || Array.isArray(point)) {
    throw new TypeError(`unit-trails: ${where} must be a point object`);
  }
  if (typeof point.region !== 'string' || point.region === '') {
    throw new TypeError(`unit-trails: ${where} needs a non-empty string region`);
  }
  if (!isFiniteNumber(point.atMs)) {
    throw new TypeError(`unit-trails: ${where} needs a finite atMs`);
  }
}

/**
 * The fading opacity of one trail point at a pinned read time: 1 at or before the point's
 * time, falling linearly to 0 at age >= fadeMs. A pure function of (point, atMs, fadeMs) —
 * the same inputs always give the same value and nothing is mutated.
 * @param {{region:string, seq?:number, atMs:number}} point a trail point
 * @param {number|Date|string} atMs the pinned read time
 * @param {number} [fadeMs] aging window; defaults to DEFAULT_FADE_MS
 * @returns {number} opacity in [0, 1]
 */
export function opacityAt(point, atMs, fadeMs = DEFAULT_FADE_MS) {
  checkPoint(point, 'opacityAt point');
  checkFadeMs(fadeMs);
  const ageMs = Math.max(0, parseTime(atMs, 'atMs') - point.atMs);
  return Math.min(1, Math.max(0, 1 - ageMs / fadeMs));
}

/**
 * Aged copies of a point list at a pinned read time: each point gains ageMs (clamped >= 0)
 * and opacity (see opacityAt). Frozen copies; the input list and points are never mutated.
 * @param {object[]} points trail points in trail order
 * @param {number|Date|string} atMs the pinned read time
 * @param {number} [fadeMs] aging window; defaults to DEFAULT_FADE_MS
 * @returns {object[]} frozen aged points, same order
 */
export function agedPoints(points, atMs, fadeMs = DEFAULT_FADE_MS) {
  if (!Array.isArray(points)) throw new TypeError('unit-trails: agedPoints needs an array of points');
  checkFadeMs(fadeMs);
  const readMs = parseTime(atMs, 'atMs');
  return Object.freeze(points.map((point) => {
    checkPoint(point, 'agedPoints point');
    const ageMs = Math.max(0, readMs - point.atMs);
    const opacity = Math.min(1, Math.max(0, 1 - ageMs / fadeMs));
    return Object.freeze({ ...point, ageMs, opacity });
  }));
}

/**
 * Create the trail tracker for one world, seeded from a snapshot.
 * @param {object} snapshot contract Snapshot; units are registered at seq `snapshot.seq ?? 0`
 *   and `snapshot.at` with empty trails. Only the units collection, `at` and `seq` are read.
 * @param {object} [options]
 * @param {number} [options.maxPoints=16] per-unit trail cap, an integer >= 1; oldest points
 *   beyond the cap drop and are counted.
 * @param {number} [options.fadeMs=300000] default aging window for trailAt, finite and > 0.
 * @returns tracker {applyDelta, applyJournal, trail, trailAt, trailInfo, currentRegion, ids, stats}
 */
export function createUnitTrails(snapshot, options = {}) {
  if (!options || typeof options !== 'object' || Array.isArray(options)) {
    throw new TypeError('unit-trails: options must be an object');
  }
  const maxPoints = options.maxPoints === undefined ? DEFAULT_MAX_POINTS : options.maxPoints;
  if (!Number.isInteger(maxPoints) || maxPoints < 1) {
    throw new TypeError('unit-trails: maxPoints must be an integer >= 1');
  }
  const fadeMs = options.fadeMs === undefined ? DEFAULT_FADE_MS : checkFadeMs(options.fadeMs);

  if (!snapshot || typeof snapshot !== 'object' || Array.isArray(snapshot)) {
    throw new TypeError('unit-trails: snapshot must be an object');
  }
  if (snapshot.schema !== undefined && snapshot.schema !== SCHEMA) {
    throw new TypeError(`unit-trails: snapshot schema must be ${SCHEMA}`);
  }
  if (!Array.isArray(snapshot.units)) {
    throw new TypeError('unit-trails: snapshot.units must be an array');
  }
  const seedAtMs = parseTime(snapshot.at, 'snapshot at');
  const seedSeq = snapshot.seq ?? 0;
  if (!Number.isInteger(seedSeq) || seedSeq < 0) {
    throw new TypeError('unit-trails: snapshot seq must be an integer >= 0');
  }

  // id -> {region, seq, atMs, points (frozen), dropped}; region/seq/atMs are last-observed.
  const registry = new Map();
  for (const rec of snapshot.units) {
    if (!rec || typeof rec !== 'object' || typeof rec.id !== 'string' || rec.id === '') {
      throw new TypeError('unit-trails: snapshot.units holds a record without a string id');
    }
    if (registry.has(rec.id)) throw new TypeError(`unit-trails: snapshot.units/${rec.id}: duplicate id`);
    if (!REGION_IDS.includes(rec.region)) {
      throw new TypeError(`unit-trails: snapshot.units/${rec.id}: unknown region ${rec.region}`);
    }
    registry.set(rec.id, { id: rec.id, region: rec.region, seq: seedSeq, atMs: seedAtMs, points: EMPTY_TRAIL, dropped: 0 });
  }

  let currentSnap = snapshot;
  let seq = seedSeq;
  let lastAtMs = seedAtMs;
  let deltasApplied = 0;

  const freezePoints = (points) => Object.freeze(points.map((p) => Object.freeze({ ...p })));

  function applyDelta(delta) {
    if (!delta || typeof delta !== 'object' || Array.isArray(delta)) {
      throw new TypeError('unit-trails: delta must be an object');
    }
    if (delta.schema !== SCHEMA) throw new TypeError(`unit-trails: delta schema must be ${SCHEMA}`);
    if (!Array.isArray(delta.ops)) throw new TypeError('unit-trails: delta.ops must be an array');
    for (const op of delta.ops) {
      if (!op || typeof op !== 'object' || Array.isArray(op)) {
        throw new TypeError('unit-trails: every op must be an object');
      }
    }
    // The reference apply is the gatekeeper (seq chain, merged-record validity). It is pure,
    // so until the time checks below pass, nothing in this tracker has changed.
    const nextSnap = applyReferenceDelta(currentSnap, delta);
    const atMs = parseTime(delta.at, 'delta at');
    if (atMs < lastAtMs) {
      throw new RangeError(`unit-trails: delta time went backwards (${atMs} < ${lastAtMs})`);
    }

    // Stage per touched unit: clones are mutated freely; the registry is committed only at
    // the end, so a mid-delta refusal above (the only refusal point) cannot half-apply.
    const staged = new Map();
    const changed = [];
    const markChanged = (id) => { if (!changed.includes(id)) changed.push(id); };
    const stageOf = (id) => {
      if (!staged.has(id)) {
        const existing = registry.get(id);
        if (!existing) return null;
        staged.set(id, { ...existing, points: [...existing.points], removed: false, changed: false });
      }
      const entry = staged.get(id);
      return entry.removed ? null : entry;
    };

    for (const op of delta.ops) {
      if (op.coll !== 'units') continue;
      if (op.op === 'remove') {
        const entry = stageOf(op.id);
        const wasStaged = staged.get(op.id);
        if (entry) {
          entry.removed = true;
          // changed names units whose TRAIL changed: removing a unit that held points
          // changes its trail (to the shared empty); an insert-then-remove of a unit that
          // never held a point leaves every trail exactly as it was.
          if (entry.points.length > 0) {
            entry.changed = true;
            markChanged(op.id);
          }
        } else if (wasStaged?.removed) {
          // Already removed earlier in this delta: nothing more to stage.
        }
        continue;
      }
      if (op.op !== 'upsert') continue; // the reference apply already refused unknown ops
      let entry = stageOf(op.id);
      const mergedRegion = op.value?.region ?? entry?.region;
      if (!entry) {
        // Insert (or re-insert after a remove in this same delta): register, no point —
        // an insertion is not a region change. The reference apply has already validated
        // the merged record, so mergedRegion is a contract region here.
        const prior = staged.get(op.id);
        staged.set(op.id, {
          id: op.id, region: mergedRegion, seq: delta.seq, atMs, points: [], dropped: 0,
          removed: false, changed: prior?.changed ?? false,
        });
        continue;
      }
      const oldRegion = entry.region;
      const oldSeq = entry.seq;
      const oldAtMs = entry.atMs;
      entry.region = mergedRegion;
      entry.seq = delta.seq;
      entry.atMs = atMs;
      if (mergedRegion !== oldRegion) {
        if (entry.points.length === 0) {
          entry.points.push({ region: oldRegion, seq: oldSeq, atMs: oldAtMs });
        }
        entry.points.push({ region: mergedRegion, seq: delta.seq, atMs });
        if (!entry.changed) {
          entry.changed = true;
          markChanged(op.id);
        }
      }
    }

    for (const entry of staged.values()) {
      if (entry.removed) continue;
      while (entry.points.length > maxPoints) {
        entry.points.shift();
        entry.dropped += 1;
      }
    }

    for (const [id, entry] of staged) {
      if (entry.removed) {
        registry.delete(id);
        continue;
      }
      const previous = registry.get(id);
      // Unchanged trails keep their exact array reference; changed trails are frozen anew;
      // an empty trail is always the one shared frozen EMPTY_TRAIL.
      const points = entry.points.length === 0
        ? EMPTY_TRAIL
        : (entry.changed ? freezePoints(entry.points) : (previous?.points ?? EMPTY_TRAIL));
      registry.set(id, {
        id, region: entry.region, seq: entry.seq, atMs: entry.atMs, points, dropped: entry.dropped,
      });
    }

    currentSnap = nextSnap;
    seq = delta.seq;
    lastAtMs = atMs;
    deltasApplied += 1;
    return Object.freeze({ seq, changed: Object.freeze(changed) });
  }

  return {
    /**
     * Feed one journal delta (the next seq after the last applied). Returns a frozen
     * {seq, changed} naming the units whose trail this delta changed, in first-change
     * order — empty when no region changed. A refused delta throws and changes nothing.
     */
    applyDelta,
    /**
     * Feed a journal (an array of deltas) in the given order — seq order, as landed.
     * Per-delta atomic, not whole-journal: a refused delta throws with earlier deltas
     * already applied. Returns the last delta's result (or the current seq state for an
     * empty journal).
     */
    applyJournal(deltas) {
      if (!Array.isArray(deltas)) throw new TypeError('unit-trails: journal must be an array of deltas');
      let result = Object.freeze({ seq, changed: Object.freeze([]) });
      for (const delta of deltas) result = applyDelta(delta);
      return result;
    },
    /**
     * The unit's stored trail: a frozen array of frozen {region, seq, atMs} points in seq
     * order, ending at its current region. Stable reference until the unit moves; one shared
     * frozen [] for units with no history and for unknown ids.
     */
    trail(unitId) {
      return registry.get(unitId)?.points ?? EMPTY_TRAIL;
    },
    /**
     * The unit's trail aged at a pinned read time: frozen {region, seq, atMs, ageMs,
     * opacity} copies via agedPoints. A pure read — it never mutates the store.
     */
    trailAt(unitId, atMs, fadeMsOverride) {
      const fade = fadeMsOverride === undefined ? fadeMs : fadeMsOverride;
      return agedPoints(registry.get(unitId)?.points ?? EMPTY_TRAIL, atMs, fade);
    },
    /** Per-unit facts: last-observed region, point count, dropped count, has-history flag. */
    trailInfo(unitId) {
      const entry = registry.get(unitId);
      if (!entry) {
        return Object.freeze({
          id: unitId, currentRegion: undefined, points: 0, dropped: 0, hasHistory: false,
        });
      }
      return Object.freeze({
        id: entry.id,
        currentRegion: entry.region,
        points: entry.points.length,
        dropped: entry.dropped,
        hasHistory: entry.points.length > 0,
      });
    },
    /** The unit's last-observed region, or undefined for an unknown/removed id. */
    currentRegion(unitId) {
      return registry.get(unitId)?.region;
    },
    /** Registered unit ids in snapshot/insert order (frozen copy). */
    ids() {
      return Object.freeze([...registry.keys()]);
    },
    /**
     * Counters over all registered units: seq/deltas applied, units registered,
     * units_trailed (with at least one point), no_history (registered units with an empty
     * trail), total points held, and points dropped by the cap summed over currently
     * registered units (a removed unit's dropped count leaves the total with it).
     */
    stats() {
      let unitsTrailed = 0;
      let points = 0;
      let dropped = 0;
      for (const entry of registry.values()) {
        if (entry.points.length > 0) unitsTrailed += 1;
        points += entry.points.length;
        dropped += entry.dropped;
      }
      return {
        seq,
        deltas: deltasApplied,
        units: registry.size,
        units_trailed: unitsTrailed,
        no_history: registry.size - unitsTrailed,
        points,
        dropped,
      };
    },
  };
}

/**
 * Build all trails from a seed snapshot plus a journal: createUnitTrails, then applyJournal
 * in the journal's given (seq) order. Returns the tracker, ready for trail/trailAt reads.
 * @param {object} snapshot contract Snapshot seed
 * @param {object[]} journal contract Deltas in seq order
 * @param {object} [options] see createUnitTrails
 */
export function buildTrails(snapshot, journal, options = {}) {
  const trails = createUnitTrails(snapshot, options);
  trails.applyJournal(journal);
  return trails;
}
