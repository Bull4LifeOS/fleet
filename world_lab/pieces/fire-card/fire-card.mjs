// The fire detail card (row W-world-g19, 2026-12-16): one fire expanded.
//
// A fire on the map is a line — `{id, region, level, age_s, size, owner}` from the landed fires piece. This
// card expands that one fire for a reader who wants the whole story of it:
// - source: where the fire comes from (the contract fire's `source`/`ref`/`why`, `src/feed/contract.js:49`),
//   joined back to the snapshot record it names (meter/unit/machine/quest), with the provenance the world
//   rule demands — every number names its source and its age (`world_lab/README.md:9`);
// - age: seconds at a pinned read time, and the size class by age (`<1h`, `<6h`, `<24h`, `older`);
// - owner-or-none: who is on it — a claimed board row whose title names the fire's ref (the fires piece's
//   ownerOf rule, `pieces/fires/fires.mjs:103-117`), else none. The region is never an owner: it is not a
//   who. A naming row that nobody has claimed still shows as `row`, with owner null beside it;
// - history: the fire's journal events (`opened`/`resized`/`cleared`) in seq order, read from a journal the
//   caller hands in, in the replay piece's delta dialect (`pieces/replay/replay.js`): direct entries
//   `{seq, at, type, fireId}` or replay deltas `{seq, at, ops}` whose `fires` op carries the event type.
//   A fire with no journal events shows `no reader yet` — never an invented timeline. A `cleared` event ends
//   the card cleared at its final age; a later `opened` starts a new generation.
//
// The piece reads the world through the landed shapes and edits nothing of theirs: `firesFrom` for the fire
// set (never fewer), one `fireState` update per `buildFireCards` for age/owner wording, `snapshot.sources`
// for provenance. It adds no cap, limit or rule of its own: the size-class edges are the row's, the owner
// rule is the fires piece's, the journal dialect is the replay piece's.

import { firesFrom } from '../../src/feed/contract.js';
import { fireState } from '../fires/fires.mjs';

/** One hour in ms: the first size-class edge. */
const HOUR_MS = 3_600_000;
/** The size-class edges in ms (1h, 6h, 24h): an age below an edge takes that edge's class. */
const SIZE_EDGES_MS = Object.freeze([HOUR_MS, 6 * HOUR_MS, 24 * HOUR_MS]);
/** The size-class labels, oldest last: `<1h`, `<6h`, `<24h`, then `older`. */
const SIZE_LABELS = Object.freeze(['<1h', '<6h', '<24h', 'older']);

/** The journal event types a fire history may carry (`reopened` reads as a new `opened`). */
const EVENT_TYPES = new Set(['opened', 'resized', 'cleared', 'reopened']);

/** Contract fire kind -> snapshot collection the kind's record lives in (the HUD piece's mapping). */
const COLLECTION_BY_KIND = Object.freeze({ meter: 'meters', unit: 'units', machine: 'machines', quest: 'quests' });

/**
 * A time in any caller form (epoch ms, a Date, an ISO string) as epoch ms, or null when it names no time.
 * Null is the honest answer for an empty source `at` (the jobs feed in the real snapshot): the caller
 * reports the age as unknown instead of guessing one.
 * @param {unknown} value
 * @returns {number|null}
 */
function timeMs(value) {
  const ms = typeof value === 'number' ? value
    : value instanceof Date ? value.getTime()
    : typeof value === 'string' && value ? Date.parse(value)
    : Number.NaN;
  return Number.isFinite(ms) ? ms : null;
}

/**
 * An age in ms, never negative: a birth after the read time (clock skew, a journal from the future) reads
 * as age zero, the same clamp the fires piece applies to `age_s` (`sizeOf` input, fires.mjs:32).
 * @param {number} ms
 * @returns {number}
 */
function clampAgeMs(ms) {
  return ms > 0 ? ms : 0;
}

