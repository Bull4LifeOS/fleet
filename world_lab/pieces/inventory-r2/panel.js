// Inventory panel for one world region (row W-world-inventory-r2): every reading of the region with its
// source and age, as data only. Built for R2 THE BOT AND THE FUND (read-only: this panel never proposes
// an action on the bot or the fund), generic over the ten contract regions so the bench can build all ten.
//
// Rules the panel keeps (the row brief):
// - one reading per unit/job/meter/machine/quest of the region present in the snapshot — no entity of
//   another region, none lost;
// - every reading carries {name, value, source, at}: name is the record id, value is the record's own
//   headline field copied as-is (never computed, null stays null), and source/at come verbatim from
//   snapshot.sources[collection] — a number never appears without its source. A collection naming no
//   source flags 'missing-source' instead of inventing one (an empty at with a named source, as the
//   snapshot's jobs feed, is kept empty, never filled in);
// - fires are exactly firesFrom(snapshot) filtered to the region (the contract's rule, never fewer);
// - moves are strings only, data for a future Suite port — this piece executes nothing, and R2 being
//   read-only lists none (see README CONTRACT ASK: no per-region move list exists in the contract).
import { COLLECTIONS, REGIONS, firesFrom } from '../../src/feed/contract.js';

/** The flag a reading carries when its collection named no source in snapshot.sources. */
export const MISSING_SOURCE = 'missing-source';

// The headline field each collection's panel shows as its reading's value: the record's own current
// state (alive/enabled/state/status), or its measured value for meters. Copied as-is, never derived.
const HEADLINE = Object.freeze({
  units: 'alive',
  jobs: 'enabled',
  meters: 'value',
  machines: 'state',
  quests: 'status',
});

// Data-only move names per region (plan section 2). The contract carries no move list and R2 is
// read-only, so every region lists none here; a name enters only with the contract (README CONTRACT ASK).
const MOVES_BY_REGION = Object.freeze({});

// The source that fed a collection, verbatim from snapshot.sources; the missing-source flag (with a
// null at) when the entry is absent or names nothing. Never invents a source or a time.
function sourceOf(snapshot, coll) {
  const entry = snapshot?.sources?.[coll];
  if (entry && typeof entry.name === 'string' && entry.name !== '') {
    return { source: entry.name, at: entry.at ?? null };
  }
  return { source: MISSING_SOURCE, at: null };
}

// The region record for an id (a string, or a record/`{id}`): the snapshot's own entry first, else the
// contract's REGIONS. Unknown ids are a caller error, refused loudly (RangeError, the sibling convention).
function regionRecord(snapshot, regionId) {
  const id = typeof regionId === 'string' ? regionId : regionId?.id;
  if (typeof id !== 'string' || id === '') throw new RangeError(`unknown region id: ${regionId}`);
  const found = (snapshot?.regions ?? []).find((r) => r?.id === id) ?? REGIONS.find((r) => r.id === id);
  if (!found) throw new RangeError(`unknown region id: ${id}`);
  return { ...found };
}

/**
 * The inventory panel of one region: every entity of the region in the snapshot as a sourced reading,
 * the region's fires, and its data-only move names. Pure: the snapshot is never mutated, and the
 * returned region/readings/moves are fresh objects the caller may change freely.
 * @param {import('../../src/feed/contract.js').Snapshot} snapshot
 * @param {string|{id: string}} regionId  Region id ('R2') or a region record.
 * @returns {{region: {id: string, key: string, name: string},
 *   readings: {name: string, value: unknown, source: string, at: string|null}[],
 *   fires: import('../../src/feed/contract.js').Fire[], moves: string[]}}
 */
export function panelData(snapshot, regionId) {
  if (!snapshot || typeof snapshot !== 'object') throw new TypeError('panelData needs a snapshot object');
  const region = regionRecord(snapshot, regionId);
  // Tolerate collections a minimal (synthetic) snapshot omitted; the contract snapshot names all five.
  const colls = {};
  for (const coll of COLLECTIONS) colls[coll] = Array.isArray(snapshot[coll]) ? snapshot[coll] : [];

  const readings = [];
  for (const coll of COLLECTIONS) {
    const { source, at } = sourceOf(snapshot, coll);
    for (const rec of colls[coll]) {
      if (rec?.region !== region.id) continue;
      readings.push({ name: rec.id, value: rec[HEADLINE[coll]] ?? null, source, at });
    }
  }

  const fires = firesFrom({ ...snapshot, ...colls }).filter((f) => f.region === region.id);
  const moves = [...(MOVES_BY_REGION[region.id] ?? [])];
  return { region, readings, fires, moves };
}

/**
 * The panel as plain text: one `"<name> = <value> [<source> @ <at>]"` line per reading, joined with
 * '\n', no trailing newline (an empty panel renders ''). No DOM, no renderer — a Suite port is a copy.
 * @param {{readings: {name: string, value: unknown, source: string, at: string|null}[]}} panel
 * @returns {string}
 */
export function renderText(panel) {
  if (!panel || !Array.isArray(panel.readings)) throw new TypeError('renderText needs a panel with a readings array');
  return panel.readings.map((r) => `${r.name} = ${r.value} [${r.source} @ ${r.at}]`).join('\n');
}
