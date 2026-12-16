// Inventory panel for R6 THE GITHUB RUNNERS (row W-world-inventory-r6 t_2612152014546df969).
//
// One region's slice of the world as plain data: every unit, job, meter, machine and quest of the
// region present in a snapshot, each as a reading carrying the source and read time that fed its
// collection (snapshot.sources, keyed by collection — see src/feed/contract.js). A collection that
// names no source is flagged "missing-source" with a null read time: a number is never shown without
// its source, and no source or time is ever invented. Fires are the contract's firesFrom filtered to
// the region (never fewer fires than that rule). Moves are the region's real commands as data only —
// the ids of its jobs, in snapshot order (the plan section 2 names live on the hub, not in this clone;
// see README "DECIDED (moves source)" and CONTRACT ASK 1) — this piece executes nothing.
//
// Pure functions over a contract-valid snapshot (validateSnapshot); the snapshot is never mutated.

import { COLLECTIONS, REGION_IDS, firesFrom } from '../../src/feed/contract.js';

/** The flag a reading carries when its collection names no source in snapshot.sources. */
const MISSING_SOURCE = 'missing-source';

/**
 * The headline field whose current value is a record's reading, per collection: a unit is its alive
 * state, a job whether it is enabled, a meter its numeric value, a machine its state, a quest its
 * status. Values are carried exactly as cut (null stays null, false and 0 stay as cut).
 */
const VALUE_FIELD = Object.freeze({
  units: 'alive',
  jobs: 'enabled',
  meters: 'value',
  machines: 'state',
  quests: 'status',
});

/**
 * The {source, at} a collection's readings carry: the name and read time the snapshot itself names
 * for that collection, or the missing-source flag with a null read time when it names none (or names
 * a time with no source name). A named source with no read time keeps its name and a null time.
 * @param {{sources?: Record<string, {name?: string, at?: string|null}>}} snapshot
 * @param {string} coll one of COLLECTIONS
 * @returns {{source: string, at: string|null}}
 */
function sourceFor(snapshot, coll) {
  const entry = snapshot?.sources ? snapshot.sources[coll] : null;
  if (entry && typeof entry.name === 'string' && entry.name !== '') {
    return { source: entry.name, at: typeof entry.at === 'string' ? entry.at : null };
  }
  return { source: MISSING_SOURCE, at: null };
}

/**
 * One region's inventory panel from a snapshot: every entity of the region as a reading, the
 * region's fires, and its move names as data only.
 * @param {import('../../src/feed/contract.js').Snapshot} snapshot a contract-valid snapshot
 * @param {string} regionId region id from the contract (e.g. 'R6'); unknown ids throw RangeError
 * @returns {{region: string,
 *   readings: {name: string, value: unknown, source: string, at: string|null}[],
 *   fires: import('../../src/feed/contract.js').Fire[], moves: string[]}}
 */
export function panelData(snapshot, regionId) {
  if (!REGION_IDS.includes(regionId)) {
    throw new RangeError(`unknown region id: ${regionId}`);
  }
  const readings = [];
  for (const coll of COLLECTIONS) {
    const { source, at } = sourceFor(snapshot, coll);
    const field = VALUE_FIELD[coll];
    const records = Array.isArray(snapshot?.[coll]) ? snapshot[coll] : [];
    for (const rec of records) {
      if (!rec || rec.region !== regionId) continue;
      readings.push({ name: rec.id ?? null, value: rec[field] ?? null, source, at });
    }
  }
  const fires = firesFrom(snapshot).filter((f) => f.region === regionId);
  const jobs = Array.isArray(snapshot?.jobs) ? snapshot.jobs : [];
  const moves = jobs
    .filter((j) => j && j.region === regionId && typeof j.id === 'string')
    .map((j) => j.id);
  return { region: regionId, readings, fires, moves };
}

/**
 * A panel as plain text: one "<name> = <value> [<source> @ <at>]" line per reading, joined with
 * newlines and no trailing newline, so a Suite port is a copy. Null or missing values and read
 * times print as "null"; a flagged reading prints its missing-source flag. An empty panel
 * renders as the empty string. No DOM, no renderer.
 * @param {{readings?: {name: unknown, value: unknown, source: unknown, at: unknown}[]}} panel
 * @returns {string}
 */
export function renderText(panel) {
  const readings = Array.isArray(panel?.readings) ? panel.readings : [];
  return readings
    .map((r) => `${r.name ?? 'null'} = ${r.value ?? 'null'} [${r.source ?? MISSING_SOURCE} @ ${r.at ?? 'null'}]`)
    .join('\n');
}
