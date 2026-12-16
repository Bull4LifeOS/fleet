// Bench for piece evidence-lane: one JSON line {"piece": "evidence-lane", ...}.
//
// Measures the ms for one evidenceData run over 10,000 planted board-note-shaped events
// (1,000 rows x 10 events, shuffled deterministically). The snapshot carries no notes to
// aggregate (cut 2026-12-15; see README DATA), so the workload is planted by pattern class:
// residue 0 lands first-try, 1 takes one READY->FIX->READY round then lands, 2 ends still-open
// on an unclosed FIX, 3 lands first-try with 2 undated SEEN notes. Expected counts are derived
// from the planting pattern itself, independently of the module; the guard refuses to print a
// rate when the module's totals disagree with them (the sibling bench convention).
//
// Run: node pieces/evidence-lane/bench.mjs   (from world_lab/)
import { performance } from 'node:perf_hooks';
import { evidenceData } from './evidence-lane.mjs';
import { REGION_IDS } from '../../src/feed/contract.js';

const ROWS = 1000;
const BASE = Date.parse('2026-12-15T00:00:00.000Z');
const MIN = 60 * 1000;
const atMin = (m) => new Date(BASE + m * MIN).toISOString();
const PIECES = ['quests', 'replay', 'coverage'];

const planted = [];
const expected = { eventsIn: 0, rows: ROWS, firstTryLands: 0, fixedLands: 0, fixRounds: 0, stillOpenRows: 0, undatedEvents: 0, datedEvents: 0 };

for (let r = 0; r < ROWS; r += 1) {
  const common = { row: `t_plant${String(r).padStart(4, '0')}`, region: REGION_IDS[r % REGION_IDS.length], piece: PIECES[r % PIECES.length] };
  const ev = (kind, min, over = {}) => ({ ...common, kind, at: atMin(min), ...over });
  const undatedSeen = () => ({ ...common, kind: 'SEEN' }); // no at field at all: undated
  const kind4 = r % 4;
  if (kind4 === 0) {
    planted.push(ev('SEEN', 0), ev('SEEN', 5), ev('READY', 10), ev('SEEN', 15), ev('SEEN', 20),
      ev('LANDED', 30), ev('SEEN', 40), ev('SEEN', 50), ev('SEEN', 60), ev('SEEN', 70));
    expected.firstTryLands += 1;
  } else if (kind4 === 1) {
    planted.push(ev('SEEN', 0), ev('READY', 10), ev('SEEN', 15), ev('FIX', 20), ev('SEEN', 25),
      ev('READY', 30), ev('SEEN', 35), ev('LANDED', 40), ev('SEEN', 50), ev('SEEN', 60));
    expected.fixedLands += 1;
    expected.fixRounds += 1;
  } else if (kind4 === 2) {
    planted.push(ev('SEEN', 0), ev('READY', 10), ev('SEEN', 15), ev('FIX', 20), ev('SEEN', 30),
      ev('SEEN', 40), ev('SEEN', 50), ev('SEEN', 60), ev('SEEN', 70), ev('SEEN', 80));
    expected.stillOpenRows += 1;
  } else {
    planted.push(undatedSeen(), undatedSeen(), ev('SEEN', 0), ev('READY', 10), ev('SEEN', 15),
      ev('LANDED', 30), ev('SEEN', 40), ev('SEEN', 50), ev('SEEN', 60), ev('SEEN', 70));
    expected.firstTryLands += 1;
    expected.undatedEvents += 2;
  }
  expected.eventsIn += 10;
  expected.datedEvents += 10 - (kind4 === 3 ? 2 : 0);
}

// Deterministic shuffle (seeded LCG), so the run proves the lane sorts per row itself.
let seed = 2612160447;
const rand = () => { seed = (seed * 1103515245 + 12345) & 0x7fffffff; return seed / 0x80000000; };
for (let i = planted.length - 1; i > 0; i -= 1) {
  const j = Math.floor(rand() * (i + 1));
  [planted[i], planted[j]] = [planted[j], planted[i]];
}

const check = (totals, label) => {
  for (const [k, want] of Object.entries(expected)) {
    if (totals[k] !== want) throw new Error(`bench broken (${label}): totals.${k} is ${totals[k]}, planting pattern says ${want}`);
  }
  if (totals.malformedEvents !== 0 || totals.unknownKindEvents !== 0 || totals.orphanFixes !== 0) {
    throw new Error(`bench broken (${label}): unexpected malformed/unknown/orphan counts in ${JSON.stringify(totals)}`);
  }
};

check(evidenceData(planted).totals, 'warmup'); // also the JIT warm-up, untimed

const start = performance.now();
const timed = evidenceData(planted).totals;
const ms = performance.now() - start;
check(timed, 'timed run');

const round3 = (x) => Math.round(x * 1000) / 1000;
console.log(JSON.stringify({
  piece: 'evidence-lane',
  events_in: timed.eventsIn,
  rows: timed.rows,
  first_try_lands: timed.firstTryLands,
  fixed_lands: timed.fixedLands,
  fix_rounds: timed.fixRounds,
  still_open: timed.stillOpenRows,
  undated: timed.undatedEvents,
  dated: timed.datedEvents,
  ms: round3(ms),
}));
