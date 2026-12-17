// Stale claimed quests from the journal (world_lab/pieces/stale-claims, row W-world-g44):
// claimed quests whose stage has not moved for longer than a stated threshold, read from
// journal stage events (last stage-change time per quest). Listed oldest-stale first with
// seat, stage and dwell-at-read-time; a quest that moved stage recently drops off, a
// re-claimed quest restarts its dwell from the new claim event, and a quest with no stage
// history is "no reader yet", counted, never called stale by guess.
// Pure: no I/O, no wall clock (the read time is pinned by the caller), no state; frozen
// output; inputs never mutated. Threshold is data: stated in README.md, strict `>`
// (dwell == threshold is not stale), and any unreadable dwell reads null -> not stale.
import { stageHistoryFromDeltas } from '../quest-card/quest-card.mjs';

const HOUR_MS = 3600000;
// Largest |ms| a Date can hold: finite numbers beyond this pass Number.isFinite but
// new Date(ms).toISOString() throws RangeError, so they read as unreadable pins.
const MAX_DATE_MS = 8.64e15;

// Stated threshold in hours (data, README.md). A claimed quest is stale iff its dwell at
// the pinned read time is strictly greater than this. Configurable per call via
// opts.threshold_h; the documented default is below and is tested on both sides of its
// boundary (dwell == threshold is not stale, dwell just above it is stale).
export const STALE_THRESHOLD_H = 48;
export const NO_READER = 'no-reader';
export const NO_READER_YET = 'no reader yet';
export const CLAIMED = 'claimed';

function parseMs(v) {
  const ms = typeof v === 'number' ? v
    : v instanceof Date ? v.getTime()
    : typeof v === 'string' ? Date.parse(v)
    : Number.NaN;
  return Number.isFinite(ms) && Math.abs(ms) <= MAX_DATE_MS ? ms : null;
}

function normalize(input, opts) {
  const o = (opts && typeof opts === 'object') ? { ...opts } : {};
  let deltas = null;
  let baseSnapshot = null;
  let readAt = null;
  let threshold_h = STALE_THRESHOLD_H;
  let opsCarrier = false;

  if (Array.isArray(input)) {
    deltas = input;
  } else if (input && typeof input === 'object') {
    if (Array.isArray(input.deltas)) deltas = input.deltas;
    else if (Array.isArray(input.journal)) deltas = input.journal;
    else if (Array.isArray(input.events)) deltas = input.events;
    else if (Array.isArray(input.ops)) { deltas = [input]; opsCarrier = true; }
    baseSnapshot = input.baseSnapshot ?? input.base_snapshot ?? input.snapshot ?? null;
    // A single contract delta's `at` is its event timestamp, not the pinned read time, so
    // the ops carrier never takes its read pin from `at` (explicit read-time keys still work).
    readAt = opsCarrier
      ? (input.readAt ?? input.read_at ?? input.readTime ?? input.read_time ?? null)
      : (input.at ?? input.readAt ?? input.read_at ?? input.readTime ?? input.read_time ?? null);
    threshold_h = input.threshold_h ?? input.thresholdHours ?? input.threshold_hours ?? threshold_h;
  }
  if (deltas === null) deltas = [];
  baseSnapshot = baseSnapshot ?? o.baseSnapshot ?? o.base_snapshot ?? o.snapshot ?? null;
  readAt = readAt ?? o.at ?? o.readAt ?? o.read_at ?? o.readTime ?? o.read_time ?? null;
  threshold_h = o.threshold_h ?? o.thresholdHours ?? o.threshold_hours ?? threshold_h;
  // Default the read pin to the snapshot cut when the caller pins nothing: a read time is
  // required for a provable dwell, and the snapshot cut is the natural one.
  if (readAt === null && baseSnapshot && typeof baseSnapshot.at === 'string') {
    readAt = baseSnapshot.at;
  }
  if (typeof threshold_h !== 'number' || !Number.isFinite(threshold_h) || threshold_h < 0) {
    threshold_h = STALE_THRESHOLD_H;
  }
  return { deltas, baseSnapshot, readAt, threshold_h };
}

