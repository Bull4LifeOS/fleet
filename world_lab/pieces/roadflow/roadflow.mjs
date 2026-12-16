// Piece roadflow: pulses along roads for deltas only — motion means change.
//
// A delta carries no regions of its own (src/feed/contract.js): regions exist per record, and an
// upsert merges into the pre-image record (src/feed/apply.js). So the flow a delta represents is
// read against the snapshot BEFORE it: per op, the record's region as the ops left it (the
// pre-image region for a first touch, then each upsert's region as it merges, exactly as
// applyDelta applies sequentially). Collapsing consecutive repeats gives the touched-region
// sequence; each consecutive pair is one road crossing (a region-changing upsert pulses old ->
// new; a multi-region delta pulses along its sequence, e.g. a claimed row: quest op on the board
// R8 then the seat's unit op in R4). One region or none — empty ops, single-region edits,
// insert-only, remove-only — spawns nothing: no delta, no pulse, no frame.
//
// A pulse lives a fixed duration on [bornAt, bornAt+durationMs) along the straight road between
// the two region centres, and crossings on the same ordered road arriving within batchMs of a
// live pulse's birth merge into it (count grows; lifetime never slides). The flow owns no timer
// and no requestAnimationFrame: the caller advances it with its own clock via tick/needsFrame,
// which is the boolean a rest-loop render returns to continue or stop. Positions are derived,
// never stored in the contract: pass layout rects or any id -> {x,y} map (see README).
import { COLLECTIONS, REGION_IDS, SCHEMA } from '../../src/feed/contract.js';

/** Default fixed pulse lifetime, ms. */
export const DEFAULT_DURATION_MS = 1200;
/** Default merge window anchored at a pulse's birth, ms: the brief's "in one second". */
export const DEFAULT_BATCH_MS = 1000;

const isFiniteNumber = (v) => typeof v === 'number' && Number.isFinite(v);

/**
 * Scale multiplier for a pulse that absorbed `count` deltas: 1 for a lone delta, then
 * 1 + 0.2*log2(count), capped at 2 so a storm road reads bigger without swallowing the map.
 * @param {number} count deltas merged into the pulse (>= 1)
 * @returns {number} uniform scale multiplier
 */
export function pulseScaleForCount(count) {
  // Counts below 1 (or fractional counts) read as the lone-delta scale 1 / the log curve as-is.
  if (!isFiniteNumber(count)) throw new TypeError('pulseScaleForCount: count must be a finite number');
  if (count <= 1) return 1;
  return Math.min(2, 1 + 0.2 * Math.log2(count));
}

/** Parse one position entry into a fresh {x,y}: [x,y] pair, {x,y} point, or {x,y,w,h} rect centre. */
function parseEntry(entry, regionId) {
  if (Array.isArray(entry)) {
    if (entry.length >= 2 && isFiniteNumber(entry[0]) && isFiniteNumber(entry[1])) return { x: entry[0], y: entry[1] };
  } else if (entry && typeof entry === 'object') {
    if (isFiniteNumber(entry.x) && isFiniteNumber(entry.y)) {
      if (isFiniteNumber(entry.w) && isFiniteNumber(entry.h)) {
        return { x: entry.x + entry.w / 2, y: entry.y + entry.h / 2 };
      }
      return { x: entry.x, y: entry.y };
    }
  }
  throw new TypeError(`roadflow: bad position entry for region ${regionId}`);
}

/**
 * Normalise the `positions` option into a lookup (regionId) -> {x,y}|undefined, or null when no
 * positions were supplied (the flow then pulses by region id only and positions read as null).
 * Accepted: a Map, a plain object keyed by region id, an array of layout-style entries
 * ({id,x,y,w,h} rects — centre used — or {id,x,y} points), or a function (regionId) -> entry.
 * Positions are captured once at construction (a function is called lazily per region, then
 * cached): a layout that moves later needs a new flow, so pulses never ride a half-moved map.
 */
