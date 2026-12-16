// Snapshot timeline index over journal exports (piece snapshot-index, row W-world-g45).
// One exported journal line = one retained read: its seq range, its time range, per-read
// counts (units/quests/fires) and a one-line digest. The index is searchable by time range
// (inclusive on both boundaries) and by kind; gaps — trimmed ranges folded under a base seq,
// and missing seqs between retained reads — are named with the oldest-retained seq where a
// base seq exists, never interpolated, and a query into a gap returns the gap verdict, never
// a nearest-read guess. Invalid export lines (contract failures via validateDelta from the
// landed journal-export piece) are counted with their seq named and never indexed. Pure:
// no I/O, no timers, the input is never mutated. It imports parseJournal and validateDelta's
// contract from the journal-export piece and the contract shapes from src/feed/contract.js;
// neither is edited here.
import { parseJournal } from '../journal-export/journal-export.mjs';

// Collections whose values determine fires: a read's ops on these are fire-relevant changes.
// Fires themselves are derived state (firesFrom), so a delta alone never yields fire counts.
const FIRE_COLLECTIONS = new Set(['units', 'meters', 'machines', 'quests']);
const KINDS = new Set(['upsert', 'remove', 'mixed', 'empty']);

function atMsOf(at) {
  const m = Date.parse(at);
  return Number.isFinite(m) ? m : NaN;
}

/** The op mix of a delta: upsert / remove / mixed / empty. */
function kindOf(delta) {
  let upsert = 0;
  let remove = 0;
  for (const op of delta.ops) {
    if (op.op === 'upsert') upsert += 1;
    else if (op.op === 'remove') remove += 1;
  }
  const n = delta.ops.length;
  if (n === 0) return 'empty';
  if (remove === 0) return 'upsert';
  if (upsert === 0) return 'remove';
  return 'mixed';
}

/** Per-read counts, each an independent recount of the read's own ops. */
function countsOf(delta) {
  let units = 0;
  let quests = 0;
  let fires = 0;
  for (const op of delta.ops) {
    if (op.coll === 'units') units += 1;
    if (op.coll === 'quests') quests += 1;
    if (FIRE_COLLECTIONS.has(op.coll)) fires += 1;
  }
  return { units, quests, fires };
}

function collectionsOf(delta) {
  const seen = new Set();
  for (const op of delta.ops) seen.add(op.coll);
  return [...seen].sort();
}

function digestOf(delta, counts) {
  return `seq ${delta.seq} @ ${delta.at} | ${kindOf(delta)} | units ${counts.units}, quests ${counts.quests}, fires ${counts.fires}`;
}

/** One index entry for a retained read: a fresh object, the source delta untouched. */
function entryOf(delta) {
  const counts = countsOf(delta);
  const ms = atMsOf(delta.at);
  return {
    seq: delta.seq,
    seqRange: [delta.seq, delta.seq],
    at: delta.at,
    atMs: ms,
    timeRange: [ms, ms],
    kind: kindOf(delta),
    collections: collectionsOf(delta),
    counts,
    digest: digestOf(delta, counts),
  };
}

/**
 * Build the timeline index from any journal form the journal-export piece parses
 * (deltas, JSON lines, NDJSON text, or {deltas, baseSeq?, trimmed?}); see parseJournal.
 * @param {unknown} journal the export in any accepted form
 * @param {object} [options] { baseSeq?: number, trimmed?: boolean }
 * @returns {object} { piece, reads, linesRead, invalid, invalidEntries, trimmed,
 *   trimmedSkipped, base_seq, from_seq, to_seq, gaps, gapCount, gapsCapped }
 */
export function buildIndex(journal, options = {}) {
  const p = parseJournal(journal, options);
  const reads = p.deltas.map(entryOf);
  const gaps = [];
  for (const g of p.gaps) gaps.push({ kind: 'missing', seq: g });
  // The trimmed-away head [1, baseSeq] is a gap too, and it names the oldest-retained seq.
  if (p.trimmed && p.base_seq !== null && p.base_seq > 0) {
    gaps.push({ kind: 'trimmed', seqRange: [1, p.base_seq], oldestRetainedSeq: p.from_seq });
  }
  gaps.sort((a, b) => {
    const aStart = a.kind === 'missing' ? a.seq : a.seqRange[0];
    const bStart = b.kind === 'missing' ? b.seq : b.seqRange[0];
    return aStart - bStart;
  });
  return {
    piece: 'snapshot-index',
    reads,
    linesRead: p.exported + p.invalid_skipped + p.trimmed_skipped,
    invalid: p.invalid_skipped,
    invalidEntries: p.invalid,
    trimmed: p.trimmed,
    trimmedSkipped: p.trimmed_skipped,
    base_seq: p.base_seq,
    from_seq: p.from_seq,
    to_seq: p.to_seq,
    gaps,
    gapCount: gaps.length,
    gapsCapped: p.gaps_capped,
  };
}