/**
 * Stale claimed quests from the journal.
 * Collects every quest id from `baseSnapshot.quests` and from coll=quests delta ops, reads
 * each quest's stage history with `stageHistoryFromDeltas` (reused from the quest-card
 * piece, never edited), and reports the claimed quests whose dwell since their last
 * stage-change exceeds `threshold_h` at the pinned read time.
 *
 * A quest is stale only when: it has at least one stage event (status 'ok'), its current
 * stage is 'claimed', and `current_dwell_h` is a finite number strictly greater than
 * `threshold_h`. Quests with no stage history read `no reader yet`, are counted, and are
 * never listed as stale. Non-claimed current stages never appear. Unknown/unreadable dwell
 * (read pin missing or earlier than the last event) reads as not stale: never guessed.
 *
 * @param {Array|object} input journal-shaped input: a contract delta array, or an object
 *   carrying `deltas`/`journal`/`events`/`ops`; optional `baseSnapshot`, `at`/`readAt`,
 *   `threshold_h`.
 * @param {object} [opts] {baseSnapshot, at/readAt, threshold_h}
 * @returns {object} frozen {quests_read, claimed_read, stale_count, no_reader_count,
 *   threshold_h, read_at, stale: [{id, seat, stage, dwell_h, read_at}]} with `stale`
 *   ordered longest-stale first, tie-broken by id ascending.
 */
export function staleClaims(input, opts = {}) {
  const { deltas, baseSnapshot, readAt, threshold_h } = normalize(input, opts);
  const readMs = parseMs(readAt);
  const readAtIso = readMs !== null ? new Date(readMs).toISOString() : null;

  const baseById = new Map();
  if (baseSnapshot && typeof baseSnapshot === 'object' && Array.isArray(baseSnapshot.quests)) {
    for (const q of baseSnapshot.quests) {
      if (q && typeof q === 'object' && typeof q.id === 'string' && q.id !== '') {
        baseById.set(q.id, q);
      }
    }
  }

  const ids = new Set(baseById.keys());
  const ordered = deltas.map((d, i) => ({ d, i })).sort((a, b) => {
    const sa = typeof a.d?.seq === 'number' && Number.isFinite(a.d.seq) ? a.d.seq : null;
    const sb = typeof b.d?.seq === 'number' && Number.isFinite(b.d.seq) ? b.d.seq : null;
    if (sa !== null && sb !== null && sa !== sb) return sa - sb;
    if (sa !== null && sb === null) return -1;
    if (sa === null && sb !== null) return 1;
    return a.i - b.i;
  }).map((x) => x.d);
  for (const d of ordered) {
    if (!d || typeof d !== 'object' || !Array.isArray(d.ops)) continue;
    for (const op of d.ops) {
      if (op && typeof op === 'object' && op.coll === 'quests' && typeof op.id === 'string' && op.id !== '') {
        ids.add(op.id);
      }
    }
  }

  let questsRead = 0;
  let claimedRead = 0;
  let noReader = 0;
  const stale = [];

  for (const id of ids) {
    const bq = baseById.get(id);
    const history = stageHistoryFromDeltas(id, ordered, {
      fromStatus: bq && typeof bq.status === 'string' ? bq.status : undefined,
      baseAt: bq && baseSnapshot && typeof baseSnapshot.at === 'string' ? baseSnapshot.at : null,
      at: readAt,
    });
    questsRead += 1;
    // No stage history: no reader yet, counted, never called stale by guess.
    if (history.status !== 'ok') {
      noReader += 1;
      continue;
    }
    const last = history.events[history.events.length - 1];
    // Non-claimed current stages never appear (a removal reads to: null, also skipped).
    if (!last || last.to !== CLAIMED) continue;
    claimedRead += 1;
    const dwell = history.current_dwell_h; // null when the read pin is unreadable
    if (typeof dwell !== 'number' || !Number.isFinite(dwell)) continue; // never guess stale
    if (dwell > threshold_h) {
      stale.push(Object.freeze({
        id,
        seat: typeof bq?.assignee === 'string' && bq.assignee !== '' ? bq.assignee : null,
        stage: CLAIMED,
        dwell_h: dwell,
        read_at: readAtIso,
      }));
    }
  }

  // Longest-stale first, deterministic tie-break by id ascending.
  stale.sort((a, b) => {
    if (b.dwell_h !== a.dwell_h) return b.dwell_h - a.dwell_h;
    if (a.id < b.id) return -1;
    if (a.id > b.id) return 1;
    return 0;
  });

  return Object.freeze({
    quests_read: questsRead,
    claimed_read: claimedRead,
    stale_count: stale.length,
    no_reader_count: noReader,
    threshold_h,
    read_at: readAtIso,
    stale: Object.freeze(stale),
  });
}

export const staleClaimedQuests = staleClaims;
export const buildStaleClaims = staleClaims;

export default Object.freeze({
  staleClaims,
  staleClaimedQuests,
  buildStaleClaims,
  STALE_THRESHOLD_H,
  NO_READER,
  NO_READER_YET,
  CLAIMED,
});
