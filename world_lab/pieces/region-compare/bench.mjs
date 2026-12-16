// Bench for piece region-compare: one JSON line {"piece": "region-compare", ...}.
//
// Measures the ms for all 45 pairs (one full compareAllPairs sweep over the ten
// contract regions) at the SNAPSHOT SIZE (the real world: 77 agents, 239 jobs, 76
// meters, 5 machines, 100 open rows, cut 2026-12-15), reporting pairs compared,
// fields per pair and the no-reader count alongside. The guard is the sibling
// convention: the pair count, per-pair field count and no-reader totals are
// cross-checked against an independent recount over the rows before any timing is
// printed — a wrong count would make the rate a lie.
//
// Run: node pieces/region-compare/bench.mjs   (from world_lab/)
import { readFileSync } from 'node:fs';
import { performance } from 'node:perf_hooks';
import { REGION_IDS } from '../../src/feed/contract.js';
import { FIELDS, NO_READER, compareAllPairs } from './region-compare.mjs';

const snap = JSON.parse(readFileSync(new URL('../../data/snapshot/world.json', import.meta.url), 'utf8'));
const ROUNDS = 200;

const all = compareAllPairs(snap);
const expectedPairs = (REGION_IDS.length * (REGION_IDS.length - 1)) / 2;
let cells = 0;
let both = 0;
for (const pair of all.pairs) {
  if (pair.rows.length !== FIELDS.length) {
    throw new Error(`bench broken: pair ${pair.a.id}/${pair.b.id} has ${pair.rows.length} rows`);
  }
  for (const row of pair.rows) {
    if (row.a === NO_READER) cells += 1;
    if (row.b === NO_READER) cells += 1;
    if (row.a === NO_READER && row.b === NO_READER) both += 1;
    if ((row.a === NO_READER || row.b === NO_READER) && row.delta !== null) {
      throw new Error(`bench broken: ${row.field} carries a delta against no-reader`);
    }
  }
}
if (
  all.pairs.length !== expectedPairs
  || all.summary.pairs !== expectedPairs
  || all.summary.fields_per_pair !== FIELDS.length
  || all.summary.no_reader_count !== cells
  || all.summary.no_reader_both_count !== both
) {
  throw new Error(
    `bench broken: pairs ${all.pairs.length} (expected ${expectedPairs}), `
    + `fields ${all.summary.fields_per_pair}, no-reader ${all.summary.no_reader_count} `
    + `(recount ${cells}), no-reader-both ${all.summary.no_reader_both_count} (recount ${both})`,
  );
}

const start = performance.now();
let seen = 0;
for (let i = 0; i < ROUNDS; i += 1) seen += compareAllPairs(snap).summary.no_reader_count;
const elapsedMs = performance.now() - start;
if (seen !== ROUNDS * cells) {
  throw new Error(`bench broken: saw ${seen} no-reader cells over ${ROUNDS} rounds`);
}

const round3 = (x) => Math.round(x * 1000) / 1000;
const msPerSweep = elapsedMs / ROUNDS;
console.log(JSON.stringify({
  piece: 'region-compare',
  pairs: all.summary.pairs,
  fields_per_pair: all.summary.fields_per_pair,
  no_reader_count: all.summary.no_reader_count,
  no_reader_both_count: all.summary.no_reader_both_count,
  reps: ROUNDS,
  ms_all_pairs: round3(msPerSweep),
  ms_per_pair: round3(msPerSweep / all.summary.pairs),
}));