/**
 * The size class of an age: `<1h` below one hour, `<6h` below six, `<24h` below twenty-four, else `older`.
 * The edges themselves belong to the older class (exactly 1h is `<6h`, exactly 24h is `older`). An unknown
 * age (null, undefined, NaN) has no class — `null`, never an invented one; a negative age clamps to zero.
 * @param {number|null|undefined} ageMs age in milliseconds
 * @returns {string|null} `<1h` | `<6h` | `<24h` | `older` | null
 */
export function sizeClassForAge(ageMs) {
  if (typeof ageMs !== 'number' || !Number.isFinite(ageMs)) return null;
  const age = clampAgeMs(ageMs);
  for (let i = 0; i < SIZE_EDGES_MS.length; i += 1) {
    if (age < SIZE_EDGES_MS[i]) return SIZE_LABELS[i];
  }
  return SIZE_LABELS[SIZE_LABELS.length - 1];
}

/**
 * One normalized journal event `{seq, at, atMs, type, fireId, level?, size?}` or the refusal when the entry
 * names no seq/time/type/fire: a journal that cannot be read exactly is refused loudly, the replay store's
 * stance (`replay.js:18-32`), instead of being guessed into a timeline.
 * @param {{seq: unknown, at: unknown, type: unknown, fireId: unknown, level?: unknown, size?: unknown}} raw
 * @param {string} where where the entry sat, for the refusal message
 * @returns {{seq: number, at: string, atMs: number, type: string, fireId: string, level?: *, size?: *}}
 */
function journalEvent(raw, where) {
  const { seq, at, type, fireId } = raw;
  const atMs = timeMs(at);
  if (!Number.isInteger(seq) || seq < 0) {
    throw new TypeError(`journal entry ${where}: seq is not a non-negative integer (${seq})`);
  }
  if (atMs === null) throw new TypeError(`journal entry ${where}: at is not a time (${at})`);
  if (typeof type !== 'string' || !EVENT_TYPES.has(type)) {
    throw new TypeError(`journal entry ${where}: type is not opened/resized/cleared (${type})`);
  }
  if (typeof fireId !== 'string' || !fireId) {
    throw new TypeError(`journal entry ${where}: no fire id`);
  }
  const event = { seq, at: new Date(atMs).toISOString(), atMs, type, fireId };
  // Extras are kept only in their card shapes (a string level, a finite numeric size): a caller object
  // handed in as an extra must never ride into the frozen history and freeze the caller's own object.
  if (typeof raw.level === 'string') event.level = raw.level;
  if (typeof raw.size === 'number' && Number.isFinite(raw.size)) event.size = raw.size;
  return Object.freeze(event);
}

/**
 * A journal as a flat event list in seq order. Two dialects, both the replay piece's language: direct fire
 * entries `{seq, at, type|event, fireId|fire_id|fire|id}` and replay deltas `{seq, at, ops}` whose
 * `fires`-collection op carries `{type}` (and optionally level/size) in its value against the op's id —
 * non-fire ops of a delta are other collections' business and are skipped. Ties keep the input order.
 * The input array is never mutated. A missing journal (null/undefined) reads as no events; anything else
 * malformed throws (see `journalEvent`).
 * @param {Array<object>|null|undefined} journal
 * @returns {ReadonlyArray<{seq: number, at: string, atMs: number, type: string, fireId: string}>}
 */
