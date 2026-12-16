// Bench for piece seat-health: one JSON line {"piece": "seat-health", ...}.
//
// Measures the ms to build the seat health rollup from the real snapshot (77 units,
// cut 2026-12-15, pinned read time snapshot.at) at the snapshot size, reporting the
// per-state counts, the longest-silent seat and the undated count alongside. The
// guard is the sibling convention: every count is re-derived straight off the
// snapshot (buckets, per-region splits, the silent pick and the seat-kind subset)
// and checked before any timing is printed — a wrong count would make the rate a lie.
//
// Run: node pieces/seat-health/bench.mjs   (from world_lab/)
import { readFileSync } from 'node:fs';
import { performance } from 'node:perf_hooks';
import { seatHealth } from './seat-health.mjs';

const snap = JSON.parse(readFileSync(new URL('../../data/snapshot/world.json', import.meta.url), 'utf8'));
const REPS = 200;
const SEAT_KINDS = ['free_seat', 'paid_seat', 'phone_seat'];

const report = seatHealth(snap);
const seatKinds = seatHealth(snap, { kinds: SEAT_KINDS });

// Independent re-derivation straight off the snapshot: a unit's timestamp is the
// first present (non-null) field of SEAT_TIME_FIELDS when the shape carries one,
// else the collection time sources.units.at (an unparseable first-present field
// makes the seat undated with no fall-through; a JSON null carries no timestamp
// so the next field decides — fix row t_2612161940557618f1); undated takes the
// bucket first, then raw state (alive field, else state, else status, treating a
// JSON null as absent like a missing field — fix row t_261216093234693916) with
// working/alive -> alive, waiting, stopped.
const sourceMs = Date.parse(snap.sources?.units?.at ?? '');
const readMs = Date.parse(snap.at);
const SEAT_TIME_FIELDS = ['last_seen', 'lastSeen', 'seen_at', 'last_seen_at', 'updated_at', 'updatedAt', 'timestamp', 'at'];
function parseBenchTime(value) {
  if (value instanceof Date) {
    const ms = value.getTime();
    return Number.isFinite(ms) ? ms : NaN;
  }
  if (typeof value === 'number') {
    return Number.isFinite(value) && Math.abs(value) <= 8640000000000000 ? value : NaN;
  }
  if (typeof value === 'string') {
    const text = value.trim();
    if (text === '') return NaN;
    const ms = Date.parse(text);
    return Number.isNaN(ms) ? NaN : ms;
  }
  return NaN;
}
const expected = { alive: 0, waiting: 0, stopped: 0, undated: 0 };
const expectedRegions = new Map();
let expectedBest = null;
let kindSeats = 0;
const kindCounts = { alive: 0, waiting: 0, stopped: 0, undated: 0 };
for (const u of snap.units) {
  let seenMs = NaN;
  let hasTimeField = false;
  for (const field of SEAT_TIME_FIELDS) {
    if (u[field] !== undefined && u[field] !== null) {
      hasTimeField = true;
      seenMs = parseBenchTime(u[field]);
      break;
    }
  }
  if (!hasTimeField) seenMs = sourceMs;
  const dated = Number.isFinite(seenMs);
  let raw;
  for (const field of ['alive', 'state', 'status']) {
    if (u[field] !== undefined && u[field] !== null) {
      raw = u[field];
      break;
    }
  }
  const bucket = !dated ? 'undated' : (raw === 'working' || raw === 'alive') ? 'alive' : raw;
  expected[bucket] += 1;
  if (!expectedRegions.has(u.region)) {
    expectedRegions.set(u.region, { alive: 0, waiting: 0, stopped: 0, undated: 0, seats: 0 });
  }
  const r = expectedRegions.get(u.region);
  r[bucket] += 1;
  r.seats += 1;
  if (SEAT_KINDS.includes(u.kind)) {
    kindSeats += 1;
    kindCounts[bucket] += 1;
  }
  if (dated && Number.isFinite(readMs) && seenMs <= readMs) {
    const seconds = (readMs - seenMs) / 1000;
    if (expectedBest === null || seconds > expectedBest.seconds
      || (seconds === expectedBest.seconds && u.id < expectedBest.id)) {
      expectedBest = { id: u.id, region: u.region, seconds };
    }
  }
}
const sum = (c) => c.alive + c.waiting + c.stopped + c.undated;
const regionMismatch = [...expectedRegions].find(([region, counts]) => {
  const got = report.regions[region];
  return !got || got.seats !== counts.seats || sum(got.counts) !== counts.seats
    || got.counts.alive !== counts.alive || got.counts.waiting !== counts.waiting
    || got.counts.stopped !== counts.stopped || got.counts.undated !== counts.undated;
});
if (
  report.seats_in !== snap.units.length
  || sum(report.counts) !== report.seats_in
  || report.counts.alive !== expected.alive
  || report.counts.waiting !== expected.waiting
  || report.counts.stopped !== expected.stopped
  || report.counts.undated !== expected.undated
  || regionMismatch !== undefined
  || JSON.stringify(report.longest_silent) !== JSON.stringify(expectedBest)
  || seatKinds.seats_in !== kindSeats
  || sum(seatKinds.counts) !== seatKinds.seats_in
  || JSON.stringify(seatKinds.counts) !== JSON.stringify(kindCounts)
) {
  throw new Error(
    `bench broken: counts ${JSON.stringify(report.counts)} (expected ${JSON.stringify(expected)}), `
    + `seats ${report.seats_in} (snapshot ${snap.units.length}), region ${regionMismatch?.[0] ?? 'ok'}, `
    + `silent ${JSON.stringify(report.longest_silent)} (expected ${JSON.stringify(expectedBest)}), `
    + `seat kinds ${seatKinds.seats_in}/${JSON.stringify(seatKinds.counts)} (expected ${kindSeats}/${JSON.stringify(kindCounts)})`,
  );
}

const start = performance.now();
let seen = 0;
for (let i = 0; i < REPS; i += 1) seen += seatHealth(snap).seats_in;
const elapsedMs = performance.now() - start;
if (seen !== REPS * report.seats_in) {
  throw new Error(`bench broken: saw ${seen} seats over ${REPS} reps`);
}

const round3 = (x) => Math.round(x * 1000) / 1000;
const regions = {};
for (const [id, entry] of Object.entries(report.regions)) {
  regions[id] = {
    seats: entry.seats,
    alive: entry.counts.alive,
    waiting: entry.counts.waiting,
    stopped: entry.counts.stopped,
    undated: entry.counts.undated,
    longest_silent_id: entry.longest_silent === null ? null : entry.longest_silent.id,
    longest_silent_seconds: entry.longest_silent === null ? null : entry.longest_silent.seconds,
  };
}
console.log(JSON.stringify({
  piece: 'seat-health',
  seats_in: report.seats_in,
  counts: report.counts,
  working: report.working,
  undated_count: report.undated_count,
  longest_silent_id: report.longest_silent_id,
  longest_silent_seconds: report.longest_silent_seconds,
  longest_silent: report.longest_silent,
  read_time: report.read_time,
  read_time_ms: report.read_time_ms,
  at: snap.at,
  source_at: snap.sources?.units?.at ?? null,
  regions,
  seat_kinds_in: seatKinds.seats_in,
  seat_kind_counts: seatKinds.counts,
  reps: REPS,
  ms: round3(elapsedMs / REPS),
  ms_per_build: round3(elapsedMs / REPS),
  total_ms: round3(elapsedMs),
}));
