// The seat health rollup (row SL-X W-world-g26): the fleet health summary the world
// shows for its seats — alive / waiting / stopped counts and per-region splits, the
// longest-silent seat at a pinned read time, and an undated bucket for seats whose
// timestamp is missing or unparseable. Pure aggregation over the input shapes: it
// reads the contract's Unit `alive` state (working | waiting | stopped,
// src/feed/contract.js:27) and the timestamps the shape carries, and invents none.
//
// The bucket rule is a partition by construction (DECIDED in README): every seat
// lands in exactly one of alive/waiting/stopped/undated, so the four counts sum to
// the seat count per region and in total. `undated` takes precedence — a seat with
// no parseable timestamp is never assumed alive or dead, so its state counts
// nowhere else. A dated seat with a missing/unknown state is refused outright
// (a contract-valid seat can never carry one) rather than bucketed by a guess.
//
// Timestamps: a seat's own first-present field wins (SEAT_TIME_FIELDS); snapshot
// seats with none inherit the collection read time `sources.units.at` — the same
// time the inventory panels stamp on unit readings — and bare-array seats inherit
// `options.sourceAt` when given. The contract's Unit carries no per-seat time yet
// (CONTRACT ASK 1 in the README), so on the cut snapshot all seats share that one
// collection time and the silent pick is decided by the id tie-break.
//
// Pure core plus a bound state: `seatHealth` never mutates its input;
// `createSeatHealth(...).apply(delta)` accepts contract deltas (schema/at/seq/ops,
// src/feed/contract.js:46-47), merges upserts sequentially onto a clone, and
// commits only when the whole delta validates — a refused delta changes nothing,
// mirroring the reference applier's atomic refusal (src/feed/apply.js:15) without
// copying its full-record validator: this piece validates seat-scoped fields only.

import { COLLECTIONS, REGION_IDS, SCHEMA } from '../../src/feed/contract.js';

/** The four buckets every seat lands in exactly once, in report order. */
export const SEAT_BUCKETS = Object.freeze(['alive', 'waiting', 'stopped', 'undated']);

/**
 * Per-seat timestamp fields in precedence order: the first field present (not
 * `undefined` and not `null`) is the seat's timestamp — a JSON `null` carries no
 * timestamp, so the next field decides. An unparseable first-present field makes
 * the seat undated and no later field is consulted.
 */
export const SEAT_TIME_FIELDS = Object.freeze([
  'last_seen', 'lastSeen', 'seen_at', 'last_seen_at', 'updated_at', 'updatedAt', 'timestamp', 'at',
]);

/**
 * Parse a seat timestamp to epoch ms, or `null` when it carries no usable time.
 * Strings go through `Date.parse` (the contract's own time check,
 * src/feed/contract.js:82); finite numbers are epoch ms; a `Date` uses its time.
 * Everything else — empty/garbage strings, null, NaN, objects, and numbers
 * outside the representable `Date` range — reads `null` so the caller counts
 * the seat undated instead of guessing (or crashing on) a time.
 * @param {unknown} value
 * @returns {number|null}
 */
export function parseSeatTime(value) {
  if (value instanceof Date) {
    const ms = value.getTime();
    return Number.isFinite(ms) ? ms : null;
  }
  if (typeof value === 'number') {
    return Number.isFinite(value) && Math.abs(value) <= 8640000000000000 ? value : null;
  }
  if (typeof value === 'string') {
    const text = value.trim();
    if (text === '') return null;
    const ms = Date.parse(text);
    return Number.isNaN(ms) ? null : ms;
  }
  return null;
}

/**
 * A seat's raw state text: `alive` first (the contract field), then `state`, then
 * `status`. A JSON `null` carries no state just like a missing field, so the next
 * field decides (fix row t_261216093234693916).
 */
function rawStateOf(rec) {
  for (const field of ['alive', 'state', 'status']) {
    if (rec[field] !== undefined && rec[field] !== null) return rec[field];
  }
  return undefined;
}

/** A seat's region key: its region string verbatim, else `unknown` (never dropped, never invented). */
function regionOf(rec) {
  return typeof rec.region === 'string' && rec.region !== '' ? rec.region : 'unknown';
}

/**
 * Normalise one seat record to the internal shape the rollup counts.
 * @throws {TypeError} on a non-object seat, a missing/empty/non-string id, or a
 *   dated seat whose state is not working/alive/waiting/stopped.
 */
