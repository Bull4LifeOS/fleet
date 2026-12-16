// Bench for piece seat-assigner: one JSON line {"piece":"seat-assigner", ...}.
//
// Runs on the real snapshot (world_lab/data/snapshot/world.json, cut 2026-12-15) with the
// real 24 seat units and their alive states. Open claimed counts are derived from the
// snapshot's assigned claimed quests; READY counts are 0 because the contract Quest.status
// enum carries no READY stage on this cut. One real alive seat with zero claimed rows (the
// lexicographically last, sirius) is planted as a no-reader probe to exercise the no-reader
// path; every other seat has reader counts. Suggestion inputs are the 100 real snapshot
// quests repeated 10 times (1,000 suggestions) so the reported number is ms per 1,000
// suggestions. The guard independently re-derives the eligible ranking (load, seat id) and
// throws before timing if any count, winner, runner-up, no-reader guarantee or quest echo
// disagrees; a printed line is never a lie.
//
// Run: node pieces/seat-assigner/bench.mjs   (from world_lab/)
import { readFileSync } from 'node:fs';
import { performance } from 'node:perf_hooks';
import { suggestAssignments } from './seat-assigner.mjs';

const snap = JSON.parse(readFileSync(new URL('../../data/snapshot/world.json', import.meta.url), 'utf8'));
const SEAT_KINDS = ['paid_seat', 'free_seat', 'phone_seat'];
const CYCLES = 10;
const REPS = 20;

const seatUnits = snap.units.filter((u) => SEAT_KINDS.includes(u.kind));
const claimedBySeat = new Map(seatUnits.map((u) => [u.id, 0]));
const readyBySeat = new Map(seatUnits.map((u) => [u.id, 0]));
for (const q of snap.quests) {
  if (!claimedBySeat.has(q.assignee)) continue;
  if (q.status === 'claimed') claimedBySeat.set(q.assignee, claimedBySeat.get(q.assignee) + 1);
  if (q.status === 'READY' || q.status === 'ready') readyBySeat.set(q.assignee, readyBySeat.get(q.assignee) + 1);
}
const zeroAlive = seatUnits
  .filter((u) => u.alive !== 'stopped'
    && claimedBySeat.get(u.id) + readyBySeat.get(u.id) === 0)
  .map((u) => u.id)
  .sort();
if (zeroAlive.length === 0) throw new Error('bench broken: no alive zero-load seat for the no-reader probe');
const noReaderProbe = zeroAlive[zeroAlive.length - 1];
const workloads = seatUnits.map((u) => (u.id === noReaderProbe
  ? { seat: u.id, alive: u.alive }
  : {
    seat: u.id,
    alive: u.alive,
    open: { claimed: claimedBySeat.get(u.id), READY: readyBySeat.get(u.id) },
  }));

const quests = [];
for (let cycle = 0; cycle < CYCLES; cycle += 1) {
  for (const q of snap.quests) {
    quests.push({ id: q.id, stage: q.status, region: q.region, age_h: q.age_h });
  }
}

const result = suggestAssignments(quests, workloads);

// Independent oracle straight off the snapshot: eligible alive seats with a workload
// reader, ranked by (claimed+READY load, seat id code-unit order).
const expectedEligible = seatUnits
  .filter((u) => u.alive === 'working' || u.alive === 'waiting')
  .filter((u) => u.id !== noReaderProbe)
  .map((u) => ({
    seat: u.id,
    alive: u.alive,
    counts: { claimed: claimedBySeat.get(u.id), READY: readyBySeat.get(u.id) },
    load: claimedBySeat.get(u.id) + readyBySeat.get(u.id),
  }))
  .sort((a, b) => (a.load - b.load) || (a.seat < b.seat ? -1 : a.seat > b.seat ? 1 : 0));
const expectedWinner = expectedEligible[0] ?? null;
const expectedRunner = expectedEligible[1] ?? null;
const expectedTied = expectedEligible
  .filter((e) => e.load === expectedWinner.load)
  .map((e) => e.seat);
