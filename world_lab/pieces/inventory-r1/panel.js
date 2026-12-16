// The inventory panel (row W-world-inventory-r1 t_261215201356a3adab): R1 ENGINE AND HUNTS, and
// generically every region of the world, as one plain inventory: every entity of the region present in a
// snapshot, one reading each, with the source that fed its collection and the time that source was read.
//
// - readings: one entry per unit/job/meter/machine/quest whose own `region` field equals the requested
//   region id, in contract collection order (units, jobs, meters, machines, quests) and snapshot order
//   within a collection. `name` is the record id; `value` is the record's headline field per collection
//   (unit `alive`, job `enabled`, meter `value`, machine `state`, quest `status` — a missing field reads
//   as null, never invented); `source` and `at` come from `snapshot.sources[collection]` ({name, at}).
// - a collection with no named source (no sources entry, or an entry naming nothing) yields
//   `source: 'missing-source'`, `at: null` — flagged, never a made-up source or time. A named source
//   whose `at` is the empty string (the snapshot's jobs feed) is carried faithfully as "".
// - fires: the contract's firesFrom(snapshot) filtered to this region, never fewer, never more.
// - moves: move names as data only. This module has no executor: a move is a string a caller may show,
//   and nothing here calls one. Only R1's names are defined in this piece (R1_MOVES); other regions
//   return an honest empty list until the contract names theirs (see README, CONTRACT ASK 1).
//
// Pure: reads the snapshot, never mutates it, no I/O, no DOM, so a Suite port is a copy.

import { COLLECTIONS, REGIONS, firesFrom } from '../../src/feed/contract.js';

/**
 * R1's move names (the engine lane: its hunts), as data only. Provisional in this piece because the
 * world plan's section 2 lives outside this repo (see README); the list is frozen and panelData returns
 * a copy, so no caller can rewrite it.
 */
export const R1_MOVES = Object.freeze(['start_hunt', 'pause_hunt', 'resume_hunt', 'stop_hunt']);

/** Move names by region id, for the regions this piece names. Regions absent here have no named moves. */
const MOVES_BY_REGION = Object.freeze({ R1: R1_MOVES });

/** The headline field whose value is an entity's reading, per contract collection. */
const VALUE_FIELD = Object.freeze({
  units: 'alive',
  jobs: 'enabled',
  meters: 'value',
  machines: 'state',
  quests: 'status',
});

/**
 * The source a collection's readings carry: {source, at} from snapshot.sources[collection], or the
 * missing-source flag when the collection names no source. A source is named only when its entry has a
 * non-blank string name; a named source keeps its `at` exactly as recorded ("" included), and a
 * non-string `at` on a named source reads as null rather than an invented time.
 * @param {Record<string, {name?: unknown, at?: unknown}>} sources snapshot.sources ({} when absent)
 * @param {string} coll collection key ('units' | 'jobs' | 'meters' | 'machines' | 'quests')
 * @returns {{source: string, at: string|null}}
 */
function sourceOf(sources, coll) {
  const entry = sources ? sources[coll] : undefined;
  const named = entry && typeof entry.name === 'string' && entry.name.trim() !== '';
  if (!named) return { source: 'missing-source', at: null };
  return { source: entry.name, at: typeof entry.at === 'string' ? entry.at : null };
}

/**
 * One region's inventory panel from a snapshot.
 * @param {import('../../src/feed/contract.js').Snapshot} snapshot contract-valid snapshot (missing
 *   collections read as empty, non-object entries skipped, missing sources as missing-source; the
 *   snapshot is never mutated)
 * @param {string} regionId region id from the contract's REGIONS ('R1' .. 'R10')
 * @returns {{region: string, readings: {name: string, value: unknown, source: string, at: string|null}[],
 *   fires: import('../../src/feed/contract.js').Fire[], moves: string[]}}
 * @throws {RangeError} when regionId is not a contract region id
 */
export function panelData(snapshot, regionId) {
  if (typeof regionId !== 'string' || !REGIONS.some((r) => r.id === regionId)) {
    throw new RangeError(`unknown region id: ${String(regionId)}`);
  }
  const snap = snapshot && typeof snapshot === 'object' ? snapshot : {};
  const sources = snap.sources && typeof snap.sources === 'object' ? snap.sources : {};

  const readings = [];
  const normalized = { ...snap, sources };
  for (const coll of COLLECTIONS) {
    // Non-object entries are not contract records: skip them for readings and for firesFrom alike, so a
    // malformed snapshot stays total instead of crashing inside the reference rule. On a contract-valid
    // snapshot this filter changes nothing.
    const records = (Array.isArray(snap[coll]) ? snap[coll] : []).filter(
      (r) => r && typeof r === 'object',
    );
    normalized[coll] = records;
    const { source, at } = sourceOf(sources, coll);
    const field = VALUE_FIELD[coll];
    for (const rec of records) {
      if (!rec || typeof rec !== 'object' || rec.region !== regionId) continue;
      readings.push({
        name: rec.id ?? null,
        value: rec[field] === undefined ? null : rec[field],
        source,
        at,
      });
    }
  }

  const fires = firesFrom(normalized).filter((f) => f.region === regionId);
  const named = MOVES_BY_REGION[regionId];
  return { region: regionId, readings, fires, moves: named ? [...named] : [] };
}

/**
 * A value as it prints in a renderText line: the value itself (null/absent prints 'null', never 0 and
 * never an invented reading).
 * @param {unknown} value
 * @returns {string}
 */
function printValue(value) {
  return value == null ? 'null' : String(value);
}

/**
 * The panel as plain text: one `<name> = <value> [<source> @ <at>]` line per reading, joined with
 * newlines and no trailing newline (an empty panel renders as the empty string). A null/absent `at`
 * prints empty after the `@`; a null value prints `null`. No DOM, no renderer.
 * @param {{readings?: {name: unknown, value: unknown, source: unknown, at: unknown}[]}} panel a panelData panel
 * @returns {string}
 */
export function renderText(panel) {
  const readings = panel && Array.isArray(panel.readings) ? panel.readings : [];
  return readings
    .map((r) => {
      const reading = r && typeof r === 'object' ? r : {};
      const name = reading.name == null ? 'null' : String(reading.name);
      const source = reading.source == null ? 'missing-source' : String(reading.source);
      const at = reading.at == null ? '' : String(reading.at);
      return `${name} = ${printValue(reading.value)} [${source} @ ${at}]`;
    })
    .join('\n');
}
