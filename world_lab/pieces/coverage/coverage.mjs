// The coverage report (row SL-X W-world-g12 t_261216031635f38699): one join over the
// ten inventory panels r1..r10 answering the world's first done measure — every
// system, agent, job, meter and open row is in the world, and a missing one is counted.
//
// How the join works, and why each gap is counted once:
// - Each region is read through its OWNING piece (`panelData(snapshot, ownRegionId)`
//   called exactly once per region). Calling one generic piece for all ten regions
//   would lose the other owners' move tables and re-count every record ten times.
// - The expected side is derived independently, straight off the snapshot: one entry
//   per record of the five contract collections. A record belongs to exactly one
//   region (its own `region` field) or to none (invalid/missing region, or malformed:
//   non-object, or no non-empty string id). Those cases are disjoint by construction, so
//   the total in `gaps` counts each uncovered record once — an unmapped unit appears
//   in `unmappedUnits` (the listing) but is one gap entry, not two.
// - Present readings are matched to expected records per region as multisets on the
//   record id, in the form its owning panel writes names: a panel that prefixes a
//   name (r4 `<collection>/`, r5 `<singular>:`, r7 `<collection>:`) prefers the
//   prefix's collection when it matches, then the full name, then the stripped id —
//   so a leftover names its own collection even when an id repeats across collections.
//   A panel that names a reading with the record id verbatim (the other seven) is
//   never stripped, so a bare id that merely looks prefixed (a unit `unit:5` beside a
//   unit `5`) matches whole and neither a record nor a reading is left over.
//   Values are never compared across pieces (r4 composites and r9 model names would
//   poison the join); counts and ids are the join-safe invariants. Leftover expected
//   records are `missing`, leftover readings are `extra` — again disjoint, each
//   counted once.
// - Readings whose collection source is incomplete (source 'missing-source', or a read
//   time that is '', null, absent, or the 'missing-source' flag itself — the siblings
//   spell the same hole four ways) are counted in `missingSourceReadings`: the entity
//   IS in the world with a visible hole, so it is reported, not counted as a gap
//   (DECIDED in README). On the cut snapshot that is every jobs reading (239 readings,
//   one collection-level hole: the jobs feed names no read time).
//
// Pure: reads the snapshot, never mutates it, no I/O, no DOM, no timers and no
// requestAnimationFrame loop — at rest this piece draws nothing, and a Suite port is
// a copy. Panels are called on a normalised view (all five collections present as
// arrays of object records with string ids) so a partial snapshot stays total; the
// records excluded from that view are exactly the malformed ones counted as gaps.

import { COLLECTIONS, REGIONS, REGION_IDS } from '../../src/feed/contract.js';
import { panelData as panelR1 } from '../inventory-r1/panel.js';
import { panelData as panelR2 } from '../inventory-r2/panel.js';
import { panelData as panelR3 } from '../inventory-r3/panel.mjs';
import { panelData as panelR4 } from '../inventory-r4/panel.mjs';
import { panelData as panelR5 } from '../inventory-r5/panel.mjs';
import { panelData as panelR6 } from '../inventory-r6/panel.mjs';
import { panelData as panelR7 } from '../inventory-r7/inventory.mjs';
import { panelData as panelR8 } from '../inventory-r8/panel.js';
import { panelData as panelR9 } from '../inventory-r9/inventory-r9.mjs';
import { panelData as panelR10, hqData } from './inventory-r10.mjs';

/**
 * The owning inventory panel per region id, called once per region by the join, with
 * the one fact about it the matcher needs: does it put a collection prefix before a
 * record id? r4 writes `<collection>/`, r5 `<singular>:` and r7 `<collection>:`, while
 * the other seven panels name a reading with the record id verbatim. The join asks the
 * owner which form it emits rather than guessing from the name's appearance, because a
 * bare id and a prefixed name look the same — a unit whose id is `unit:5` reads exactly
 * like a prefixed id, and guessing is what reported it as missing-plus-extra.
 */
