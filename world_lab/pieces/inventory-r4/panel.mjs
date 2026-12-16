// Inventory panel for one region (row W-world-inventory-r4): every reading of
// the region with its source and age. Pure data in, plain text out: no DOM, no
// renderer, no execution — a Suite port is a copy.
//
// Real data only, per the contract's rules (src/feed/contract.js:5-8): every
// reading's source and read time come verbatim from snapshot.sources, keyed by
// the collection that fed the record (units, jobs, meters, machines, quests).
// A collection that names no source yields readings flagged 'missing-source'
// with at: null; a source that names no read time (the snapshot's jobs source
// carries at: '') is read as-is — never replaced by the snapshot's own time or
// any other invention.
import { COLLECTIONS, REGIONS, firesFrom } from '../../src/feed/contract.js';

/**
 * The move names per region, as data only: this piece executes nothing.
 * Only R4 is named here; other regions return [] until their own inventory
 * piece lands. The R4 names are grounded in the R4 operations the snapshot
 * itself lists (`fleet_queue_reseat`, `seat_stop` jobs; the raised-setting-at-
 * next-start reading `seat_effort`) — the plan file itself is not vendored in
 * this clone, so confirming the verbatim plan section 2 names is a CONTRACT
 * ASK in this piece's README. Frozen, and copied per panel.
 */
export const REGION_MOVES = Object.freeze({
  R4: Object.freeze([
    'claim row for seat',
    'free seat',
    'restart seat',
    'reseat fleet queue',
    'set seat model',
    'set seat effort',
  ]),
});

// The source that fed a collection, or the missing-source flag when the
// snapshot names none (entry absent, or no non-empty name): never invented.
function sourceFor(snapshot, coll) {
  const entry = snapshot?.sources?.[coll];
  if (entry && typeof entry.name === 'string' && entry.name.trim() !== '') {
    return { source: entry.name, at: entry.at ?? null };
  }
  return { source: 'missing-source', at: null };
}

// The region record for an id: the snapshot's own regions first (the feed is
// the authority on the world it cut), then the contract's ten. Always a copy,
// so a caller mutating a panel cannot reach the snapshot or the contract.
function regionFor(snapshot, regionId) {
  const rec = (Array.isArray(snapshot?.regions)
    ? snapshot.regions.find((r) => r?.id === regionId)
    : undefined) ?? REGIONS.find((r) => r.id === regionId);
  if (!rec) throw new RangeError(`unknown region id: ${regionId}`);
  return { ...rec };
}

/**
 * One-line summary of a record, built only from its own fields. Null and
 * missing fields print '-' (never 0, like pieces/hud/format.js); the boolean
 * false of a real field stays 'false'.
 */
function valueOf(coll, rec) {
  const dash = (v) => (v === null || v === undefined || v === '') ? '-' : v;
  switch (coll) {
    case 'units':
      return `${dash(rec.alive)} | ${dash(rec.kind)} | ${rec.model || '-'} | rating ${dash(rec.rating)} | full_power ${dash(rec.full_power)}`;
    case 'jobs':
      return `enabled ${dash(rec.enabled)} | every_s ${dash(rec.every_s)} | owner ${rec.owner || '-'}`;
    case 'meters':
      return `${dash(rec.value)} ${dash(rec.level)}`;
    case 'machines':
      return `${rec.state || '-'} | cpu ${dash(rec.cpu_pct)} | ram_free ${dash(rec.ram_free_gb)} | disk_free ${dash(rec.disk_free_gb)} | gpu ${dash(rec.gpu_pct)}`;
    case 'quests':
      return `${dash(rec.status)} | ${rec.title || '-'}`;
    default:
      return String(rec.id ?? '-');
  }
}

/**
 * The inventory panel of one region.
 * @param {object} snapshot  A contract Snapshot (missing collections read as empty).
 * @param {string} regionId  One of the contract's region ids ('R4' for the free fleet seats).
 * @returns {{region: {id: string, key: string, name: string},
 *   readings: {name: string, value: string, source: string, at: string|null}[],
 *   fires: ReturnType<typeof firesFrom>, moves: string[]}}
 *   readings: one {name, value, source, at} per unit/job/meter/machine/quest
 *   of this region present in the snapshot, in snapshot order per collection;
 *   name is `<collection>/<id>` (ids repeat across collections). source/at
 *   come verbatim from snapshot.sources[collection]; a collection with no
 *   named source yields source 'missing-source', at null.
 *   fires: firesFrom(snapshot) filtered to this region, exactly.
 *   moves: a fresh copy of this region's move names (strings only).
 * @throws {RangeError} on an unknown regionId.
 */
export function panelData(snapshot, regionId) {
  const region = regionFor(snapshot, regionId);
  const readings = [];
  for (const coll of COLLECTIONS) {
    const list = Array.isArray(snapshot?.[coll]) ? snapshot[coll] : [];
    const { source, at } = sourceFor(snapshot, coll);
    for (const rec of list) {
      if (rec?.region === regionId) {
        readings.push({ name: `${coll}/${rec.id}`, value: valueOf(coll, rec), source, at });
      }
    }
  }
  // firesFrom reads the five collections directly; hand it the same empty
  // defaults the loop above used, so a partial snapshot still panels cleanly.
  const shaped = Object.fromEntries(COLLECTIONS.map(
    (c) => [c, Array.isArray(snapshot?.[c]) ? snapshot[c] : []]));
  return {
    region,
    readings,
    fires: firesFrom(shaped).filter((f) => f.region === regionId),
    moves: [...(REGION_MOVES[regionId] ?? [])],
  };
}

/**
 * One line per reading: "<name> = <value> [<source> @ <at>]", joined by '\n'
 * with no trailing newline. A missing-source reading shows its flag and a
 * null at; a source with no read time shows an empty at. Plain text only.
 * @param {{readings: {name: string, value: string, source: string, at: string|null}[]}} panel
 * @returns {string}
 */
export function renderText(panel) {
  // One line per reading is the contract, so a carried field that happens to
  // hold a line break (a scrubbed title, say) folds it to a space here;
  // panelData itself keeps the record's fields verbatim.
  const oneLine = (v) => String(v).replace(/[\r\n]+/g, ' ');
  return (panel?.readings ?? [])
    .map((r) => `${oneLine(r.name)} = ${oneLine(r.value)} [${oneLine(r.source)} @ ${oneLine(r.at)}]`)
    .join('\n');
}
