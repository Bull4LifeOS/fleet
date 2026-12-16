// The evidence lane (row SL-X W-world-g25): the burst's board-note evidence events over time —
// one dated timeline per row, first-try lands, READY->FIX->READY fix rounds (K05), still-open
// FIXes, orphan FIXes, time-to-land, rolled up per contract region and per carried piece.
//
// The note spellings are copied from the board, never invented: kinds are read the way
// superleader/ready_note.py:84-104 reads them (first whitespace token, exact uppercase, colon
// forms count, FIXED is not FIX), the entry shape is the board's {by, note, text, at}
// (superleader/sqlite_board.py:363-365), and the READY/FIX rule follows superleader/land_gate.py:
// the newest READY decides, a FIX after it voids it, FIXes before the first READY are ignored.
// Regions come from the engine contract (contract.js:25), never a copy here. Pure aggregation:
// no clock, no I/O, no state between calls, and the input is never mutated. Undated events are
// counted in their own bucket and never ordered, aged, or defaulted to a base time.
import { REGION_IDS } from '../../src/feed/contract.js';

/** The evidence kinds the lane carries. RED is carried (the brief's fifth kind) but, having no
 * board-note rule behind it, opens no fix round and blocks no land — see README DECIDED. */
export const EVENT_KINDS = Object.freeze(['SEEN', 'READY', 'LANDED', 'FIX', 'RED']);
const KIND_SET = new Set(EVENT_KINDS);

const isRecord = (v) => v !== null && typeof v === 'object' && !Array.isArray(v);

/** The first field of `fields` present (not undefined) on `obj`, as {found, value}. */
function firstField(obj, fields) {
  for (const f of fields) {
    if (obj[f] !== undefined) return { found: true, value: obj[f] };
  }
  return { found: false, value: undefined };
}

/**
 * Read one event's evidence kind, or null when it carries none. An explicit `kind` (else `type`)
 * field wins and must be an exact EVENT_KINDS member after trimming — an unknown explicit kind
 * reads null rather than falling through to the note text, so a deliberate label is never
 * overruled by a guess. Trimming is the only spelling forgiven on that branch: a trailing colon is
 * not trimmed away, so an explicit `READY:` is an unknown kind (the `KIND:` prefix rule below is a
 * note-text rule, never a spelling for the field). Otherwise the board note text (`note`, else
 * `text`) is parsed exactly as ready_note.py:84-104 does, with RED accepted the same way: a `KIND:`
 * prefix counts however the rest of the line runs (`FIX:tests failed`, `READY::` — the source's
 * startswith checks), else the first whitespace token must be the kind (`READY br sha`, a bare
 * `FIX`, tab-separated and BOM-led lines count); `FIXED`, lowercase kinds and free text do not.
 */
export function kindOf(event) {
  if (!isRecord(event)) return null;
  const explicit = firstField(event, ['kind', 'type']);
  if (explicit.found) {
    if (typeof explicit.value !== 'string') return null;
    const k = explicit.value.trim();
    return KIND_SET.has(k) ? k : null;
  }
  const note = firstField(event, ['note', 'text']);
  if (!note.found || typeof note.value !== 'string') return null;
  let text = note.value.trim();
  if (text.charCodeAt(0) === 0xfeff) text = text.slice(1).trim();
  for (const k of EVENT_KINDS) {
    if (text.startsWith(`${k}:`)) return k; // ready_note.py:96-103: any `KIND:` prefix counts
  }
  const first = text.split(/\s+/)[0] ?? '';
  const token = first.endsWith(':') ? first.slice(0, -1) : first;
  return KIND_SET.has(token) ? token : null;
}

/** Numeric epoch -> ms: magnitudes >= 1e11 are epoch-ms, below are epoch-seconds (board
 * time.time() ~1.7e9 vs JS ms ~1.7e12; the bound separates every realistic stamp). */
function epochToMs(v) {
  return Math.abs(v) >= 1e11 ? v : v * 1000;
}

