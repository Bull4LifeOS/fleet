// The quest stage dwell histogram (world_lab/pieces/quest-dwell, row W-world-g34): from the landed replay
// journal's stage events (reusing the quest-card piece's stageHistoryFromDeltas shape, never editing its
// folder), the dwell-time distribution per stage: a bucketed histogram with stated bucket edges, median
// and p90 per stage where samples exist, and still-open (censored) dwells counted separately. Stage
// regressions (re-opened) start a new dwell record. Pure aggregation over journal-shaped input: no I/O,
// no wall clock (the read time is pinned by the caller), no state, frozen output, inputs never mutated.
import { stageHistoryFromDeltas } from '../quest-card/quest-card.mjs';

const HOUR_MS = 3600000;

export const BUCKET_EDGES = Object.freeze([1, 6, 24]);
export const BUCKET_LABELS = Object.freeze(['<1h', '1-6h', '6-24h', '>=24h']);
export const BUCKET_EDGES_HOURS = BUCKET_EDGES;
export const BUCKETS = BUCKET_EDGES;
export const EDGES = BUCKET_EDGES;

export const NO_READER = 'no-reader';
export const NO_READER_YET = 'no reader yet';

const round6 = (x) => Math.round(x * 1e6) / 1e6;
const MAX_DATE_MS = 8.64e15;

function parseMs(v) {
  const ms = typeof v === 'number' ? v
    : v instanceof Date ? v.getTime()
    : typeof v === 'string' ? Date.parse(v)
    : Number.NaN;
  return Number.isFinite(ms) && Math.abs(ms) <= MAX_DATE_MS ? ms : null;
}

function labelsFrom(edges) {
  const out = [];
  out.push(`<${edges[0]}h`);
  for (let i = 1; i < edges.length; i += 1) out.push(`${edges[i - 1]}-${edges[i]}h`);
  out.push(`>=${edges[edges.length - 1]}h`);
  return out;
}

function edgesFrom(opts) {
  const e = opts?.edges ?? opts?.buckets ?? opts?.bucketEdges ?? opts?.bucket_edges ?? opts?.bucketEdgesHours;
  if (Array.isArray(e) && e.length > 0 && e.every((n) => typeof n === 'number' && Number.isFinite(n))) {
    return [...e].sort((a, b) => a - b);
  }
  return [...BUCKET_EDGES];
}

function bucketIndex(hours, edges) {
  for (let i = 0; i < edges.length; i += 1) if (hours < edges[i]) return i;
  return edges.length;
}

function standardMedian(sorted) {
  const n = sorted.length;
  if (n === 0) return null;
  const mid = Math.floor(n / 2);
  if (n % 2 === 1) return round6(sorted[mid]);
  return round6((sorted[mid - 1] + sorted[mid]) / 2);
}

function lowerMedian(sorted) {
  if (sorted.length === 0) return null;
  return round6(sorted[Math.floor(sorted.length / 2)]);
}

function nearestP90(sorted) {
  const n = sorted.length;
  if (n === 0) return null;
  const idx = Math.ceil(0.9 * n) - 1;
  const clamped = Math.min(Math.max(idx, 0), n - 1);
  return round6(sorted[clamped]);
}

function linearP90(sorted) {
  const n = sorted.length;
  if (n === 0) return null;
  if (n === 1) return round6(sorted[0]);
  const h = 0.9 * (n - 1);
  const lo = Math.floor(h);
  const hi = Math.ceil(h);
  if (lo === hi) return round6(sorted[lo]);
  const frac = h - lo;
  return round6(sorted[lo] * (1 - frac) + sorted[hi] * frac);
}

