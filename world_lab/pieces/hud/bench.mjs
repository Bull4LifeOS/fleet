// bench.mjs: format every meter, machine and quest of the real snapshot 200 times.
// Prints ONE JSON line: {"piece":"hud","lines":N,"ms":..}
// Run: node pieces/hud/bench.mjs   (from world_lab/)
import { readFileSync } from 'node:fs';
import { meterLine, machineLine, questLine } from './format.js';

const snap = JSON.parse(readFileSync(new URL('../../data/snapshot/world.json', import.meta.url), 'utf8'));
// Fixed reference clock (the snapshot's own cut time) so ages are stable run to run.
const nowIso = snap.at;
const REPS = 200;

const t0 = performance.now();
let lines = 0;
for (let r = 0; r < REPS; r += 1) {
  for (const m of snap.meters) { meterLine(snap, m.id, nowIso); lines += 1; }
  for (const m of snap.machines) { machineLine(snap, m.id, nowIso); lines += 1; }
  for (const q of snap.quests) { questLine(snap, q.id, nowIso); lines += 1; }
}
const ms = Math.round(performance.now() - t0);
console.log(JSON.stringify({ piece: 'hud', lines, ms }));