function normalizeSeat(rec, fallbackMs, index) {
  if (!rec || typeof rec !== 'object' || Array.isArray(rec)) {
    throw new TypeError(`seatHealth: seat at index ${index} is not an object`);
  }
  if (typeof rec.id !== 'string' || rec.id === '') {
    throw new TypeError(`seatHealth: seat at index ${index} has no non-empty string id`);
  }
  let seenMs = null;
  let hasField = false;
  for (const field of SEAT_TIME_FIELDS) {
    // A JSON `null` carries no timestamp, just like a missing field, so the
    // next field decides (null-means-absent, fix row t_2612161940557618f1).
    if (rec[field] !== undefined && rec[field] !== null) {
      hasField = true;
      seenMs = parseSeatTime(rec[field]);
      break;
    }
  }
  if (!hasField) seenMs = fallbackMs;
  const alive = rawStateOf(rec);
  let bucket;
  if (seenMs === null) {
    bucket = 'undated';
  } else if (alive === 'working' || alive === 'alive') {
    bucket = 'alive';
  } else if (alive === 'waiting') {
    bucket = 'waiting';
  } else if (alive === 'stopped') {
    bucket = 'stopped';
  } else {
    throw new TypeError(
      `seatHealth: seat ${rec.id} has unknown state ${JSON.stringify(alive)}`
      + ' (a dated seat must be working/alive, waiting or stopped)',
    );
  }
  return {
    id: rec.id,
    region: regionOf(rec),
    kind: typeof rec.kind === 'string' ? rec.kind : null,
    alive: alive === undefined ? null : alive,
    bucket,
    seen_ms: seenMs,
    seen_at: seenMs === null ? null : new Date(seenMs).toISOString(),
  };
}

/**
 * Normalise every kept seat (the kinds filter, when given, applies before id/state
 * validation, so a filtered-out record can never refuse the rollup).
 * @throws {TypeError} on malformed seats or duplicate ids among the kept seats.
 */
function normalizeSeats(records, fallbackMs, kinds) {
  const seen = new Set();
  const out = [];
  records.forEach((rec, index) => {
    if (kinds && !(rec && typeof rec === 'object' && typeof rec.kind === 'string' && kinds.has(rec.kind))) return;
    const seat = normalizeSeat(rec, fallbackMs, index);
    if (seen.has(seat.id)) throw new TypeError(`seatHealth: duplicate seat id ${seat.id}`);
    seen.add(seat.id);
    out.push(seat);
  });
  return out;
}

/**
 * Pull the record list, snapshot fallbacks and seq out of any accepted input:
 * a bare seat array, a `{seats}` object, or a snapshot (its `units`).
 * @throws {TypeError} on a non-object input or a non-array units/seats field.
 */
function extractInput(input) {
  if (Array.isArray(input)) return { records: input, at: undefined, sourceAt: undefined, seq: 0 };
  if (!input || typeof input !== 'object') {
    throw new TypeError('seatHealth: snapshot or seat array required');
  }
  if ('units' in input) {
    if (!Array.isArray(input.units)) throw new TypeError('seatHealth: snapshot units must be an array');
    return {
      records: input.units,
      at: input.at,
      sourceAt: input.sources?.units?.at,
      seq: typeof input.seq === 'number' ? input.seq : 0,
    };
  }
  if ('seats' in input) {
    if (!Array.isArray(input.seats)) throw new TypeError('seatHealth: seats must be an array');
    return {
      records: input.seats,
      at: input.at,
      sourceAt: input.sources?.units?.at ?? input.sourceAt ?? input.source_at,
      seq: typeof input.seq === 'number' ? input.seq : 0,
    };
  }
  return { records: [], at: input.at, sourceAt: input.sources?.units?.at, seq: 0 };
}

/**
 * Resolve options against the input's own fallbacks. An explicit `readTime`
 * (alias `at`) or `sourceAt` must parse — a bad explicit value is refused, never
 * silently dropped — while a bad snapshot-carried value simply dates nothing /
 * pins nothing (the hole is reported in the report, per-brief rule 4).
 * @returns {{kinds: Set<string>|null, fallbackMs: number|null, readMs: number|null}}
 */