export function normalizeJournal(journal) {
  if (journal === null || journal === undefined) return Object.freeze([]);
  if (!Array.isArray(journal)) throw new TypeError('a journal is an array of entries or replay deltas');
  const out = [];
  journal.forEach((item, index) => {
    const where = `#${index}`;
    if (item && Array.isArray(item.ops)) {
      // The delta itself must read as a replay delta (seq/time) even when none of its ops are fires:
      // a journal of unreadable deltas is refused whole, not half-read.
      if (!Number.isInteger(item.seq) || item.seq < 0) {
        throw new TypeError(`journal entry ${where}: seq is not a non-negative integer (${item.seq})`);
      }
      if (timeMs(item.at) === null) throw new TypeError(`journal entry ${where}: at is not a time (${item.at})`);
      item.ops.forEach((op, opIndex) => {
        if (!op || op.coll !== 'fires') return;
        const value = op.value ?? {};
        out.push(journalEvent({
          seq: item.seq,
          at: item.at,
          type: value.type ?? value.event,
          fireId: value.fireId ?? value.fire_id ?? op.id,
          level: value.level,
          size: value.size,
        }, `${where} op ${opIndex}`));
      });
      return;
    }
    out.push(journalEvent({
      seq: item?.seq,
      at: item?.at ?? item?.atMs ?? item?.time,
      type: item?.type ?? item?.event,
      fireId: item?.fireId ?? item?.fire_id ?? item?.fire ?? item?.id,
      level: item?.level,
      size: item?.size,
    }, where));
  });
  const decorated = out.map((event, i) => ({ event, i }));
  decorated.sort((a, b) => (a.event.seq - b.event.seq) || (a.event.atMs - b.event.atMs) || (a.i - b.i));
  return Object.freeze(decorated.map((d) => d.event));
}

/**
 * Exactly the journal events of one fire, in seq order — other fires' events never leak in, because the
 * filter is on the normalized fire id and nothing else.
 * @param {Array<object>|null|undefined} journal a journal in either dialect (see `normalizeJournal`)
 * @param {string} fireId the fire's contract id, e.g. `meter:strength_gap`
 * @returns {ReadonlyArray<object>} the fire's events, seq order
 */
export function eventsForFire(journal, fireId) {
  if (typeof fireId !== 'string' || !fireId) throw new TypeError(`no fire id (${fireId})`);
  return Object.freeze(normalizeJournal(journal).filter((e) => e.fireId === fireId));
}

/**
 * The generations inside one fire's event list: an `opened`/`reopened` opens a new generation (closing any
 * before it), a `resized` belongs to the open generation (starting an implicit one when none is open or the
 * last was cleared), a `cleared` closes its generation. The card reports the last generation; the summaries
 * keep every generation's span so a reopen is visible beside the life it followed.
 * @param {ReadonlyArray<object>} events one fire's events, seq order
 * @returns {{opened: object|null, cleared: object|null, events: object[]}[]}
 */
function generationsOf(events) {
  const gens = [];
  for (const event of events) {
    const last = gens[gens.length - 1];
    if (event.type === 'opened' || event.type === 'reopened') {
      gens.push({ opened: event, cleared: null, events: [event] });
    } else if (event.type === 'cleared') {
      if (!last || last.cleared) gens.push({ opened: null, cleared: event, events: [event] });
      else { last.cleared = event; last.events.push(event); }
    } else { // resized
      if (!last || last.cleared) gens.push({ opened: null, cleared: null, events: [event] });
      else last.events.push(event);
    }
  }
  return gens;
}

/**
 * A title or id as comparable word tokens — the fires piece's rule word for word (`fires.mjs:63-65`):
 * lowercased, every separator one word boundary, so `strength_gap`, "strength gap" and "strength-gap"
 * name the same words.
 * @param {string} s
 * @returns {string}
 */
function words(s) {
  return String(s ?? '').toLowerCase().replace(/[^a-z0-9]+/g, ' ').trim();
}

/**
 * The provenance of one collection at the read time: the source name and read time the snapshot carries
 * (`snapshot.sources[collection]`), plus that source's age in ms at the read time. A source with no read
 * time (empty/absent `at`) ages to null — reported unknown, never as fresh.
 * @param {object|null} snapshot
 * @param {string|null} collection
 * @param {number|null} readMs the pinned read time in epoch ms
 * @returns {{name: string|null, at: string|null, age_ms: number|null}}
 */
function provenanceOf(snapshot, collection, readMs) {
  const source = collection ? snapshot?.sources?.[collection] : null;
  const atMs = timeMs(source?.at);
  return {
    name: typeof source?.name === 'string' && source.name ? source.name : null,
    at: typeof source?.at === 'string' && source.at ? source.at : null,
    age_ms: atMs !== null && readMs !== null ? clampAgeMs(readMs - atMs) : null,
  };
}

