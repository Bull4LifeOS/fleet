// Bench for piece alert-bands: one JSON line {"piece": "alert-bands", ...}.
//
// Measures ms per 1,000 readings classifying the real snapshot's readings (readingsFromWorld over
// world.json: machine, seat, quest and fire streams) with DEFAULT_BANDS, over REPS passes.
// Crossings are counted by one tracker over three passes: the real readings, then a labelled
// synthetic escalation delta (every warn reading moved to its crit edge) and a synthetic recovery
// delta (every breaching reading moved just inside its ok side) — the synthetic passes exist so
// enter-critical and recover crossings are counted on the same real reading set, never as a claim
// about the world. Guards throw rather than print a lying rate.
//
// Run: node pieces/alert-bands/bench.mjs   (from world_lab/)
import { performance } from 'node:perf_hooks';
import { readFileSync } from 'node:fs';
import { firesFrom } from '../../src/feed/contract.js';
import { DEFAULT_BANDS, classifyReadings, createAlertTracker, readingsFromWorld } from './alert-bands.mjs';

const snap = JSON.parse(readFileSync(new URL('../../data/snapshot/world.json', import.meta.url), 'utf8'));
const readings = readingsFromWorld(snap);
const seats = snap.units.filter((u) => typeof u.kind === 'string' && u.kind.endsWith('_seat')).length;
const openQuests = snap.quests.filter((q) => ['todo', 'claimed', 'blocked'].includes(q.status)).length;
const expected = snap.machines.length * 5 + seats + openQuests + firesFrom(snap).length * 2;
if (readings.length !== expected) {
  throw new Error(`bench guard: expected ${expected} readings, extraction produced ${readings.length}`);
}

const tracker = createAlertTracker();
const first = tracker.applyDelta(readings);
const { counts } = first;
if (counts.total !== readings.length || counts.ok + counts.warn + counts.critical + counts.noReader !== readings.length) {
  throw new Error(`bench guard: state counts ${JSON.stringify(counts)} do not sum to ${readings.length}`);
}
const breachesBefore = first.breaches.length;
if (breachesBefore !== counts.warn + counts.critical) {
  throw new Error(`bench guard: ${breachesBefore} breaches but warn+critical is ${counts.warn + counts.critical}`);
}

// Synthetic escalation: warn readings to their crit edge; recovery: every breach just inside ok.
const escalate = first.classified
  .filter((r) => r.state === 'warn')
  .map((r) => ({ ...r, value: r.band.critAt }));
tracker.applyDelta(escalate);
if (tracker.breaches().some((b) => b.state !== 'critical')) {
  throw new Error('bench guard: escalation pass left a warn breach behind');
}
const recoverDelta = tracker.breaches().map((b) => ({
  id: b.id, field: b.field, at: b.at, source: b.source, age_s: b.age_s,
  value: b.band.direction === 'above' ? b.band.warnAt - 1 : b.band.warnAt + 1,
}));
tracker.applyDelta(recoverDelta);
if (tracker.breaches().length !== 0) throw new Error('bench guard: recovery pass left breaches behind');
const crossings = tracker.crossings();
if (crossings['enter-critical'] !== counts.critical + counts.warn || crossings.recover !== breachesBefore) {
  throw new Error(`bench guard: crossings ${JSON.stringify(crossings)} do not reconcile with the passes`);
}

const REPS = 2000;
for (let r = 0; r < 20; r += 1) classifyReadings(readings, DEFAULT_BANDS); // warmup, untimed
const start = performance.now();
for (let r = 0; r < REPS; r += 1) {
  const out = classifyReadings(readings, DEFAULT_BANDS);
  if (out.counts.total !== readings.length) throw new Error('bench guard: a timed pass lost readings');
}
const elapsedMs = performance.now() - start;
const msPer1000 = Number(((elapsedMs / (REPS * readings.length)) * 1000).toFixed(3));

console.log(JSON.stringify({
  piece: 'alert-bands',
  readings: readings.length,
  states: { ok: counts.ok, warn: counts.warn, critical: counts.critical, 'no-reader': counts.noReader },
  crossings: {
    'enter-warn': crossings['enter-warn'],
    'enter-critical': crossings['enter-critical'],
    recover: crossings.recover,
    ease: crossings.ease,
  },
  breaches: breachesBefore,
  no_reader: counts.noReader,
  ms_per_1000_readings: msPer1000,
  reps: REPS,
  snapshot: {
    units: snap.units.length,
    jobs: snap.jobs.length,
    meters: snap.meters.length,
    machines: snap.machines.length,
    quests: snap.quests.length,
  },
}));