function normalize(input, opts) {
  const o = (opts && typeof opts === 'object') ? { ...opts } : {};
  // Treat all accepted edge/label aliases as one opts group over one input group, so any opts
  // spelling beats any input spelling (an input key with higher lookup order must not win).
  const hasOptEdges = o.edges != null || o.buckets != null || o.bucketEdges != null
    || o.bucket_edges != null || o.bucketEdgesHours != null;
  const hasOptLabels = o.labels != null || o.bucketLabels != null;
  let deltas = null;
  let baseSnapshot = o.baseSnapshot ?? o.base_snapshot ?? o.snapshot ?? null;
  let readAt = o.at ?? o.readAt ?? o.read_at ?? o.readTime ?? o.read_time ?? null;
  let baseAt = o.baseAt ?? o.base_at ?? null;
  let fromStatus = o.fromStatus ?? o.from_status ?? null;

  if (Array.isArray(input)) deltas = input;
  else if (input && typeof input === 'object') {
    if (Array.isArray(input.deltas)) deltas = input.deltas;
    else if (Array.isArray(input.journal)) deltas = input.journal;
    else if (Array.isArray(input.events)) deltas = input.events;
    else if (Array.isArray(input.ops)) deltas = [input];
    if (input.baseSnapshot !== undefined) baseSnapshot = baseSnapshot ?? input.baseSnapshot;
    if (input.base_snapshot !== undefined) baseSnapshot = baseSnapshot ?? input.base_snapshot;
    if (input.snapshot !== undefined) baseSnapshot = baseSnapshot ?? input.snapshot;
    if (input.at !== undefined) readAt = readAt ?? input.at;
    if (input.readAt !== undefined) readAt = readAt ?? input.readAt;
    if (input.read_at !== undefined) readAt = readAt ?? input.read_at;
    if (input.readTime !== undefined) readAt = readAt ?? input.readTime;
    if (input.read_time !== undefined) readAt = readAt ?? input.read_time;
    if (input.baseAt !== undefined) baseAt = baseAt ?? input.baseAt;
    if (input.base_at !== undefined) baseAt = baseAt ?? input.base_at;
    if (input.fromStatus !== undefined) fromStatus = fromStatus ?? input.fromStatus;
    if (input.from_status !== undefined) fromStatus = fromStatus ?? input.from_status;
    if (!hasOptEdges) {
      if (input.edges !== undefined) o.edges = o.edges ?? input.edges;
      if (input.buckets !== undefined) o.buckets = o.buckets ?? input.buckets;
      if (input.bucketEdges !== undefined) o.bucketEdges = o.bucketEdges ?? input.bucketEdges;
      if (input.bucket_edges !== undefined) o.bucket_edges = o.bucket_edges ?? input.bucket_edges;
      if (input.bucketEdgesHours !== undefined) o.bucketEdgesHours = o.bucketEdgesHours ?? input.bucketEdgesHours;
    }
    if (!hasOptLabels) {
      if (input.labels !== undefined) o.labels = o.labels ?? input.labels;
      if (input.bucketLabels !== undefined) o.bucketLabels = o.bucketLabels ?? input.bucketLabels;
    }
  }
  if (deltas === null && Array.isArray(o.deltas)) deltas = o.deltas;
  if (deltas === null && Array.isArray(o.journal)) deltas = o.journal;
  if (deltas === null && Array.isArray(o.events)) deltas = o.events;
  if (!Array.isArray(deltas)) deltas = [];

  return { deltas, baseSnapshot, readAt, baseAt, fromStatus, opts: o };
}