/**
 * The snapshot record a fire's source names, summarized to the fields the card shows: a meter its
 * value/level/target, a unit its alive state (and kind, under `unit_kind` so it cannot be mistaken for the
 * fire kind), a machine its state, a quest its title/status. Anything else — or no such record — is null:
 * the card never invents a record for a source the snapshot does not carry.
 * @param {string|null} kind contract fire kind
 * @param {object|null} record the joined snapshot record
 * @returns {object|null}
 */
function recordSummary(kind, record) {
  if (!record) return null;
  switch (kind) {
    case 'meter': return { value: record.value ?? null, level: record.level ?? null, target: record.target ?? null };
    case 'unit': return { alive: record.alive ?? null, unit_kind: record.kind ?? null };
    case 'machine': return { state: record.state ?? null };
    case 'quest': return { title: record.title ?? null, status: record.status ?? null };
    default: return null;
  }
}

/**
 * Why the fire burns, in the contract's words: the fire's own `why` when it carries one, else the record's
 * (`firesFrom`'s derivations, `contract.js:105-116` — a stopped unit's why is `stopped`, a quest fire's is
 * its title).
 * @param {string|null} kind
 * @param {string|null|undefined} fireWhy
 * @param {object|null} record
 * @returns {string|null}
 */
function whyOf(kind, fireWhy, record) {
  if (typeof fireWhy === 'string' && fireWhy) return fireWhy;
  if (!record) return null;
  if (kind === 'meter') return record.why ?? null;
  if (kind === 'unit') return record.alive ?? null;
  if (kind === 'machine') return record.why || record.state || null;
  if (kind === 'quest') return record.title ?? null;
  return null;
}

/**
 * The level a bare fire id takes from its record when the caller handed in no fire object: a meter's own
 * level, AMBER for a stopped unit / not-ok machine / blocked quest (the `firesFrom` rule), else null.
 * @param {string|null} kind
 * @param {object|null} record
 * @returns {string|null}
 */
function recordLevel(kind, record) {
  if (!record) return null;
  if (kind === 'meter') return record.level ?? null;
  if (kind === 'unit') return record.alive === 'stopped' ? 'AMBER' : null;
  if (kind === 'machine') return record.state && !/^(ok|up|green|fresh)$/i.test(record.state) ? 'AMBER' : null;
  if (kind === 'quest') return record.status === 'blocked' ? 'AMBER' : null;
  return null;
}

/**
 * The quest titles of one snapshot, each normalized once (not once per fire: `buildFireCards` cards every
 * fire against the same 100-row board, and re-normalizing every title per fire was the first version's
 * measured bench cost — the fires piece hit the same wall and indexed, `fires.mjs:80-93`).
 * @param {object[]} quests
 * @returns {{quest: object, tokens: string}[]}
 */
function questIndex(quests) {
  const out = [];
  for (const q of quests) {
    if (!q || !q.id) continue;
    out.push({ quest: q, tokens: ` ${words(q.title)} ` });
  }
  return out;
}

/**
 * The board row that names a fire: its own row for a quest fire, else the quest whose title token-names
 * the fire's ref — a claimed row first, then snapshot order, the fires piece's ownerOf rule
 * (`fires.mjs:103-117`) — or the row the enriched fire's `owner` already linked when that id is a real
 * quest of this snapshot. Null when no row names it. `index` is the once-per-build title index from
 * `questIndex` when the caller has one; without it the titles are normalized for this one search.
 * `trustEnriched` is for `buildFireCards`, where the enriched list is the fires piece's own update output:
 * its owner link already ran this exact search (`ownerOf`, fires.mjs:103-117), so a non-quest owner (the
 * region fallback) means the search found no naming row — re-searching would only re-pay its cost.
 * @param {object|null} snapshot
 * @param {string|null} kind
 * @param {string} ref the fire's bare record id
 * @param {string|null|undefined} enrichedOwner the fires piece's owner wording, when the caller has it
 * @param {{quest: object, tokens: string}[]|null} [index]
 * @param {boolean} [trustEnriched]
 * @returns {object|null} the quest record
 */
