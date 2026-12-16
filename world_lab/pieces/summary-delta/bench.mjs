// Bench for piece summary-delta: one JSON line {"piece": "summary-delta", ...}.
//
// Measures the ms per 1,000 deltas of the real snapshot's world-summary read
// (77 units, 239 jobs, 76 meters, 5 machines, 100 open quests, cut 2026-12-15)
// against itself, a planted mutated copy and a missing-collection copy (both
// directions), reporting the pairs diffed, the slots changed and the gaps
// counted over that pair set. The guard is the sibling convention: counts and
// the identity/gap laws are recounted independently before timing, so a wrong
// delta cannot produce a lying rate. Guards throw rather than print.
//
// Run: node pieces/summary-delta/bench.mjs   (from world_lab/)
import { readFileSync } from 'node:fs';
import { performance } from 'node:perf_hooks';
import { firesFrom } from '../../src/feed/contract.js';
import { summaryData } from '../world-summary/world-summary.mjs';
import { MAX_LINE_CHARS, SLOTS, summaryDelta } from './summary-delta.mjs';

const snap = JSON.parse(readFileSync(new URL('../../data/snapshot/world.json', import.meta.url), 'utf8'));

// The seat kinds of the landed world-summary piece, repeated here so the guard
// recounts seats straight off the raw snapshot (not through the piece under test).
const SEAT_KINDS = ['paid_seat', 'free_seat', 'phone_seat'];
const OPEN_STAGES = ['todo', 'claimed', 'blocked'];

// The planted mutated read, built once and untimed: one working seat stops
// (opens a unit fire), one todo quest is claimed, one RED meter turns GREEN
// and one GREEN meter turns RED (net fire counts unchanged), the oldest open
// quest ages one hour, and the first machine's CPU load rises.
const mutated = structuredClone(snap);
const workingSeat = mutated.units.find((u) => u && SEAT_KINDS.includes(u.kind) && u.alive === 'working');
if (!workingSeat) throw new Error('bench broken: no working seat to mutate');
workingSeat.alive = 'stopped';
const todoQuest = mutated.quests.find((q) => q && q.status === 'todo');
if (!todoQuest) throw new Error('bench broken: no todo quest to mutate');
todoQuest.status = 'claimed';
const redMeter = mutated.meters.find((m) => m && m.level === 'RED');
const greenMeter = mutated.meters.find((m) => m && m.level === 'GREEN');
if (!redMeter || !greenMeter) throw new Error('bench broken: no RED/GREEN meter pair to swap');
redMeter.level = 'GREEN';
greenMeter.level = 'RED';
const oldestOpenQuest = mutated.quests
  .filter((q) => q && OPEN_STAGES.includes(q.status) && typeof q.age_h === 'number')
  .reduce((best, q) => (best === null || q.age_h > best.age_h ? q : best), null);
if (!oldestOpenQuest) throw new Error('bench broken: no dated open quest to age');
oldestOpenQuest.age_h += 1;
mutated.machines[0].cpu_pct = 100;

// A missing-collection read: its units section is absent, so its seats, fires
// and the ages they own are gaps, never invented zeros.
const missingUnits = structuredClone(snap);
delete missingUnits.units;

const baseRead = summaryData(snap);
const mutatedRead = summaryData(mutated);
const missingRead = summaryData(missingUnits);

// The pair set: real identity, planted mutation both ways, missing units both ways.
const PAIRS = [
  ['identity', baseRead, baseRead],
  ['planted', baseRead, mutatedRead],
  ['planted-mirror', mutatedRead, baseRead],
  ['gap', baseRead, missingRead],
  ['gap-mirror', missingRead, baseRead],
];

const check = (cond, msg) => { if (!cond) throw new Error(`bench broken: ${msg}`); };
const reports = PAIRS.map(([name, before, after]) => [name, summaryDelta(before, after), before, after]);

// Independently recount the planted mutations straight off the raw snapshots.
const seatCount = (s, alive) => s.units.filter((u) => u && SEAT_KINDS.includes(u.kind) && u.alive === alive).length;
const stageCount = (s, status) => s.quests.filter((q) => q && q.status === status).length;
const fireCount = (s, level) => {
  const fires = firesFrom(s);
  return level === null ? fires.length : fires.filter((f) => f.level === level).length;
};
const oldestOpenAgeS = (s) => Math.max(...s.quests
  .filter((q) => q && OPEN_STAGES.includes(q.status) && typeof q.age_h === 'number')
  .map((q) => q.age_h)) * 3600;
const expect = {
  working: seatCount(mutated, 'working') - seatCount(snap, 'working'),
  alive: (seatCount(mutated, 'working') + seatCount(mutated, 'waiting'))
    - (seatCount(snap, 'working') + seatCount(snap, 'waiting')),
  total: seatCount(mutated, 'working') + seatCount(mutated, 'waiting') + seatCount(mutated, 'stopped')
    - (seatCount(snap, 'working') + seatCount(snap, 'waiting') + seatCount(snap, 'stopped')),
  todo: stageCount(mutated, 'todo') - stageCount(snap, 'todo'),
  claimed: stageCount(mutated, 'claimed') - stageCount(snap, 'claimed'),
  blocked: stageCount(mutated, 'blocked') - stageCount(snap, 'blocked'),
  open: fireCount(mutated, null) - fireCount(snap, null),
  RED: fireCount(mutated, 'RED') - fireCount(snap, 'RED'),
  AMBER: fireCount(mutated, 'AMBER') - fireCount(snap, 'AMBER'),
  qold: oldestOpenAgeS(mutated) - oldestOpenAgeS(snap),
};

