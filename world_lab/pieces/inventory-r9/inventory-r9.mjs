// The R9 MODELS AND KEYS inventory panel (row W-world-inventory-r9 t_26121520151186e1d5, 2026-12-16).
//
// One panel per world region: every entity of the region present in the snapshot as a reading, each
// carrying the source that collection was read from and the time it was read — the world's rule that a
// number without its source and age is not shown (world_lab/README.md: "each number with its source and
// its age"). R9 is "Models and keys (names only)" (src/feed/contract.js), so a unit's reading value is
// its model name; no key value exists in the snapshot and none is ever shown by this piece.
//
// The panel is plain data plus a plain-text rendering, so a Suite port is a copy: this piece executes
// nothing (moves are data only) and never mutates the snapshot it reads.

import { COLLECTIONS, REGIONS, firesFrom } from '../../src/feed/contract.js';

/** The flag a reading carries in place of a source name or read time the snapshot does not have. */
export const MISSING_SOURCE = 'missing-source';

/** The region this piece exists for; panelData defaults to it when no region id is passed. */
const DEFAULT_REGION = 'R9';

/**
 * The move names of each region, from plan section 2, as data only — a later piece executes them, this
 * one never does. The plan lives on the hub and no move list is in this repo's contract yet (measured
 * 2026-12-16; see this piece's README CONTRACT ASK), so the map is empty rather than filled with
 * invented names: panelData returns [] until the contract carries the list.
 */
const MOVES_BY_REGION = Object.freeze({});

/**
 * The headline value of one record, by collection: the one field a reader of the region asks about first.
 * A unit's model name (names only), a job's enabled state, a meter's numeric value, a machine's state,
 * a quest's status. A unit whose model name is empty falls back to its alive state, so a reading never
 * shows an empty value for a record the contract allows.
 * @param {string} coll one of the contract's COLLECTIONS
 * @param {object} rec the entity record
 * @returns {string|number|null}
 */
function valueOf(coll, rec) {
  switch (coll) {
    case 'units':
      return typeof rec.model === 'string' && rec.model !== '' ? rec.model : (rec.alive ?? '');
    case 'jobs':
      return rec.enabled ? 'enabled' : 'disabled';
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
 * quests), snapshot order within a collection; `name` is the record id, `value` its headline field
 * (see valueOf), `source`/`at` its collection's source and read time (see sourceOf). `fires` is exactly
 * firesFrom(snapshot) filtered to this region — never fewer, never more. `moves` is a copy of the
 * region's move names (strings only; nothing is executed here).
 *
 * @param {import('../../src/feed/contract.js').Snapshot} snapshot
 * @param {string} [regionId] default 'R9'
 * @returns {{region: {id: string, key: string, name: string}|null,
 *   readings: {name: string, value: string|number|null, source: string, at: string}[],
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
      readings.push({ name: rec.id, value: valueOf(coll, rec), source, at });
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
 * @param {{readings?: {name: string, value: string|number|null, source: string, at: string}[]}|null} panel
 * @returns {string}
 */
export function renderText(panel) {
  const readings = Array.isArray(panel?.readings) ? panel.readings : [];
  return readings.map((r) => {
    const x = r ?? {};
    return `${x.name} = ${x.value} [${x.source} @ ${x.at}]`;
  }).join('\n');
}