export function questDwellHistogram(input, opts) {
  const { deltas, baseSnapshot, readAt, baseAt, fromStatus, opts: o } = normalize(input, opts);
  const edges = edgesFrom(o);
  const labels = Array.isArray(o.labels) && o.labels.length === edges.length + 1
    ? o.labels
    : (Array.isArray(o.bucketLabels) ? o.bucketLabels : labelsFrom(edges));

  const ordered = deltas.map((d, i) => ({ d, i })).sort((a, b) => {
    const sa = typeof a.d?.seq === 'number' && Number.isFinite(a.d.seq) ? a.d.seq : null;
    const sb = typeof b.d?.seq === 'number' && Number.isFinite(b.d.seq) ? b.d.seq : null;
    if (sa !== null && sb !== null && sa !== sb) return sa - sb;
    if (sa !== null && sb === null) return -1;
    if (sa === null && sb !== null) return 1;
    return a.i - b.i;
  }).map((x) => x.d);

  const ids = new Set();
  if (baseSnapshot && typeof baseSnapshot === 'object' && Array.isArray(baseSnapshot.quests)) {
    for (const q of baseSnapshot.quests) if (q && typeof q.id === 'string' && q.id !== '') ids.add(q.id);
  }
  for (const d of ordered) {
    if (!d || typeof d !== 'object' || !Array.isArray(d.ops)) continue;
    for (const op of d.ops) {
      if (op && typeof op === 'object' && op.coll === 'quests' && typeof op.id === 'string' && op.id !== '') ids.add(op.id);
    }
  }

  const baseById = new Map();
  if (baseSnapshot && typeof baseSnapshot === 'object' && Array.isArray(baseSnapshot.quests)) {
    for (const q of baseSnapshot.quests) if (q && typeof q.id === 'string' && q.id !== '') baseById.set(q.id, q);
  }

  const samplesByStage = new Map();
  const ensureStage = (s) => {
    if (typeof s !== 'string' || s === '') return;
    if (!samplesByStage.has(s)) samplesByStage.set(s, []);
  };
  for (const s of ['todo', 'claimed', 'blocked', 'done', 'void']) ensureStage(s);

  let completedTotal = 0;
  let undatedCompleted = 0;
  let censored = 0;
  let regressions = 0;
  let questsRead = 0;

  for (const id of ids) {
    const bq = baseById.get(id);
    const hist = stageHistoryFromDeltas(id, ordered, {
      fromStatus: bq && typeof bq.status === 'string' ? bq.status : (typeof fromStatus === 'string' ? fromStatus : undefined),
      baseAt: bq ? (baseSnapshot.at ?? baseAt) : baseAt,
      at: readAt,
    });
    questsRead += 1;
    for (const e of hist.events) {
      if (e && e.reopened === true) regressions += 1;
      if (e && typeof e.from === 'string' && e.from !== '') {
        ensureStage(e.from);
        if (typeof e.dwell_h === 'number' && Number.isFinite(e.dwell_h)) {
          samplesByStage.get(e.from).push(e.dwell_h);
          completedTotal += 1;
        } else {
          undatedCompleted += 1;
        }
      }
    }
    let finalStage = null;
    if (hist.events.length > 0) finalStage = hist.events[hist.events.length - 1].to;
    else if (bq && typeof bq.status === 'string') finalStage = bq.status;
    else if (typeof fromStatus === 'string') finalStage = fromStatus;
    if (typeof finalStage === 'string' && finalStage !== '') {
      censored += 1;
      ensureStage(finalStage);
    }
  }

  const stages = {};
  for (const [stage, samples] of samplesByStage.entries()) {
    const sorted = [...samples].sort((a, b) => a - b);
    const buckets = new Array(edges.length + 1).fill(0);
    for (const v of samples) buckets[bucketIndex(v, edges)] += 1;
    const n = samples.length;
    const median = n >= 2 ? standardMedian(sorted) : null;
    const p90 = n >= 2 ? nearestP90(sorted) : null;
    const medianOut = n >= 2 ? median : NO_READER;
    const p90Out = n >= 2 ? p90 : NO_READER;
    stages[stage] = Object.freeze({
      stage,
      count: n,
      n,
      samples: n,
      completed: n,
      values: Object.freeze([...samples]),
      dwells: Object.freeze([...samples]),
      durations: Object.freeze([...samples]),
      buckets: Object.freeze([...buckets]),
      bucket_counts: Object.freeze([...buckets]),
      bucketCounts: Object.freeze([...buckets]),
      counts: Object.freeze([...buckets]),
      median: medianOut,
      p90: p90Out,
      p50: medianOut,
      median_number: median,
      p90_number: p90,
      median_mean: median,
      median_lower: lowerMedian(sorted),
      p90_nearest: p90,
      p90_linear: n >= 2 ? linearP90(sorted) : null,
      status: n >= 2 ? 'ok' : NO_READER,
      no_reader: n < 2,
      noReader: n < 2,
      bucket_edges: Object.freeze([...edges]),
      bucketEdges: Object.freeze([...edges]),
      bucket_labels: Object.freeze([...labels]),
      bucketLabels: Object.freeze([...labels]),
    });
  }

  const completedPerStage = {};
  for (const [stage, samples] of samplesByStage.entries()) completedPerStage[stage] = samples.length;

  const result = {
    quests_read: questsRead,
    questsRead: questsRead,
    quests: questsRead,
    completed_dwells: completedTotal,
    completedDwells: completedTotal,
    completed: completedTotal,
    completed_dwells_per_stage: completedPerStage,
    completedDwellsPerStage: completedPerStage,
    completedPerStage: completedPerStage,
    censored,
    censored_count: censored,
    censoredCount: censored,
    censored_dwells: censored,
    undated: undatedCompleted,
    undated_count: undatedCompleted,
    undatedCount: undatedCompleted,
    undated_completed: undatedCompleted,
    regressions,
    regression_count: regressions,
    regressionCount: regressions,
    reopened: regressions,
    reopened_count: regressions,
    reopenedCount: regressions,
    stages: Object.freeze(stages),
    byStage: Object.freeze(stages),
    perStage: Object.freeze(stages),
    bucket_edges: Object.freeze([...edges]),
    bucketEdges: Object.freeze([...edges]),
    bucket_labels: Object.freeze([...labels]),
    bucketLabels: Object.freeze([...labels]),
    buckets: Object.freeze([...edges]),
  };
  return Object.freeze(result);
}

export function bucketForDwell(hours, edges = BUCKET_EDGES) {
  const e = edgesFrom({ edges: Array.isArray(edges) ? edges : BUCKET_EDGES });
  const idx = bucketIndex(Number(hours), e);
  const labs = labelsFrom(e);
  return Object.freeze({ index: idx, label: labs[idx], edges: Object.freeze([...e]), labels: Object.freeze([...labs]) });
}

export const questDwell = questDwellHistogram;
export const questDwellData = questDwellHistogram;
export const dwellHistogram = questDwellHistogram;
export const questStageDwell = questDwellHistogram;
export const questStageDwellHistogram = questDwellHistogram;
export const buildQuestDwell = questDwellHistogram;
export const buildQuestDwellHistogram = questDwellHistogram;
export const aggregateQuestDwell = questDwellHistogram;
export const questDwellAggregation = questDwellHistogram;
export const computeQuestDwell = questDwellHistogram;
export const summarizeQuestDwell = questDwellHistogram;

export default Object.freeze({
  questDwellHistogram,
  questDwell,
  questDwellData,
  dwellHistogram,
  questStageDwell,
  questStageDwellHistogram,
  buildQuestDwell,
  buildQuestDwellHistogram,
  aggregateQuestDwell,
  questDwellAggregation,
  computeQuestDwell,
  summarizeQuestDwell,
  bucketForDwell,
  BUCKET_EDGES,
  BUCKET_LABELS,
  BUCKET_EDGES_HOURS,
  BUCKETS,
  EDGES,
  NO_READER,
  NO_READER_YET,
});