const OWNERS = Object.freeze({
  R1: { panel: panelR1, prefixes: false },
  R2: { panel: panelR2, prefixes: false },
  R3: { panel: panelR3, prefixes: false },
  R4: { panel: panelR4, prefixes: true },
  R5: { panel: panelR5, prefixes: true },
  R6: { panel: panelR6, prefixes: false },
  R7: { panel: panelR7, prefixes: true },
  R8: { panel: panelR8, prefixes: false },
  R9: { panel: panelR9, prefixes: false },
  R10: { panel: panelR10, prefixes: false },
});

/**
 * Name prefixes the sibling panels put before a record id, with the collection each
 * encodes: r4 `<collection>/`, r5 `<singular>:`, r7 `<collection>:`.
 */
const PREFIXES = Object.freeze([
  ...COLLECTIONS.flatMap((c) => [[`${c}/`, c], [`${c}:`, c]]),
  ['unit:', 'units'], ['job:', 'jobs'], ['meter:', 'meters'],
  ['machine:', 'machines'], ['quest:', 'quests'],
]);

/**
 * Parse a reading name into the id it names and the collection its prefix encodes
 * (null for a bare id) — but only when the owning panel really prefixes a name. A panel
 * that names a reading with the record id verbatim gets the name back whole: stripping a
 * prefix off it would turn a bare id that merely looks prefixed into a shorter id and
 * let it steal that shorter id's record, reporting one missing plus one extra.
 * @param {unknown} name a reading's `name`
 * @param {boolean} [prefixed] whether the owning panel prefixes a name
 * @returns {{id: string, collectionHint: string|null}}
 */
function parseReadingName(name, prefixed = false) {
  if (typeof name !== 'string') return { id: '', collectionHint: null };
  if (!prefixed) return { id: name, collectionHint: null };
  for (const [prefix, coll] of PREFIXES) {
    if (name.startsWith(prefix) && name.length > prefix.length) {
      return { id: name.slice(prefix.length), collectionHint: coll };
    }
  }
  return { id: name, collectionHint: null };
}

/**
 * Whether a reading's provenance is incomplete under any sibling's spelling of the
 * hole: flagged source, flagged/absent extra key (r5's `missingSource`), or a read
 * time that is '', null, undefined or the 'missing-source' flag itself.
 * @param {{source?: unknown, at?: unknown, missingSource?: unknown}} reading
 * @returns {boolean}
 */
function isMissingSource(reading) {
  if (!reading || typeof reading !== 'object') return true;
  if (reading.missingSource === true) return true;
  if (reading.source == null || reading.source === '' || reading.source === 'missing-source') return true;
  return reading.at == null || reading.at === '' || reading.at === 'missing-source';
}

/**
 * The coverage report over inventory-r1..r10 for one snapshot.
 * @param {import('../../src/feed/contract.js').Snapshot} snapshot
 * @returns {{
 *   regions: {id: string, region: {id: string, key: string, name: string}, expected: number,
 *     present: number, counts: Record<string, number>,
 *     missing: {collection: string, id: string}[], extra: {name: unknown}[],
 *     fires: number, moves: number, unitsMapped: number, missingSourceReadings: number}[],
 *   unmappedUnits: {id: string, region: unknown}[],
 *   unmappedRecords: {collection: string, id: string|null, region: unknown}[],
 *   totals: {records: number, recordsMapped: number, readingsPresent: number,
 *     readingsMissing: number, readingsExtra: number, units: number, unitsMapped: number,
 *     unitsUnmapped: number, fires: number, moves: number, missingSourceReadings: number},
 *   hq: {focus: string|null, openAsks: number, correctionsByKind: null},
 *   gaps: object[], gapCount: number}}
 *   `gaps` holds one entry per uncovered record/reading, disjoint by kind:
 *   'unmapped-record' (no valid region or malformed), 'missing-reading' (expected in
 *   its region, not emitted by the owning panel), 'extra-reading' (emitted, matches no
 *   record). `gapCount` is `gaps.length` — each gap counted once.
 * @throws {TypeError} when snapshot is missing/not an object
 */