function namingQuest(snapshot, kind, ref, enrichedOwner, index = null, trustEnriched = false) {
  const quests = Array.isArray(snapshot?.quests) ? snapshot.quests : [];
  if (kind === 'quest') return quests.find((q) => q.id === ref) ?? null;
  if (typeof enrichedOwner === 'string' && enrichedOwner) {
    const linked = quests.find((q) => q.id === enrichedOwner);
    if (linked) return linked;
    if (trustEnriched) return null;
  }
  const w = words(ref);
  if (!w) return null;
  const key = ` ${w} `;
  let first = null;
  for (const { quest, tokens } of index ?? questIndex(quests)) {
    if (!tokens.includes(key)) continue;
    if (quest.status === 'claimed') return quest;
    if (first === null) first = quest;
  }
  return first;
}

/**
 * One naming row as the card shows it, with the quests collection's provenance and its age at the read
 * time. `assignee` is null for a row nobody holds — the row exists, the person does not (yet).
 * @param {object|null} quest
 * @param {object|null} snapshot
 * @param {number|null} readMs
 * @returns {object|null}
 */
function questSummary(quest, snapshot, readMs) {
  if (!quest) return null;
  return {
    quest_id: quest.id,
    assignee: typeof quest.assignee === 'string' && quest.assignee ? quest.assignee : null,
    title: quest.title ?? null,
    status: quest.status ?? null,
    ...provenanceOf(snapshot, 'quests', readMs),
  };
}

/**
 * The fire's kind and ref from whatever the caller handed in: a contract fire carries both; an enriched
 * fire (`{id, region, level, age_s, size, owner}`, `fires.mjs:153-160`) dropped them, so they are read off
 * the id's prefix — the firefx piece's precedent (`kindOf`, `pieces/firefx/firefx.mjs:69-89`). A prefix that
 * is no contract kind reads as kind null: the card reports the source as unknown rather than guessing.
 * @param {object|string} fire a contract fire, an enriched fire, or a bare fire id
 * @returns {{id: string, kind: string|null, ref: string, raw: object}}
 */
function fireParts(fire) {
  const raw = typeof fire === 'string' ? { id: fire } : fire;
  if (!raw || typeof raw !== 'object' || typeof raw.id !== 'string' || !raw.id) {
    throw new TypeError(`a fire needs an id (${JSON.stringify(fire)})`);
  }
  const colon = raw.id.indexOf(':');
  const prefix = colon > 0 ? raw.id.slice(0, colon) : null;
  const suffix = colon > 0 ? raw.id.slice(colon + 1) : raw.id;
  const kindCandidate = raw.source ?? prefix;
  const kind = Object.hasOwn(COLLECTION_BY_KIND, kindCandidate) ? kindCandidate : null;
  const ref = typeof raw.ref === 'string' && raw.ref ? raw.ref : suffix;
  return { id: raw.id, kind, ref, raw };
}

/**
 * The pinned read time in epoch ms: the caller's `at`/`readAt`/`now` when given (an unparseable explicit
 * time refuses — a card aged against a guessed time would lie), else the snapshot's own `at`, else null
 * (ages that need a read time then report unknown).
 * @param {object} options
 * @param {object|null} snapshot
 * @returns {number|null}
 */
function readMsOf(options, snapshot) {
  const explicit = options.at ?? options.readAt ?? options.now;
  if (explicit !== undefined && explicit !== null) {
    const ms = timeMs(explicit);
    if (ms === null) throw new TypeError(`read time is not a time (${explicit})`);
    return ms;
  }
  return timeMs(snapshot?.at);
}

/**
 * The first-seen time a caller carries in: a `seenAtMs` epoch number, or a `seen` Map from a fireState
 * (`fireState().seen()`, fireId -> epoch ms). Null when neither names this fire.
 * @param {object} options
 * @param {string} fireId
 * @returns {number|null}
 */
