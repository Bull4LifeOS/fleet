// Bench for piece fire-ladder: one JSON line {"piece": "fire-ladder", ...}.
//
// Measures the ms to ladder 10,000 planted fires at a pinned read time, on the real snapshot's
// size (77 agents, 239 jobs, 76 meters, 5 machines, 100 open rows, cut 2026-12-15). The workload
// plants 10,000 meter fires (RED/AMBER alternating across the ten regions), ages every fire at a
// pinned read time 4 h after birth (all in the <6h bucket), and times the ladder pass over 50
// calls. A guard refuses to print a rate unless the full planted set ladders.
// Run: node pieces/fire-ladder/bench.mjs   (from world_lab/)
import { readFileSync } from 'node:fs';
import { performance } from 'node:perf_hooks';
import { firesFrom } from '../../src/feed/contract.js';
import { ladderState } from './ladder.mjs';

const snap = JSON.parse(readFileSync(new URL('../../data/snapshot/world.json', import.meta.url), 'utf8'));
const t0 = Date.parse(snap.at);

// 10,000 planted fires: one meter fire each, RED/AMBER alternating, spread across the regions.
const MANY = 10_000;
const manyMeters = Array.from({ length: MANY }, (_, i) => ({
  id: `ladder_bench_meter_${i}`,
  region: `R${1 + (i % 10)}`,
  level: i % 2 === 0 ? 'RED' : 'AMBER',
  value: i, target: 'bench', why: 'bench fire',
}));
const manySnap = { ...snap, meters: manyMeters };

const state = ladderState();
const fires = state.update(manySnap, new Date(t0).toISOString());

// Guard: the bench must ladder the full fire set (planted meters plus the snapshot's own
// stopped units and not-ok machines), never fewer than the reference rule
// (the fires bench's guard, pieces/fires/bench.mjs:33-37).
const reference = firesFrom(manySnap).length;
if (fires.length !== reference) {
  throw new Error(`bench broken: ${reference} fires in the snapshot, the update found ${fires.length}`);
}

// A pinned read time 4 h after birth: every fire is in the <6h bucket (1h <= age < 6h).
const readAt = new Date(t0 + 4 * 3_600_000).toISOString();
const warm = state.ladder({ at: readAt }); // warm-up pass

const calls = 50;
const start = performance.now();
let report = warm;
for (let i = 0; i < calls; i += 1) report = state.ladder({ at: readAt });
const ms = performance.now() - start;

const round3 = (x) => Math.round(x * 1000) / 1000;
console.log(JSON.stringify({
  piece: 'fire-ladder',
  planted: MANY,
  ladder_calls: calls,
  ms_per_ladder: round3(ms / calls),
  open: report.open,
  dated: report.dated,
  undated: report.undated.length,
  counts: report.counts,
  pinned_at: report.pinned_at,
  snapshot: {
    units: snap.units.length,
    jobs: snap.jobs.length,
    meters: snap.meters.length,
    machines: snap.machines.length,
    quests: snap.quests.length,
  },
}));
