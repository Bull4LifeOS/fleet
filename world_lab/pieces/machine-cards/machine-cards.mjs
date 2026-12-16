// Machine cards: one pure view-model card per machine in the snapshot's machines collection.
//
// Every card carries exactly the contract Machine fields (src/feed/contract.js:38-39, ten fields in
// contract order), each as {name, value, display, status, reason, source, at, age_s}. A present value
// is carried exactly as the shape has it; a field the shape lacks on that machine (absent key or an
// explicit null, which the contract allows for telemetry) reads exactly 'no reader yet' with value
// null; a reading of the wrong type or non-finite (a string where a number belongs, NaN, Infinity, a
// boolean, an object) is an unparseable gap: counted on that field and in the card/total no-reader
// counts, displayed 'no reader yet', never coerced to 0. A reported 0 is a real reading and stays 0.
//
// Provenance follows the landed weather piece (pieces/weather/weather.mjs provenanceOf, itself the
// inventory-r7 rule): copied from snapshot.sources.machines only when it names both a source and a
// read time, else 'missing-source' with age_s null — a time is never invented. Age is
// snapshot.at minus the source time, clamped at 0. There is no per-machine source in the contract, so
// every field of every card carries the collection's source/at/age (CONTRACT ASK in the README).
//
// The stateful store (createMachineCards) follows pieces/units and pieces/weather: applyDelta
// validates every machines op before writing anything (a refused delta mutates nothing), merges
// upserts over the stored record like src/feed/apply.js, and rewrites only cards whose JSON changed —
// a one-machine delta leaves every other card byte-identical. Provenance is frozen at store level on
// the delta path: a Delta carries an `at` but no `sources` (contract.js:47), so recomputing ages from
// it would either invent provenance or disturb untouched cards; applySnapshot is the refresh path.
import { REGIONS, COLLECTIONS, SCHEMA } from '../../src/feed/contract.js';

/** The exact words a missing/unparseable field reads. A gap is a state, never the number 0. */
export const NO_READER_YET = 'no reader yet';

/** The contract Machine fields, in contract order (contract.js:38-39). Frozen; no invented fields. */
export const MACHINE_FIELDS = Object.freeze([
  'id', 'region', 'kind', 'state', 'cpu_pct', 'ram_free_gb', 'ram_total_gb', 'disk_free_gb', 'gpu_pct', 'why',
]);

/** Machine fields the contract types as finite number | null (contract.js:38-39). */
export const NUMERIC_FIELDS = Object.freeze(['cpu_pct', 'ram_free_gb', 'ram_total_gb', 'disk_free_gb', 'gpu_pct']);

/** Machine fields the contract types as string (contract.js:38-39). */
export const STRING_FIELDS = Object.freeze(['id', 'region', 'kind', 'state', 'why']);

/**
 * Provenance of the machines collection: `{source, at, age_s}` copied from `snapshot.sources.machines`
 * only when it names both a source and a read time; otherwise source is 'missing-source' and age_s is
 * null — a time is never invented. `age_s` is snapshot.at minus the source time, clamped at 0, and
 * null unless the entry is named and both times parse (the pieces/weather rule, copied verbatim so
 * this file ports to the Suite standalone).
 */
export function provenanceOf(snapshot) {
  const e = snapshot?.sources?.machines;
  const named = typeof e?.name === 'string' && e.name !== '' && typeof e?.at === 'string' && e.at !== '';
  const at = typeof e?.at === 'string' ? e.at : '';
  let age_s = null;
  const readMs = Date.parse(at);
  const snapMs = Date.parse(snapshot?.at ?? '');
  if (named && !Number.isNaN(readMs) && !Number.isNaN(snapMs)) age_s = Math.max(0, (snapMs - readMs) / 1000);
  return { source: named ? e.name : 'missing-source', at, age_s };
}

/** Normalize a caller-supplied provenance the same way provenanceOf reports absence. */
function normalizeProvenance(provenance) {
  const p = provenance ?? {};
  return {
    source: typeof p.source === 'string' && p.source !== '' ? p.source : 'missing-source',
    at: typeof p.at === 'string' ? p.at : '',
    age_s: typeof p.age_s === 'number' && Number.isFinite(p.age_s) ? p.age_s : null,
  };
}