function positionsLookup(positions) {
  if (positions === undefined || positions === null) return null;
  if (typeof positions === 'function') {
    const cache = new Map();
    return (id) => {
      if (!cache.has(id)) {
        const entry = positions(id);
        cache.set(id, entry === undefined || entry === null ? undefined : parseEntry(entry, id));
      }
      const hit = cache.get(id);
      return hit ? { ...hit } : undefined;
    };
  }
  const map = new Map();
  const put = (id, entry) => {
    if (typeof id !== 'string' || id === '') throw new TypeError('roadflow: every position needs a string region id');
    map.set(id, parseEntry(entry, id));
  };
  if (positions instanceof Map) {
    for (const [id, entry] of positions) put(id, entry);
  } else if (Array.isArray(positions)) {
    for (const entry of positions) {
      if (!entry || typeof entry !== 'object' || Array.isArray(entry)) throw new TypeError('roadflow: position array entries must be objects with an id');
      put(entry.id, entry);
    }
  } else if (typeof positions === 'object') {
    for (const [id, entry] of Object.entries(positions)) put(id, entry);
  } else {
    throw new TypeError('roadflow: positions must be a Map, an object, an array, or a function');
  }
  return (id) => {
    const hit = map.get(id);
    return hit ? { ...hit } : undefined;
  };
}

/**
 * Structural refusal of a malformed delta, before any region is read from it: the Delta envelope
 * ({schema, at, seq} per the contract — a wrong schema or a non-integer seq is refused here just
 * as applyDelta refuses it) plus every op's shape. Record *field* validity on the merged record
 * stays applyDelta's job; roadflow reads only regions and never applies the delta itself.
 */
function validateDelta(delta) {
  if (!delta || typeof delta !== 'object' || Array.isArray(delta)) throw new TypeError('roadflow: delta must be an object');
  if (delta.schema !== SCHEMA) throw new TypeError(`roadflow: delta schema must be ${SCHEMA}`);
  if (!Number.isInteger(delta.seq) || delta.seq < 1) throw new TypeError('roadflow: delta seq must be a positive integer');
  if (typeof delta.at !== 'string' || Number.isNaN(Date.parse(delta.at))) throw new TypeError('roadflow: delta at must be a time string');
  if (!Array.isArray(delta.ops)) throw new TypeError('roadflow: delta.ops must be an array');
  for (const op of delta.ops) {
    if (!op || typeof op !== 'object' || Array.isArray(op)) throw new TypeError('roadflow: every op must be an object');
    if (op.op !== 'upsert' && op.op !== 'remove') throw new TypeError(`roadflow: unknown op ${op.op}`);
    if (!COLLECTIONS.includes(op.coll)) throw new TypeError(`roadflow: unknown collection ${op.coll}`);
    if (typeof op.id !== 'string' || op.id === '') throw new TypeError('roadflow: every op needs a non-empty string id');
    if (op.value !== undefined) {
      if (!op.value || typeof op.value !== 'object' || Array.isArray(op.value)) throw new TypeError('roadflow: op value must be an object');
      if (op.value.region !== undefined && (typeof op.value.region !== 'string' || op.value.region === '')) {
        throw new TypeError('roadflow: op value region must be a non-empty string');
      }
    }
  }
}

/**
 * The touched-region sequence of a delta against the pre-delta snapshot, consecutive repeats
 * collapsed: per op the pre-image record's region, then (upsert only) the new region when the
 * op carries one. `snapshotBefore` may be null (only the ops' own regions speak). Pure.
 * @param {object|null} snapshotBefore the snapshot the delta applies onto
 * @param {object} delta a contract Delta {schema, at, seq, ops}
 * @returns {string[]} regions in first-touched order, consecutive repeats collapsed
 */
export function touchedRegions(snapshotBefore, delta) {
  const seq = collapsedSequence(snapshotBefore, delta);
  const out = [];
  for (const r of seq) if (!out.includes(r)) out.push(r);
  return out;
}

/**
 * The road crossings of a delta: consecutive pairs of its touched-region sequence, directed
 * first -> second. Pure; see touchedRegions for how the sequence is derived.
 * @param {object|null} snapshotBefore the snapshot the delta applies onto
 * @param {object} delta a contract Delta
 * @returns {{from: string, to: string}[]} one entry per crossing, in op order
 */
