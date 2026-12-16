// Bench for piece stale-claims: one JSON line {"piece": "stale-claims", ...}.
// Builds a deterministic journal over 40 quests: 6 claimed-and-stale (dwell 200h), 3
// claimed-and-fresh (dwell 10h), 2 claimed at the boundary (dwell exactly 48h, not stale,
// strict >), 3 claimed that moved off claimed recently, 3 re-claimed (dwell restarts at the
// re-claim event, 10h), 3 claimed with no stage history (no reader), and 14 todo with no
// history (no reader). Pads to a 10,000-event journal with no-op status patches (unchanged
// status is skipped by stageHistoryFromDeltas but still processed) and reports the ms for one
// full aggregation, plus claimed quests read, stale count and no-reader count.
// Guarded: the result must read every quest and produce exactly the expected counts before
// its rate means anything.
// Run: node pieces/stale-claims/bench.mjs   (from world_lab/)
import { performance } from 'node:perf_hooks';

const QUESTS = 40;
const EVENTS = 10000;
const HOUR_MS = 3600000;
const baseMs = Date.parse('2026-12-16T00:00:00Z');
const readMs = baseMs + 200 * HOUR_MS; // pinned read time
const readAt = new Date(readMs).toISOString();
const at = (h) => new Date(baseMs + h * HOUR_MS).toISOString();

const baseQuests = Array.from({ length: QUESTS }, (_, i) => ({
  id: `q${String(i).padStart(3, '0')}`,
  region: 'R8',
  title: `q${i}`,
  status: i <= 10 ? 'todo' : (i <= 19 ? 'claimed' : 'todo'),
  lane: 'free',
  assignee: i % 2 === 0 ? 'seat-a' : 'seat-b',
  difficulty: 3,
  age_h: 1,
}));
const baseSnapshot = {
  schema: 'b4l-world/1',
  at: readAt,
  sources: { quests: { name: 'bench', at: readAt } },
  regions: [], units: [], jobs: [], meters: [], machines: [], quests: baseQuests,
};

import { staleClaims } from './stale-claims.mjs';

const deltas = [];
let seq = 0;
const finalStatus = new Map(baseQuests.map((q) => [q.id, q.status]));
const push = (id, status, h) => {
  seq += 1;
  deltas.push({ schema: 'b4l-world/1', at: at(h), seq, ops: [{ op: 'upsert', coll: 'quests', id, value: { status } }] });
  finalStatus.set(id, status);
};

// q000-q005: claimed at baseMs, never moves -> dwell 200h > 48 -> stale
for (let i = 0; i < 6; i += 1) push(`q${String(i).padStart(3, '0')}`, 'claimed', 0);
// q006-q008: claimed at baseMs+190h -> dwell 10h < 48 -> fresh
for (let i = 6; i < 9; i += 1) push(`q${String(i).padStart(3, '0')}`, 'claimed', 190);
// q009-q010: claimed at baseMs+152h -> dwell exactly 48h -> NOT stale (strict >)
for (let i = 9; i < 11; i += 1) push(`q${String(i).padStart(3, '0')}`, 'claimed', 152);
// q011-q013: claimed -> done at baseMs+195h (readMs - 5h): current done, not claimed
for (let i = 11; i < 14; i += 1) push(`q${String(i).padStart(3, '0')}`, 'done', 195);
// q014-q016: claimed -> done at +100h, done -> claimed at +190h (readMs - 10h): dwell 10h,
// re-claim restarts dwell from the new claim event -> not stale
for (let i = 14; i < 17; i += 1) {
  push(`q${String(i).padStart(3, '0')}`, 'done', 100);
  push(`q${String(i).padStart(3, '0')}`, 'claimed', 190);
}
// q017-q019: base claimed, no events -> no reader
// q020-q039: base todo, no events -> no reader

// Pad to EVENTS with no-op status patches (status == current -> skipped as a stage change,
// but still processed so the 10,000-event journal is real).
while (deltas.length < EVENTS) {
  const id = `q${String(deltas.length % QUESTS).padStart(3, '0')}`;
  push(id, finalStatus.get(id), deltas.length % 200);
}

const first = staleClaims(deltas, { baseSnapshot, at: readAt });
if (first.quests_read !== QUESTS) throw new Error(`bench broken: quests_read ${first.quests_read} !== ${QUESTS}`);
if (first.claimed_read !== 14) throw new Error(`bench broken: claimed_read ${first.claimed_read} !== 14`);
if (first.stale_count !== 6) throw new Error(`bench broken: stale_count ${first.stale_count} !== 6`);
if (first.no_reader_count !== 23) throw new Error(`bench broken: no_reader_count ${first.no_reader_count} !== 23`);
if (first.stale.map((s) => s.id).join(',') !== 'q000,q001,q002,q003,q004,q005') {
  throw new Error(`bench broken: stale ids ${first.stale.map((s) => s.id).join(',')}`);
}
if (first.stale.some((s) => s.seat === null || s.stage !== 'claimed' || typeof s.dwell_h !== 'number')) {
  throw new Error('bench broken: stale entry missing seat/stage/dwell_h');
}

const start = performance.now();
let read = 0;
for (let i = 0; i < 5; i += 1) {
  read += staleClaims(deltas, { baseSnapshot, at: readAt }).quests_read;
}
const ms = performance.now() - start;

const round3 = (x) => Math.round(x * 1000) / 1000;
console.log(JSON.stringify({
  piece: 'stale-claims',
  quests_read: first.quests_read,
  claimed_quests_read: first.claimed_read,
  stale_count: first.stale_count,
  no_reader_count: first.no_reader_count,
  threshold_h: first.threshold_h,
  read_at: first.read_at,
  ms: round3(ms / 5),
  ms_per_run: round3(ms / 5),
  quests_seen: read,
  events: EVENTS,
  quests: QUESTS,
  snapshot: { units: 77, jobs: 239, meters: 76, machines: 5, quests: QUESTS },
}));