function resolveOptions(extracted, options) {
  if (options === undefined) options = {};
  if (!options || typeof options !== 'object' || Array.isArray(options)) {
    throw new TypeError('seatHealth: options must be an object');
  }
  let kinds = null;
  if (options.kinds !== undefined) {
    if (!Array.isArray(options.kinds) || options.kinds.some((k) => typeof k !== 'string')) {
      throw new TypeError('seatHealth: kinds must be an array of strings');
    }
    kinds = new Set(options.kinds);
  }
  let fallbackMs;
  if (options.sourceAt !== undefined) {
    fallbackMs = options.sourceAt === null ? null : parseSeatTime(options.sourceAt);
    if (options.sourceAt !== null && fallbackMs === null) {
      throw new TypeError('seatHealth: sourceAt is not a time');
    }
  } else {
    fallbackMs = parseSeatTime(extracted.sourceAt);
  }
  const pin = options.readTime !== undefined ? options.readTime : options.at;
  let readMs;
  if (pin !== undefined && pin !== null) {
    readMs = parseSeatTime(pin);
    if (readMs === null) throw new TypeError('seatHealth: readTime is not a time');
  } else if (pin === null) {
    readMs = null;
  } else {
    readMs = parseSeatTime(extracted.at);
  }
  return { kinds, fallbackMs, readMs };
}

/** One partition counter set plus its running longest-silent pick. */
function emptyEntry(region) {
  return {
    region,
    seats: 0,
    counts: { alive: 0, waiting: 0, stopped: 0, undated: 0 },
    longest_silent: null,
  };
}

/**
 * Offer a seat to a longest-silent pick: only a dated seat at or before the read
 * time can be silent (a future-dated seat is excluded, never clamped to 0; with
 * no pin there is no pick at all). The greatest duration wins; ties break to the
 * smallest seat id, stated as a rule rather than engine sort stability.
 */
function considerSilent(best, seat, readMs) {
  if (readMs === null || seat.seen_ms === null || seat.seen_ms > readMs) return best;
  const seconds = (readMs - seat.seen_ms) / 1000;
  if (best === null || seconds > best.seconds || (seconds === best.seconds && seat.id < best.id)) {
    return { id: seat.id, region: seat.region, seconds };
  }
  return best;
}

/**
 * Build the rollup report from normalised seats at a pinned read time.
 * Regions are always R1..R10 in contract order (zero-filled), then any extra
 * region present in the input, sorted — so per-region seats sum to the total
 * and an out-of-contract region is listed, never dropped. (`Object.fromEntries`
 * keeps even a `__proto__` region as a listed own key; integer-like region
 * names still follow ordinary JS object key order, contract regions aside.)
 */
function buildReport(seats, readMs) {
  const entries = new Map(REGION_IDS.map((id) => [id, emptyEntry(id)]));
  const extras = [...new Set(seats.map((s) => s.region).filter((r) => !entries.has(r)))].sort();
  for (const region of extras) entries.set(region, emptyEntry(region));
  const counts = { alive: 0, waiting: 0, stopped: 0, undated: 0 };
  let best = null;
  for (const seat of seats) {
    counts[seat.bucket] += 1;
    const entry = entries.get(seat.region);
    entry.seats += 1;
    entry.counts[seat.bucket] += 1;
    entry.longest_silent = considerSilent(entry.longest_silent, seat, readMs);
    best = considerSilent(best, seat, readMs);
  }
  const regions = Object.fromEntries(entries);
  return {
    seats_in: seats.length,
    counts,
    working: counts.alive,
    undated_count: counts.undated,
    read_time: readMs === null ? null : new Date(readMs).toISOString(),
    read_time_ms: readMs,
    longest_silent: best,
    longest_silent_id: best === null ? null : best.id,
    longest_silent_seconds: best === null ? null : best.seconds,
    regions,
  };
}

/**
 * The seat health rollup over one input (pure; never mutates it).
 * @param {object|object[]} input a snapshot, a `{seats}` object, or a bare seat array
 * @param {{readTime?: unknown, at?: unknown, sourceAt?: unknown, kinds?: string[]}} [options]
 *   `readTime`/`at` pins the read time (else a snapshot's `at`, else none);
 *   `sourceAt` supplies the fallback timestamp for seats carrying none (else a
 *   snapshot's `sources.units.at`); `kinds` keeps only seats of the named kinds.
 * @returns {ReturnType<typeof buildReport>}
 * @throws {TypeError} on a malformed input/options, malformed or duplicate seats,
 *   or a bad explicit pin/source.
 */
export function seatHealth(input, options) {
  const extracted = extractInput(input);
  const { kinds, fallbackMs, readMs } = resolveOptions(extracted, options);
  return buildReport(normalizeSeats(extracted.records, fallbackMs, kinds), readMs);
}

