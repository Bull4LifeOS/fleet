// Seat card: a pure per-unit detail card view-model over the landed feed shapes (G-14).
// Given a snapshot-shaped input and a unit id, the card shows exactly what the shape carries —
// the unit's 18 recorded fields (alive, model, rating, full_power, row_now among them) plus the
// quests assigned to the unit — each field with its own collection's source and age. The two
// fields no landed shape carries yet (sessions, child_sessions) read 'no reader yet' on every
// card and are counted. A recorded null stays null (the reader exists; the feed recorded no
// value); an unread field is never filled from prose, a sibling flag or another unit, and an
// unknown id yields an explicit empty card. No I/O, no clock reads, no imports: nowIso is a
// parameter, the card is frozen, and later mutation of the input changes nothing built.

/** The marker every field with no reader yet carries, verbatim. */
export const NO_READER_YET = 'no reader yet';

/** The card fields no landed shape carries (measured against the snapshot key union). Frozen. */
export const NO_READER_YET_FIELDS = Object.freeze(['sessions', 'child_sessions']);

// The 18 fields of the Unit record (contract typedef), in card order.
const UNIT_FIELDS = Object.freeze([
  'id', 'region', 'kind', 'harness', 'machine', 'alive', 'model', 'rating', 'score',
  'full_power', 'row_now', 'why', 'held', 'fail_rate', 'done_7d', 'subagents',
  'stealth', 'free',
]);

// The fields a joined quest summary copies (the Quest typedef minus the assignee join key).
const QUEST_FIELDS = Object.freeze(['id', 'title', 'status', 'region', 'lane', 'difficulty', 'age_h']);

/**
 * The 21 field names of a seat card, in render order: the 18 unit fields, the joined `quest`,
 * then the two unread fields. Every card carries all of them; none is omitted.
 */
export const CARD_FIELDS = Object.freeze([
  'id', 'region', 'kind', 'harness', 'machine', 'alive', 'model', 'rating', 'score',
  'full_power', 'row_now', 'quest', 'why', 'held', 'fail_rate', 'done_7d', 'subagents',
  'stealth', 'free', ...NO_READER_YET_FIELDS,
]);

/**
 * Age label for an ISO reading time against a reference clock, the hud rule restated locally so
 * the piece stays import-free: 'now' under a second (clock skew included), else whole
 * s/m/h/d units, never rounded up. A missing/unparseable timestamp or a bad reference clock is
 * 'unknown' — never a guessed age.
 */
function ageLabel(iso, nowIso) {
  if (iso == null || iso === '') return 'unknown';
  const t = Date.parse(iso);
  if (Number.isNaN(t)) return 'unknown';
  const now = nowIso instanceof Date ? nowIso.getTime()
    : typeof nowIso === 'number' ? nowIso
    : Date.parse(nowIso);
  if (Number.isNaN(now)) return 'unknown';
  const diffMs = now - t;
  if (diffMs < 1000) return 'now';
  const s = Math.floor(diffMs / 1000);
  if (s < 60) return `${s}s`;
  const m = Math.floor(s / 60);
  if (m < 60) return `${m}m`;
  const h = Math.floor(m / 60);
  if (h < 24) return `${h}h`;
  return `${Math.floor(h / 24)}d`;
}

function assertSnapshot(snapshot) {
  if (!snapshot || typeof snapshot !== 'object' || Array.isArray(snapshot)) {
    throw new TypeError('snapshot must be an object');
  }
}

// A missing collection reads as empty (drilldown form); a present non-array refuses.
function collectionOf(snapshot, coll) {
  const v = snapshot[coll];
  if (v === undefined) return [];
  if (!Array.isArray(v)) throw new TypeError(`snapshot.${coll} must be an array`);
  return v;
}

// The named source of a collection as {name, at, age}; a missing/empty/non-string name reads
// 'unknown', never an invented source (hud form). The name and the time are read independently
// (the notifications sourceOfEvent precedent): that fallback never takes a valid string `at`
// with it — the collection keeps its timestamp and ages from it. Only a string `at` is carried
// (the contract's Source.at is a string): a non-string `at` reads null, so no caller-held
// object reference is ever retained inside a built card. The age is computed against the
// caller's reference clock.
function sourceWithAge(snapshot, coll, nowIso) {
  const entry = snapshot.sources && typeof snapshot.sources === 'object' ? snapshot.sources[coll] : null;
  const name = entry && typeof entry.name === 'string' && entry.name !== ''
    ? entry.name
    : 'unknown';
  const at = entry && typeof entry.at === 'string' ? entry.at : null;
  return Object.freeze({ name, at, age: ageLabel(at, nowIso) });
}

// A recorded scalar copied out of the input: primitives pass by value (so later input mutation
// cannot reach a built card); a missing key or a non-scalar recorded value reads null — the
// contract carries scalars only, and a retained object reference would break purity.
function scalarOf(rec, key) {
  if (!rec || typeof rec !== 'object') return null;
  const v = rec[key];
  return v === null || typeof v === 'string' || typeof v === 'number' || typeof v === 'boolean' ? v : null;
}

// One frozen provenance entry {value, source, at, age} under a collection's source.
function entry(value, src) {
  return Object.freeze({ value, source: src.name, at: src.at, age: src.age });
}

// One frozen joined-quest summary: fresh scalar copies, never the snapshot's own record.
function questSummary(q) {
  const s = {};
  for (const f of QUEST_FIELDS) s[f] = scalarOf(q, f);
  return Object.freeze(s);
}

