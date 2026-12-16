// The R10 HQ inventory panel (row SL-X W-world-g12 t_261216031635f38699): HQ, engine
// itself, as one plain inventory like its siblings r1..r9 — every entity of the region
// present in a snapshot, one reading each, with the source that fed its collection and
// the time that source was read. This module lives inside the coverage piece
// (pieces/coverage/) because that row's FILES allocate only that folder.
//
// - readings: one entry per unit/job/meter/machine/quest whose own `region` field equals
//   the requested region id, in contract collection order (units, jobs, meters, machines,
//   quests) and snapshot order within a collection. `name` is the record id; `value` is
//   the record's headline field per collection (unit `alive`, job `enabled`, meter
//   `value`, machine `state`, quest `status` — a missing field reads as null, never
//   invented); `source` and `at` come from `snapshot.sources[collection]` ({name, at}).
// - a collection with no named source (no sources entry, or an entry naming nothing)
//   yields `source: 'missing-source'`, `at: null` — flagged, never a made-up source or
//   time. A named source keeps its `at` exactly as recorded ("" included, as the cut's
//   jobs feed carries it), copied per the sibling majority rule (r1/r3/r6).
// - fires: the contract's firesFrom(snapshot) filtered to this region, never fewer,
//   never more.
// - moves: strings only, data only, nothing executed. Empty by DECIDED (see README):
//   the plan section 2 move list lives on the hub, not in this repo, so no names are
//   invented here (CONTRACT ASK 2 in README).
//
// `hqData` carries the three HQ readings the brief names beyond the panel: focus (the
// engine unit's own `row_now` text as cut — the snapshot's only focus-shaped field),
// open asks (the count of open rows whose region is R10; snapshot quests are the open
// rows), and corrections by kind (no corrections collection exists in the contract, so
// the value is null — absent, never an invented count; CONTRACT ASK 1 in README).
//
// Pure: reads the snapshot, never mutates it, no I/O, no DOM, no timers, so a Suite
// port is a copy and at rest the piece draws nothing.

import { COLLECTIONS, REGIONS, REGION_IDS, firesFrom } from '../../src/feed/contract.js';

/** The flag a reading carries when its collection names no source in snapshot.sources. */
export const MISSING_SOURCE = 'missing-source';

/** The region this piece exists for; panelData defaults to it when no region id is passed. */
const DEFAULT_REGION = 'R10';

/** The headline field whose value is an entity's reading, per contract collection. */
const VALUE_FIELD = Object.freeze({
  units: 'alive',
  jobs: 'enabled',
  meters: 'value',
  machines: 'state',
  quests: 'status',
});

/** Move names by region id, as data only. Empty by DECIDED (see module header / README). */
const MOVES_BY_REGION = Object.freeze({});

/**
 * The source a collection's readings carry: {source, at} from snapshot.sources[collection],
 * or the missing-source flag when the collection names no source. A source is named only
 * when its entry has a non-empty string name; a named source keeps its `at` exactly as
 * recorded ("" included), and a non-string `at` on a named source reads as null rather
 * than an invented time.
 * @param {Record<string, {name?: unknown, at?: unknown}|undefined>|undefined} sources snapshot.sources
 * @param {string} coll collection key ('units' | 'jobs' | 'meters' | 'machines' | 'quests')
 * @returns {{source: string, at: string|null}}
 */
function sourceOf(sources, coll) {
  const entry = sources && typeof sources === 'object' ? sources[coll] : undefined;
  const named = entry && typeof entry.name === 'string' && entry.name !== '';
  if (!named) return { source: MISSING_SOURCE, at: null };
  return { source: entry.name, at: typeof entry.at === 'string' ? entry.at : null };
}

/**
 * One region's inventory panel from a snapshot (generic over the ten contract regions,
 * like every sibling; this piece owns R10).
 * @param {import('../../src/feed/contract.js').Snapshot} snapshot a contract-valid snapshot
 *   (missing collections read as empty, non-object entries skipped; never mutated)
 * @param {string} [regionId] region id from the contract's REGIONS ('R1' .. 'R10'), default 'R10'
 * @returns {{region: {id: string, key: string, name: string},
 *   readings: {name: string, value: unknown, source: string, at: string|null}[],
 *   fires: import('../../src/feed/contract.js').Fire[], moves: string[]}}
 *   `region` is a copy of the snapshot's own region record, else the contract's;
 *   `readings` holds one entry per entity of the region in contract collection order,
 *   snapshot order within a collection; `fires` is exactly firesFrom(snapshot) filtered
 *   to the region; `moves` is a fresh copy of the region's data-only move names.
 * @throws {TypeError} when snapshot is missing/not an object
 * @throws {RangeError} when regionId is not a contract region id
 */
