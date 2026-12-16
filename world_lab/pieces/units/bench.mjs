import { performance } from 'node:perf_hooks';
import * as THREE from 'three';
import { SCHEMA } from '../../src/feed/contract.js';
import { createUnitLayer } from './units.mjs';

// bench: build a layer of 1,000 units, then apply one 10-unit delta (10 upsert ops) REPEATS times.
// Prints ONE JSON line: {"piece":"units","units":1000,"delta_units":10,"repeats":N,"ms":..}
// where ms is the time for ONE 10-unit apply (total / repeats). Run in world_lab/:
//   node pieces/units/bench.mjs
const UNITS = 1000;
const DELTA_UNITS = 10;
const REPEATS = 2000;
const ALIVE = ['working', 'waiting', 'stopped'];

// Deterministic synthetic units at bench scale (the real snapshot holds 77; the Suite world grows
// past it, so the number that matters is the per-delta cost at 1,000).
const units = Array.from({ length: UNITS }, (_, i) => ({
  id: `u${i}`, region: 'R1', kind: 'free_seat', harness: 'bench', machine: 'bench',
  model: 'bench-model', rating: i % 11, alive: ALIVE[i % 3], full_power: i % 4 !== 0,
  why: '', held: '', row_now: '', score: (i % 10) + 1, fail_rate: null, done_7d: null,
  subagents: null, stealth: false, free: true,
}));
const touched = Array.from({ length: DELTA_UNITS }, (_, k) => `u${Math.floor((k * UNITS) / DELTA_UNITS)}`);

const buildStart = performance.now();
const layer = createUnitLayer(THREE, units, (id, u, i) => [(i % 32) * 2, 0, Math.floor(i / 32) * 2]);
const constructionMs = performance.now() - buildStart;
if (layer.count !== UNITS) throw new Error(`bench guard: expected ${UNITS} units, got ${layer.count}`);

// One 10-unit delta, re-applied: seq advances by 1 each time (the layer's own rule), the touched
// set and its values cycle deterministically, and the update ranges are cleared between applies
// exactly as the renderer clears them after uploading a frame.
let applyMs = 0;
for (let r = 0; r < REPEATS; r++) {
  layer.mesh.instanceMatrix.clearUpdateRanges();
  layer.mesh.instanceColor.clearUpdateRanges();
  layer.ringMesh.instanceMatrix.clearUpdateRanges();
  const delta = {
    schema: SCHEMA, seq: r + 1, at: '2026-12-16T00:00:00Z',
    ops: touched.map((id, k) => ({
      op: 'upsert', coll: 'units', id,
      value: { alive: ALIVE[(r + k) % 3], rating: (r + k) % 11, full_power: (r + k) % 2 === 0 },
    })),
  };
  const start = performance.now();
  const changed = layer.apply(delta);
  applyMs += performance.now() - start;
  if (changed.length !== DELTA_UNITS) {
    throw new Error(`bench guard: expected ${DELTA_UNITS} changed units, got ${changed.length}`);
  }
  if (r === 0 && layer.mesh.instanceColor.updateRanges.length !== DELTA_UNITS) {
    throw new Error('bench guard: the 10-unit delta did not range exactly 10 instances');
  }
}

console.log(JSON.stringify({
  piece: 'units',
  units: UNITS,
  delta_units: DELTA_UNITS,
  repeats: REPEATS,
  ms: Number((applyMs / REPEATS).toFixed(4)),
  total_ms: Number(applyMs.toFixed(2)),
  construction_ms: Number(constructionMs.toFixed(2)),
}));