/**
 * One field of one machine's card: `{name, value, display, status, reason, source, at, age_s}`.
 * `status` is 'present' | 'no-reader' | 'unparseable'; `reason` is 'present' | 'missing' | 'null' |
 * 'unparseable'. Present values keep their exact value and display `String(value)`; every gap has
 * value null and display exactly 'no reader yet'. Numeric fields accept only finite numbers (a
 * string/NaN/Infinity/boolean/object is unparseable, never coerced); string fields accept only strings.
 *
 * @throws {Error} on a field name outside the contract Machine shape.
 */
export function machineField(machine, fieldName, provenance = {}) {
  if (!MACHINE_FIELDS.includes(fieldName)) throw new Error(`unknown machine field ${fieldName}`);
  const { source, at, age_s } = normalizeProvenance(provenance);
  const base = { name: fieldName, source, at, age_s };
  const raw = machine && typeof machine === 'object' ? machine[fieldName] : undefined;
  if (raw === undefined) {
    return { ...base, value: null, display: NO_READER_YET, status: 'no-reader', reason: 'missing' };
  }
  if (raw === null) {
    return { ...base, value: null, display: NO_READER_YET, status: 'no-reader', reason: 'null' };
  }
  if (NUMERIC_FIELDS.includes(fieldName)) {
    if (typeof raw !== 'number' || !Number.isFinite(raw)) {
      return { ...base, value: null, display: NO_READER_YET, status: 'unparseable', reason: 'unparseable' };
    }
  } else if (STRING_FIELDS.includes(fieldName)) {
    if (typeof raw !== 'string') {
      return { ...base, value: null, display: NO_READER_YET, status: 'unparseable', reason: 'unparseable' };
    }
  } else {
    // Unreachable while the numeric/string partition covers MACHINE_FIELDS; a shape field added to
    // MACHINE_FIELDS without joining a partition is a gap, never silently present.
    return { ...base, value: null, display: NO_READER_YET, status: 'unparseable', reason: 'unparseable' };
  }
  return { ...base, value: raw, display: String(raw), status: 'present', reason: 'present' };
}

/** The contract name of a region id ('The machines' for R7), or null when the region is unmapped. */
function regionNameOf(regionId) {
  const r = REGIONS.find((x) => x.id === regionId);
  return r ? r.name : null;
}

/**
 * One machine's card from a contract Machine record (any object with those keys; a null/non-object
 * record still gets a card with every field a gap — no machine is ever dropped).
 * Card: `{id, region, region_name, fields[10], fields_per_card, no_reader_count, unparseable_count,
 * missing[], source, at, age_s}`. `id`/`region` mirror the parsed id/region fields (null when gapped);
 * `missing` names every non-present field in contract order. Pure; never mutates the record.
 *
 * @param {object|null} machine a contract Machine (only the ten shape fields are read)
 * @param {{source:string, at:string, age_s:number|null}} [provenance] from provenanceOf()
 */
export function machineCard(machine, provenance = {}) {
  const prov = normalizeProvenance(provenance);
  const fields = MACHINE_FIELDS.map((name) => machineField(machine, name, prov));
  const byName = Object.fromEntries(fields.map((f) => [f.name, f]));
  const gaps = fields.filter((f) => f.status !== 'present');
  const region = byName.region.status === 'present' ? byName.region.value : null;
  return {
    id: byName.id.status === 'present' ? byName.id.value : null,
    region,
    region_name: region === null ? null : regionNameOf(region),
    fields,
    fields_per_card: MACHINE_FIELDS.length,
    no_reader_count: gaps.length,
    unparseable_count: fields.filter((f) => f.status === 'unparseable').length,
    missing: gaps.map((f) => f.name),
    source: prov.source,
    at: prov.at,
    age_s: prov.age_s,
  };
}