/** Read a raw time value (number, numeric string, ISO string, Date) as epoch ms, else null. */
function readTimeValue(v) {
  if (typeof v === 'number') return Number.isFinite(v) ? epochToMs(v) : null;
  if (v instanceof Date) {
    const ms = v.getTime();
    return Number.isFinite(ms) ? ms : null;
  }
  if (typeof v === 'string') {
    const t = v.trim();
    if (t === '' || t === 'missing-source') return null; // the siblings' hole spellings (coverage.mjs)
    if (/^[+-]?(\d+\.?\d*|\.\d+)([eE][+-]?\d+)?$/.test(t)) {
      const n = Number(t);
      return Number.isFinite(n) ? epochToMs(n) : null;
    }
    const ms = Date.parse(t); // the contract's own time check (contract.js:82)
    return Number.isFinite(ms) ? ms : null;
  }
  return null;
}

const TIME_FIELDS = ['at', 'timestamp', 'ts', 't', 'time', 'createdAt', 'created_at', 'date'];

/**
 * Read a time as epoch ms, or null when it names no time (undated). Accepts an event object —
 * the first present (not undefined) of at/timestamp/ts/t/time/createdAt/created_at/date decides,
 * so a hole spelling in `at` reads undated even when another field is dated — or a raw time
 * value. Null is the only undated signal: callers must never substitute a base time for it.
 */
export function parseEventTime(value) {
  if (value instanceof Date) return readTimeValue(value);
  if (isRecord(value)) {
    const field = firstField(value, TIME_FIELDS);
    return field.found ? readTimeValue(field.value) : null;
  }
  return readTimeValue(value);
}

const ROW_FIELDS = ['row', 'rowId', 'row_id', 'quest', 'questId', 'quest_id', 'id'];

/** A row id from the first present row field: a non-empty trimmed string, else null (a present
 * but unusable id — number, empty string — decides malformed rather than falling through). */
function rowIdOf(obj) {
  const field = firstField(obj, ROW_FIELDS);
  if (!field.found) return null;
  return typeof field.value === 'string' && field.value.trim() !== '' ? field.value.trim() : null;
}

/** A usable carried label (region/piece): a non-empty trimmed string, else null. */
function labelOf(obj, field) {
  const v = obj?.[field];
  return typeof v === 'string' && v.trim() !== '' ? v.trim() : null;
}

/**
 * Flatten the accepted inputs into {ev, wrapper, index} entries: flat events as given, plus
 * board-shaped row wrappers ({id|row, region?, piece?, notes|events: [...]}) whose notes inherit
 * the wrapper when they carry no row/region/piece of their own; a record with notes/events array
 * fields is a wrapper (notes wins when both are present, and the record's own kind/time fields
 * are then ignored — it is not itself an event). A bare string note becomes an
 * undated {note} event. A lone wrapper object reads as a one-row input; anything else that is
 * not an array reads as empty. The input itself is never copied into or mutated.
 */
function flatten(input) {
  let items;
  if (Array.isArray(input)) items = input;
  else if (isRecord(input) && (Array.isArray(input.notes) || Array.isArray(input.events))) items = [input];
  else return [];
  const out = [];
  for (const item of items) {
    if (isRecord(item) && (Array.isArray(item.notes) || Array.isArray(item.events))) {
      const notes = Array.isArray(item.notes) ? item.notes : item.events;
      for (const n of notes) {
        out.push({ ev: typeof n === 'string' ? { note: n } : n, wrapper: item });
      }
    } else {
      out.push({ ev: item, wrapper: null });
    }
  }
  return out.map((entry, index) => ({ ...entry, index }));
}

/** One zeroed rollup bucket (regions are seeded per contract region; pieces per carried id). */
function emptyBucket(id) {
  return { id, rows: 0, events: 0, datedEvents: 0, undatedEvents: 0, firstTryLands: 0, fixedLands: 0, fixRounds: 0, stillOpenRows: 0, orphanFixes: 0 };
}

/** Fold one finished row into a rollup bucket. */
function addRowToBucket(bucket, row) {
  bucket.rows += 1;
  bucket.events += row.events;
  bucket.datedEvents += row.datedCount;
  bucket.undatedEvents += row.undatedCount;
  bucket.firstTryLands += row.firstTryLands;
  bucket.fixedLands += row.fixedLands;
  bucket.fixRounds += row.fixRounds;
  bucket.stillOpenRows += row.stillOpen ? 1 : 0;
  bucket.orphanFixes += row.orphanFixes;
}