function parseTimeBound(v) {
  if (typeof v === 'number') return Number.isFinite(v) ? v : NaN;
  if (typeof v === 'string') {
    const m = Date.parse(v);
    return Number.isFinite(m) ? m : NaN;
  }
  return NaN;
}

/**
 * Range search over the index: by seq window, time window (inclusive both boundaries),
 * kind, and collections touched. Gaps whose seq range overlaps the seq window come back
 * as gap verdicts; a time window alone cannot place a seq gap (missing seqs carry no time).
 * @param {object} index a buildIndex result
 * @param {object} [options] { fromSeq?, toSeq?, fromTime?, toTime?, kind?, collections? }
 * @returns {object} { reads, gaps, total }
 */
export function queryReads(index, options = {}) {
  const { fromSeq, toSeq, fromTime, toTime, kind, collections } = options;
  let fromMs;
  let toMs;
  if (fromTime !== undefined) {
    fromMs = parseTimeBound(fromTime);
    if (!Number.isFinite(fromMs)) throw new TypeError('fromTime is not a time');
  }
  if (toTime !== undefined) {
    toMs = parseTimeBound(toTime);
    if (!Number.isFinite(toMs)) throw new TypeError('toTime is not a time');
  }
  const colls = collections === undefined ? null : [...collections];
  const reads = [];
  for (const e of index.reads) {
    if (fromSeq !== undefined && e.seq < fromSeq) continue;
    if (toSeq !== undefined && e.seq > toSeq) continue;
    if (fromMs !== undefined && e.atMs < fromMs) continue;
    if (toMs !== undefined && e.atMs > toMs) continue;
    if (kind !== undefined && e.kind !== kind) continue;
    if (colls && !colls.every((c) => e.collections.includes(c))) continue;
    reads.push(e);
  }
  const gaps = [];
  if (fromSeq !== undefined || toSeq !== undefined) {
    const lo = fromSeq === undefined ? 0 : fromSeq;
    const hi = toSeq === undefined ? Infinity : toSeq;
    for (const g of index.gaps) {
      const gStart = g.kind === 'missing' ? g.seq : g.seqRange[0];
      const gEnd = g.kind === 'missing' ? g.seq : g.seqRange[1];
      if (gEnd >= lo && gStart <= hi) gaps.push({ verdict: 'gap', gap: g });
    }
  }
  return { reads, gaps, total: reads.length };
}

/**
 * Point lookup: exact seq or exact time. A missing seq answers a gap verdict (trimmed,
   missing or outside-index) and never the nearest read; a time with no read answers none.
 * @param {object} index a buildIndex result
 * @param {object} spec { seq?: number, time?: string|number }
 * @returns {object} {verdict:'gap', gap} | {verdict:'read', read} | {verdict:'none'}
 */
export function readAt(index, spec) {
  const { seq, time } = spec === null || spec === undefined ? {} : spec;
  if (seq !== undefined) {
    if (!Number.isInteger(seq) || seq < 1) throw new TypeError('seq must be a positive integer');
    for (const e of index.reads) if (e.seq === seq) return { verdict: 'read', read: e };
    const q = queryReads(index, { fromSeq: seq, toSeq: seq });
    if (q.gaps.length > 0) return { verdict: 'gap', gap: q.gaps[0].gap };
    return { verdict: 'gap', gap: { kind: 'outside-index', seq } };
  }
  if (time !== undefined) {
    const ms = parseTimeBound(time);
    if (!Number.isFinite(ms)) throw new TypeError('time is not a time');
    for (const e of index.reads) if (e.atMs === ms) return { verdict: 'read', read: e };
    return { verdict: 'none' };
  }
  throw new TypeError('readAt needs seq or time');
}
