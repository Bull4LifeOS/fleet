// Inventory panel for one world region (row W-world-inventory-r5, this piece owns R5 THE PHONES):
// every reading of the region with its source and age, as plain data a Suite port can copy verbatim.
// Readings are built only from the snapshot's own records and snapshot.sources — a number never appears
// without the source that fed its collection, and a collection with no usable source is flagged
// missing-source instead of being given an invented name or time. Fires are the contract's own
// firesFrom filtered to the region (never recomputed, never fewer). Moves are data only: this piece
// executes nothing. Pure functions, no DOM, no renderer, no I/O.
import { COLLECTIONS, REGION_IDS, firesFrom } from '../../src/feed/contract.js';

/**
 * Plan section 2 move names per region, as data only. This context's clone does not carry the plan
 * (`hub engine/current/plan/world-master-plan.md`, contract.js:2), so R5's names are taken from the
 * phone operations present in the snapshot's R5 jobs — wake/fill the phone seats, keep the phone
 * awake, keep adb alive, check idle phones (`phone_seats`, `phone_fill`, `phone_keep`,
 * `phone_adb_keep`, `phone_idle_alarm`). Engine confirms or replaces this table against the plan
 * (see README CONTRACT ASK 1); until a region's own piece lands, its panel carries no moves.
 */
export const MOVES_BY_REGION = Object.freeze({
  R5: Object.freeze([
    'wake_phone_seat',
    'fill_phone_seat',
    'keep_phone_awake',
    'phone_adb_keepalive',
    'check_phone_idle',
  ]),
});

// One reading per record: the value is the record's own state field, the name mirrors the contract's
// fire ids (`meter:<id>`, `unit:<id>`, ...) so the same id in two collections (the phone_seats job
// and meter) stays two distinct readings. A null meter value stays null — never dressed up as 0.
const SINGULAR = Object.freeze({
  units: 'unit', jobs: 'job', meters: 'meter', machines: 'machine', quests: 'quest',
});
const VALUE_OF = Object.freeze({
  units: (r) => r.alive,
  jobs: (r) => r.enabled,
  meters: (r) => r.value,
  machines: (r) => r.state,
  quests: (r) => r.status,
});

/**
 * The provenance of one reading. A complete source entry (a name and a read time) is copied
 * verbatim. An incomplete one is flagged `missingSource: true` and its time becomes null — never
 * an invented one, and never half-copied: with no recorded name (the hud `sourceOf` rule, whose
 * 'unknown' fallback discards the entry wholesale) the source reads 'missing-source' and any time
 * goes with it; with a recorded name but no read time (the cut snapshot's jobs source) the real
 * name is kept and only the time is null. The flag key appears only on flagged readings, so clean
 * readings carry exactly {name, value, source, at}.
 * @param {object|undefined} sources  snapshot.sources, keyed by collection
 * @param {string} coll  collection key ('units' | 'jobs' | 'meters' | 'machines' | 'quests')
 * @returns {{source: string, at: string|null, missingSource?: true}}
 */
function provenance(sources, coll) {
  const entry = sources && typeof sources === 'object' ? sources[coll] : null;
  const hasName = !!entry && typeof entry.name === 'string' && entry.name !== '';
  const hasAt = !!entry && typeof entry.at === 'string' && entry.at !== '';
  if (hasName && hasAt) return { source: entry.name, at: entry.at };
  return {
    source: hasName ? entry.name : 'missing-source',
    at: null,
    missingSource: true,
  };
}

/**
 * Build the inventory panel of one region from a snapshot: {region, readings, fires, moves}.
 * readings — one per unit/job/meter/machine/quest record of the region, in contract collection
 * order then snapshot order, each {name, value, source, at} (plus missingSource when flagged);
 * fires — firesFrom(snapshot) filtered to the region, exactly the contract rule's fires;
 * moves — the region's move names as a fresh string array (data only, nothing executed);
 * region — the region id echoed back. Missing collections/sources and non-object records in a
 * partial snapshot read as empty/flagged rather than throwing, because a panel must never invent
 * data to fill a gap.
 * @param {object} snapshot  a contract Snapshot (src/feed/contract.js)
 * @param {string} regionId  a contract region id ('R1'..'R10'; this piece owns 'R5')
 * @returns {{region: string, readings: object[], fires: object[], moves: string[]}}
 * @throws {TypeError} when snapshot is missing/not an object
 * @throws {RangeError} when regionId is not a contract region id
 */
export function panelData(snapshot, regionId) {
  if (!snapshot || typeof snapshot !== 'object') {
    throw new TypeError('panelData: snapshot required');
  }
  if (!REGION_IDS.includes(regionId)) {
    throw new RangeError(`panelData: unknown region ${regionId}`);
  }
  // Normalise once for both the readings walk and firesFrom, which trusts array collections of
  // record objects: a partial snapshot's missing collections become empty and non-object records
  // drop out, instead of throwing or minting readings from nothing.
  const snap = { ...snapshot };
  for (const coll of COLLECTIONS) {
    snap[coll] = Array.isArray(snapshot[coll])
      ? snapshot[coll].filter((r) => !!r && typeof r === 'object')
      : [];
  }

  const readings = [];
  for (const coll of COLLECTIONS) {
    const prov = provenance(snapshot.sources, coll);
    for (const rec of snap[coll]) {
      if (rec.region !== regionId) continue;
      readings.push({
        name: `${SINGULAR[coll]}:${rec.id}`,
        value: VALUE_OF[coll](rec),
        source: prov.source,
        at: prov.at,
        ...(prov.missingSource ? { missingSource: true } : {}),
      });
    }
  }

  return {
    region: regionId,
    readings,
    fires: firesFrom(snap).filter((f) => f.region === regionId),
    moves: [...(MOVES_BY_REGION[regionId] ?? [])],
  };
}

/**
 * Render a panel as plain text: one `"<name> = <value> [<source> @ <at>]"` line per reading,
 * joined with '\n' and no trailing newline (empty string when there are no readings). Values print as
 * recorded — a null meter value or a missing read time prints `null`, never an invented number.
 * Duck-typed over panel.readings so a Suite port can render a panel built anywhere.
 * @param {{readings?: object[]}} panel  a panel from panelData (or any readings-shaped object)
 * @returns {string}
 */
export function renderText(panel) {
  const readings = panel && Array.isArray(panel.readings) ? panel.readings : [];
  return readings
    .map((r) => `${r.name} = ${r.value} [${r.source} @ ${r.at}]`)
    .join('\n');
}
