// Bench for piece machine-cards: one JSON line {"piece": "machine-cards", ...}.
//
// Measures ms to build all cards from the real snapshot (mean over BUILDS builds of buildCards over
// world.json's machines; workload construction stays outside the timed loop), and proves the bench's
// own numbers reconcile with the fixture before printing anything: machines carded, fields per card
// and the no-reader total are recounted independently from the snapshot records, and a one-machine
// delta through the store must change exactly that card. Any guard failure throws instead of
// printing a lying total.
//
// Run: node pieces/machine-cards/bench.mjs   (from world_lab/)
import { performance } from 'node:perf_hooks';
import { readFileSync } from 'node:fs';
import { buildCards, createMachineCards } from './machine-cards.mjs';

const snap = JSON.parse(readFileSync(new URL('../../data/snapshot/world.json', import.meta.url), 'utf8'));

const EXPECTED_FIELDS = ['id', 'region', 'kind', 'state', 'cpu_pct', 'ram_free_gb', 'ram_total_gb', 'disk_free_gb', 'gpu_pct', 'why'];
const NUMERIC = new Set(['cpu_pct', 'ram_free_gb', 'ram_total_gb', 'disk_free_gb', 'gpu_pct']);

// Independent recount straight from the fixture records (no piece code involved in the expectation).
let wantNoReader = 0;
let wantUnparseable = 0;
for (const m of snap.machines) {
  for (const f of EXPECTED_FIELDS) {
    const v = m[f];
    if (v === null || v === undefined) { wantNoReader += 1; continue; }
    const ok = NUMERIC.has(f)
      ? typeof v === 'number' && Number.isFinite(v)
      : typeof v === 'string';
    if (!ok) { wantNoReader += 1; wantUnparseable += 1; }
  }
}

const BUILDS = 2000;
let buildMs = 0;
let built = null;
for (let i = 0; i < BUILDS; i += 1) {
  const start = performance.now();
  built = buildCards(snap);
  buildMs += performance.now() - start;
}

if (built.machines_carded !== snap.machines.length || built.cards.length !== snap.machines.length) {
  throw new Error(`bench guard: expected ${snap.machines.length} machines carded, got ${built.machines_carded}`);
}
if (built.fields_per_card !== EXPECTED_FIELDS.length || built.field_names.join(',') !== EXPECTED_FIELDS.join(',')) {
  throw new Error(`bench guard: field list drifted from the contract shape: ${built.field_names.join(',')}`);
}
if (built.no_reader_total !== wantNoReader || built.unparseable_total !== wantUnparseable) {
  throw new Error(`bench guard: no-reader total ${built.no_reader_total} (unparseable ${built.unparseable_total}) != recount ${wantNoReader} (unparseable ${wantUnparseable})`);
}
if (built.cards.some((c, i) => c.id !== snap.machines[i].id)) {
  throw new Error('bench guard: card ids do not match fixture machine ids in order');
}

// Delta isolation guard: one machine's delta changes only its own card.
const store = createMachineCards(snap);
const before = store.cards().map((c) => JSON.stringify(c));
const changed = store.applyDelta({ ops: [{ op: 'upsert', coll: 'machines', id: 'laptop', value: { cpu_pct: 5 } }] });
if (changed.length !== 1 || changed[0] !== 'laptop') {
  throw new Error(`bench guard: one-machine delta reported ${JSON.stringify(changed)}`);
}
const after = store.cards().map((c) => JSON.stringify(c));
for (let i = 0; i < after.length; i += 1) {
  if (snap.machines[i].id === 'laptop') {
    if (after[i] === before[i]) throw new Error('bench guard: delta machine card did not change');
  } else if (after[i] !== before[i]) {
    throw new Error(`bench guard: delta disturbed card ${snap.machines[i].id}`);
  }
}

const round = (x, digits) => Number(x.toFixed(digits));
console.log(JSON.stringify({
  piece: 'machine-cards',
  machines_carded: built.machines_carded,
  machines: built.machines_carded,
  fields_per_card: built.fields_per_card,
  field_names: built.field_names,
  no_reader_total: built.no_reader_total,
  unparseable_total: built.unparseable_total,
  builds: BUILDS,
  ms: round(buildMs / BUILDS, 4),
  total_ms: round(buildMs, 4),
  source: built.source,
  at: built.at,
  age_s: built.age_s,
  snapshot_at: built.snapshot_at,
  delta_changed: changed,
  snapshot: {
    units: snap.units.length,
    jobs: snap.jobs.length,
    meters: snap.meters.length,
    machines: snap.machines.length,
    quests: snap.quests.length,
  },
}));