export function coverageData(snapshot) {
  if (!snapshot || typeof snapshot !== 'object') {
    throw new TypeError('coverageData: snapshot required');
  }

  // Universe: every record of the five collections, raw. Malformed records (non-object
  // or no non-empty string id) and records in no contract region are unmapped gaps,
  // each once; the normalised view handed to the panels keeps only well-formed object
  // records and a regions list only when the snapshot carries a real array (a stray
  // non-array would crash a sibling panel that trusts it).
  const rawRecords = [];
  const normalized = { ...snapshot };
  if (!Array.isArray(snapshot.regions)) delete normalized.regions;
  for (const coll of COLLECTIONS) {
    const list = Array.isArray(snapshot[coll]) ? snapshot[coll] : [];
    normalized[coll] = list.filter(
      (r) => r && typeof r === 'object' && typeof r.id === 'string' && r.id !== '',
    );
    for (const rec of list) rawRecords.push({ collection: coll, rec });
  }

  const gaps = [];
  const unmappedRecords = [];
  const unmappedUnits = [];
  const expectedByRegion = new Map(REGION_IDS.map((id) => [id, []]));
  const countsByRegion = new Map(REGION_IDS.map((id) => [id, Object.fromEntries(COLLECTIONS.map((c) => [c, 0]))]));
  let unitsTotal = 0;
  let unitsMapped = 0;

  for (const { collection, rec } of rawRecords) {
    const id = rec && typeof rec === 'object' && typeof rec.id === 'string' && rec.id !== '' ? rec.id : null;
    const region = rec && typeof rec === 'object' ? rec.region : undefined;
    if (collection === 'units') unitsTotal += 1;
    if (id === null || !REGION_IDS.includes(region)) {
      const entry = { collection, id, region };
      unmappedRecords.push(entry);
      gaps.push({ kind: 'unmapped-record', ...entry });
      if (collection === 'units') unmappedUnits.push({ id, region });
      continue;
    }
    expectedByRegion.get(region).push({ collection, id });
    countsByRegion.get(region)[collection] += 1;
    if (collection === 'units') unitsMapped += 1;
  }

  const regions = [];
  let readingsPresent = 0;
  let readingsMissing = 0;
  let readingsExtra = 0;
  let firesTotal = 0;
  let movesTotal = 0;
  let missingSourceTotal = 0;

  for (const reg of REGIONS) {
    const id = reg.id;
    // Region wording: the snapshot's own regions first (the feed is the authority on
    // the world it cut), else the contract's — a copy either way, like the siblings.
    const fromSnapshot = Array.isArray(snapshot.regions)
      ? snapshot.regions.find((r) => r?.id === id)
      : undefined;
    const regRec = fromSnapshot ?? reg;
    const panel = OWNERS[id].panel(normalized, id);
    const readings = Array.isArray(panel?.readings) ? panel.readings : [];
    const expected = expectedByRegion.get(id);

    // Multiset match in the form the owning panel writes names: a panel that really
    // prefixes tries the hint first (r4/r5/r7), then the full name, then the stripped
    // id; a panel that names a reading with the record id verbatim matches the whole
    // name and is never stripped. Contract collection order on the expected side breaks
    // any remaining tie deterministically.
    const unmatched = [...expected];
    const extra = [];
    for (const reading of readings) {
      const { id: rid, collectionHint } = parseReadingName(reading?.name, OWNERS[id].prefixes);
      let idx = -1;
      if (collectionHint) idx = unmatched.findIndex((e) => e.id === rid && e.collection === collectionHint);
      if (idx < 0) idx = unmatched.findIndex((e) => e.id === reading?.name);
      if (idx < 0) idx = unmatched.findIndex((e) => e.id === rid);
      if (idx >= 0) unmatched.splice(idx, 1);
      else extra.push({ name: reading?.name ?? null });
    }
    const missing = unmatched.map((e) => ({ collection: e.collection, id: e.id }));
    for (const m of missing) gaps.push({ kind: 'missing-reading', region: id, ...m });
    for (const e of extra) gaps.push({ kind: 'extra-reading', region: id, name: e.name });

    const missingSourceReadings = readings.filter(isMissingSource).length;
    const fires = Array.isArray(panel?.fires) ? panel.fires.length : 0;
    const moves = Array.isArray(panel?.moves) ? panel.moves.length : 0;
    readingsPresent += readings.length;
    readingsMissing += missing.length;
    readingsExtra += extra.length;
    firesTotal += fires;
    movesTotal += moves;
    missingSourceTotal += missingSourceReadings;

    regions.push({
      id,
      region: { id: regRec.id, key: regRec.key, name: regRec.name },
      expected: expected.length,
      present: readings.length,
      counts: countsByRegion.get(id),
      missing,
      extra,
      fires,
      moves,
      unitsMapped: countsByRegion.get(id).units,
      missingSourceReadings,
    });
  }

  return {
    regions,
    unmappedUnits,
    unmappedRecords,
    totals: {
      records: rawRecords.length,
      recordsMapped: rawRecords.length - unmappedRecords.length,
      readingsPresent,
      readingsMissing,
      readingsExtra,
      units: unitsTotal,
      unitsMapped,
      unitsUnmapped: unmappedUnits.length,
      fires: firesTotal,
      moves: movesTotal,
      missingSourceReadings: missingSourceTotal,
    },
    hq: hqData(snapshot),
    gaps,
    gapCount: gaps.length,
  };
}

