import { readFileSync } from 'node:fs';
import { performance } from 'node:perf_hooks';
import { moves, preview, refusal } from './moves.mjs';

// Bench for piece moves: one JSON line {"piece": "moves", ...}.
// Workload: REPS previews of every renderable move, with args taken from the real snapshot
// (a quest id, a seat, a phone, a machine, a site job), plus one pass of hard-line plants.
// The guard throws instead of printing a rate when any clean preview is refused, any plant
// slips through unscreened, or the counts stop adding up.
const snap = JSON.parse(readFileSync(new URL('../../data/snapshot/world.json', import.meta.url), 'utf8'));

const ROW = snap.quests[0].id;
const SEAT = snap.units.find((u) => u.region === 'R4').id;
const PHONE = snap.units.find((u) => u.region === 'R5').id;
const BOT = snap.units.find((u) => u.id === 'bot').id;
const MACHINE = snap.machines[0].id;
const JOB = snap.jobs.find((j) => j.region === 'R3').id;
const SHA = 'a1b2c3d4e5f6';

const CLEAN = {
  'b4l_run.submit': { row: ROW },
  'b4l_run.log': { run: 'run_26121501' },
  'b4l_run.cancel': { run: 'run_26121501' },
  'cc.say': { to: SEAT, text: 'hello there' },
  route_row: { row: ROW, seat: SEAT },
  ready_post: { row: ROW, branch: 'feat/moves-registry', sha: SHA },
  land: { row: ROW, branch: 'feat/moves-registry' },
  'site_jobs.set_enabled': { job: JOB, enabled: true },
  'agent.restart': { agent: SEAT },
  'agent.pause': { agent: SEAT },
  'agent.wake': { agent: SEAT },
  'gpu_loop.pace': { machine: MACHINE, pace: 'fast' },
  'burst.on': {},
  'burst.off': {},
  'phone.pause': { phone: PHONE },
  'phone.resume': { phone: PHONE },
};

const PLANTS = [
  ['b4l_run.submit', { row: 'pay invoice now' }],
  ['b4l_run.submit', { row: ROW, api_key: 'zzz' }],
  ['agent.restart', { agent: BOT }],
  ['cc.say', { to: SEAT, text: 'place an order now' }],
  ['cc.publish', { text: 'hello there' }],
  ['cc.say', { to: SEAT, text: 'create a new account' }],
];

const REPS = 200;
const renderable = moves.filter((m) => !m.hardLine);
let previews = 0;
const started = performance.now();
for (let rep = 0; rep < REPS; rep++) {
  for (const m of renderable) {
    const line = preview(m.id, CLEAN[m.id]);
    if (line === null || refusal(m.id, CLEAN[m.id]) !== null) {
      throw new Error(`bench guard: clean move ${m.id} did not preview on rep ${rep}`);
    }
    previews += 1;
  }
}

let refusals = 0;
for (const [id, args] of PLANTS) {
  if (preview(id, args) !== null || refusal(id, args) === null) {
    throw new Error(`bench guard: hard-line plant for ${id} was not refused`);
  }
  refusals += 1;
}
if (previews !== REPS * renderable.length) throw new Error('bench guard: preview count drifted');

const ms = performance.now() - started;
console.log(JSON.stringify({
  piece: 'moves',
  moves: moves.length,
  refusals,
  previews,
  reps: REPS,
  ms: Number(ms.toFixed(2)),
  ms_per_preview: Number((ms / previews).toFixed(4)),
}));
