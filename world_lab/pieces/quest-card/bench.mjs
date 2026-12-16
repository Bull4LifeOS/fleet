// Bench for piece quest-card: one JSON line {"piece": "quest-card", ...}.
//
// Builds every quest card from the real snapshot (100 open quests, cut 2026-12-15) repeatedly and
// reports the mean ms to build ALL cards once. The snapshot carries no journal, so history events
// read 0 and every card honestly reads `no reader yet` — the guard refuses to print a rate whose
// carded/unmapped/no-reader counts disagree with a plain count over the same snapshot.
//
// Run: node pieces/quest-card/bench.mjs   (from world_lab/)
import { readFileSync } from 'node:fs';
import { performance } from 'node:perf_hooks';
import { questCards } from './quest-card.mjs';

const snap = JSON.parse(readFileSync(new URL('../../data/snapshot/world.json', import.meta.url), 'utf8'));
const BUILDS = 1000;

// Guard: the summary must equal a plain count over the snapshot before its rate means anything.
// Snapshot regions are all valid contract regions, so unmapped R8 is exactly the R8 count.
const plainUnmapped = snap.quests.filter((x) => x.region === 'R8').length;
const plainBudget = (d) => (typeof d !== 'number' || !Number.isFinite(d) || d <= 0 ? null
  : d <= 2 ? 24 : d <= 4 ? 48 : 72);
const plainSitting = snap.quests.filter((x) => x.status === 'claimed' && plainBudget(x.difficulty) !== null
  && Number.isFinite(x.age_h) && Math.max(x.age_h, 0) > plainBudget(x.difficulty)).length;
const first = questCards(snap);
const reasonsTotal = Object.values(first.summary.region_reasons).reduce((n, c) => n + c, 0);
if (first.summary.quests_carded !== snap.quests.length
  || first.summary.unmapped_r8_count !== plainUnmapped
  || first.summary.no_reader_count !== snap.quests.length
  || first.summary.history_events_read !== 0
  || first.summary.sitting_count !== plainSitting
  || reasonsTotal !== snap.quests.length) {
  throw new Error('bench broken: card summary disagrees with a plain count over the snapshot');
}

const start = performance.now();
let carded = 0;
for (let i = 0; i < BUILDS; i += 1) {
  carded += questCards(snap).summary.quests_carded;
}
const ms = performance.now() - start;

const round3 = (x) => Math.round(x * 1000) / 1000;
console.log(JSON.stringify({
  piece: 'quest-card',
  builds: BUILDS,
  quests_carded: first.summary.quests_carded,
  history_events_read: first.summary.history_events_read,
  no_reader_count: first.summary.no_reader_count,
  unmapped_r8_count: first.summary.unmapped_r8_count,
  reopened_count: first.summary.reopened_count,
  sitting_count: first.summary.sitting_count,
  ms: round3(ms / BUILDS),
  ms_per_card: round3(ms / BUILDS / first.summary.quests_carded),
  cards_seen: carded,
  snapshot: {
    units: snap.units.length,
    jobs: snap.jobs.length,
    meters: snap.meters.length,
    machines: snap.machines.length,
    quests: snap.quests.length,
  },
}));
