// inventory-r7: the region inventory panel. One reading per entity of a region (units, jobs, meters,
// machines, quests), each carrying the source and read time its collection names in snapshot.sources, plus
// the region's fires straight from the contract rule. Pure and total over contract-valid snapshots: it reads,
// never writes, and a Suite port is a copy of this file.
//
// The panel shows a source and an age for every number because the world draws nothing at rest and trusts
// nothing unsourced (contract header, src/feed/contract.js:5-8): a collection whose feed entry is absent or
// carries no non-empty name/at is flagged "missing-source" instead of being lent an invented provenance.
// Moves are data only and this piece executes nothing; the per-region table below is empty today because the
// plan section 2 list lives in the hub plan file, which is not in this repo (see README DECIDED / CONTRACT ASK).

import { REGIONS, COLLECTIONS, firesFrom } from '../../src/feed/contract.js';

/**
 * @typedef {{name: string, value: unknown, source: string, at: string}} Reading
 * @typedef {{region: {id: string, key: string, name: string}, readings: Reading[], fires: object[], moves: string[]}} Panel
 */

// Move names per region, as data only. Empty by DECIDED (README): engine publishes the plan section 2 list in
// the CONTRACT ASK, and the names land here, one row per region. Frozen so a caller cannot edit the table.
const MOVES_BY_REGION = Object.freeze({});

/**
 * A machine's reading: its raw telemetry in one fixed-order string, because a Machine has no single
 * `value` field as a Meter does. Fields the snapshot carries as null stay "null" — shown as absent,
 * never filled in. No temperature field exists in the Machine shape, so no heat is shown.
 * @param {object} m a Machine record
 * @returns {string}
 */
function machineValue(m) {
  return `${m.state} cpu=${m.cpu_pct} ram_free_gb=${m.ram_free_gb} ram_total_gb=${m.ram_total_gb} disk_free_gb=${m.disk_free_gb} gpu_pct=${m.gpu_pct}`;
}

// The primary raw field each collection's reading carries. Raw values only: nothing is computed, scaled
// or renamed, so a reading can always be checked back against its record.
const PRIMARY_VALUE = {
  units: (r) => r.alive,
  jobs: (r) => r.enabled,
  meters: (r) => r.value,
  machines: machineValue,
  quests: (r) => r.status,
};

/**
 * The provenance of one collection, copied from snapshot.sources only when the entry names both a
 * source and a read time. Anything less is flagged "missing-source": the recorded `at` string is still
 * copied when there is one (it is real, just unattributed), but no time is ever invented.
 * @param {object|undefined} sources snapshot.sources
 * @param {string} coll collection name
 * @returns {{source: string, at: string}}
 */
function provenance(sources, coll) {
  const e = sources?.[coll];
  const named = typeof e?.name === 'string' && e.name !== '' && typeof e?.at === 'string' && e.at !== '';
  return {
    source: named ? e.name : 'missing-source',
    at: typeof e?.at === 'string' ? e.at : '',
  };
}

/**
 * Build one region's inventory panel from a snapshot.
 * @param {import('../../src/feed/contract.js').Snapshot} snapshot the world snapshot
 * @param {string} regionId one of the contract's REGION_IDS (R1..R10)
 * @returns {Panel} a fresh {region, readings, fires, moves}; the snapshot is not mutated
 * @throws {Error} on an unknown region id — a panel for an invented region would be a lie with a header
 */
export function panelData(snapshot, regionId) {
  const region = REGIONS.find((r) => r.id === regionId);
  if (!region) throw new Error(`unknown region ${regionId}`);
  const readings = [];
  for (const coll of COLLECTIONS) {
    const { source, at } = provenance(snapshot.sources, coll);
    const rows = Array.isArray(snapshot[coll]) ? snapshot[coll] : [];
    for (const rec of rows) {
      if (rec.region !== regionId) continue;
      readings.push({ name: `${coll}:${rec.id}`, value: PRIMARY_VALUE[coll](rec), source, at });
    }
  }
  return {
    region: { ...region },
    readings,
    fires: firesFrom(snapshot).filter((f) => f.region === regionId),
    moves: [...(MOVES_BY_REGION[regionId] ?? [])],
  };
}

/**
 * Render a panel as plain text: one line per reading, `"<name> = <value> [<source> @ <at>]"`,
 * joined by newlines with no trailing newline. No DOM, no renderer — the Suite port copies this.
 * @param {Panel} panel a panel from panelData (any object with a readings list renders the same way)
 * @returns {string} "" for a panel with no readings
 */
export function renderText(panel) {
  return panel.readings.map((r) => `${r.name} = ${r.value} [${r.source} @ ${r.at}]`).join('\n');
}
