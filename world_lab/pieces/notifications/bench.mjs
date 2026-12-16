import { readFileSync } from 'node:fs';
import {
  DEFAULT_TTL_MS,
  EVENT_KINDS,
  MAX_NOTICES,
  createNotifications,
  eventsFromSnapshotDiff,
} from './notifications.mjs';
import { firesFrom } from '../../src/feed/contract.js';

// bench: one JSON line {"piece":"notifications",...} with events in, notices shown, deduped,
// dropped-overflow and ms per 1,000 events. The stream is deterministic fake time (no waiting):
// the real snapshot's fire-opened events (one per fire of firesFrom), those same events repeated
// 1 s later (the dedupe phase), then synthetic events rotating every known kind at 10 ms
// intervals, with an unknown kind every 997th. Guards throw before printing unless the whole
// workload ran, the cap held at exactly MAX_NOTICES, and every counter path was exercised -
// the number is never printed for a shrunk or unexercised stream.
// Run: node pieces/notifications/bench.mjs (from world_lab/)
const TOTAL = 10_000;
const snapshot = JSON.parse(readFileSync(new URL('../../data/snapshot/world.json', import.meta.url), 'utf8'));
const base = Date.parse(snapshot.at);

const real = eventsFromSnapshotDiff(null, snapshot);
const repeat = real.map((e) => ({ ...e, at: new Date(base + 1_000).toISOString() }));
const synthetic = [];
const syntheticCount = TOTAL - real.length - repeat.length;
for (let i = 0; i < syntheticCount; i += 1) {
  const subject = i % 97;
  synthetic.push({
    kind: i % 997 === 996 ? 'mystery-kind' : EVENT_KINDS[i % EVENT_KINDS.length],
    id: `synth-${subject}`,
    ref: `s${subject}`,
    region: `R${(i % 10) + 1}`,
    level: i % 3 === 0 ? 'RED' : 'AMBER',
    source: { name: 'bench-feed', at: snapshot.at },
    // 10 ms steps, plus a 31 s clock jump every 2,000 events so the visible stack also
    // expires by age inside the stream (overflow alone would evict everything first).
    at: base + 2_000 + i * 10 + Math.floor(i / 2_000) * 31_000,
  });
}
const events = [...real, ...repeat, ...synthetic];
if (events.length !== TOTAL) throw new Error(`guard: workload shrank to ${events.length} events`);
if (real.length !== firesFrom(snapshot).length) {
  throw new Error(`guard: ${real.length} real fire events for ${firesFrom(snapshot).length} fires`);
}

const warmup = createNotifications();
for (const e of events.slice(0, 1_000)) warmup.notify(e);

const layer = createNotifications();
const t0 = performance.now();
for (const e of events) layer.notify(e);
const elapsedMs = performance.now() - t0;
const s = layer.stats();
const msPer1000 = Math.round(((elapsedMs * 1_000) / TOTAL) * 1000) / 1000;

if (s.eventsIn !== TOTAL) throw new Error(`guard: layer saw ${s.eventsIn} events, not ${TOTAL}`);
if (s.visible !== MAX_NOTICES) throw new Error(`guard: ${s.visible} visible, cap is ${MAX_NOTICES}`);
if (!(s.droppedOverflow > 0)) throw new Error('guard: overflow never dropped a notice');
if (!(s.deduped > 0)) throw new Error('guard: the repeat phase never deduped');
if (!(s.unknown > 0)) throw new Error('guard: unknown kinds were never counted');
if (!(s.expired > 0)) throw new Error('guard: no notice ever expired in the stream');
if (!(msPer1000 < 50)) throw new Error(`guard: ${msPer1000} ms per 1,000 events is not under 50`);

console.log(JSON.stringify({
  piece: 'notifications',
  events_in: s.eventsIn,
  notices_shown: s.noticesShown,
  deduped: s.deduped,
  dropped_overflow: s.droppedOverflow,
  expired: s.expired,
  unknown: s.unknown,
  visible: s.visible,
  max_notices: MAX_NOTICES,
  ttl_ms: DEFAULT_TTL_MS,
  ms_per_1000_events: msPer1000,
  snapshot_fires: firesFrom(snapshot).length,
  snapshot_at: snapshot.at,
}));