export function panelData(snapshot, regionId = DEFAULT_REGION) {
  if (!snapshot || typeof snapshot !== 'object') {
    throw new TypeError('panelData: snapshot required');
  }
  if (typeof regionId !== 'string' || !REGION_IDS.includes(regionId)) {
    throw new RangeError(`unknown region id: ${String(regionId)}`);
  }
  const fromSnapshot = Array.isArray(snapshot.regions)
    ? snapshot.regions.find((r) => r?.id === regionId)
    : undefined;
  const rec = fromSnapshot ?? REGIONS.find((r) => r.id === regionId);
  const region = { id: rec.id, key: rec.key, name: rec.name };

  const readings = [];
  // Normalise once for the readings walk and firesFrom alike: missing collections read
  // as empty and non-object entries drop out, so a partial snapshot stays total instead
  // of crashing inside the reference rule. On a contract-valid snapshot nothing changes.
  const normalized = { ...snapshot, sources: snapshot.sources ?? {} };
  for (const coll of COLLECTIONS) {
    const records = (Array.isArray(snapshot[coll]) ? snapshot[coll] : [])
      .filter((r) => r && typeof r === 'object');
    normalized[coll] = records;
    const { source, at } = sourceOf(snapshot.sources, coll);
    const field = VALUE_FIELD[coll];
    for (const rec2 of records) {
      if (rec2.region !== regionId) continue;
      readings.push({
        name: rec2.id ?? null,
        value: rec2[field] === undefined ? null : rec2[field],
        source,
        at,
      });
    }
  }
  return {
    region,
    readings,
    fires: firesFrom(normalized).filter((f) => f.region === regionId),
    moves: [...(MOVES_BY_REGION[regionId] ?? [])],
  };
}

/**
 * The HQ summary of a snapshot: engine itself in three readings.
 * - `focus`: the first unit with id `engine`'s `row_now` text exactly as cut (an empty
 *   string is carried as cut), or null when no such unit is present (the unit's own
 *   current-row field is the only focus-shaped field the snapshot has; a true focus
 *   field is CONTRACT ASK 1).
 * - `openAsks`: the number of quests whose region is R10. Snapshot quests are the
 *   open rows by construction of the cut, so every R10 quest here is an open ask;
 *   no status filter is applied (a done/void R10 quest in a hand-built snapshot
 *   would still count — the feed never cuts one).
 * - `correctionsByKind`: null — the contract has no corrections collection, so no
 *   per-kind count can be read without inventing one (CONTRACT ASK 1). Null means
 *   absent, distinct from an empty map, which would claim zero known corrections.
 * @param {import('../../src/feed/contract.js').Snapshot} snapshot
 * @returns {{focus: string|null, openAsks: number, correctionsByKind: null}}
 * @throws {TypeError} when snapshot is missing/not an object
 */
export function hqData(snapshot) {
  if (!snapshot || typeof snapshot !== 'object') {
    throw new TypeError('hqData: snapshot required');
  }
  const units = Array.isArray(snapshot.units) ? snapshot.units : [];
  const engine = units.find((u) => u && typeof u === 'object' && u.id === 'engine');
  const focus = engine && typeof engine.row_now === 'string' ? engine.row_now : null;
  const quests = Array.isArray(snapshot.quests) ? snapshot.quests : [];
  const openAsks = quests.filter((q) => q && typeof q === 'object' && q.region === 'R10').length;
  return { focus, openAsks, correctionsByKind: null };
}

/**
 * A value as it prints in a renderText line: the value itself (null/absent prints
 * 'null', never 0 and never an invented reading).
 * @param {unknown} value
 * @returns {string}
 */
function printValue(value) {
  return value == null ? 'null' : String(value);
}

/**
 * The panel as plain text: one `<name> = <value> [<source> @ <at>]` line per reading,
 * joined with newlines and no trailing newline (an empty panel renders as the empty
 * string). Fields print as carried: an empty-string `at` prints empty, a null `at`
 * prints 'null', and a null value prints 'null' — never an invented reading. No DOM,
 * no renderer, no loop.
 * @param {{readings?: {name: unknown, value: unknown, source: unknown, at: unknown}[]}|null} panel a panelData panel
 * @returns {string}
 */
export function renderText(panel) {
  const readings = panel && Array.isArray(panel.readings) ? panel.readings : [];
  return readings
    .map((r) => {
      const reading = r && typeof r === 'object' ? r : {};
      const name = reading.name == null ? 'null' : String(reading.name);
      const source = reading.source == null ? MISSING_SOURCE : String(reading.source);
      const at = reading.at == null ? 'null' : String(reading.at);
      return `${name} = ${printValue(reading.value)} [${source} @ ${at}]`;
    })
    .join('\n');
}
