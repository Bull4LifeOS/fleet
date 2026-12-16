// Inventory panel for one world region (row W-world-inventory-r8): every reading of the
// region with its source and source time, the region's fires, and its move names as data.
//
// The piece reads the world only through the contract shapes (src/feed/contract.js): region
// ids (REGION_IDS, derived from REGIONS) and collection order (COLLECTIONS) come from the
// contract, fires from firesFrom, and every
// reading's source/at is copied from snapshot.sources[collection] — never invented. A
// collection that names no source yields readings flagged 'missing-source' instead of a
// made-up source. Moves are strings in a frozen table; this piece executes nothing.
//
// Why one value per record: the panel line is "<name> = <value> [<source> @ <at>]", so each
// record contributes its primary field (unit alive, job enabled, meter value, machine state,
// quest status) raw and untransformed — a null meter value stays null here and prints as
// 'null' in renderText, exactly as recorded.

import { COLLECTIONS, REGION_IDS, firesFrom } from '../../src/feed/contract.js';

/**
 * Move names per region, as data only (strings; nothing here executes them).
 *
 * The world plan's section-2 move list is not part of this checkout (see README
 * CONTRACT ASK), so R8 carries provisional board-transition names in the snapshot's
 * snake_case id style, derived from the quest lifecycle the contract's QUEST_STATUS names
 * (claim/release todo <-> claimed, block/unblock, complete -> done, void) plus the board
 * operations spawn (a new row) and assign, which have no status of their own. Every other
 * region is an empty list in this piece rather
 * than invented names; engine supplies the exact names and this table is the one place
 * to replace.
 */
export const MOVES_BY_REGION = Object.freeze({
  R8: Object.freeze([
    'spawn_quest',
    'claim_quest',
    'release_quest',
    'assign_quest',
    'block_quest',
    'unblock_quest',
    'complete_quest',
    'void_quest',
  ]),
});

// Each collection's primary field, i.e. the reading's value. Raw record fields only.
const VALUE_FIELD = Object.freeze({
  units: 'alive',
  jobs: 'enabled',
  meters: 'value',
  machines: 'state',
  quests: 'status',
});

/**
 * Build one region's inventory panel from a snapshot. Pure: never mutates the snapshot,
 * and every call returns fresh arrays/objects.
 * @param {object} snapshot  A contract Snapshot (partial snapshots read missing
 *   collections as empty, so a feed cut with fewer collections cannot crash the panel).
 * @param {string} regionId  One of the contract's REGION_IDS ('R8' = the board and the plan).
 * @returns {{region: string, readings: {name: string, value: unknown, source: string, at: unknown}[],
 *   fires: ReturnType<typeof firesFrom>, moves: string[]}}
 *   `region` is the id string (the contract spells region as an id everywhere);
 *   `readings` holds one entry per unit/job/meter/machine/quest of the region in contract
 *   collection order, snapshot order within a collection, with source/at copied from
 *   snapshot.sources[collection] (or source 'missing-source' when the collection names
 *   no usable source); `fires` is firesFrom filtered to the region; `moves` is a copy of
 *   the region's move names.
 * @throws {TypeError} when snapshot is not an object.
 * @throws {RangeError} when regionId is not a known region id.
 */
export function panelData(snapshot, regionId) {
  if (!snapshot || typeof snapshot !== 'object') {
    throw new TypeError('panelData: snapshot is required');
  }
  if (!REGION_IDS.includes(regionId)) {
    throw new RangeError(`panelData: unknown region id: ${regionId}`);
  }

  const sources = snapshot.sources ?? {};
  const readings = [];
  for (const coll of COLLECTIONS) {
    const src = sources[coll];
    const source = src && typeof src.name === 'string' && src.name !== '' ? src.name : 'missing-source';
    const at = src?.at ?? null;
    const field = VALUE_FIELD[coll];
    for (const rec of snapshot[coll] ?? []) {
      if (rec.region !== regionId) continue;
      readings.push({ name: rec.id, value: rec[field], source, at });
    }
  }

  // firesFrom walks units/meters/machines/quests directly; hand it a normalised view so a
  // partial snapshot (missing, null or undefined collections) reads as empty collections
  // instead of throwing mid-panel. The input snapshot itself is never touched.
  const normalised = { ...snapshot };
  for (const coll of COLLECTIONS) {
    if (!Array.isArray(normalised[coll])) normalised[coll] = [];
  }
  const fires = firesFrom(normalised).filter((f) => f.region === regionId);

  return {
    region: regionId,
    readings,
    fires,
    moves: [...(MOVES_BY_REGION[regionId] ?? [])],
  };
}

/**
 * Render a panel as plain text: one line per reading,
 * "<name> = <value> [<source> @ <at>]", joined with '\n' and no trailing newline.
 * Literal substitution of the reading fields (null prints 'null', an empty at prints
 * empty) so the text always shows exactly what the panel carries. An empty panel
 * renders as ''.
 * @param {{readings: {name: string, value: unknown, source: string, at: unknown}[]}} panel
 *   A panel as returned by panelData (any object with a readings array renders the same way).
 * @returns {string}
 * @throws {TypeError} when panel has no readings array.
 */
export function renderText(panel) {
  if (!panel || !Array.isArray(panel.readings)) {
    throw new TypeError('renderText: panel.readings array is required');
  }
  return panel.readings.map((r) => `${r.name} = ${r.value} [${r.source} @ ${r.at}]`).join('\n');
}