const byName = Object.fromEntries(reports.map(([name, d, before, after]) => [name, { d, before, after }]));

// Identity: every resolved slot is zero, an unchanged worst word is not a change,
// and the two undated real reads keep their markers (silent, fold).
const id = byName.identity.d;
check(id.changed === 0, `identity changed ${id.changed} != 0`);
check(id.gapCount === 2, `identity gaps ${id.gapCount} != 2`);
check(
  id.line === 'seats working=0 alive=0 total=0 | quests todo=0 claimed=0 blocked=0 | fires open=0 RED=0 AMBER=0 worst=RED | silent=? | qold=0 | fold=? | machines loaded=0 | gaps=2',
  `identity line is not all-zero with the two real markers: ${id.line}`,
);
check(id.slots.worst.text === 'RED' && id.slots.worst.moved === false, 'identity worst word moved');

// Planted pair: each slot matches the raw recount, worst stays RED, loaded
// moves, and changed counts exactly the 8 moved resolved slots.
const pl = byName.planted.d;
for (const [slot, value] of Object.entries(expect)) {
  check(pl.slots[slot].delta === value, `${slot} delta ${pl.slots[slot].delta} != recount ${value}`);
  check(pl.slots[slot].text === (value === 0 ? '0' : `${value < 0 ? '-' : '+'}${Math.abs(value)}`),
    `${slot} token ${pl.slots[slot].text} != ${value}`);
}
check(pl.slots.worst.text === 'RED', `worst class changed unexpectedly: ${pl.slots.worst.text}`);
check(pl.slots.loaded.delta === mutatedRead.machines.loadPct - baseRead.machines.loadPct
  && pl.slots.loaded.delta !== 0 && pl.slots.loaded.text !== '0', `loaded did not move: ${pl.slots.loaded.text}`);
check(pl.gapCount === 2, `planted gaps ${pl.gapCount} != 2`);
check(pl.changed === 8, `planted changed ${pl.changed} != 8`);
check(pl.line.length <= MAX_LINE_CHARS, `planted line exceeds the template bound ${MAX_LINE_CHARS}: ${pl.line}`);

// Mirror pair: numeric slots negate and gaps stay gaps.
const pm = byName['planted-mirror'].d;
check(pm.gapCount === pl.gapCount && pm.changed === pl.changed, 'mirror gap/changed counts differ');
for (const slot of SLOTS) {
  if (slot === 'gaps' || slot === 'worst') continue;
  if (pl.slots[slot].delta === null) check(pm.slots[slot].delta === null, `${slot} mirror null delta changed`);
  else check(pm.slots[slot].delta === -pl.slots[slot].delta, `${slot} mirror delta ${pm.slots[slot].delta} != -${pl.slots[slot].delta}`);
}

// Gap pair: exactly the nine slots owned by the missing units section gap,
// the other slots still read 0, and gap sides name the right read.
const gapSlots = ['working', 'alive', 'total', 'open', 'RED', 'AMBER', 'worst', 'silent', 'fold'];
for (const [name, d] of [['gap', byName.gap.d], ['gap-mirror', byName['gap-mirror'].d]]) {
  check(d.gapCount === gapSlots.length, `${name} gaps ${d.gapCount} != ${gapSlots.length}`);
  check(JSON.stringify(d.gaps.map((g) => g.slot)) === JSON.stringify(gapSlots), `${name} gap slots differ: ${JSON.stringify(d.gaps)}`);
  for (const slot of SLOTS) {
    if (slot === 'gaps' || gapSlots.includes(slot)) continue;
    check(d.slots[slot].text === '0', `${name} ${slot} should still delta exactly, got ${d.slots[slot].text}`);
  }
  check(d.changed === 0, `${name} changed ${d.changed} != 0`);
}
check(byName.gap.d.gaps.find((g) => g.slot === 'working').side === 'after', 'gap working side != after');
check(byName['gap-mirror'].d.gaps.find((g) => g.slot === 'working').side === 'before', 'gap-mirror working side != before');
check(byName.gap.d.gaps.find((g) => g.slot === 'silent').side === 'both', 'gap silent side != both');

const sampleSlotsChanged = reports.reduce((n, [, d]) => n + d.changed, 0);
const sampleGaps = reports.reduce((n, [, d]) => n + d.gapCount, 0);

// Timing: 200 rounds over the 5-pair set = 1,000 deltas, all inputs built above.
const ROUNDS = 200;
const deltasTimed = ROUNDS * PAIRS.length;
const start = performance.now();
for (let r = 0; r < ROUNDS; r += 1) {
  for (const [, , before, after] of reports) summaryDelta(before, after);
}
const elapsedMs = performance.now() - start;
const msPer1000 = (elapsedMs * 1000) / deltasTimed;
const msPer1000Rounded = Math.round(msPer1000 * 1000) / 1000;

console.log(JSON.stringify({
  piece: 'summary-delta',
  pairs: PAIRS.length,
  slots_changed: sampleSlotsChanged,
  gaps: sampleGaps,
  gap_count: sampleGaps,
  rounds: ROUNDS,
  deltas_timed: deltasTimed,
  line: pl.line,
  ms_per_1000: msPer1000Rounded,
  ms_per_1000_deltas: msPer1000Rounded,
  snapshot: {
    units: snap.units.length,
    jobs: snap.jobs.length,
    meters: snap.meters.length,
    machines: snap.machines.length,
    quests: snap.quests.length,
  },
}));
