// Bench for piece label-resolver: one JSON line {"piece": "label-resolver", ...}.
//
// Measures the ms to resolve the max-budget set (40 labels) x100 at the SNAPSHOT SIZE
// (the real world: 77 agents, 239 jobs, 76 meters, 5 machines, 100 open rows, cut
// 2026-12-15). The set is the budget piece's priority top-40 from the real snapshot
// (`candidatesFrom` + `rankLabels` at the MAX_LABELS cap with 1x1 boxes, so its
// anchor-overlap cull shrinks to sub-unit anchor coincidences) carrying the
// realistic default 96x22 label box — the general case the resolver exists for.
// Guards run before any timing is printed:
// counts reconcile, every id is placed xor dropped exactly once, placed boxes are
// pairwise non-overlapping under an independent re-derivation of the budget geometry,
// and every nudge is inside the stated budget.
//
// Run: node pieces/label-resolver/bench.mjs   (from world_lab/)
import { readFileSync } from 'node:fs';
import { performance } from 'node:perf_hooks';
import { MAX_LABELS, candidatesFrom, rankLabels } from '../labels/labels.mjs';
import { layout } from '../layout/layout.mjs';
import {
  DEFAULT_MAX_NUDGE,
  resolveLabelCollisions,
} from './label-resolver.mjs';

const snap = JSON.parse(readFileSync(new URL('../../data/snapshot/world.json', import.meta.url), 'utf8'));
const REPS = 100;

const visible = rankLabels(candidatesFrom(snap, layout(snap)), { labelW: 1, labelH: 1 })
  .map((c) => ({ ...c, w: 96, h: 22 }));
if (visible.length !== MAX_LABELS) {
  throw new Error(`bench broken: max-budget set has ${visible.length} labels, expected ${MAX_LABELS}`);
}

const result = resolveLabelCollisions(visible, { maxNudge: DEFAULT_MAX_NUDGE });
if (result.counts.in !== MAX_LABELS
  || result.counts.placed + result.counts.droppedByCollision !== MAX_LABELS
  || result.counts.placed !== result.placed.length
  || result.counts.droppedByCollision !== result.droppedByCollision.length) {
  throw new Error(`bench broken: counts do not reconcile (${JSON.stringify(result.counts)})`);
}
const named = [...result.placed.map((p) => p.id), ...result.droppedByCollision.map((d) => d.id)];
if (new Set(named).size !== MAX_LABELS
  || !visible.every((v) => named.includes(v.id))) {
  throw new Error('bench broken: an id is missing or placed/dropped more than once');
}
// Independent pairwise check: centre-based boxes, touching edges do not overlap.
for (let i = 0; i < result.placed.length; i += 1) {
  const a = result.placed[i];
  if (a.nudge > DEFAULT_MAX_NUDGE + 1e-9) {
    throw new Error(`bench broken: ${a.id} nudged ${a.nudge} beyond ${DEFAULT_MAX_NUDGE}`);
  }
  for (let j = i + 1; j < result.placed.length; j += 1) {
    const b = result.placed[j];
    if (Math.abs(a.x - b.x) * 2 < a.w + b.w && Math.abs(a.y - b.y) * 2 < a.h + b.h) {
      throw new Error(`bench broken: ${a.id} overlaps ${b.id}`);
    }
  }
}
if (result.placed.length === 0 || result.droppedByCollision.length === 0) {
  throw new Error('bench broken: workload shrank to a trivial resolve (no nudging pressure)');
}

for (let i = 0; i < 5; i += 1) resolveLabelCollisions(visible, { maxNudge: DEFAULT_MAX_NUDGE });
const start = performance.now();
let seenPlaced = 0;
for (let i = 0; i < REPS; i += 1) {
  seenPlaced += resolveLabelCollisions(visible, { maxNudge: DEFAULT_MAX_NUDGE }).counts.placed;
}
const elapsedMs = performance.now() - start;
if (seenPlaced !== REPS * result.counts.placed) {
  throw new Error(`bench broken: placed count drifted over ${REPS} resolves`);
}

const round3 = (x) => Math.round(x * 1000) / 1000;
console.log(JSON.stringify({
  piece: 'label-resolver',
  labels_in: result.counts.in,
  placed: result.counts.placed,
  dropped_by_collision: result.counts.droppedByCollision,
  dropped_ids: result.droppedByCollision.map((d) => d.id),
  max_nudge: DEFAULT_MAX_NUDGE,
  reps: REPS,
  ms_for_100_resolves: round3(elapsedMs),
  ms_per_resolve: round3(elapsedMs / REPS),
}));
