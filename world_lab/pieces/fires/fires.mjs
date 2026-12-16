// The fire layer (row W-world-fires t_261215234659bd4732, 2026-12-16).
//
// Every fault of the world is a fire that burns where it is and grows with its age. The floor rule is the
// engine's own firesFrom (src/feed/contract.js: "a piece may show fires better, never find fewer"), so this
// piece never re-derives or shrinks the fire set: it calls firesFrom and adds, around each fire,
// - age: seconds since the update that first saw the fire (a fire that goes out and comes back is born new),
// - size: the size rule below, growing with the fire's age and its level,
// - owner: a "who is on it" link - a quest whose title names the fire, else the region the fire burns in.
//
// State is per fireState() instance and survives across update() calls, the way a live map keeps burning
// while it redraws: the world's deltas (src/feed/apply.js) move the snapshot, each new snapshot is one
// update, and a fire disappears from the list the moment its fault is gone.

import { REGIONS, firesFrom } from '../../src/feed/contract.js';

/** The base size of one burning fire by level: a RED fault burns four times an AMBER one. */
const SIZE_BASE = Object.freeze({ RED: 4, AMBER: 1 });

/** One age unit (seconds): one hour a fire stays unput-out; the size rule grows the base linearly in it (base * (1 + age / AGE_TAU_S)). */
const AGE_TAU_S = 3600;

/**
 * The size rule: base size by level, growing linearly with age. No cap of this piece's own: a fault nobody
 * fixes is allowed to look unbounded. A level that is not burning (GREEN, or nothing) has no size.
 * @param {'RED'|'AMBER'|string} level
 * @param {number} ageS seconds since the fire was first seen (negative ages clamp to 0)
 * @returns {number}
 */
export function sizeOf(level, ageS) {
  const base = SIZE_BASE[level] ?? 0;
  if (base <= 0) return 0;
  const age = Number.isFinite(ageS) && ageS > 0 ? ageS : 0;
  return base * (1 + age / AGE_TAU_S);
}

/**
 * The `at` of an update as epoch ms: an ISO time string, an epoch-ms number, else the snapshot's own cut
 * time (the live feed's snapshot and delta both carry `at`), else 0 when nothing names a time.
 * @param {string|number|undefined} at
 * @param {{at?: string}} [snapshot]
 * @returns {number}
 */
function atMs(at, snapshot) {
  if (typeof at === 'number' && Number.isFinite(at)) return at;
  if (typeof at === 'string' && at) {
    const t = Date.parse(at);
    if (!Number.isNaN(t)) return t;
  }
  if (snapshot && typeof snapshot.at === 'string') {
    const t = Date.parse(snapshot.at);
    if (!Number.isNaN(t)) return t;
  }
  return 0;
}

/**
 * A title or id as comparable word tokens: lowercased, every separator (underscore, hyphen, space, anything
 * non-alphanumeric) one word boundary, so "strength_gap" and a title that says "strength gap" or
 * "strength-gap" all name the same words.
 * @param {string} s
 * @returns {string}
 */
function words(s) {
  return String(s ?? '').toLowerCase().replace(/[^a-z0-9]+/g, ' ').trim();
}

/**
 * Does this title name this id? Case-insensitive, every separator spelling the same word boundary, and on
 * whole tokens: a title names an id only when the id's words appear together as words in the title, never as
 * a slice of a longer word.
 * @param {string} title
 * @param {string} id
 * @returns {boolean}
 */
function titleNames(title, id) {
  const w = words(id);
  return !!w && ` ${words(title)} `.includes(` ${w} `);
}

/**
 * The quest titles of one snapshot, each normalized once (not once per fire: a 100-quest board times 24
 * fires would re-normalize every title 24 times), with the claimed flag the owner link prefers.
 * @param {import('../../src/feed/contract.js').Quest[]} quests
 * @returns {{id: string, claimed: boolean, tokens: string}[]}
 */
function questIndex(quests) {
  const out = [];
  for (const q of quests) {
    if (!q || !q.id) continue;
    out.push({ id: q.id, claimed: q.status === 'claimed', tokens: ` ${words(q.title)} ` });
  }
  return out;
}

/**
 * The "who is on it" link for one fire: the id of a quest whose title names the fire (a claimed quest first,
 * then snapshot order - somebody is on that one), else the region the fire burns in. A blocked-quest fire is
 * its own link.
 * @param {import('../../src/feed/contract.js').Fire} fire
 * @param {{id: string, claimed: boolean, tokens: string}[]} index
 * @returns {string}
 */
function ownerOf(fire, index) {
  if (fire.source === 'quest') return fire.ref;
  const w = words(fire.ref);
  if (w) {
    const key = ` ${w} `;
    let first = null;
    for (const q of index) {
      if (!q.tokens.includes(key)) continue;
      if (q.claimed) return q.id;
      if (first === null) first = q.id;
    }
    if (first !== null) return first;
  }
  return fire.region;
}

/**
 * A fire state: one instance per burning world view (one live feed session). It keeps each fire's first-seen
 * time across updates and never mutates the snapshots it reads.
 * @returns {{
 *   update: (snapshot: import('../../src/feed/contract.js').Snapshot, at?: string|number) =>
 *     import('../../src/feed/contract.js').Fire[],
 *   totals: () => {region: string, fires: number, size: number}[],
 *   fires: () => import('../../src/feed/contract.js').Fire[],
 *   seen: () => Map<string, number>,
 * }}
 */
export function fireState() {
  /** @type {Map<string, number>} fire id -> epoch ms of the update that first saw it burning. */
  const firstSeen = new Map();
  let last = [];

  /**
   * One update of the world: derive the fires of `snapshot` (the reference rule, never fewer), age each one
   * against the update that first saw it, and return them. A fire absent from a previous update is forgotten,
   * so its next burning starts a new age ("resets when a fire goes out and comes back").
   * @param {import('../../src/feed/contract.js').Snapshot} snapshot
   * @param {string|number} [at] when this world was read (ISO time or epoch ms)
   * @returns {{id: string, region: string, level: 'RED'|'AMBER', age_s: number, size: number, owner: string}[]}
   */
  function update(snapshot, at) {
    const now = atMs(at, snapshot);
    const quests = Array.isArray(snapshot?.quests) ? snapshot.quests : [];
    const index = questIndex(quests);
    const burning = new Set();
    const out = [];
    for (const f of firesFrom(snapshot)) {
      burning.add(f.id);
      if (!firstSeen.has(f.id)) firstSeen.set(f.id, now);
      const ageS = Math.max(0, (now - firstSeen.get(f.id)) / 1000);
      out.push({
        id: f.id,
        region: f.region,
        level: f.level,
        age_s: ageS,
        size: sizeOf(f.level, ageS),
        owner: ownerOf(f, index),
      });
    }
    for (const id of [...firstSeen.keys()]) {
      if (!burning.has(id)) firstSeen.delete(id);
    }
    last = out;
    return out;
  }

  /**
   * The per-region totals of the last update, every region in the contract's order: `fires` counts the
   * region's fires and `size` sums them, so a total is exactly its fires (a region with no fire is zero).
   * @returns {{region: string, fires: number, size: number}[]}
   */
  function totals() {
    return REGIONS.map((r) => {
      const own = last.filter((f) => f.region === r.id);
      return { region: r.id, fires: own.length, size: own.reduce((a, f) => a + f.size, 0) };
    });
  }

  return { update, totals, fires: () => last, seen: () => new Map(firstSeen) };
}