/** Totals over a card list: machines carded, fields per card, no-reader and unparseable counts. */
function totalsOf(cards, provenance, snapshotAt) {
  return {
    machines_carded: cards.length,
    fields_per_card: MACHINE_FIELDS.length,
    field_names: [...MACHINE_FIELDS],
    no_reader_total: cards.reduce((a, c) => a + c.no_reader_count, 0),
    unparseable_total: cards.reduce((a, c) => a + c.unparseable_count, 0),
    source: provenance.source,
    at: provenance.at,
    age_s: provenance.age_s,
    snapshot_at: typeof snapshotAt === 'string' ? snapshotAt : null,
  };
}

/**
 * Build one card per machine of a snapshot, in snapshot order. A missing/non-array machines list
 * cards nothing; null entries and duplicate ids are carded as listed (the pure listing never drops
 * or merges a record — the stateful store is the one that refuses duplicate ids).
 *
 * @returns {{cards: object[], machines_carded:number, fields_per_card:number, field_names:string[],
 *   no_reader_total:number, unparseable_total:number, source:string, at:string,
 *   age_s:number|null, snapshot_at:string|null}}
 */
export function buildCards(snapshot) {
  const provenance = provenanceOf(snapshot);
  const machines = Array.isArray(snapshot?.machines) ? snapshot.machines : [];
  const cards = machines.map((m) => machineCard(m, provenance));
  return { cards, ...totalsOf(cards, provenance, snapshot?.at) };
}

/** A deep copy of a card (fields and missing are fresh), so callers cannot reach into the store. */
function cloneCard(card) {
  return {
    ...card,
    fields: card.fields.map((f) => ({ ...f })),
    missing: [...card.missing],
  };
}

/**
 * Render cards as deterministic plain text: per card a header line
 * `<id> [<region> <region_name>] [<source> @ <at>, age_s=<age_s>]` (gapped id/region read
 * 'no reader yet') followed by one `  <field>: <display>` line per field in contract order.
 * No DOM, no trailing newline; an empty list renders ''.
 *
 * @throws {TypeError} when `cards` is not an array.
 */
export function renderCards(cards) {
  if (!Array.isArray(cards)) throw new TypeError('renderCards: cards must be an array');
  const lines = [];
  for (const card of cards) {
    const id = card.id ?? NO_READER_YET;
    const region = card.region ?? NO_READER_YET;
    const regionName = card.region_name ? ` ${card.region_name}` : '';
    lines.push(`${id} [${region}${regionName}] [${card.source} @ ${card.at}, age_s=${card.age_s}]`);
    for (const f of card.fields) lines.push(`  ${f.name}: ${f.display}`);
  }
  return lines.join('\n');
}

/**
 * A stateful card store over one snapshot's machines: the pure cards above, plus changed-only
 * updates. Constructing refuses a non-object snapshot, a non-array machines list, and duplicate
 * string machine ids (the addressing key) — atomically, before anything is stored.
 *
 * - `.cards()` / `.card(id)` / `.ids()` / `.indexOfId(id)` — fresh copies, snapshot order.
 * - `.totals()` — the buildCards totals over the live cards (provenance as stored).
 * - `.machineCount`, `.fields_per_card`, `.no_reader_total`, `.unparseable_total` — live getters.
 * - `.applySnapshot(snapshot)` — move to a new snapshot (weather-overlay semantics): on the same
 *   id sequence only JSON-changed cards are rewritten and reported; when the id sequence changes
 *   (append/remove/reorder) every live card plus removed ids is reported. Provenance refreshes
 *   from the new snapshot, so a new source age legitimately rewrites every card.
 * - `.applyDelta(delta)` — contract-shaped delta (see module header): a Delta object, a single op,
 *   or an array of ops; machines ops upsert-merge or remove, other collections are skipped. The
 *   whole delta is validated before any write (a refused delta mutates nothing), provenance stays
 *   frozen, and the deduped changed ids are returned in op order.
 *
 * @throws {TypeError|Error} naming the cause for a refused snapshot.
 */
