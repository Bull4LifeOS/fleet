// Bench for piece seat-card: one JSON line {"piece": "seat-card", ...}.
//
// Measures the ms to build every seat's detail card from the SNAPSHOT SIZE (the real world: 77
// units, cut 2026-12-15). The guards refuse to print a rate for a build whose cards disagree
// with a plain re-count over the same snapshot: field counts per card, the no-reader-yet total
// recounted entry by entry, an unknown-id empty-card probe, and a byte-identical snapshot.
//
// Run: node pieces/seat-card/bench.mjs   (from world_lab/)
import { readFileSync } from 'node:fs';
import { performance } from 'node:perf_hooks';
import { CARD_FIELDS, NO_READER_YET, NO_READER_YET_FIELDS, seatCard, seatCards } from './seat-card.mjs';

const snap = JSON.parse(readFileSync(new URL('../../data/snapshot/world.json', import.meta.url), 'utf8'));
const REPS = 200;
const before = JSON.stringify(snap);

// Guards: the cards must equal a plain recount over the snapshot before any rate means anything.
const cards = seatCards(snap, snap.at);
if (cards.length !== snap.units.length) {
  throw new Error(`bench broken: carded ${cards.length} of ${snap.units.length} units`);
}
let unreadTotal = 0;
for (const card of cards) {
  if (card.found !== true) throw new Error(`bench broken: ${card.id} card is not found`);
  if (Object.keys(card.fields).length !== CARD_FIELDS.length) {
    throw new Error(`bench broken: ${card.id} card has ${Object.keys(card.fields).length} fields, expected ${CARD_FIELDS.length}`);
  }
  if (card.sources.units.name !== snap.sources.units.name || card.sources.units.at !== snap.sources.units.at) {
    throw new Error(`bench broken: ${card.id} card units source disagrees with the snapshot`);
  }
  const unreadHere = Object.values(card.fields).filter((e) => e.value === NO_READER_YET).length;
  if (unreadHere !== NO_READER_YET_FIELDS.length) {
    throw new Error(`bench broken: ${card.id} card has ${unreadHere} no-reader-yet fields, expected ${NO_READER_YET_FIELDS.length}`);
  }
  unreadTotal += unreadHere;
}
const expectedUnread = NO_READER_YET_FIELDS.length * snap.units.length;
if (unreadTotal !== expectedUnread) {
  throw new Error(`bench broken: no-reader-yet total ${unreadTotal} != ${NO_READER_YET_FIELDS.length} x ${snap.units.length}`);
}
const probe = seatCard(snap, 'no-such-unit-bench-probe', snap.at);
if (probe.found !== false || probe.fields.alive.value !== null || probe.fields.quest.value.length !== 0) {
  throw new Error('bench broken: unknown-id probe did not return the explicit empty card');
}
if (JSON.stringify(snap) !== before) throw new Error('bench broken: carding mutated the snapshot');

const start = performance.now();
let seen = 0;
for (let i = 0; i < REPS; i += 1) {
  seen += seatCards(snap, snap.at).length;
}
const ms = performance.now() - start;
if (seen !== REPS * snap.units.length) throw new Error('bench broken: timed loop carded the wrong count');

const round4 = (x) => Math.round(x * 10000) / 10000;
const msAll = round4(ms / REPS);
console.log(JSON.stringify({
  piece: 'seat-card',
  units_carded: cards.length,
  fields_per_card: CARD_FIELDS.length,
  no_reader_yet_per_card: NO_READER_YET_FIELDS.length,
  no_reader_yet_total: unreadTotal,
  reps: REPS,
  ms_to_build_all_cards: msAll,
  ms_per_card: round4(msAll / cards.length),
}));