/**
 * The evidence lane of an events input: per-row dated timelines with first-try lands, fix
 * rounds, still-open and orphan FIXes and time-to-land, rolled up per region and per piece.
 *
 * Every input event is classified exactly once — malformed (no usable row id), unknown-kind
 * (kindOf reads none), undated (known kind, no readable time) or dated — so
 * totals.eventsIn = malformed + unknownKind + undated + dated, and the region/piece rollups
 * (every seeded contract region, plus carried unknowns in their own buckets) sum back to the
 * per-row counts. Per row, dated events run in (time, input index) order through the segment
 * machine stated in README.md: a qualifying LANDED (ready-seen, no open FIX) ends a segment as
 * a first-try land (zero fix rounds in it) or a fixed land, and resets it. Kind counts include
 * undated notes; timeline and timing fields are dated-only and null without qualifying stamps.
 * Malformed input reads as empty counts, never a throw.
 */
export function evidenceData(events) {
  const flat = flatten(events);
  let malformedEvents = 0;
  let unknownKindEvents = 0;
  let undatedEvents = 0;
  let datedEvents = 0;

  const accs = new Map(); // row id -> accumulator (insertion order, sorted at the end)
  for (const { ev, wrapper, index } of flat) {
    const rowId = isRecord(ev) ? (rowIdOf(ev) ?? (wrapper && !firstField(ev, ROW_FIELDS).found ? rowIdOf(wrapper) : null)) : null;
    if (rowId === null) { malformedEvents += 1; continue; }
    const kind = kindOf(ev);
    if (kind === null) { unknownKindEvents += 1; continue; }
    const atMs = parseEventTime(ev);
    let acc = accs.get(rowId);
    if (!acc) {
      acc = {
        row: rowId, region: 'unmapped', piece: 'unknown', regionSet: false, pieceSet: false,
        events: 0, datedCount: 0, undatedCount: 0,
        counts: { SEEN: 0, READY: 0, LANDED: 0, FIX: 0, RED: 0 },
        dated: [],
        firstReadyAtMs: null, landedAtMs: null, timeToLandMs: null,
        firstTryLands: 0, fixedLands: 0, fixRounds: 0, orphanFixes: 0,
        landedNoReady: 0, landedWithOpenFix: 0,
        segReady: false, segOpenFix: false, segRounds: 0, segOrphans: 0, segLastReadyAtMs: null,
      };
      accs.set(rowId, acc);
    }
    // First classified event (input order) carrying a usable label sets the row's bucket;
    // a wrapper's label is the note's when the note carries none of its own.
    if (!acc.regionSet) {
      const region = labelOf(ev, 'region') ?? labelOf(wrapper, 'region');
      if (region !== null) { acc.region = region; acc.regionSet = true; }
    }
    if (!acc.pieceSet) {
      const piece = labelOf(ev, 'piece') ?? labelOf(wrapper, 'piece');
      if (piece !== null) { acc.piece = piece; acc.pieceSet = true; }
    }
    acc.events += 1;
    acc.counts[kind] += 1;
    if (atMs === null) {
      acc.undatedCount += 1;
      undatedEvents += 1;
    } else {
      acc.datedCount += 1;
      datedEvents += 1;
      acc.dated.push({ kind, atMs, index });
    }
  }

  const resetSegment = (acc) => {
    acc.segReady = false;
    acc.segOpenFix = false;
    acc.segRounds = 0;
    acc.segOrphans = 0;
    acc.segLastReadyAtMs = null;
  };

  const rows = [];
  for (const acc of accs.values()) {
    acc.dated.sort((a, b) => (a.atMs - b.atMs) || (a.index - b.index));
    for (const { kind, atMs } of acc.dated) {
      if (kind === 'READY') {
        if (acc.segOpenFix) { acc.fixRounds += 1; acc.segRounds += 1; acc.segOpenFix = false; }
        if (acc.firstReadyAtMs === null) acc.firstReadyAtMs = atMs;
        acc.segReady = true;
        acc.segLastReadyAtMs = atMs;
      } else if (kind === 'FIX') {
        if (acc.segReady) acc.segOpenFix = true;
        else { acc.orphanFixes += 1; acc.segOrphans += 1; }
      } else if (kind === 'LANDED') {
        if (acc.segReady && !acc.segOpenFix) {
          if (acc.segRounds === 0) acc.firstTryLands += 1; else acc.fixedLands += 1;
          if (acc.landedAtMs === null) {
            acc.landedAtMs = atMs;
            acc.timeToLandMs = atMs - acc.segLastReadyAtMs;
          }
          resetSegment(acc);
        } else if (acc.segReady) {
          acc.landedWithOpenFix += 1; // K05: the open FIX voided that READY; the segment stays open
        } else {
          acc.landedNoReady += 1;
          resetSegment(acc);
        }
      }
      // SEEN and RED are timeline kinds only: they change no READY/FIX state.
    }
    let lane;
    if (acc.segOpenFix) lane = 'still-open';
    else if (acc.segReady) lane = 'ready-no-land';
    else if (acc.segOrphans > 0) lane = 'fix-no-ready';
    else if (acc.firstTryLands > 0) lane = 'first-try-land';
    else if (acc.fixedLands > 0) lane = 'fixed-land';
    else if (acc.landedNoReady > 0) lane = 'landed-no-ready';
    else if (acc.datedCount === 0) lane = 'undated-only';
    else lane = 'no-ready';
    rows.push({
      row: acc.row, region: acc.region, piece: acc.piece, lane,
      firstTryLand: acc.firstTryLands > 0,
      firstTryLands: acc.firstTryLands, fixedLands: acc.fixedLands, fixRounds: acc.fixRounds,
      stillOpen: acc.segOpenFix, orphanFixes: acc.orphanFixes,
      landedNoReady: acc.landedNoReady, landedWithOpenFix: acc.landedWithOpenFix,
      seenCount: acc.counts.SEEN, readyCount: acc.counts.READY, fixCount: acc.counts.FIX,
      landedCount: acc.counts.LANDED, redCount: acc.counts.RED,
      events: acc.events, datedCount: acc.datedCount, undatedCount: acc.undatedCount,
      firstReadyAtMs: acc.firstReadyAtMs, landedAtMs: acc.landedAtMs, timeToLandMs: acc.timeToLandMs,
      timeline: acc.dated.map(({ kind, atMs, index }) => ({ kind, atMs, index })),
    });
  }
  rows.sort((a, b) => (a.row < b.row ? -1 : a.row > b.row ? 1 : 0));

  const regionBuckets = new Map(REGION_IDS.map((id) => [id, emptyBucket(id)]));
  const extraRegions = new Set();
  const pieceBuckets = new Map();
  for (const row of rows) {
    if (!regionBuckets.has(row.region)) { regionBuckets.set(row.region, emptyBucket(row.region)); extraRegions.add(row.region); }
    addRowToBucket(regionBuckets.get(row.region), row);
    if (!pieceBuckets.has(row.piece)) pieceBuckets.set(row.piece, emptyBucket(row.piece));
    addRowToBucket(pieceBuckets.get(row.piece), row);
  }
  const regions = [
    ...REGION_IDS.map((id) => regionBuckets.get(id)),
    ...[...extraRegions].sort().map((id) => regionBuckets.get(id)),
  ];
  const pieces = [...pieceBuckets.keys()].sort().map((id) => pieceBuckets.get(id));

  const sum = (f) => rows.reduce((n, r) => n + f(r), 0);
  const totals = {
    eventsIn: flat.length,
    malformedEvents, unknownKindEvents, undatedEvents, datedEvents,
    rows: rows.length,
    firstTryLands: sum((r) => r.firstTryLands),
    fixedLands: sum((r) => r.fixedLands),
    fixRounds: sum((r) => r.fixRounds),
    stillOpenRows: sum((r) => (r.stillOpen ? 1 : 0)),
    orphanFixes: sum((r) => r.orphanFixes),
    landedNoReady: sum((r) => r.landedNoReady),
  };
  return { rows, regions, pieces, totals };
}
