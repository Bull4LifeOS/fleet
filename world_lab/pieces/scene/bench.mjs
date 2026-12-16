// bench: the composed scene on the real snapshot, headless (counting fake renderer, manual
// clock). (a) 60 s at rest must draw 0 frames; (b) 100 one-unit deltas, each flushed by its
// own frame, must draw <= 100 frames; (c) the CPU cost per such frame (apply + dirty flush +
// fake draw — no GPU work is claimed). Prints ONE JSON line.
import { readFileSync } from 'node:fs';
import { firesFrom } from '../../src/feed/contract.js';
import { createManualClock } from '../rest/rest.js';
import { createWorldScene } from './scene.mjs';

const snap = JSON.parse(readFileSync(new URL('../../data/snapshot/world.json', import.meta.url), 'utf8'));
const clock = createManualClock({ frameMs: 20 });
let calls = 0;
const renderer = { render() { calls += 1; } };

const t0 = performance.now();
const world = createWorldScene({ snapshot: snap, renderer, clock });
const constructionMs = performance.now() - t0;

// (a) 60 s at rest: nothing is invalidated, so nothing is scheduled or drawn.
clock.advance(60000);
clock.runUntilIdle();
const framesRest = calls;
if (clock.now !== 60000) throw new Error(`rest clock ended at ${clock.now} ms, expected 60000`);
if (framesRest !== 0) throw new Error(`rest drew ${framesRest} frames in 60 s, expected 0`);
if (world.unitLayer.count !== snap.units.length || world.fireMesh.count !== firesFrom(snap).length) {
  throw new Error('scene does not hold the whole snapshot (units/fires disagree with the contract)');
}

const target = snap.units[0];
const toggle = (seq) => ({
  schema: snap.schema,
  at: snap.at,
  seq,
  ops: [{
    op: 'upsert', coll: 'units', id: target.id,
    value: { alive: world.snapshot.units.find((u) => u.id === target.id).alive === 'working' ? 'waiting' : 'working' },
  }],
});

// Warmup (10 deltas) so the timed 100 measure the settled path, not first-run JIT.
for (let seq = 1; seq <= 10; seq += 1) { world.applyDelta(toggle(seq)); clock.runUntilIdle(); }
const baseline = calls;

// (b)+(c) 100 deltas, each flushed by its frame; time apply+flush+draw per frame.
const t1 = performance.now();
for (let seq = 11; seq <= 110; seq += 1) { world.applyDelta(toggle(seq)); clock.runUntilIdle(); }
const deltaMs = performance.now() - t1;
const framesForDeltas = calls - baseline;
if (framesForDeltas > 100) throw new Error(`100 deltas drew ${framesForDeltas} frames, expected <= 100`);
if (world.stats().flushes.units !== 110) {
  throw new Error(`expected the unit layer to flush once per delta (110 with warmup), got ${world.stats().flushes.units}`);
}

const round3 = (v) => Number(v.toFixed(3));
console.log(JSON.stringify({
  piece: 'scene',
  units: snap.units.length,
  regions: snap.regions.length,
  fires: firesFrom(snap).length,
  simulated_rest_ms: 60000,
  frames_rest_60s: framesRest,
  deltas: 100,
  frames_for_deltas: framesForDeltas,
  construction_ms: round3(constructionMs),
  cost_per_frame_ms: round3(deltaMs / 100),
}));
world.dispose();