function seenMsOf(options, fireId) {
  if (typeof options.seenAtMs === 'number' && Number.isFinite(options.seenAtMs)) return options.seenAtMs;
  if (options.seen && typeof options.seen.get === 'function') {
    const ms = options.seen.get(fireId);
    return typeof ms === 'number' && Number.isFinite(ms) ? ms : null;
  }
  return null;
}

/**
 * Freeze a card deeply: the card is a reading, and a later mutation of it (or of a nested block) must not
 * rewrite what was read — the same stance as the drilldown piece's frozen detail.
 * @param {*} value
 * @returns {*} the same value, frozen
 */
function freezeDeep(value) {
  if (value && (Array.isArray(value) || typeof value === 'object')) {
    for (const v of Object.values(value)) freezeDeep(v);
    Object.freeze(value);
  }
  return value;
}

/**
 * The card itself, from already-resolved parts (the one place the rules live; `buildFireCard` and
 * `buildFireCards` are its two doors). Age basis precedence: the journal's opened event (final age at the
 * clear when cleared), then fireState first-seen, then an enriched fire's `age_s`, else unknown — each
 * basis named on the card so a reader can tell a dated birth from a first-sighting.
 * @param {{parts: object, snapshot: object|null, events: ReadonlyArray<object>, readMs: number|null,
 *   seenMs: number|null, trustEnriched?: boolean, recordsByCollection?: Map<string, Map<string, object>>|null}} ctx
 * @returns {object} the frozen card
 */
