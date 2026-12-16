// Bench for piece quests: one JSON line {"piece": "quests", ...}.
//
// Measures the ms per board at the SNAPSHOT SIZE (the real world: 100 open quests across 10 regions,
// cut 2026-12-15). The guard refuses to print a rate for a board whose stage counts disagree with a
// plain count over the same snapshot (the sibling convention, cf. pieces/fires/bench.mjs).
//
// Run: node pieces/quests/bench.mjs   (from world_lab/)
import { readFileSync } from 'node:fs';
import { performance } from 'node:perf_hooks';
import { questBoard } from './quests.mjs';

const snap = JSON.parse(readFileSync(new URL('../../data/snapshot/world.json', import.meta.url), 'utf8'));
const BOARDS = 2000;

// Guard: the board must equal a plain count over the snapshot before its rate means anything.
const plain = {};
for (const x of snap.quests) {
  plain[x.region] ??= { todo: 0, claimed: 0, blocked: 0 };
  if (['todo', 'claimed', 'blocked'].includes(x.status)) plain[x.region][x.status] += 1;
}
const board0 = questBoard(snap);
for (const [rid, p] of Object.entries(plain)) {
  const b = board0[rid];
  if (!b || b.todo !== p.todo || b.claimed !== p.claimed || b.blocked !== p.blocked) {
    throw new Error(`bench broken: ${rid} board disagrees with a plain count over the snapshot`);
  }
}
const sittingTotal = Object.values(board0).reduce((n, b) => n + b.sitting.length, 0);

const start = performance.now();
let seen = 0;
for (let i = 0; i < BOARDS; i += 1) {
  const b = questBoard(snap);
  seen += b.R8.claimed;
}
const ms = performance.now() - start;

const round3 = (x) => Math.round(x * 1000) / 1000;
console.log(JSON.stringify({
  piece: 'quests',
  boards: BOARDS,
  ms_per_board: round3(ms / BOARDS),
  quests: snap.quests.length,
  sitting_in_snapshot: sittingTotal,
  claimed_seen: seen,
  snapshot: {
    units: snap.units.length,
    jobs: snap.jobs.length,
    meters: snap.meters.length,
    machines: snap.machines.length,
    quests: snap.quests.length,
  },
}));
