// Bench for piece quest-dwell: one JSON line {"piece": "quest-dwell", ...}.
//
// Aggregates a 10,000-event journal (one upsert per event, cycling todo -> claimed -> done -> todo
// so regressions are exercised) over 100 quests and reports the ms for one full aggregation, plus
// quests read, completed dwells per stage, censored count and regression count. Guarded: the result
// must read every quest and close exactly one dwell per event before its rate means anything.
//
// Run: node pieces/quest-dwell/bench.mjs   (from world_lab/)
import { readFileSync } from 'node:fs';
import { performance } from 'node:perf_hooks';
import { questDwellHistogram } from './quest-dwell.mjs';

const QUESTS = 100;
const EVENTS = 10000;

const t0 = Date.parse('2026-12-16T00:00:00Z');
const baseQuests = Array.from({ length: QUESTS }, (_, i) => ({
  id: `q${i}`, region: 'R8', title: `q${i}`, status: 'todo', lane: 'free',
  assignee: '', difficulty: 3, age_h: 1,
}));
const baseSnapshot = {
  schema: 'b4l-world/1',
  at: new Date(t0).toISOString(),
  sources: { quests: { name: 'bench', at: new Date(t0).toISOString() } },
  regions: [], units: [], jobs: [], meters: [], machines: [],
  quests: baseQuests,
};

// Cycle of stages; the last step (done -> todo) is a regression and starts a new dwell record.
const CYCLE = ['claimed', 'done', 'todo'];
const cur = new Array(QUESTS).fill('todo');
const deltas = [];
let time = t0;
for (let i = 0; i < EVENTS; i += 1) {
  const qi = i % QUESTS;
  const next = CYCLE[cur[qi] === 'todo' ? 0 : cur[qi] === 'claimed' ? 1 : 2];
  // map: todo->claimed, claimed->done, done->todo
  const actual = cur[qi] === 'todo' ? 'claimed' : cur[qi] === 'claimed' ? 'done' : 'todo';
  cur[qi] = actual;
  time += 60000;
  deltas.push({
    schema: 'b4l-world/1',
    at: new Date(time).toISOString(),
    seq: i + 1,
    ops: [{ op: 'upsert', coll: 'quests', id: `q${qi}`, value: { status: actual } }],
  });
}
const readAt = new Date(time + 60000).toISOString();

const first = questDwellHistogram(deltas, { baseSnapshot, at: readAt });
if (first.quests_read !== QUESTS) throw new Error(`bench broken: quests_read ${first.quests_read} !== ${QUESTS}`);
if (first.completed_dwells !== EVENTS) throw new Error(`bench broken: completed_dwells ${first.completed_dwells} !== ${EVENTS}`);
if (first.censored !== QUESTS) throw new Error(`bench broken: censored ${first.censored} !== ${QUESTS}`);

const start = performance.now();
let read = 0;
for (let i = 0; i < 5; i += 1) {
  read += questDwellHistogram(deltas, { baseSnapshot, at: readAt }).quests_read;
}
const ms = performance.now() - start;

const round3 = (x) => Math.round(x * 1000) / 1000;
console.log(JSON.stringify({
  piece: 'quest-dwell',
  quests_read: first.quests_read,
  questsRead: first.quests_read,
  events: EVENTS,
  completed_dwells: first.completed_dwells,
  completed_dwells_per_stage: first.completed_dwells_per_stage,
  completedDwellsPerStage: first.completed_dwells_per_stage,
  censored: first.censored,
  censored_count: first.censored,
  regressions: first.regressions,
  regression_count: first.regressions,
  ms: round3(ms / 5),
  ms_per_run: round3(ms / 5),
  quests_seen: read,
  snapshot: { quests: QUESTS },
}));