function cardFrom({ parts, snapshot, events, readMs, seenMs, trustEnriched = false, recordsByCollection = null }) {
  const { id, kind, ref, raw } = parts;
  const collection = kind ? COLLECTION_BY_KIND[kind] : null;
  const byId = collection ? recordsByCollection?.get(collection) : undefined;
  // A null hole in the collection (a record the caller's snapshot no longer carries) is skipped, not
  // crashed on — the same guard the by-id index build below applies, so both doors read the same record.
  const record = byId
    ? byId.get(ref) ?? null
    : (collection && Array.isArray(snapshot?.[collection]) ? snapshot[collection] : []).find((r) => r && r.id === ref) ?? null;
  const gens = generationsOf(events);
  const last = gens[gens.length - 1] ?? null;

  const enrichedAgeS = typeof raw.age_s === 'number' && Number.isFinite(raw.age_s) ? clampAgeMs(raw.age_s * 1000) : null;
  let ageMs = null;
  let basis = 'unknown';
  let openedAt = last?.opened ? last.opened.at : null;
  // The age field's own provenance (`card.provenance.age`): where the age was read from and when that
  // reading sits. A cleared generation with no recorded opening has no derivable final age — unknown,
  // never the fallback ages of a still-burning reading dressed as a final one.
  let ageProvName = null;
  let ageProvAt = null;
  let ageProvAgeMs = null;
  if (last?.opened && last.cleared) {
    ageMs = clampAgeMs(last.cleared.atMs - last.opened.atMs);
    basis = 'journal';
    ageProvName = 'journal';
    ageProvAt = last.opened.at;
    ageProvAgeMs = ageMs;
  } else if (last?.cleared) {
    ageProvName = 'journal';
    ageProvAt = last.cleared.at;
  } else if (last?.opened && readMs !== null) {
    ageMs = clampAgeMs(readMs - last.opened.atMs);
    basis = 'journal';
    ageProvName = 'journal';
    ageProvAt = last.opened.at;
    ageProvAgeMs = ageMs;
  } else if (seenMs !== null && readMs !== null) {
    ageMs = clampAgeMs(readMs - seenMs);
    basis = 'seen';
    openedAt = new Date(seenMs).toISOString();
    ageProvName = 'fire-state first-seen';
    ageProvAt = openedAt;
    ageProvAgeMs = ageMs;
  } else if (enrichedAgeS !== null) {
    ageMs = enrichedAgeS;
    basis = 'fire-state';
    // The enriched shape carries no update time, so the reading's `at`/age honestly read null.
    ageProvName = 'fire-state age_s';
  } else if (last?.opened) {
    ageProvName = 'journal';
    ageProvAt = last.opened.at;
  }

  const naming = namingQuest(snapshot, kind, ref, raw.owner, null, trustEnriched);
  const row = questSummary(naming, snapshot, readMs);
  // Owner = somebody is on it: the naming row is `claimed` (the fires piece's claimed flag,
  // `status === 'claimed'` — todo rows may carry an assignee string and are still unclaimed, measured
  // on the real snapshot 2026-12-16). A quest fire is its own row, so its assignee is who is on it
  // whatever the blocked row's status label says.
  const hasAssignee = naming !== null && typeof naming.assignee === 'string' && naming.assignee !== '';
  const claimed = naming !== null && (kind === 'quest' ? hasAssignee : naming.status === 'claimed');
  const readAt = readMs !== null ? new Date(readMs).toISOString() : null;
  const sourceProv = provenanceOf(snapshot, collection, readMs);
  const ownerProv = row
    ? { name: row.name, at: row.at, age_ms: row.age_ms }
    : provenanceOf(snapshot, 'quests', readMs);

  return freezeDeep({
    id,
    region: raw.region ?? record?.region ?? null,
    level: raw.level ?? recordLevel(kind, record),
    status: last?.cleared ? 'cleared' : 'active',
    generation: gens.length || 1,
    generations: gens.map((g, i) => ({
      generation: i + 1,
      opened_at: g.opened ? g.opened.at : null,
      cleared_at: g.cleared ? g.cleared.at : null,
      status: g.cleared ? 'cleared' : (i === gens.length - 1 ? 'active' : 'superseded'),
      events: g.events.length,
    })),
    source: {
      kind,
      ref,
      collection,
      why: whyOf(kind, raw.why, record),
      record: recordSummary(kind, record),
      ...sourceProv,
    },
    age: {
      age_ms: ageMs,
      age_s: ageMs !== null ? ageMs / 1000 : null,
      basis,
      opened_at: openedAt,
      read_at: readAt,
    },
    size_class: sizeClassForAge(ageMs),
    owner: claimed ? row : null,
    row,
    // Every headline field's provenance in one place (`world_lab/README.md:9`): the source it was read
    // from, the time of that reading, and that reading's age at the pinned read time. `size_class`
    // derives from `age`, so its provenance is the age's; `owner`'s is the naming row's quests reading
    // (or, when no row names the fire, the quests source's — the freshness of the none verdict).
    provenance: {
      source: { name: sourceProv.name, at: sourceProv.at, age_ms: sourceProv.age_ms },
      age: { name: ageProvName, at: ageProvAt, age_ms: ageProvAgeMs },
      size_class: { name: 'age', at: readAt, age_ms: ageMs },
      owner: { name: ownerProv.name, at: ownerProv.at, age_ms: ownerProv.age_ms },
    },
    history: {
      status: events.length ? 'ok' : 'no reader yet',
      events: [...events],
      count: events.length,
    },
    cleared_at: last?.cleared ? last.cleared.at : null,
    read_at: readAt,
  });
}

/**
 * One fire's detail card.
 * @param {object|string} fire a contract fire (`{id, region, source, ref, level, why}`), an enriched fire
 *   (`{id, region, level, age_s, size, owner}` from the fires piece), or a bare fire id (`meter:<ref>`)
 * @param {object} [options]
 * @param {object} [options.snapshot] the world snapshot the source record and provenance are joined from
 * @param {Array<object>} [options.journal] fire journal entries or replay deltas (see `normalizeJournal`);
 *   absent/empty means `no reader yet`, never an invented timeline
 * @param {string|number|Date} [options.at] the pinned read time (aliases `readAt`, `now`); default the
 *   snapshot's `at`
 * @param {ReadonlyMap<string, number>} [options.seen] a fireState's first-seen map (age fallback)
 * @param {number} [options.seenAtMs] this fire's first-seen epoch ms (age fallback, beats `seen`)
 * @returns {object} the frozen card: `{id, region, level, status, generation, generations, source, age,
 *   size_class, owner, row, provenance, history, cleared_at, read_at}` — `provenance` gives each of
 *   source/age/size_class/owner its source name, reading time and age at the read time
 */
