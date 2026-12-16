// Bench for piece region-scoreboard: one JSON line {"piece": "region-scoreboard", ...}.
//
// Measures the ms per scoreboard build at the SNAPSHOT SIZE (2026-12-15 cut:
// 77 units, 100 quests, 5 machines, 24 derived fires over 10 regions). The
// guard refuses to print a rate whose totals disagree with plain counts over
// the same snapshot (the sibling convention, cf. pieces/coverage/bench.mjs).
//
// Run: node pieces/region-scoreboard/bench.mjs   (from world_lab/)
import { readFileSync } from 'node:fs';
import { performance } from 'node:perf_hooks';
import { buildScoreboard } from './region-scoreboard.mjs';
import { REGION_IDS, firesFrom } from '../../src/feed/contract.js';

const snap = JSON.parse(readFileSync(new URL('../../data/snapshot/world.json', import.meta.url), 'utf8'));
const REPS = 200;

// Guard: the board must equal plain counts over the snapshot before its rate
// means anything. Throws instead of printing a lying number.
const board0 = buildScoreboard(snap);
const plainUnits = snap.units.length;
const plainQuests = snap.quests.length;
const plainMachines = snap.machines.length;
const plainFires = firesFrom(snap).length;
const sumRegions = (kind) => board0.regions.reduce((n, r) => n + r[kind].total, 0);
if (
  board0.regions.length !== REGION_IDS.length
  || sumRegions('units') + board0.unmapped.units !== plainUnits
  || sumRegions('quests') + board0.unmapped.quests !== plainQuests
  || sumRegions('machines') + board0.unmapped.machines !== plainMachines
  || sumRegions('fires') + board0.unmapped.fires !== plainFires
  || board0.totals.units.total !== plainUnits
  || board0.totals.quests.total !== plainQuests
  || board0.totals.machines.total !== plainMachines
  || board0.totals.fires.total !== plainFires
) {
  throw new Error('bench broken: scoreboard totals disagree with plain counts over the snapshot');
}
for (const rid of REGION_IDS) {
  const row = board0.regions.find((r) => r.id === rid);
  const want = {
    units: snap.units.filter((u) => u.region === rid).length,
    quests: snap.quests.filter((q) => q.region === rid).length,
    machines: snap.machines.filter((m) => m.region === rid).length,
    fires: firesFrom(snap).filter((f) => f.region === rid).length,
  };
  if (row.units.total !== want.units || row.quests.total !== want.quests
    || row.machines.total !== want.machines || row.fires.total !== want.fires) {
    throw new Error(`bench broken: ${rid} row disagrees with a plain count over the snapshot`);
  }
}

const start = performance.now();
let seen = 0;
for (let i = 0; i < REPS; i += 1) {
  seen += buildScoreboard(snap).totals.units.total;
}
const ms = performance.now() - start;
if (seen !== REPS * plainUnits) throw new Error('bench broken: builds disagree across reps');

const round3 = (x) => Math.round(x * 1000) / 1000;
console.log(JSON.stringify({
  piece: 'region-scoreboard',
  regions: board0.regions.length,
  units: board0.totals.units.total,
  quests: board0.totals.quests.total,
  fires: board0.totals.fires.total,
  machines: board0.totals.machines.total,
  units_by_alive: {
    alive: board0.totals.units.alive,
    working: board0.totals.units.working,
    waiting: board0.totals.units.waiting,
    stopped: board0.totals.units.stopped,
    unknown: board0.totals.units.unknown,
  },
  quests_by_stage: {
    open: board0.totals.quests.open,
    todo: board0.totals.quests.todo,
    claimed: board0.totals.quests.claimed,
    blocked: board0.totals.quests.blocked,
    done: board0.totals.quests.done,
    void: board0.totals.quests.void,
    unknown: board0.totals.quests.unknown,
  },
  fires_by_level: {
    RED: board0.totals.fires.RED,
    AMBER: board0.totals.fires.AMBER,
    unknown: board0.totals.fires.unknown,
  },
  fires_by_size_class: { ...board0.totals.fires.bySizeClass },
  no_reader: board0.noReader.count,
  no_reader_cells: board0.noReader.cells,
  no_reader_kinds: [...board0.noReader.kinds],
  unmapped: { ...board0.unmapped },
  at: board0.at,
  reps: REPS,
  ms: round3(ms / REPS),
  snapshot: {
    units: snap.units.length,
    jobs: snap.jobs.length,
    meters: snap.meters.length,
    machines: snap.machines.length,
    quests: snap.quests.length,
  },
}));
