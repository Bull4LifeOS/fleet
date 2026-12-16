// The R3 inventory panel (region R3, THE SUITE AND THE SITE): every reading of the region with its
// source and age, as data only. Reads the world through the engine's contract shapes, so a port into
// the Suite is a copy. This piece executes nothing: moves are names, fires are the contract's rule.
import { COLLECTIONS, REGIONS, firesFrom } from '../../src/feed/contract.js';

/** The flag a reading carries when its collection names no source: flagged, never invented. */
export const MISSING_SOURCE = 'missing-source';

/**
 * The region's move names as data only (plan section 2). The plan file is external to this repo
 * (see README CONTRACT ASK 1), so the R3 names shipped here are grounded in the operations the
 * snapshot itself lists for R3: 'publish site' (the `*_publish` jobs), 'land site change'
 * (`site_land`), 'mirror suite' (`suite_mirror`), 'walk suite' (`suite_walk`). Regions other
 * than R3 return [] until their own inventory piece or the contract names theirs. Frozen so a
 * caller can never poison the next panel; panelData copies the array per call.
 */
export const REGION_MOVES = Object.freeze({
  R3: Object.freeze(['publish site', 'land site change', 'mirror suite', 'walk suite']),
});

// The one headline field each collection's reading carries, copied as-is from the record
// (a meter's own `value` field included; null stays null): the panel inventories readings,
// it never computes a number of its own.
const HEADLINE = { units: 'alive', jobs: 'enabled', meters: 'value', machines: 'state', quests: 'status' };

/**
 * The source and read time a collection's readings carry, verbatim from snapshot.sources.
 * An absent entry, or an entry with no name, is no source: the reading is flagged
 * `missing-source` with `at: null` rather than given a made-up source or time. A named
 * entry keeps its `at` faithful — including the snapshot jobs feed's empty string — and
 * a named entry with no time reads `at: null`, never the snapshot's own time.
 */
function sourceOf(snapshot, coll) {
  const entry = snapshot.sources?.[coll];
  if (!entry || typeof entry.name !== 'string' || entry.name === '') {
    return { source: MISSING_SOURCE, at: null };
  }
  return { source: entry.name, at: typeof entry.at === 'string' ? entry.at : null };
}

/**
 * A copy of the region record `{id, key, name}` for regionId: the snapshot's own record
 * when it carries one, else the contract's canonical REGIONS. Unknown ids are refused
 * with a RangeError rather than fabricated.
 */
function regionRecord(snapshot, regionId) {
  const fromSnapshot = Array.isArray(snapshot.regions) ? snapshot.regions.find((r) => r && r.id === regionId) : undefined;
  const rec = fromSnapshot ?? REGIONS.find((r) => r.id === regionId);
  if (!rec) throw new RangeError(`unknown region ${regionId}`);
  return { id: rec.id, key: rec.key, name: rec.name };
}

/**
 * Build one region's inventory panel from a snapshot.
 *
 * @param {object} snapshot - a contract Snapshot (collections plus `sources` and `regions`).
 * @param {string} regionId - a region id such as 'R3'.
 * @returns {{region: {id:string, key:string, name:string},
 *   readings: {name:string, value:*, source:string, at:string|null}[],
 *   fires: object[], moves: string[]}}
 *   `readings` holds one entry per unit/job/meter/machine/quest of this region present in
 *   the snapshot, in contract collection order (units, jobs, meters, machines, quests),
 *   snapshot order within a collection; `name` is the record id and `value` its headline
 *   field. `fires` is `firesFrom(snapshot)` filtered to this region, exactly. `moves` are
 *   the region's move names as plain strings — data only, nothing is executed.
 * @throws {TypeError} when snapshot is not an object.
 * @throws {RangeError} when regionId names no known region.
 * The snapshot is never mutated; a missing collection reads as empty.
 */
export function panelData(snapshot, regionId) {
  if (!snapshot || typeof snapshot !== 'object') throw new TypeError('panelData needs a snapshot object');
  const region = regionRecord(snapshot, regionId);
  const collections = {};
  for (const coll of COLLECTIONS) collections[coll] = Array.isArray(snapshot[coll]) ? snapshot[coll] : [];

  const readings = [];
  for (const coll of COLLECTIONS) {
    const { source, at } = sourceOf(snapshot, coll);
    for (const rec of collections[coll]) {
      if (!rec || rec.region !== regionId) continue;
      readings.push({ name: rec.id, value: rec[HEADLINE[coll]], source, at });
    }
  }

  const fires = firesFrom({ ...snapshot, ...collections }).filter((f) => f.region === regionId);
  const moves = [...(REGION_MOVES[regionId] ?? [])];
  return { region, readings, fires, moves };
}

/**
 * Render a panel as plain text: one `"<name> = <value> [<source> @ <at>]"` line per
 * reading, joined with '\n' (no trailing newline; an empty panel renders ''). No DOM,
 * no renderer, so a Suite port is a copy of this function.
 *
 * @param {{readings: {name:string, value:*, source:string, at:string|null}[]}} panel
 * @returns {string}
 * @throws {TypeError} when panel carries no readings array.
 */
export function renderText(panel) {
  if (!panel || !Array.isArray(panel.readings)) throw new TypeError('renderText needs a panel with a readings array');
  return panel.readings.map((r) => `${r.name} = ${r.value} [${r.source} @ ${r.at}]`).join('\n');
}