function buildCard(snapshot, unitId, nowIso, unit, quests) {
  const refNow = nowIso ?? snapshot.at ?? null;
  const unitsSrc = sourceWithAge(snapshot, 'units', refNow);
  const questsSrc = sourceWithAge(snapshot, 'quests', refNow);
  const joined = unit === null
    ? Object.freeze([])
    : Object.freeze(quests
      .filter((q) => q !== null && typeof q === 'object' && q.assignee === unitId)
      .map(questSummary));
  const fields = {};
  for (const f of CARD_FIELDS) {
    if (NO_READER_YET_FIELDS.includes(f)) {
      fields[f] = Object.freeze({ value: NO_READER_YET, source: null, at: null, age: null });
    } else if (f === 'quest') {
      fields[f] = entry(joined, questsSrc);
    } else if (f === 'id') {
      // The id field echoes the requested id even on the empty card, so the card names the
      // unit that was asked for; on a found card it is the record's own id (the same string).
      fields[f] = entry(unit === null ? unitId : scalarOf(unit, 'id'), unitsSrc);
    } else {
      fields[f] = entry(unit === null ? null : scalarOf(unit, f), unitsSrc);
    }
  }
  const card = {
    found: unit !== null,
    id: unitId,
    fields: Object.freeze(fields),
    noReaderYet: Object.freeze([...NO_READER_YET_FIELDS]),
    noReaderYetCount: NO_READER_YET_FIELDS.length,
    sources: Object.freeze({ units: unitsSrc, quests: questsSrc }),
  };
  // Flat convenience mirrors of the canonical entries, projected in this same build.
  for (const f of [...UNIT_FIELDS, 'quest']) card[f] = fields[f].value;
  return Object.freeze(card);
}

/**
 * The seat detail card for one unit: a frozen view-model over the snapshot-shaped input.
 * Reader-backed fields (the 18 unit fields and the `quest` join by assignee) carry their
 * recorded value with their collection's source/at/age; `sessions` and `child_sessions` read
 * 'no reader yet'. An unknown id returns the explicit empty card (`found: false`, requested id
 * echoed, reader-backed scalars null, quest empty) — never another unit's data. Duplicate ids:
 * the first record wins. A missing collection reads as empty.
 *
 * @param {object} snapshot  Snapshot-shaped input ({units, quests, sources, at}).
 * @param {string} unitId    The unit (seat) id to card.
 * @param {string|number|Date} [nowIso]  Reference clock for ages; defaults to snapshot.at.
 * @returns {object} The frozen card (see README API).
 */
export function seatCard(snapshot, unitId, nowIso) {
  if (typeof unitId !== 'string') {
    throw new TypeError(`unit id must be a string (${JSON.stringify(unitId)})`);
  }
  assertSnapshot(snapshot);
  const units = collectionOf(snapshot, 'units');
  const quests = collectionOf(snapshot, 'quests');
  const unit = units.find((u) => u !== null && typeof u === 'object' && u.id === unitId) ?? null;
  return buildCard(snapshot, unitId, nowIso, unit, quests);
}

/**
 * Cards for every unit in the snapshot, in snapshot order: `seatCard` per unit with a string
 * id, as one frozen array. Records that are not objects with a string id are skipped (they
 * cannot be asked for by id either).
 *
 * @param {object} snapshot  Snapshot-shaped input.
 * @param {string|number|Date} [nowIso]  Reference clock for ages; defaults to snapshot.at.
 * @returns {object[]} The frozen array of frozen cards.
 */
export function seatCards(snapshot, nowIso) {
  assertSnapshot(snapshot);
  const units = collectionOf(snapshot, 'units');
  const quests = collectionOf(snapshot, 'quests');
  // Each card is built from the first record carrying its id — the same record seatCard(id)
  // reads — so batch and single lookups agree even on duplicate ids.
  return Object.freeze(units
    .filter((u) => u !== null && typeof u === 'object' && typeof u.id === 'string')
    .map((u) => buildCard(snapshot, u.id, nowIso, units.find((x) => x !== null && typeof x === 'object' && x.id === u.id), quests)));
}

// Display form for the text renderer only (the model keeps recorded values): null/empty reads
// '-', a quest list reads its ids. Display never feeds back into the card.
function displayValue(v) {
  if (v === null || v === undefined || v === '') return '-';
  if (Array.isArray(v)) {
    return v.length === 0 ? '-' : v.map((q) => (q && q.id != null ? String(q.id) : '-')).join(', ');
  }
  return String(v);
}

/**
 * The card as deterministic plain text: an id header, then one line per field in CARD_FIELDS
 * order. Reader-backed lines end with the hud tail `[src <name>, <age> old]`; unread lines
 * print `<field>: no reader yet`. Display only — nothing here is stored or fed back.
 *
 * @param {object} card  A card built by seatCard/seatCards.
 * @returns {string} The text card (no trailing newline).
 */
export function renderSeatCardText(card) {
  if (!card || typeof card !== 'object' || !card.fields || typeof card.fields !== 'object') {
    throw new TypeError('card must be a seatCard() result');
  }
  const header = card.found === false
    ? `${card.id}  (unknown unit — empty card)`
    : `${card.id}  seat card`;
  const lines = [header];
  for (const f of CARD_FIELDS) {
    const e = card.fields[f];
    if (!e || typeof e !== 'object') throw new TypeError(`card.fields.${f} is missing`);
    // Keyed on the field name, not the value: a recorded string that happens to read
    // 'no reader yet' in a reader-backed field keeps its source tail.
    if (NO_READER_YET_FIELDS.includes(f)) {
      lines.push(`${f}: ${NO_READER_YET}`);
    } else {
      lines.push(`${f}: ${displayValue(e.value)} [src ${e.source ?? 'unknown'}, ${e.age ?? 'unknown'} old]`);
    }
  }
  return lines.join('\n');
}