export function createMachineCards(snapshot) {
  if (!snapshot || typeof snapshot !== 'object' || Array.isArray(snapshot)) {
    throw new TypeError('createMachineCards: snapshot must be an object');
  }

  /** Validate + clone a snapshot's machine records before anything is mutated. */
  function recordsOf(snap) {
    if (!snap || typeof snap !== 'object' || Array.isArray(snap)) {
      throw new TypeError('createMachineCards: snapshot must be an object');
    }
    if (snap.machines !== undefined && !Array.isArray(snap.machines)) {
      throw new TypeError('createMachineCards: snapshot.machines must be an array');
    }
    const records = (snap.machines ?? []).map((m) => (
      m && typeof m === 'object' && !Array.isArray(m) ? { ...m } : m
    ));
    const seen = new Set();
    for (const rec of records) {
      if (rec && typeof rec === 'object' && typeof rec.id === 'string') {
        if (seen.has(rec.id)) throw new Error(`createMachineCards: duplicate machine id ${JSON.stringify(rec.id)}`);
        seen.add(rec.id);
      }
    }
    return records;
  }

  let provenance = provenanceOf(snapshot);
  let snapshotAt = typeof snapshot.at === 'string' ? snapshot.at : null;
  let records = recordsOf(snapshot);
  let cards = records.map((r) => machineCard(r, provenance));
  let indexById = new Map();
  const reindex = () => {
    indexById = new Map();
    cards.forEach((c, i) => { if (typeof c.id === 'string') indexById.set(c.id, i); });
  };
  reindex();

  const idOf = (rec) => (rec && typeof rec === 'object' && typeof rec.id === 'string' ? rec.id : null);

  /**
   * Move the store to a new snapshot: re-derive provenance and cards; on the same id sequence
   * rewrite only JSON-changed cards and report them; on any id-sequence change report every live
   * id plus removed ids (order defines the list, as in pieces/weather). A refused snapshot
   * (non-object, non-array machines, duplicate string ids) mutates nothing.
   */
  function applySnapshot(nextSnapshot) {
    const nextRecords = recordsOf(nextSnapshot); // validates before any mutation
    const nextProvenance = provenanceOf(nextSnapshot);
    const nextCards = nextRecords.map((r) => machineCard(r, nextProvenance));
    const sameSequence = nextRecords.length === records.length
      && nextRecords.every((r, i) => idOf(r) === idOf(records[i]));
    const changed = [];
    if (sameSequence) {
      nextCards.forEach((card, i) => {
        if (JSON.stringify(card) !== JSON.stringify(cards[i])) changed.push(card.id);
      });
    } else {
      for (const card of nextCards) changed.push(card.id);
      for (const old of cards) {
        if (typeof old.id === 'string' && !changed.includes(old.id)) changed.push(old.id);
      }
    }
    records = nextRecords;
    provenance = nextProvenance;
    snapshotAt = typeof nextSnapshot?.at === 'string' ? nextSnapshot.at : null;
    cards = nextCards;
    reindex();
    return changed.filter((id) => typeof id === 'string');
  }

  /**
   * Apply a contract-shaped delta touching only that machine's card. Accepts a Delta
   * `{schema?, at?, seq?, ops}` (seq is the feed client's concern, not re-checked here), a single
   * op, or an array of ops. Upserts merge `{...stored, ...value, id}` like src/feed/apply.js;
   * removes splice. Whole-delta validation precedes any write; provenance is frozen, so untouched
   * cards stay byte-identical even when the delta carries a new `at`.
   *
   * @returns {string[]} deduped changed machine ids in op order (added and removed included).
   */
  function applyDelta(delta) {
    let ops;
    if (Array.isArray(delta)) {
      ops = delta;
    } else if (delta && typeof delta === 'object' && Array.isArray(delta.ops)) {
      ops = delta.ops;
    } else if (delta && typeof delta === 'object' && typeof delta.op === 'string') {
      ops = [delta];
    } else {
      throw new TypeError('applyDelta: delta needs an ops array, a single op, or an array of ops');
    }
    if (!Array.isArray(delta)
      && typeof delta === 'object' && delta !== null
      && delta.schema !== undefined && delta.schema !== SCHEMA) {
      throw new Error(`applyDelta: delta schema ${JSON.stringify(delta.schema)} is not ${SCHEMA}`);
    }

    // Phase 1: validate every machines op before anything is written (other collections skipped).
    const machinesOps = [];
    for (const op of ops) {
      if (!op || typeof op !== 'object' || Array.isArray(op)) {
        throw new TypeError('applyDelta: each op must be an object');
      }
      const coll = op.coll === undefined ? 'machines' : op.coll;
      if (typeof coll !== 'string' || !COLLECTIONS.includes(coll)) {
        throw new Error(`applyDelta: unknown collection ${JSON.stringify(coll)}`);
      }
      if (coll !== 'machines') continue;
      if (op.op !== 'upsert' && op.op !== 'remove') {
        throw new Error(`applyDelta: unknown machines op ${JSON.stringify(op.op)}`);
      }
      if (typeof op.id !== 'string' || op.id === '') {
        throw new TypeError('applyDelta: a machines op needs a non-empty string id');
      }
      if (op.op === 'upsert' && op.value !== undefined
        && (op.value === null || typeof op.value !== 'object' || Array.isArray(op.value))) {
        throw new TypeError(`applyDelta: upsert value for ${op.id} must be an object`);
      }
      machinesOps.push(op);
    }

    // Phase 2: apply to a cloned record list; cards recompute under the frozen provenance.
    const beforeById = new Map(cards.filter((c) => typeof c.id === 'string').map((c) => [c.id, JSON.stringify(c)]));
    const nextRecords = records.map((r) => (
      r && typeof r === 'object' && !Array.isArray(r) ? { ...r } : r
    ));
    for (const op of machinesOps) {
      const i = nextRecords.findIndex((r) => idOf(r) === op.id);
      if (op.op === 'remove') {
        if (i >= 0) nextRecords.splice(i, 1);
      } else {
        const base = i >= 0 && nextRecords[i] && typeof nextRecords[i] === 'object' && !Array.isArray(nextRecords[i])
          ? nextRecords[i] : {};
        const rec = { ...base, ...(op.value ?? {}), id: op.id };
        if (i >= 0) nextRecords[i] = rec; else nextRecords.push(rec);
      }
    }
    const nextCards = nextRecords.map((r) => machineCard(r, provenance));
    const nextById = new Map(nextCards.filter((c) => typeof c.id === 'string').map((c) => [c.id, c]));

    const changed = [];
    for (const op of machinesOps) {
      if (changed.includes(op.id)) continue;
      const beforeJson = beforeById.get(op.id);
      const now = nextById.get(op.id);
      if (now === undefined) {
        if (beforeJson !== undefined) changed.push(op.id);
      } else if (beforeJson === undefined || JSON.stringify(now) !== beforeJson) {
        changed.push(op.id);
      }
    }

    records = nextRecords;
    cards = nextCards;
    reindex();
    return changed;
  }

  /** Fresh copies of the live cards, in snapshot order. */
  function listCards() { return cards.map(cloneCard); }

  /** A fresh copy of one machine's card, or undefined when the id is not in the store. */
  function card(id) {
    const i = indexById.get(id);
    return i === undefined ? undefined : cloneCard(cards[i]);
  }

  return {
    get machineCount() { return cards.length; },
    get fields_per_card() { return MACHINE_FIELDS.length; },
    get no_reader_total() { return cards.reduce((a, c) => a + c.no_reader_count, 0); },
    get unparseable_total() { return cards.reduce((a, c) => a + c.unparseable_count, 0); },
    cards: listCards,
    card,
    ids: () => cards.map((c) => c.id),
    indexOfId: (id) => (indexById.get(id) ?? -1),
    // snapshot_at stays at the last snapshot's time while the store lives on deltas; the cards
    // themselves carry the collection provenance above, which is what they display.
    totals: () => totalsOf(cards, provenance, snapshotAt),
    applySnapshot,
    applyDelta,
  };
}