/**
 * Deep-copy a plain seat record (delta values are feed data; `Date` fields
 * survive). Non-objects pass through; an uncloneable value falls back to a
 * shallow copy rather than refusing held state over an exotic field.
 */
function cloneRecord(rec) {
  if (!rec || typeof rec !== 'object') return rec;
  try {
    return structuredClone(rec);
  } catch {
    return { ...rec };
  }
}

/**
 * A bound seat-health state: `report()` rebuilds the rollup from the held seats,
 * `seats()` lists the held seats normalised (the same records the rollup counts),
 * and `apply(delta)` moves seats by a contract delta — or an ops array / single
 * op. Upserts merge onto the held record and apply sequentially (a second op on a
 * seat sees the first op's result); `remove` of an unknown id is a no-op; known
 * non-`units` collections are skipped after op/id validation (their values are
 * not inspected). A kinds-filtered seat held dormant is the merge base when an
 * upsert later promotes it into the kept set, and remove by id deletes it too.
 * `seq` (when the delta carries one) must be
 * exactly the next integer, `at` advances the pinned read time, and the whole
 * delta validates before anything commits — a refused delta changes nothing and
 * `apply` returns the committed report.
 * @param {object|object[]} input same shapes as {@link seatHealth}
 * @param {object} [options] same options as {@link seatHealth}
 * @returns {{report: () => ReturnType<typeof buildReport>, seats: () => object[], apply: (delta: unknown) => ReturnType<typeof buildReport>}}
 */