/**
 * The coverage report as plain text: one line per region
 * (`R1 present=.. expected=.. missing=.. extra=.. fires=.. moves=.. units_mapped=.. missing_source=..`),
 * then a `TOTAL` line (records, mapped, present, gaps and the unmapped unit ids) and
 * an `HQ` line (focus as cut, open asks, corrections absent), joined with `\n` and no
 * trailing newline. An absent/empty report renders as the empty string.
 * @param {ReturnType<typeof coverageData>|null} report
 * @returns {string}
 */
export function renderText(report) {
  if (!report || !Array.isArray(report.regions)) return '';
  const lines = report.regions.map((r) => (
    `${r.id} present=${r.present} expected=${r.expected} missing=${r.missing?.length ?? 0} `
    + `extra=${r.extra?.length ?? 0} fires=${r.fires} moves=${r.moves} `
    + `units_mapped=${r.unitsMapped} missing_source=${r.missingSourceReadings}`
  ));
  const t = report.totals ?? {};
  const unmapped = (report.unmappedUnits ?? []).map((u) => u?.id ?? 'null').join(' ');
  lines.push(
    `TOTAL records=${t.records ?? 0} mapped=${t.recordsMapped ?? 0} present=${t.readingsPresent ?? 0} `
    + `expected=${t.recordsMapped ?? 0} gaps=${report.gapCount ?? 0} `
    + `fires=${t.fires ?? 0} moves=${t.moves ?? 0} missing_source=${t.missingSourceReadings ?? 0} `
    + `units_mapped=${t.unitsMapped ?? 0} unmapped_units=[${unmapped}]`,
  );
  const hq = report.hq ?? {};
  const focus = hq.focus == null ? 'null' : String(hq.focus).replace(/[\r\n]+/g, ' ');
  const corrections = hq.correctionsByKind == null ? 'missing' : 'present';
  lines.push(`HQ focus=${focus} open_asks=${hq.openAsks ?? 0} corrections=${corrections}`);
  return lines.join('\n');
}