export function deltaPairs(snapshotBefore, delta) {
  const seq = collapsedSequence(snapshotBefore, delta);
  const pairs = [];
  for (let i = 1; i < seq.length; i += 1) pairs.push({ from: seq[i - 1], to: seq[i] });
  return pairs;
}

function collapsedSequence(snapshotBefore, delta) {
  validateDelta(delta);
  if (snapshotBefore !== null && snapshotBefore !== undefined && (typeof snapshotBefore !== 'object' || Array.isArray(snapshotBefore))) {
    throw new TypeError('roadflow: snapshotBefore must be an object or null');
  }
  const indexes = new Map(); // coll -> Map(id -> region), built lazily per touched collection
  const indexOf = (coll) => {
    if (!indexes.has(coll)) {
      const records = snapshotBefore?.[coll];
      const byId = new Map();
      if (records !== undefined) {
        if (!Array.isArray(records)) throw new TypeError(`roadflow: snapshotBefore.${coll} must be an array`);
        for (const rec of records) {
          if (!rec || typeof rec !== 'object' || typeof rec.id !== 'string' || rec.id === '') {
            throw new TypeError(`roadflow: snapshotBefore.${coll} holds a record without a string id`);
          }
          if (rec.region !== undefined && typeof rec.region !== 'string') {
            throw new TypeError(`roadflow: snapshotBefore.${coll}/${rec.id} region must be a string`);
          }
          if (byId.has(rec.id)) throw new TypeError(`roadflow: snapshotBefore.${coll}/${rec.id}: duplicate id`);
          byId.set(rec.id, typeof rec.region === 'string' ? rec.region : null);
        }
      }
      indexes.set(coll, byId);
    }
    return indexes.get(coll);
  };
  const seq = [];
  const append = (region) => {
    if (typeof region === 'string' && region !== '' && seq[seq.length - 1] !== region) seq.push(region);
  };
  // Ops apply sequentially onto the evolving record list (apply.js), so a second op on the same
  // record reads the region the first op left it in — tracked in `overrides`, never re-read from
  // the pre-delta snapshot. Without this a same-record region change would echo a spurious
  // reverse pulse on the very next op.
  const overrides = new Map(); // `${coll}\0${id}` -> region | null (removed / not yet inserted)
  for (const op of delta.ops) {
    const key = `${op.coll}\0${op.id}`;
    const oldRegion = overrides.has(key) ? overrides.get(key) : (indexOf(op.coll).get(op.id) ?? null);
    append(oldRegion);
    if (op.op === 'upsert') {
      const newRegion = op.value?.region ?? oldRegion;
      overrides.set(key, newRegion);
      append(newRegion);
    } else {
      overrides.set(key, null);
    }
  }
  return seq;
}

/**
 * Create a road flow: the pulse state machine for one world.
 *
 * @param {object} [options]
 * @param {number} [options.durationMs=1200] fixed pulse lifetime; must be finite and > 0
 * @param {number} [options.batchMs=1000] merge window from a pulse's birth; finite, >= 0
 *   (0 = never merge). A crossing merges when `atMs - bornAt < batchMs`.
 * @param {*} [options.positions] region geometry: Map/object/array/function (see module header);
 *   when supplied every pulsed region must have a position, when omitted pulses carry region ids
 *   only and positions read as null.
 * @returns flow state machine {applyDelta, spawn, tick, needsFrame, positionAt, road, positionOf, stats}
 */
