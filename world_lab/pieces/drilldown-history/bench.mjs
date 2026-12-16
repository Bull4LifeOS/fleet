import { performance } from 'node:perf_hooks';
import { createVisitHistory } from './history.mjs';

// Bench: a planted walk over the visit history — drill deep past the cap
// (oldest dropped from the bottom and counted), retreat partway, climb back,
// then drill in from mid-stack (which must clear the forward cache). Prints
// ONE JSON line: {"piece":"drilldown-history", pushes, backs, forwards,
// dropped, ms_per_1000_ops, ...}. Throws before printing if the semantics
// did not hold, so the printed number is only meaningful when the guards pass.

const MAX_DEPTH = 50;
const REGIONS = ['R1', 'R2', 'R3', 'R4', 'R5', 'R6', 'R7', 'R8', 'R9', 'R10'];

const history = createVisitHistory({ maxDepth: MAX_DEPTH });
let pushes = 0;
let backs = 0;
let forwards = 0;

const t0 = performance.now();

// Phase 1: drill deep past the cap — oldest entries dropped from the bottom.
for (let i = 0; i < 120; i += 1) {
  history.push(REGIONS[i % REGIONS.length], { kind: 'perspective', zoom: 10 + i });
  pushes += 1;
}

// Phase 2: retreat partway, then climb back toward the tip.
for (let i = 0; i < 40; i += 1) { if (history.canBack) { history.back(); backs += 1; } }
for (let i = 0; i < 20; i += 1) { if (history.canForward) { history.forward(); forwards += 1; } }

// Phase 3: a fresh drill-in from mid-stack invalidates the forward cache.
history.push('R7', { kind: 'orthographic', zoom: 4 });
pushes += 1;

const t1 = performance.now();
const state = history.state();
const ops = pushes + backs + forwards;
const ms = t1 - t0;
const msPer1000 = ops > 0 ? (ms / ops) * 1000 : 0;

// Guards: bail before printing if the semantics did not hold.
if (history.dropped !== 120 - MAX_DEPTH) {
  throw new Error(`bench guard: dropped ${history.dropped}, expected ${120 - MAX_DEPTH}`);
}
if (state.current.regionId !== 'R7' || state.position !== 30 || state.entries.length !== 31) {
  throw new Error(`bench guard: unexpected state ${JSON.stringify(state)}`);
}
if (state.canForward !== false) {
  throw new Error('bench guard: forward cache was not cleared by the mid-stack drill-in');
}

console.log(JSON.stringify({
  piece: 'drilldown-history',
  max_depth: MAX_DEPTH,
  pushes,
  backs,
  forwards,
  dropped: history.dropped,
  ops,
  ms: Math.round(ms * 1000) / 1000,
  ms_per_1000_ops: Math.round(msPer1000 * 1000) / 1000,
}));
