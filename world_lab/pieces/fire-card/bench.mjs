// Bench for piece fire-card: one JSON line {"piece": "fire-card", ...}.
//
// Measures the ms to build ALL cards at the SNAPSHOT SIZE (the real world: 77 agents, 239 jobs, 76 meters,
// 5 machines, 100 open rows, cut 2026-12-15): one `buildFireCards(snapshot, {at: snapshot.at})` cards every
// `firesFrom` fire with its source record, age, size class, owner-or-none and provenance. The reported ms
// is the mean over repeated full builds, so it prices the map case (every burning fire expanded at once),
// not a single card.
//
// No journal is handed in, on purpose: no real fire journal exists on disk (measured 2026-12-16, see the
// piece README's DATA), so the real counts are history events read 0 and no-reader = every fire. The bench
// never invents a timeline to make those numbers prettier; the history rules are proved on a fake journal
// fixture in the tests instead.
//
// Run: node pieces/fire-card/bench.mjs   (from world_lab/)
import { readFileSync } from 'node:fs';
import { performance } from 'node:perf_hooks';
import { firesFrom } from '../../src/feed/contract.js';
import { buildFireCards } from './fire-card.mjs';

const snap = JSON.parse(readFileSync(new URL('../../data/snapshot/world.json', import.meta.url), 'utf8'));

const BUILDS = 500;

// Guard: the bench must measure the real fire set, not a shrunk one (the sibling convention).
const realFires = firesFrom(snap).length;
const cards = buildFireCards(snap, { at: snap.at });
if (cards.length !== realFires) {
  throw new Error(`bench broken: ${realFires} fires in the snapshot, the cards found fewer`);
}
const historyEventsRead = cards.reduce((n, c) => n + c.history.count, 0);
const noReaderCount = cards.filter((c) => c.history.status === 'no reader yet').length;
const withHistory = cards.filter((c) => c.history.count > 0).length;
if (noReaderCount + withHistory !== cards.length) {
  throw new Error('bench broken: history counts do not sum over the cards');
}

// Warm up (JIT, module caches), then time repeated full builds.
for (let i = 0; i < 25; i += 1) buildFireCards(snap, { at: snap.at });
const start = performance.now();
for (let i = 0; i < BUILDS; i += 1) buildFireCards(snap, { at: snap.at });
const ms = performance.now() - start;

const round3 = (x) => Math.round(x * 1000) / 1000;
console.log(JSON.stringify({
  piece: 'fire-card',
  fires_carded: cards.length,
  history_events_read: historyEventsRead,
  no_reader_count: noReaderCount,
  ms_to_build_all_cards: round3(ms / BUILDS),
  builds: BUILDS,
  read_at: snap.at,
  snapshot: {
    units: snap.units.length,
    jobs: snap.jobs.length,
    meters: snap.meters.length,
    machines: snap.machines.length,
    quests: snap.quests.length,
  },
}));