export function createRoadFlow(options = {}) {
  if (!options || typeof options !== 'object' || Array.isArray(options)) throw new TypeError('roadflow: options must be an object');
  const durationMs = options.durationMs === undefined ? DEFAULT_DURATION_MS : options.durationMs;
  const batchMs = options.batchMs === undefined ? DEFAULT_BATCH_MS : options.batchMs;
  if (!isFiniteNumber(durationMs) || durationMs <= 0) throw new TypeError('roadflow: durationMs must be a finite number > 0');
  if (!isFiniteNumber(batchMs) || batchMs < 0) throw new TypeError('roadflow: batchMs must be a finite number >= 0');
  const lookup = positionsLookup(options.positions);

  let pulses = []; // live pulses, oldest first: {id, from, to, count, bornAt, expiresAt, fromPos, toPos}
  let nextId = 1;
  let lastAt = null;
  const counts = { deltas: 0, pairs: 0, spawned: 0, merged: 0, expired: 0 };

  function checkTime(atMs) {
    if (!isFiniteNumber(atMs) || atMs < 0) throw new TypeError('roadflow: atMs must be a finite number >= 0');
    if (lastAt !== null && atMs < lastAt) throw new RangeError(`roadflow: time went backwards (${atMs} < ${lastAt})`);
  }
  function advance(atMs) {
    checkTime(atMs);
    lastAt = atMs;
    const kept = [];
    for (const p of pulses) {
      if (p.expiresAt <= atMs) counts.expired += 1;
      else kept.push(p);
    }
    pulses = kept;
  }
  function validatePair(from, to) {
    if (typeof from !== 'string' || from === '' || typeof to !== 'string' || to === '') {
      throw new TypeError('roadflow: from and to must be non-empty region id strings');
    }
    if (from === to) throw new TypeError(`roadflow: a road needs two different regions (${from} -> ${to})`);
    for (const id of [from, to]) {
      if (lookup) {
        if (!lookup(id)) throw new TypeError(`roadflow: no position for region ${id}`);
      } else if (!REGION_IDS.includes(id)) {
        throw new TypeError(`roadflow: unknown region ${id}`);
      }
    }
  }
  function endpoints(from, to) {
    if (!lookup) return { fromPos: null, toPos: null };
    return { fromPos: lookup(from), toPos: lookup(to) };
  }
  function tAt(pulse, atMs) {
    // A snapshot carries its own lifetime (expiresAt - bornAt is the duration it was born
    // under), so positionAt answers for the pulse's flow, not necessarily this one's.
    const span = Number.isFinite(pulse.expiresAt) && pulse.expiresAt > pulse.bornAt
      ? pulse.expiresAt - pulse.bornAt
      : durationMs;
    const t = (atMs - pulse.bornAt) / span;
    return Math.min(1, Math.max(0, t));
  }
  function snapshot(pulse, atMs) {
    const t = tAt(pulse, atMs);
    const withPos = pulse.fromPos && pulse.toPos
      ? {
          x: pulse.fromPos.x + (pulse.toPos.x - pulse.fromPos.x) * t,
          y: pulse.fromPos.y + (pulse.toPos.y - pulse.fromPos.y) * t,
        }
      : { x: null, y: null };
    return Object.freeze({
      id: pulse.id, from: pulse.from, to: pulse.to, count: pulse.count,
      bornAt: pulse.bornAt, expiresAt: pulse.expiresAt, t,
      ...withPos,
      fromPos: pulse.fromPos ? Object.freeze({ ...pulse.fromPos }) : null,
      toPos: pulse.toPos ? Object.freeze({ ...pulse.toPos }) : null,
    });
  }
  // Spawn or merge one validated crossing at atMs (clock already advanced, expiry swept).
  function cross(from, to, atMs) {
    for (let i = pulses.length - 1; i >= 0; i -= 1) {
      const p = pulses[i];
      if (p.from === from && p.to === to && atMs - p.bornAt < batchMs) {
        p.count += 1;
        counts.merged += 1;
        return p;
      }
    }
    const pulse = {
      id: nextId, from, to, count: 1, bornAt: atMs, expiresAt: atMs + durationMs,
      ...endpoints(from, to),
    };
    nextId += 1;
    pulses.push(pulse);
    counts.spawned += 1;
    return pulse;
  }

  return {
    /**
     * Feed one delta (read against `snapshotBefore`, before the caller applies it) at time
     * `atMs`. Returns frozen snapshots of the pulses this delta spawned or merged into, in pair
     * order — empty when the delta touches zero or one region. A refused delta (malformed, or a
     * region with no position / outside the contract) throws and counts nothing.
     */
    applyDelta(snapshotBefore, delta, atMs) {
      const pairs = deltaPairs(snapshotBefore, delta); // validates the delta shape first
      for (const { from, to } of pairs) validatePair(from, to);
      // Mirror applyDelta's ordering rule when the pre-delta snapshot carries a seq: a gapped or
      // replayed delta must not pulse a world it will never be applied to. (Snapshots cut from
      // world.json carry no seq; there the shape check above is the whole envelope rule.)
      if (snapshotBefore && Number.isFinite(snapshotBefore.seq) && delta.seq !== snapshotBefore.seq + 1) {
        throw new RangeError(`roadflow: delta seq ${delta.seq} after ${snapshotBefore.seq}: ask for a fresh snapshot`);
      }
      advance(atMs);
      // One delta contributes at most once per road, however often its region sequence revisits
      // the same ordered pair: later revisits in this delta return the same pulse, count intact.
      const seen = new Map();
      const touched = pairs.map(({ from, to }) => {
        const key = `${from}\0${to}`;
        if (!seen.has(key)) seen.set(key, cross(from, to, atMs));
        return seen.get(key);
      });
      counts.deltas += 1;
      counts.pairs += pairs.length;
      return touched.map((p) => snapshot(p, atMs));
    },
    /**
     * Spawn (or merge, per the batch rule) one pulse on the road from -> to at `atMs`: the
     * primitive `applyDelta` uses per crossing, for callers that know the flow themselves.
     * @returns {object[]} a one-element array with the touched pulse snapshot
     */
    spawn(from, to, atMs) {
      validatePair(from, to);
      advance(atMs);
      return [snapshot(cross(from, to, atMs), atMs)];
    },
    /**
     * Advance the flow's clock to `atMs`, expire finished pulses, and return frozen snapshots
     * of the live ones (each with its current `t`, `x`, `y` along its road).
     */
    tick(atMs) {
      advance(atMs);
      return pulses.map((p) => snapshot(p, atMs));
    },
    /** True iff a pulse lives at `atMs` — the exact boolean a render loop returns to continue. */
    needsFrame(atMs) {
      advance(atMs);
      return pulses.length > 0;
    },
    /**
     * Where `pulse` (a snapshot from tick/applyDelta/spawn) is at `atMs`: {x, y, t} clamped to
     * the road, or null when the flow has no positions for its regions. A pure query: it neither
     * advances the flow clock nor expires anything.
     */
    positionAt(pulse, atMs) {
      if (!pulse || typeof pulse !== 'object' || !Number.isFinite(pulse.bornAt)) {
        throw new TypeError('roadflow: positionAt needs a pulse snapshot with a bornAt');
      }
      if (!isFiniteNumber(atMs) || atMs < 0) throw new TypeError('roadflow: atMs must be a finite number >= 0');
      const t = tAt(pulse, atMs);
      const fromPos = pulse.fromPos ? parseEntry(pulse.fromPos, pulse.from) : lookup?.(pulse.from);
      const toPos = pulse.toPos ? parseEntry(pulse.toPos, pulse.to) : lookup?.(pulse.to);
      if (!fromPos || !toPos) return null;
      return Object.freeze({
        x: fromPos.x + (toPos.x - fromPos.x) * t,
        y: fromPos.y + (toPos.y - fromPos.y) * t,
        t,
      });
    },
    /**
     * The road itself: both region centres and their distance. Length is null when the flow has
     * no positions; with positions, a region without one refuses here too.
     */
    road(from, to) {
      validatePair(from, to);
      const { fromPos, toPos } = endpoints(from, to);
      return Object.freeze({
        from, to, fromPos, toPos,
        length: fromPos ? Math.hypot(toPos.x - fromPos.x, toPos.y - fromPos.y) : null,
      });
    },
    /** A copy of a region's centre {x,y}, or undefined (no positions, or none for that region). */
    positionOf(regionId) {
      return lookup ? lookup(regionId) : undefined;
    },
    /** Counters: successful deltas/pairs processed, pulses spawned/merged/expired, live now. */
    stats() {
      return { ...counts, active: pulses.length, lastAt };
    },
  };
}
