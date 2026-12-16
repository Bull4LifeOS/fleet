// Bench for piece snapshot-diff: one JSON line {"piece": "snapshot-diff", ...}.
//
// Measures the ms to diff the real snapshot (77 agents, 239 jobs, 76 meters, 5 machines,
// 100 open rows, cut 2026-12-15) against a planted mutated copy at the same size: one unit
// removed, one added, one stopped (a unit fire opens), one rescored; one job flipped; a GREEN
// meter turned RED (a fire opens) and a RED meter turned GREEN (a fire clears); one machine
// state flipped; a todo claimed, a claimed released (a regression), one quest removed, one
// added. The guard is the sibling convention: it throws before timing unless the diff reports
// exactly those planted changes and reconciles, so the printed rate can never lie.
//
// Run: node pieces/snapshot-diff/bench.mjs   (from world_lab/)
import { readFileSync } from 'node:fs';
import { performance } from 'node:perf_hooks';
import { COLLECTIONS } from '../../src/feed/contract.js';
import { snapshotDiff } from './snapshot-diff.mjs';

const snap = JSON.parse(readFileSync(new URL('../../data/snapshot/world.json', import.meta.url), 'utf8'));

// The planted mutated copy, built once, untimed.
const after = structuredClone(snap);
const removedUnit = after.units[after.units.length - 1];
const waitingUnit = after.units.find((u) => u.alive === 'waiting' && u.id !== removedUnit.id);
const scoredUnit = after.units.find((u) => u.id !== removedUnit.id && u.id !== waitingUnit.id);
waitingUnit.alive = 'stopped';
scoredUnit.score = 999;
after.units.splice(after.units.indexOf(removedUnit), 1);
after.units.push({ ...structuredClone(scoredUnit), id: 'bench_new_unit' });
after.jobs[0].enabled = !after.jobs[0].enabled;
const greenMeter = after.meters.find((m) => m.level === 'GREEN');
const redMeter = after.meters.find((m) => m.level === 'RED');
greenMeter.level = 'RED';
redMeter.level = 'GREEN';
after.machines[0].state = after.machines[0].state === 'GREEN' ? 'RED' : 'GREEN';
const todoQuest = after.quests.find((q) => q.status === 'todo');
const claimedQuest = after.quests.find((q) => q.status === 'claimed');
todoQuest.status = 'claimed';
claimedQuest.status = 'todo';
const removedQuest = [...after.quests].reverse().find((q) => q.id !== todoQuest.id && q.id !== claimedQuest.id);
after.quests.splice(after.quests.indexOf(removedQuest), 1);
after.quests.push({ ...structuredClone(todoQuest), id: 'bench_new_quest', status: 'todo' });
after.at = '2026-12-16T00:00:00Z';

// Guard: the bench must measure exactly the planted diff, reconciled kind by kind.
const check = (cond, msg) => { if (!cond) throw new Error(`bench broken: ${msg}`); };
const d = snapshotDiff(snap, after);
for (const coll of COLLECTIONS) {
  const c = d.collections[coll];
  check(c.before + c.delta === c.after, `${coll} does not reconcile`);
  check(c.before === c.unchanged + c.changed.length + c.removed.length, `${coll} before does not account`);
  check(c.after === c.unchanged + c.changed.length + c.added.length, `${coll} after does not account`);
}
check(d.gapCount === 0, `expected 0 gaps, got ${d.gapCount}`);
check(JSON.stringify(d.collections.units.added) === '["bench_new_unit"]', 'units.added is not the planted unit');
check(JSON.stringify(d.collections.units.removed) === JSON.stringify([removedUnit.id]), 'units.removed is not the planted unit');
check(d.collections.units.stateChanged.length === 1 && d.collections.units.stateChanged[0].id === waitingUnit.id,
  'units.stateChanged is not the planted stop');
check(d.collections.units.changed.length === 2, 'units.changed is not the planted stop + rescore');
check(d.collections.jobs.stateChanged.length === 1, 'jobs flip not counted once');
check(d.collections.jobs.changed.length === 1, 'jobs.changed is not the planted flip');
check(d.collections.machines.stateChanged.length === 1, 'machines flip not counted once');
check(d.collections.meters.stateChanged.length === 2, 'meters flips not counted twice');
check(d.questStages.transitions['todo->claimed'] === 1, 'todo->claimed not counted once');
check(d.questStages.transitions['claimed->todo'] === 1, 'claimed->todo not counted once');
check(d.questStages.transitions['(added)->todo'] === 1, 'planted added quest not counted');
check(d.questStages.transitions[`${removedQuest.status}->(removed)`] === 1, 'planted removed quest not counted');
check(d.questStages.regressions['claimed->todo'] === 1, 'claimed->todo is not the regression');
check(JSON.stringify(d.fires.opened) === JSON.stringify(
  [`machine:${after.machines[0].id}`, `meter:${greenMeter.id}`, `unit:${waitingUnit.id}`].sort()),
  'opened fires are not exactly the three planted fires');
check(JSON.stringify(d.fires.cleared) === JSON.stringify([`meter:${redMeter.id}`]),
  'cleared fires are not exactly the planted GREEN meter');
check(d.totals.added === 2 && d.totals.removed === 2 && d.totals.changed === 8,
  'totals are not the planted 2 added / 2 removed / 8 changed');
check(d.totals.before === d.totals.after && d.totals.delta === 0, 'totals do not reconcile to delta 0');

const DIFFS = 2000;
const start = performance.now();
for (let i = 0; i < DIFFS; i += 1) snapshotDiff(snap, after);
const ms = performance.now() - start;
const round3 = (x) => Math.round(x * 1000) / 1000;

console.log(JSON.stringify({
  piece: 'snapshot-diff',
  diffs: DIFFS,
  ms_per_diff: round3(ms / DIFFS),
  units: {
    before: d.collections.units.before,
    after: d.collections.units.after,
    delta: d.collections.units.delta,
    added: d.collections.units.added,
    removed: d.collections.units.removed,
    changed: d.collections.units.changed.length,
    state_changed: d.collections.units.stateChanged.length,
  },
  quest_transitions: d.questStages.transitions,
  quest_regressions: d.questStages.regressions,
  fires: {
    before: d.fires.before,
    after: d.fires.after,
    opened: d.fires.opened,
    cleared: d.fires.cleared,
    aged: d.fires.aged.length,
  },
  gaps: d.gapCount,
  totals: d.totals,
  snapshot: {
    units: snap.units.length,
    jobs: snap.jobs.length,
    meters: snap.meters.length,
    machines: snap.machines.length,
    quests: snap.quests.length,
  },
}));
