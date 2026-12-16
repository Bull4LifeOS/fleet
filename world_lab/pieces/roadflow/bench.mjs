// Bench for piece roadflow: one JSON line {"piece":"roadflow",...}.
//
// Scenario (guards throw instead of printing a lying line, sibling convention): the real snapshot
// laid out by the layout piece; then 500 deltas 100 ms apart from t=5 s to t=54.9 s — one real
// quest bouncing R8 <-> R4, each delta fed to the flow against the pre-delta snapshot and then
// applied for real by applyDelta (seq 1..500). A 60 fps frame clock checks 3600 frames over
// exactly 60 s: a frame is drawn iff flow.tick(frameTime) is non-empty after the deltas due at
// that time. The 5 s head and the tail after the last pulse expires must draw 0 frames — that
// is "no delta -> no pulse -> no frame" measured, not asserted.
//
// Run: node pieces/roadflow/bench.mjs   (from world_lab/)
import { readFileSync } from 'node:fs';
import { performance } from 'node:perf_hooks';
import { layout } from '../layout/layout.mjs';
import { applyDelta } from '../../src/feed/apply.js';
import { createRoadFlow } from './roadflow.mjs';

const snap = JSON.parse(readFileSync(new URL('../../data/snapshot/world.json', import.meta.url), 'utf8'));
const quest = snap.quests.find((q) => q.region === 'R8');
if (!quest) throw new Error('bench broken: snapshot has no R8 quest to bounce');

const DELTAS = 500;
const STEP_MS = 100;
const FIRST_MS = 5000;
const LAST_MS = FIRST_MS + (DELTAS - 1) * STEP_MS; // 54900
const TOTAL_MS = 60000;
const FRAME_MS = 1000 / 60;
const FRAMES = Math.round(TOTAL_MS / FRAME_MS); // 3600
if (Math.abs(FRAMES * FRAME_MS - TOTAL_MS) > 1e-6) throw new Error('bench broken: frame clock does not tile 60 s');

const flow = createRoadFlow({
  positions: layout(snap, { width: 1200, height: 800, seed: 7 }).regions,
  durationMs: 1200,
  batchMs: 1000,
});

let before = { ...snap, seq: 0 };
let nextDelta = 0;
let processed = 0;
let framesDrawn = 0;
let lastExpiryMs = 0;
const drawnAt = []; // per-frame drawn flags, for the exact post-hoc idle accounting below
const t0 = performance.now();
for (let frame = 0; frame < FRAMES; frame += 1) {
  const at = frame * FRAME_MS;
  while (nextDelta < DELTAS && FIRST_MS + nextDelta * STEP_MS <= at) {
    const atMs = FIRST_MS + nextDelta * STEP_MS;
    const to = before.quests.find((q) => q.id === quest.id).region === 'R8' ? 'R4' : 'R8';
    const delta = {
      schema: snap.schema, at: new Date(atMs).toISOString(), seq: nextDelta + 1,
      ops: [{ op: 'upsert', coll: 'quests', id: quest.id, value: { region: to } }],
    };
    flow.applyDelta(before, delta, atMs);
    before = applyDelta(before, delta);
    nextDelta += 1;
    processed += 1;
  }
  const live = flow.tick(at);
  for (const p of live) if (p.expiresAt > lastExpiryMs) lastExpiryMs = p.expiresAt;
  drawnAt.push(live.length > 0);
  if (live.length > 0) framesDrawn += 1;
}
const ms = performance.now() - t0;
const stats = flow.tick(TOTAL_MS);
const st = flow.stats();
// Exact idle: frames before the first delta, and frames at/after the last pulse's own expiry
// (merges never extend it, so this is earlier than LAST_MS + durationMs). Drawn there must be 0.
let idleFramesChecked = 0;
let idleFramesDrawn = 0;
for (let frame = 0; frame < FRAMES; frame += 1) {
  const at = frame * FRAME_MS;
  if (at < FIRST_MS || at >= lastExpiryMs) {
    idleFramesChecked += 1;
    if (drawnAt[frame]) idleFramesDrawn += 1;
  }
}

if (processed !== DELTAS || before.seq !== DELTAS) throw new Error(`bench broken: processed ${processed}, seq ${before.seq}`);
if (framesDrawn === 0 || framesDrawn >= FRAMES) throw new Error(`bench broken: frames_drawn ${framesDrawn} of ${FRAMES}`);
if (idleFramesDrawn !== 0) throw new Error(`bench broken: ${idleFramesDrawn} frames drawn while idle`);
if (stats.length !== 0 || st.active !== 0) throw new Error('bench broken: pulses still live at 60 s');

console.log(JSON.stringify({
  piece: 'roadflow',
  deltas: processed,
  simulated_ms: TOTAL_MS,
  frames_checked: FRAMES,
  frames_drawn: framesDrawn,
  last_expiry_ms: lastExpiryMs,
  idle_frames_checked: idleFramesChecked,
  idle_frames_drawn: idleFramesDrawn,
  pairs: st.pairs,
  pulses_spawned: st.spawned,
  merged: st.merged,
  expired: st.expired,
  process_ms: Number(ms.toFixed(2)),
}));
