import { readFileSync } from 'node:fs';
import { performance } from 'node:perf_hooks';
import { REGION_IDS, SCHEMA } from '../../src/feed/contract.js';
import { buildTrails } from './unit-trails.mjs';

// bench: build all unit trails from a scripted journal over the real snapshot's 77 units.
// The journal moves the first 30 units (the first 10 twice, the very first 21 times in all,
// past the 16-point cap so drops are counted) one minute apart; the other 47 units never
// move and must count as no-history. Prints ONE JSON line:
// {"piece":"unit-trails","units":77,"deltas":59,"units_trailed":30,"total_points":83,
//  "no_history":47,"dropped":6,"ms":..}
// ms is the wall time of buildTrails over the scripted journal (generation excluded).
const snap = JSON.parse(readFileSync(new URL('../../data/snapshot/world.json', import.meta.url), 'utf8'));
const baseMs = Date.parse(snap.at);

const journal = [];
const current = new Map(snap.units.map((u) => [u.id, u.region]));
let seq = 0;
function pushMove(id) {
  const from = current.get(id);
  const to = REGION_IDS[(REGION_IDS.indexOf(from) + 1) % REGION_IDS.length];
  seq += 1;
  journal.push({
    schema: SCHEMA,
    at: new Date(baseMs + seq * 60_000).toISOString(),
    seq,
    ops: [{ op: 'upsert', coll: 'units', id, value: { region: to } }],
  });
  current.set(id, to);
}
for (const u of snap.units.slice(0, 30)) pushMove(u.id);
for (const u of snap.units.slice(0, 10)) pushMove(u.id);
for (let i = 0; i < 19; i += 1) pushMove(snap.units[0].id);

const t0 = performance.now();
const trails = buildTrails(snap, journal);
const ms = performance.now() - t0;
const st = trails.stats();

// Guards: the printed numbers must be the scripted truth, or the line would lie. The first
// unit moved 21 times (22 raw points, cap 16 -> 6 dropped); 30 units trailed, 47 untouched.
if (st.units !== 77 || st.units_trailed !== 30 || st.no_history !== 47 || st.dropped !== 6 || st.deltas !== seq) {
  throw new Error(`bench guard: unexpected stats ${JSON.stringify(st)} for ${seq} scripted deltas`);
}
for (const id of trails.ids()) {
  const pts = trails.trail(id);
  if (pts.length > 0 && pts.at(-1).region !== current.get(id)) {
    throw new Error(`bench guard: trail for ${id} ends at ${pts.at(-1).region}, not current ${current.get(id)}`);
  }
  if (trails.currentRegion(id) !== current.get(id)) {
    throw new Error(`bench guard: current region for ${id} disagrees with the journal`);
  }
}

console.log(JSON.stringify({
  piece: 'unit-trails',
  units: st.units,
  deltas: st.deltas,
  units_trailed: st.units_trailed,
  total_points: st.points,
  no_history: st.no_history,
  dropped: st.dropped,
  ms: Number(ms.toFixed(2)),
}));
