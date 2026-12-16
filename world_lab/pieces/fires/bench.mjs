// Bench for piece fires: one JSON line {"piece": "fires", ...}.
//
// Measures the ms per update at the SNAPSHOT SIZE (the real world: 77 agents, 239 jobs, 76 meters, 5 machines,
// 100 open rows, cut 2026-12-15). The workload is a deterministic 3-stage rotation, every stage at the same
// snapshot size, so each update path is paid for: a fire going out (stage B), a fire being born (stage C), the
// set returning unchanged (stage A). Warm keeps one fireState across all updates (the live-feed case); cold
// takes a fresh fireState per update (the priming path). The guard is the sibling convention: a wrong fire
// count means the measured rate would lie.
//
// Run: node pieces/fires/bench.mjs   (from world_lab/)
import { readFileSync } from 'node:fs';
import { performance } from 'node:perf_hooks';
import { firesFrom } from '../../src/feed/contract.js';
import { fireState } from './fires.mjs';

const snap = JSON.parse(readFileSync(new URL('../../data/snapshot/world.json', import.meta.url), 'utf8'));

// Three snapshots at the snapshot size. at advances one minute per update, like a live minute feed.
const t0 = Date.parse(snap.at);
const withLevels = (byId, extraMeters = []) => ({
  ...snap,
  meters: [...snap.meters.map((m) => (byId[m.id] ? { ...m, level: byId[m.id] } : m)), ...extraMeters],
});
const STAGES = [
  withLevels({}), // the real world as cut
  withLevels({ card_parity: 'GREEN' }), // a RED fire goes out
  withLevels({ card_parity: 'GREEN' }, // a fire is born: a GREEN meter turns AMBER
    [{ id: 'bench_new_meter', region: 'R8', level: 'AMBER', value: 0, target: 'bench', why: 'bench birth' }]),
];
const UPDATES = 2000; // per the warm cycle; cold runs one third as many, every update primes a fresh map
const at = (i) => new Date(t0 + i * 60_000).toISOString();

// Guard: the bench must measure the real fire set, not a shrunk one.
const realFires = firesFrom(STAGES[0]).length;
if (fireState().update(STAGES[0], snap.at).length !== realFires) {
  throw new Error(`bench broken: ${realFires} fires in the snapshot, the update found fewer`);
}

const warmStart = performance.now();
const warm = fireState();
let seen = 0;
for (let i = 0; i < UPDATES; i += 1) {
  seen += warm.update(STAGES[i % STAGES.length], at(i)).length;
}
const warmMs = performance.now() - warmStart;

const coldStart = performance.now();
for (let i = 0; i < Math.floor(UPDATES / 3); i += 1) {
  fireState().update(STAGES[i % STAGES.length], at(i));
}
const coldMs = performance.now() - coldStart;

const round3 = (x) => Math.round(x * 1000) / 1000;
console.log(JSON.stringify({
  piece: 'fires',
  updates: UPDATES,
  ms_per_update: round3(warmMs / UPDATES),
  cold_ms_per_update: round3(coldMs / Math.floor(UPDATES / 3)),
  fires_seen: seen,
  fires_in_snapshot: realFires,
  snapshot: {
    units: snap.units.length,
    jobs: snap.jobs.length,
    meters: snap.meters.length,
    machines: snap.machines.length,
    quests: snap.quests.length,
  },
}));