export function buildFireCard(fire, options = {}) {
  const opts = options ?? {};
  const parts = fireParts(fire);
  const snapshot = opts.snapshot ?? null;
  const events = opts.journal !== null && opts.journal !== undefined
    ? eventsForFire(opts.journal, parts.id)
    : [];
  return cardFrom({
    parts,
    snapshot,
    events,
    readMs: readMsOf(opts, snapshot),
    seenMs: seenMsOf(opts, parts.id),
  });
}

/**
 * Every fire of a snapshot as a card, in `firesFrom` order and never fewer of them: the contract fires
 * joined by id to one `fireState` update at the pinned read time (age, owner wording) and to the journal
 * grouped once by fire id, so a journal's cost is paid once however many fires burn.
 * @param {object} snapshot a world snapshot (`b4l-world/1`)
 * @param {object} [options] as `buildFireCard`, plus:
 * @param {Array<object>} [options.enriched] a fires piece update list to join by id instead of deriving one
 * @param {object} [options.seen] a fireState (with `.seen()`) or its seen Map, for the age fallback
 * @returns {ReadonlyArray<object>} one frozen card per `firesFrom` fire, in firesFrom order
 */
export function buildFireCards(snapshot, options = {}) {
  if (!snapshot || typeof snapshot !== 'object') throw new TypeError('buildFireCards needs a snapshot');
  const opts = options ?? {};
  const readMs = readMsOf(opts, snapshot);
  const enrichedById = new Map();
  // A caller-supplied seen (Map or fireState) wins on both paths: silently replacing it with a fresh
  // state's map would re-prime every fire at the read time and report age 0 against the caller's clock.
  let seenMap = null;
  if (opts.seen && typeof opts.seen.get === 'function') seenMap = opts.seen;
  else if (opts.seen && typeof opts.seen.seen === 'function') seenMap = opts.seen.seen();
  if (opts.enriched) {
    for (const f of opts.enriched) enrichedById.set(f.id, f);
  } else {
    const state = fireState();
    for (const f of state.update(snapshot, readMs ?? snapshot.at)) enrichedById.set(f.id, f);
    if (seenMap === null) seenMap = state.seen();
  }

  const eventsByFire = new Map();
  if (opts.journal !== null && opts.journal !== undefined) {
    for (const e of normalizeJournal(opts.journal)) {
      const list = eventsByFire.get(e.fireId) ?? [];
      list.push(e);
      eventsByFire.set(e.fireId, list);
    }
  }

  // Once-per-build joins (the fires piece's indexing lesson): each collection indexed by id once instead
  // of per fire. Quest titles are not re-indexed here: the enriched owner link already carries the fires
  // piece's title search, and `trustEnriched` lets the card join it directly (see `namingQuest`).
  const recordsByCollection = new Map();
  for (const collection of Object.values(COLLECTION_BY_KIND)) {
    if (!Array.isArray(snapshot[collection]) || recordsByCollection.has(collection)) continue;
    recordsByCollection.set(collection, new Map(snapshot[collection].filter((r) => r && r.id).map((r) => [r.id, r])));
  }

  const cards = firesFrom(snapshot).map((contractFire) => {
    const enriched = enrichedById.get(contractFire.id);
    const merged = enriched
      ? { ...contractFire, age_s: enriched.age_s, size: enriched.size, owner: enriched.owner }
      : contractFire;
    return cardFrom({
      parts: fireParts(merged),
      snapshot,
      events: eventsByFire.get(contractFire.id) ?? [],
      readMs,
      seenMs: seenMap?.get(contractFire.id) ?? null,
      trustEnriched: true,
      recordsByCollection,
    });
  });
  return freezeDeep(cards);
}