const expectedNoReader = 1;
const expectedIneligible = seatUnits.filter((u) => u.alive === 'stopped').length;
const expectedSeats = seatUnits.length;

if (result.seats_considered !== expectedSeats
  || result.eligible_seats !== expectedEligible.length
  || result.ineligible_seats !== expectedIneligible
  || result.no_reader_seats !== expectedNoReader
  || result.no_reader.length !== expectedNoReader
  || result.no_reader[0] !== noReaderProbe
  || result.suggestions_made !== quests.length
  || result.suggestions.length !== quests.length
  || result.seat !== expectedWinner.seat
  || result.suggestion.seat !== expectedWinner.seat
  || result.suggestion.runner_up === null
  || result.suggestion.runner_up.seat !== expectedRunner.seat
  || result.suggestion.reasons.winner_counts.claimed !== expectedWinner.counts.claimed
  || result.suggestion.reasons.winner_counts.READY !== expectedWinner.counts.READY
  || result.suggestion.reasons.runner_up_counts.claimed !== expectedRunner.counts.claimed
  || result.suggestion.reasons.runner_up_counts.READY !== expectedRunner.counts.READY
  || JSON.stringify(result.suggestion.reasons.tied_with_winner) !== JSON.stringify(expectedTied)
  || result.suggestion.reasons.no_reader.includes(result.seat)) {
  throw new Error(`bench broken: seats ${result.seats_considered}/${expectedSeats} eligible `
    + `${result.eligible_seats}/${expectedEligible.length} no-reader ${result.no_reader_seats}/${expectedNoReader} `
    + `winner ${result.seat}/${expectedWinner.seat} runner-up `
    + `${result.suggestion.runner_up && result.suggestion.runner_up.seat}/${expectedRunner.seat}`);
}
for (let i = 0; i < result.suggestions.length; i += 1) {
  const s = result.suggestions[i];
  const q = quests[i];
  if (s.seat !== expectedWinner.seat
    || s.reason !== 'least-open-claimed+READY'
    || s.quest.id !== q.id
    || s.quest.stage !== q.stage
    || s.quest.region !== q.region
    || s.quest.age_h !== q.age_h
    || s.winner.load !== expectedWinner.load
    || s.runner_up.load !== expectedRunner.load
    || s.reasons.no_reader_seats !== expectedNoReader) {
    throw new Error(`bench broken: suggestion ${i} disagrees with the independent oracle`);
  }
}

const start = performance.now();
let timedSuggestions = 0;
for (let rep = 0; rep < REPS; rep += 1) {
  const r = suggestAssignments(quests, workloads);
  timedSuggestions += r.suggestions_made;
}
const elapsedMs = performance.now() - start;
if (timedSuggestions !== REPS * quests.length) {
  throw new Error(`bench broken: timed ${timedSuggestions} suggestions, expected ${REPS * quests.length}`);
}

const round3 = (x) => Math.round(x * 1000) / 1000;
const perThousand = round3(elapsedMs / (timedSuggestions / 1000));
console.log(JSON.stringify({
  piece: 'seat-assigner',
  seats_considered: result.seats_considered,
  eligible_seats: result.eligible_seats,
  ineligible_seats: result.ineligible_seats,
  no_reader_seats: result.no_reader_seats,
  no_reader: result.no_reader,
  suggestions_made: result.suggestions_made,
  suggested_seat: result.seat,
  runner_up_seat: result.suggestion.runner_up === null ? null : result.suggestion.runner_up.seat,
  winner_counts: result.suggestion.reasons.winner_counts,
  runner_up_counts: result.suggestion.reasons.runner_up_counts,
  tied_with_winner: result.suggestion.reasons.tied_with_winner,
  tie_break_applied: result.suggestion.reasons.tie_break_applied,
  reps: REPS,
  timed_suggestions: timedSuggestions,
  ms: round3(elapsedMs),
  ms_per_1000_suggestions: perThousand,
  snapshot: {
    units: snap.units.length,
    jobs: snap.jobs.length,
    meters: snap.meters.length,
    machines: snap.machines.length,
    quests: snap.quests.length,
  },
}));
