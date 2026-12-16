// The R10 HQ - ENGINE ITSELF inventory panel (row W-world-inventory-r10 t_261215201513c27cf6, 2026-12-16).
//
// One panel per world region: every entity of the region present in the snapshot as a reading, each
// carrying the source that collection was read from and the time it was read — the world's rule that a
// number without its source and age is not shown (world_lab/README.md: "each number with its source and
// its age"). R10 is "HQ: engine itself" (src/feed/contract.js) — the panel the engine reads first: its
// own unit (`engine`), its own jobs and meters. A reading's value is the record's raw headline field,
// copied untransformed, so what the panel shows is exactly what the feed sent.
//
// The panel is plain data plus a plain-text rendering, so a Suite port is a copy: this piece executes
// nothing (moves are data only) and never mutates the snapshot it reads.

import { COLLECTIONS, REGIONS, firesFrom } from '../../src/feed/contract.js';

/** The flag a reading carries in place of a source name or read time the snapshot does not have. */
export const MISSING_SOURCE = 'missing-source';

/**
 * The flag a reading carries in place of a record id the snapshot does not carry. A reading's name is
 * documented as a string ({name: string}, see panelData), so an id that is absent, null or not a
 * non-empty string reads this flag instead of undefined/null/'' — the hole stays visible next to the
 * value it belongs to, exactly as MISSING_SOURCE does for a source or a read time.
 */
export const MISSING_NAME = 'missing-name';

/** The region this piece exists for; panelData defaults to it when no region id is passed. */
const DEFAULT_REGION = 'R10';

/**
 * The move names of each region, from plan section 2, as data only — a later piece executes them, this
 * one never does. The plan lives on the hub and no move list is in this repo's contract yet (measured
 * 2026-12-16; see this piece's README CONTRACT ASK), so the map is empty rather than filled with
 * invented names: panelData returns [] until the contract carries the list.
 */
const MOVES_BY_REGION = Object.freeze({});

/**
 * The headline field of one record, by collection, copied raw and never derived: a unit's alive state,
 * a job's enabled boolean, a meter's numeric value (null stays null — never an invented number), a
 * machine's state, a quest's status. This is the majority mapping of the sibling inventory pieces.
 * @param {string} coll one of the contract's COLLECTIONS
 * @param {object} rec the entity record
 * @returns {*} the record's own headline value, or null/'' when the record carries none
 */
function valueOf(coll, rec) {
  switch (coll) {
    case 'units':
      return rec.alive ?? '';
    case 'jobs':
      return rec.enabled ?? null;
    case 'meters':
      return rec.value ?? null;
    case 'machines':
      return rec.state ?? '';
    case 'quests':
      return rec.status ?? '';
    default:
      return '';
  }
}

/**
 * The reading name of one record: its id when that is a usable non-empty string — the shape the
 * contract requires of every collection's id (validateRecord) and the one the live feed always
 * delivers. A snapshot handed to panelData directly can carry a region-matching record with no id, a
 * null/empty one, or a non-string one; such a record reads MISSING_NAME rather than a name the
 * documented {name: string} reading shape forbids.
 * @param {object} rec the entity record
 * @returns {string} the record's id, or MISSING_NAME
 */
function nameOf(rec) {
  return typeof rec.id === 'string' && rec.id !== '' ? rec.id : MISSING_NAME;
}

/**
 * The source and read time of one collection, verbatim from snapshot.sources. Each component the
 * snapshot does not carry — no entry for the collection, no name, or no read time (the real snapshot's
 * jobs feed leaves `at` empty) — is flagged MISSING_SOURCE in its own field, so a reading never carries
 * an invented source or time and the hole stays visible next to the value it belongs to.
 * @param {object} snapshot
 * @param {string} coll one of the contract's COLLECTIONS
 * @returns {{source: string, at: string}}
 */
function sourceOf(snapshot, coll) {
  const src = snapshot?.sources?.[coll];
  return {
    source: typeof src?.name === 'string' && src.name !== '' ? src.name : MISSING_SOURCE,
    at: typeof src?.at === 'string' && src.at !== '' ? src.at : MISSING_SOURCE,
  };
}

/**
 * The inventory panel of one region: every entity of the region in the snapshot as a reading, the
 * region's fires, and its move names as data.
 *
 * `region` is the region object from the snapshot's own `regions` list (the board's own wording), with
 * the contract's REGIONS as fallback and null for an unknown id. `readings` holds one
 * {name, value, source, at} per entity in contract collection order (units, jobs, meters, machines,
 * quests), snapshot order within a collection; `name` is the record id (see nameOf), `value` its raw
 * headline field (see valueOf), `source`/`at` its collection's source and read time (see sourceOf).
 * `fires` is exactly firesFrom(snapshot) filtered to this region — never fewer, never more. `moves` is
 * a copy of the region's move names (strings only; nothing is executed here).
 *
 * @param {import('../../src/feed/contract.js').Snapshot} snapshot
 * @param {string} [regionId] default 'R10'
 * @returns {{region: {id: string, key: string, name: string}|null,
 *   readings: {name: string, value: *, source: string, at: string}[],
 *   fires: import('../../src/feed/contract.js').Fire[], moves: string[]}}
 */
export function panelData(snapshot, regionId = DEFAULT_REGION) {
  const snap = snapshot && typeof snapshot === 'object' ? snapshot : {};
  const fromSnapshot = Array.isArray(snap.regions) ? snap.regions.find((r) => r?.id === regionId) : undefined;
  const found = fromSnapshot ?? REGIONS.find((r) => r.id === regionId) ?? null;
  const readings = [];
  for (const coll of COLLECTIONS) {
    const records = Array.isArray(snap[coll]) ? snap[coll] : [];
    const { source, at } = sourceOf(snap, coll);
    for (const rec of records) {
      if (!rec || rec.region !== regionId) continue;
      readings.push({ name: nameOf(rec), value: valueOf(coll, rec), source, at });
    }
  }
  const safe = {
    units: Array.isArray(snap.units) ? snap.units : [],
    jobs: Array.isArray(snap.jobs) ? snap.jobs : [],
    meters: Array.isArray(snap.meters) ? snap.meters : [],
    machines: Array.isArray(snap.machines) ? snap.machines : [],
    quests: Array.isArray(snap.quests) ? snap.quests : [],
  };
  const fires = firesFrom(safe).filter((f) => f.region === regionId);
  return {
    region: found ? { ...found } : null,
    readings,
    fires,
    moves: [...(MOVES_BY_REGION[regionId] ?? [])],
  };
}

/**
 * The panel as plain text: one "<name> = <value> [<source> @ <at>]" line per reading, joined with
 * newlines and no trailing newline, so a Suite port (or a log line) is a copy of this output. An empty
 * panel renders as the empty string.
 * @param {{readings?: {name: string, value: *, source: string, at: string}[]}|null} panel
 * @returns {string}
 */
export function renderText(panel) {
  const readings = Array.isArray(panel?.readings) ? panel.readings : [];
  return readings.map((r) => {
    const x = r ?? {};
    return `${x.name} = ${x.value} [${x.source} @ ${x.at}]`;
  }).join('\n');
}
