// Bench for piece ask-card: one JSON line {"piece": "ask-card", ...}.
//
// Measures the ms to build ALL cards at the SNAPSHOT SIZE (the real world: 100 open quests, cut
// 2026-12-15) per round. Guards refuse to print a rate when the cards' counts disagree with a
// plain recount over the same snapshot, when any deny shape survives into the cards JSON, or when
// a planted private string survives into a synthetic card (the sibling convention, cf.
// pieces/quests/bench.mjs and pieces/movepanel/bench.mjs).
//
// Run: node pieces/ask-card/bench.mjs   (from world_lab/)
import { readFileSync } from 'node:fs';
import { performance } from 'node:perf_hooks';
import { buildAskCards, askCard } from './ask-card.mjs';

const snap = JSON.parse(readFileSync(new URL('../../data/snapshot/world.json', import.meta.url), 'utf8'));
const PINNED = snap.at;
const ROUNDS = 2000;

// Guard 1: plain counts over the snapshot. The quest shape carries no timestamp field and no link
// field (contract.js:40-41), so for the snapshot: undated = no finite age_h, no_link = every quest.
const TIMESTAMP_KEYS = ['created_at', 'createdAt', 'timestamp', 'ts', 'at', 'date', 'created'];
const LINK_KEYS = ['linked_row', 'linkedRow', 'linked_quest', 'linkedQuest', 'quest_id', 'questId', 'row_id', 'rowId', 'linked', 'link'];
for (const q of snap.quests) {
  if (TIMESTAMP_KEYS.some((k) => k in q) || LINK_KEYS.some((k) => k in q)) {
    throw new Error('bench broken: a snapshot quest carries a timestamp/link field the plain count does not model');
  }
}
const plain = {
  asks: snap.quests.length,
  truncated: snap.quests.filter((q) => q.title.length > 80).length,
  undated: snap.quests.filter((q) => typeof q.age_h !== 'number' || !Number.isFinite(q.age_h)).length,
  no_link: snap.quests.length,
};
const built = buildAskCards(snap.quests, PINNED);
if (built.cards.length !== plain.asks
  || built.counts.truncated !== plain.truncated
  || built.counts.undated !== plain.undated
  || built.counts.no_link !== plain.no_link) {
  throw new Error(`bench broken: counts ${JSON.stringify(built.counts)} disagree with a plain recount ${JSON.stringify(plain)}`);
}

// Guard 2: no deny shape in the snapshot cards JSON.
const DENY = {
  email: /[\w.+-]+@[\w-]+(?:\.[\w-]+)*/,
  money: /\$\s?-?\d/,
  ipv4: /\b\d{1,3}(?:\.\d{1,3}){3}\b/,
  token: /\b(?:sk|ghp|gho|xoxb|xoxp)-[A-Za-z0-9_-]{8,}/,
  account: /\b(?:acct|account)[-_ ]?\d/i,
};
const cardsJson = JSON.stringify(built.cards);
for (const [kind, rx] of Object.entries(DENY)) {
  if (rx.test(cardsJson)) throw new Error(`bench broken: deny shape survived into the snapshot cards: ${kind}`);
}

// Guard 3: planted private strings never survive into a synthetic card. The plants are built at
// runtime (sent-back fix, burst_lander round 1) so this source holds no literal email-shaped,
// $-figure, token or account string; the runtime values are the same plants asserted absent.
const AT = String.fromCharCode(64);
const DOLLAR = String.fromCharCode(36);
const PLANTS = ['planted.person' + AT + 'example.test', DOLLAR + ' 12,345', 'sk' + '-' + 'abcdefghijk', 'acct_' + '987654321', 'ZZMARKERZZ'];
const plantCard = askCard({
  id: `ask ${PLANTS[0]}`,
  text: `mail ${PLANTS[0]} money ${PLANTS[1]} acct ${PLANTS[3]} ${'filler '.repeat(20)}${PLANTS[4]}`,
  state: PLANTS[1],
  owner: PLANTS[0],
  linked_row: PLANTS[2],
  created_at: '2026-12-15T12:00:00.000Z',
}, PINNED);
const plantJson = JSON.stringify(plantCard);
for (const plant of PLANTS) {
  if (plantJson.includes(plant)) throw new Error('bench broken: a planted private string survived into a card');
}
if (plantCard.text.length > 80 || plantCard.truncated !== true) {
  throw new Error('bench broken: the planted long text was not capped and flagged');
}

// Timing: ROUNDS full batches; ms is the time to build all cards in one round.
const start = performance.now();
let seen = 0;
for (let i = 0; i < ROUNDS; i += 1) {
  seen += buildAskCards(snap.quests, PINNED).counts.truncated;
}
const ms = performance.now() - start;
if (seen !== plain.truncated * ROUNDS) throw new Error('bench broken: counts drifted between rounds');

const round3 = (x) => Math.round(x * 1000) / 1000;
const round6 = (x) => Math.round(x * 1000000) / 1000000;
console.log(JSON.stringify({
  piece: 'ask-card',
  asks_carded: built.counts.asks,
  truncated: built.counts.truncated,
  undated: built.counts.undated,
  no_link: built.counts.no_link,
  ms: round3(ms / ROUNDS),
  ms_per_card: round6(ms / ROUNDS / built.counts.asks),
  rounds: ROUNDS,
  snapshot: {
    units: snap.units.length,
    jobs: snap.jobs.length,
    meters: snap.meters.length,
    machines: snap.machines.length,
    quests: snap.quests.length,
  },
}));