export function createSeatHealth(input, options) {
  const extracted = extractInput(input);
  const { kinds, fallbackMs, readMs } = resolveOptions(extracted, options);
  let held = new Map();
  let dormantById = new Map();
  let dormantSeq = 0;
  for (const rec of extracted.records) {
    // Held verbatim (cloned) so deltas merge onto the caller's full records;
    // validation happens in normalizeSeats on every read, kinds filter included.
    // A kinds-filtered record is held dormant under a synthetic key: the filter
    // applies before the duplicate check, exactly as in the pure builder, and an
    // upsert by id later promotes it — merging onto the dormant base record —
    // while remove by id deletes it outright (dormantById indexes those keys).
    const kept = !kinds || (rec && typeof rec === 'object' && typeof rec.kind === 'string' && kinds.has(rec.kind));
    if (kept && rec && typeof rec === 'object' && typeof rec.id === 'string' && rec.id !== '') {
      if (held.has(rec.id)) throw new TypeError(`seatHealth: duplicate seat id ${rec.id}`);
      held.set(rec.id, cloneRecord(rec));
    } else {
      const hadKept = rec && typeof rec === 'object' && held.has(rec.id);
      dormantSeq += 1;
      const key = `\0dormant-${dormantSeq}`;
      held.set(key, cloneRecord(rec));
      if (
        rec && typeof rec === 'object' && typeof rec.id === 'string' && rec.id !== ''
        && !hadKept && !dormantById.has(rec.id)
      ) {
        dormantById.set(rec.id, key);
      }
    }
  }
  // Refuse malformed held seats up front, exactly as seatHealth would.
  normalizeSeats([...held.values()], fallbackMs, kinds);
  let seq = extracted.seq;
  let currentReadMs = readMs;

  const currentSeats = (map) => normalizeSeats([...map.values()], fallbackMs, kinds);

  function report() {
    return buildReport(currentSeats(held), currentReadMs);
  }

  function seats() {
    return currentSeats(held).map((s) => ({ ...s }));
  }

  function apply(delta) {
    let ops;
    let deltaAt;
    let deltaSeq;
    if (Array.isArray(delta)) {
      ops = delta;
    } else if (delta && typeof delta === 'object' && Array.isArray(delta.ops)) {
      if (delta.schema !== undefined && delta.schema !== SCHEMA) {
        throw new TypeError(`apply: delta schema ${JSON.stringify(delta.schema)} is not ${SCHEMA}`);
      }
      ops = delta.ops;
      deltaAt = delta.at;
      deltaSeq = delta.seq;
    } else if (delta && typeof delta === 'object' && typeof delta.op === 'string') {
      ops = [delta];
      deltaAt = delta.at;
      deltaSeq = delta.seq;
    } else {
      throw new TypeError('apply: delta with ops required');
    }
    if (deltaSeq !== undefined) {
      if (!Number.isInteger(deltaSeq)) throw new TypeError('apply: delta seq must be an integer');
      if (deltaSeq !== seq + 1) {
        throw new TypeError(`apply: delta seq ${deltaSeq} after ${seq}: ask for a fresh snapshot`);
      }
    }
    let nextReadMs = currentReadMs;
    if (deltaAt !== undefined) {
      nextReadMs = parseSeatTime(deltaAt);
      if (nextReadMs === null) throw new TypeError('apply: delta at is not a time');
    }
    const candidate = new Map([...held].map(([id, rec]) => [id, cloneRecord(rec)]));
    const candidateDormant = new Map(dormantById);
    for (const op of ops) {
      if (!op || typeof op !== 'object' || Array.isArray(op)) {
        throw new TypeError('apply: op is not an object');
      }
      // Op shape is validated for every collection, skipped ones included; only
      // the value (below) is seat-scoped and unchecked on a skipped collection.
      if (op.op !== 'upsert' && op.op !== 'remove') {
        throw new TypeError(`apply: unknown op ${JSON.stringify(op.op)}`);
      }
      if (typeof op.id !== 'string' || op.id === '') {
        throw new TypeError('apply: op needs a non-empty string id');
      }
      const coll = op.coll === undefined ? 'units' : op.coll;
      if (coll !== 'units') {
        if (COLLECTIONS.includes(coll)) continue;
        throw new TypeError(`apply: unknown collection ${coll}`);
      }
      if (op.op === 'remove') {
        candidate.delete(op.id);
        const dormantKey = candidateDormant.get(op.id);
        if (dormantKey !== undefined) {
          candidate.delete(dormantKey);
          candidateDormant.delete(op.id);
        }
        continue;
      }
      if (!op.value || typeof op.value !== 'object' || Array.isArray(op.value)) {
        throw new TypeError(`apply: upsert ${op.id} needs a value object`);
      }
      if (op.value.id !== undefined && op.value.id !== op.id) {
        throw new TypeError(`apply: upsert ${op.id} value id ${JSON.stringify(op.value.id)} differs`);
      }
      // Merge base: the held record, else its dormant copy (promotion), else {}.
      let base = candidate.get(op.id);
      if (base === undefined) {
        const dormantKey = candidateDormant.get(op.id);
        if (dormantKey !== undefined) {
          base = candidate.get(dormantKey);
          if (base !== undefined) candidate.delete(dormantKey);
          candidateDormant.delete(op.id);
        }
      }
      candidate.set(op.id, { ...(base ?? {}), ...cloneRecord(op.value), id: op.id });
    }
    // Validate the whole candidate (kinds-filtered) before committing anything.
    const committed = buildReport(currentSeats(candidate), nextReadMs);
    held = candidate;
    dormantById = candidateDormant;
    currentReadMs = nextReadMs;
    seq = deltaSeq === undefined ? seq + 1 : deltaSeq;
    return committed;
  }

  return { report, seats, apply };
}

/**
 * The rollup as plain text: a summary line
 * (`seat-health seats=.. alive=.. waiting=.. stopped=.. undated=.. working=.. read_time=..`),
 * one line per region in report order (`R4 seats=.. alive=.. …`), and a
 * `longest_silent=<id> <seconds>s` line (`none` when no seat can be silent),
 * joined with `\n` and no trailing newline. An absent report renders `''`.
 * @param {ReturnType<typeof buildReport>|null} report
 * @returns {string}
 */
export function renderText(report) {
  if (!report || typeof report !== 'object' || !report.counts || !report.regions) return '';
  const c = report.counts;
  const lines = [
    `seat-health seats=${report.seats_in ?? 0} alive=${c.alive} waiting=${c.waiting} stopped=${c.stopped}`
    + ` undated=${c.undated} working=${report.working ?? c.alive} read_time=${report.read_time ?? 'none'}`,
  ];
  for (const entry of Object.values(report.regions)) {
    const ec = entry.counts;
    lines.push(
      `${entry.region} seats=${entry.seats} alive=${ec.alive} waiting=${ec.waiting}`
      + ` stopped=${ec.stopped} undated=${ec.undated}`,
    );
  }
  lines.push(report.longest_silent === null || report.longest_silent === undefined
    ? 'longest_silent=none'
    : `longest_silent=${report.longest_silent.id} ${report.longest_silent.seconds}s`);
  return lines.join('\n');
}
