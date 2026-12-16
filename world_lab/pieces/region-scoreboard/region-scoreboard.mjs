// The region scoreboard (row W-world-g18 t_261216044658eec10b): per-region counts
// over the snapshot/feed shape — units by alive state, open quests by stage,
// fires by level and size class, machines by state — one row per contract
// region R1..R10 plus a totals row that reconciles exactly with the input.
//
// Rules (README.md in this folder states the DECIDEDs behind them):
// - Regions, stages and levels come from the engine contract
//   (../../src/feed/contract.js), never a copy written here; region wording
//   comes from the snapshot's own `regions` list when it carries the id.
// - Fires are derived only by the contract's firesFrom; size-class labels
//   ('large'/'small') are this piece's age-0 classes over the fires piece's
//   base sizes (RED 4, AMBER 1, pieces/fires/fires.mjs), so the board stays
//   a pure function of one snapshot (no first-seen state, no clock).
// - A kind whose collection array is missing/non-array is no-reader: its
//   cells are null, never a measured 0, and it is counted in `noReader`.
//   A present array always measures (zeros included); a missing source
//   name/at is flagged 'missing-source' without changing the counts.
// - Records in no contract region and non-object entries are counted in
//   `unmapped`, never dropped, so sum(regions) + unmapped == input length
//   for every measured kind. Duplicate ids count per array entry.
//
// Pure: reads the snapshot, never mutates it, no I/O, no DOM, no timers.
// Delta application runs the reference applyDelta (../../src/feed/apply.js)
// and reuses the previous scoreboard's row objects for regions whose row did
// not change (structural sharing), so callers can check changed rows by
// reference as well as by value.

import { REGIONS, REGION_IDS, ALIVE, QUEST_STATUS, firesFrom } from '../../src/feed/contract.js';
import { applyDelta as applyFeedDelta } from '../../src/feed/apply.js';

/** The kinds this scoreboard counts, in row order. Fires are derived, not stored. */
export const SCOREBOARD_KINDS = Object.freeze(['units', 'quests', 'machines', 'fires']);

/** Age-0 base size by fire level, mirroring pieces/fires/fires.mjs (RED burns 4x AMBER). */
const FIRE_SIZE_BASE = Object.freeze({ RED: 4, AMBER: 1 });

/** The named source of the derived fires kind (the contract rule that derives them). */
const FIRE_SOURCE_NAME = 'derived: firesFrom(meters+units+machines+quests)';

/** Collections firesFrom reads; fires are no-reader when any of them is missing. */
const FIRE_INPUT_COLLECTIONS = Object.freeze(['meters', 'units', 'machines', 'quests']);

const MISSING_SOURCE = 'missing-source';
const ALIVE_SET = new Set(ALIVE);
const STATUS_SET = new Set(QUEST_STATUS);
const OPEN_STAGES = new Set(['todo', 'claimed', 'blocked']);
const REGION_SET = new Set(REGION_IDS);

const isRecord = (v) => v !== null && typeof v === 'object' && !Array.isArray(v);

/**
 * The age-0 base size of a fire at a level: RED 4, AMBER 1, anything else 0
 * (a non-burning or unknown level has no size, as in pieces/fires).
 * @param {string} level fire level
 * @returns {number}
 */
export function baseSizeOf(level) {
  return typeof level === 'string' && Object.hasOwn(FIRE_SIZE_BASE, level) ? FIRE_SIZE_BASE[level] : 0;
}

/**
 * The size class of a fire at a level: 'large' for RED (base 4), 'small' for
 * AMBER (base 1), null for any other level (it has no size class).
 * @param {string} level fire level
 * @returns {'large'|'small'|null}
 */
export function sizeClassOf(level) {
  if (level === 'RED') return 'large';
  if (level === 'AMBER') return 'small';
  return null;
}

/** One collection's named source from snapshot.sources, each hole flagged separately. */
function sourceOf(snapshot, coll) {
  const raw = isRecord(snapshot.sources) ? snapshot.sources[coll] : undefined;
  const entry = isRecord(raw) ? raw : {};
  return {
    name: typeof entry.name === 'string' && entry.name.trim() !== '' ? entry.name : MISSING_SOURCE,
    at: typeof entry.at === 'string' && entry.at.trim() !== '' ? entry.at : MISSING_SOURCE,
  };
}

/** Structural equality over the plain data scoreboards carry (key-order free). */
function deepEqual(a, b) {
  if (Object.is(a, b)) return true;
  if (typeof a !== 'object' || a === null || typeof b !== 'object' || b === null) return false;
  if (Array.isArray(a) !== Array.isArray(b)) return false;
  if (Array.isArray(a)) {
    return a.length === b.length && a.every((v, i) => deepEqual(v, b[i]));
  }
  const keysA = Object.keys(a);
  return keysA.length === Object.keys(b).length
    && keysA.every((k) => Object.hasOwn(b, k) && deepEqual(a[k], b[k]));
}

const emptyUnits = () => ({ total: 0, alive: 0, working: 0, waiting: 0, stopped: 0, unknown: 0 });
const emptyQuests = () => ({
  total: 0, open: 0, todo: 0, claimed: 0, blocked: 0, done: 0, void: 0, unknown: 0,
});
const emptyMachines = () => ({ total: 0, byState: {} });
const emptyFires = () => ({
  total: 0, RED: 0, AMBER: 0, unknown: 0,
  bySizeClass: { large: 0, small: 0, unknown: 0 }, sizeAtAge0: 0,
});

/** Set an own enumerable property even for '__proto__', which plain assignment would pollute. */
function setOwn(obj, key, value) {
  if (key === '__proto__') {
    Object.defineProperty(obj, key, { value, enumerable: true, configurable: true, writable: true });
  } else obj[key] = value;
}

/** Increment an own count, safe for hostile keys like '__proto__' or 'constructor'. */
function bumpCount(obj, key) {
  setOwn(obj, key, (Object.hasOwn(obj, key) ? obj[key] : 0) + 1);
}

/** A byState map rebuilt with sorted keys, so equal boards serialize identically. */
function sortedByState(counts) {
  const out = {};
  for (const k of Object.keys(counts).sort()) setOwn(out, k, counts[k]);
  return out;
}

/**
 * Region wording for the contract regions: the snapshot's own regions list
 * wins per id (first entry carrying it), else the contract's REGIONS.
 */
function regionMeta(snapshot) {
  const meta = new Map(REGIONS.map((r) => [r.id, { id: r.id, key: r.key, name: r.name }]));
  if (Array.isArray(snapshot.regions)) {
    const seen = new Set();
    for (const entry of snapshot.regions) {
      if (!isRecord(entry) || !REGION_SET.has(entry.id) || seen.has(entry.id)) continue;
      seen.add(entry.id);
      const base = meta.get(entry.id);
      meta.set(entry.id, {
        id: entry.id,
        key: typeof entry.key === 'string' && entry.key !== '' ? entry.key : base.key,
        name: typeof entry.name === 'string' && entry.name !== '' ? entry.name : base.name,
      });
    }
  }
  return meta;
}

/**
 * The region scoreboard of one snapshot.
 *
 * Returns `{at, regions, totals, unmapped, noReader, sources, input}`:
 * - `regions`: exactly one row per contract region, in contract order, each
 *   `{id, key, name, units, quests, machines, fires, sources, noReader}`.
 *   A kind cell is its count object (zeros included) when the kind's input
 *   is measured, or `null` when it is no-reader. `units` is
 *   `{total, alive, working, waiting, stopped, unknown}` with
 *   alive = working + waiting; `quests` is `{total, open, todo, claimed,
 *   blocked, done, void, unknown}` with open = todo + claimed + blocked;
 *   `machines` is `{total, byState}`; `fires` is `{total, RED, AMBER,
 *   unknown, bySizeClass:{large, small, unknown}, sizeAtAge0}`.
 *   `sources[kind]` is `{name, at, status}` (`status` 'measured' or
 *   'no-reader'; the fires entry adds `derivedFrom` and `derivedSources`
 *   and its `at` is the 'missing-source' sentinel — fires have no reader
 *   time of their own), naming the source of every kind even where the
 *   count is 0. `noReader` lists the row's no-reader kinds.
 * - `totals`: the same kind cells summed over regions (null when the kind
 *   is no-reader), plus `unmapped` and `noReader` summaries.
 * - `unmapped`: per kind, records counted in no region (unknown region or
 *   non-object entry); null for a no-reader kind. `unmapped.meters` counts
 *   non-record meter entries excluded from fire derivation (meters have no
 *   displayed kind). For every measured kind, sum of region totals +
 *   unmapped == input array length (fires: the firesFrom length over
 *   record entries).
 * - `noReader`: `{kinds, count, cells}` — missing kinds globally, and
 *   cells = count x regions.
 * - `sources`: per kind `{name, at, status}` as on the rows.
 * - `input`: raw input lengths per collection (null when absent/non-array)
 *   plus the derived fires length.
 *
 * @param {import('../../src/feed/contract.js').Snapshot} snapshot
 * @returns {object} the scoreboard (fresh objects; the input is never mutated)
 * @throws {TypeError} when snapshot is missing/not an object
 */
export function buildScoreboard(snapshot) {
  if (!isRecord(snapshot)) throw new TypeError('buildScoreboard: snapshot required');

  const measured = {
    units: Array.isArray(snapshot.units),
    quests: Array.isArray(snapshot.quests),
    machines: Array.isArray(snapshot.machines),
    fires: FIRE_INPUT_COLLECTIONS.every((c) => Array.isArray(snapshot[c])),
  };
  const noReaderKinds = SCOREBOARD_KINDS.filter((k) => !measured[k]);

  const acc = new Map(REGION_IDS.map((id) => [id, {
    units: emptyUnits(), quests: emptyQuests(), machines: emptyMachines(), fires: emptyFires(),
  }]));
  const unmapped = { units: 0, quests: 0, machines: 0, fires: 0 };

  if (measured.units) {
    for (const rec of snapshot.units) {
      if (!isRecord(rec) || !REGION_SET.has(rec.region)) { unmapped.units += 1; continue; }
      const a = acc.get(rec.region).units;
      a.total += 1;
      if (ALIVE_SET.has(rec.alive)) {
        a[rec.alive] += 1;
        if (rec.alive !== 'stopped') a.alive += 1;
      } else a.unknown += 1;
    }
  }
  if (measured.quests) {
    for (const rec of snapshot.quests) {
      if (!isRecord(rec) || !REGION_SET.has(rec.region)) { unmapped.quests += 1; continue; }
      const a = acc.get(rec.region).quests;
      a.total += 1;
      if (STATUS_SET.has(rec.status)) {
        a[rec.status] += 1;
        if (OPEN_STAGES.has(rec.status)) a.open += 1;
      } else a.unknown += 1;
    }
  }
  if (measured.machines) {
    for (const rec of snapshot.machines) {
      if (!isRecord(rec) || !REGION_SET.has(rec.region)) { unmapped.machines += 1; continue; }
      const a = acc.get(rec.region).machines;
      a.total += 1;
      const state = typeof rec.state === 'string' && rec.state !== '' ? rec.state : '(missing)';
      bumpCount(a.byState, state);
    }
    for (const entry of acc.values()) entry.machines.byState = sortedByState(entry.machines.byState);
  }

  let firesList = null;
  if (measured.fires) {
    // firesFrom walks the four input collections and dereferences every
    // entry (contract.js:104-117): on the raw lists a null entry throws and
    // a primitive entry mints a phantom fire with undefined region/level.
    // The derived view therefore keeps only record entries, and every
    // excluded entry is counted in `unmapped` (meters included, though
    // meters are not a displayed kind) — never dropped silently.
    const view = { ...snapshot };
    for (const coll of FIRE_INPUT_COLLECTIONS) view[coll] = snapshot[coll].filter(isRecord);
    firesList = firesFrom(view);
    for (const fire of firesList) {
      if (!REGION_SET.has(fire.region)) { unmapped.fires += 1; continue; }
      const a = acc.get(fire.region).fires;
      a.total += 1;
      if (fire.level === 'RED' || fire.level === 'AMBER') a[fire.level] += 1;
      else a.unknown += 1;
      a.bySizeClass[sizeClassOf(fire.level) ?? 'unknown'] += 1;
      a.sizeAtAge0 += baseSizeOf(fire.level);
    }
  }

  const sources = {};
  for (const kind of ['units', 'quests', 'machines']) {
    sources[kind] = { ...sourceOf(snapshot, kind), status: measured[kind] ? 'measured' : 'no-reader' };
  }
  // Fires have no reader of their own and no read time: `at` is the
  // missing-source sentinel and provenance is the derived-from collections'
  // sources. Snapshot.at deliberately does not sit on rows — every live
  // delta advances it, which would mark every row changed (DONE WHEN 3).
  sources.fires = {
    name: FIRE_SOURCE_NAME,
    at: MISSING_SOURCE,
    status: measured.fires ? 'measured' : 'no-reader',
    derivedFrom: [...FIRE_INPUT_COLLECTIONS],
    derivedSources: {
      meters: sourceOf(snapshot, 'meters'),
      units: sourceOf(snapshot, 'units'),
      machines: sourceOf(snapshot, 'machines'),
      quests: sourceOf(snapshot, 'quests'),
    },
  };

  const meta = regionMeta(snapshot);
  const regions = REGION_IDS.map((id) => {
    const m = meta.get(id);
    const a = acc.get(id);
    return {
      id,
      key: m.key,
      name: m.name,
      units: measured.units ? a.units : null,
      quests: measured.quests ? a.quests : null,
      machines: measured.machines ? a.machines : null,
      fires: measured.fires ? a.fires : null,
      sources: {
        units: { ...sources.units },
        quests: { ...sources.quests },
        machines: { ...sources.machines },
        fires: {
          ...sources.fires,
          derivedFrom: [...sources.fires.derivedFrom],
          derivedSources: {
            meters: { ...sources.fires.derivedSources.meters },
            units: { ...sources.fires.derivedSources.units },
            machines: { ...sources.fires.derivedSources.machines },
            quests: { ...sources.fires.derivedSources.quests },
          },
        },
      },
      noReader: [...noReaderKinds],
    };
  });

  const sumKind = (kind, make, fields) => {
    if (!measured[kind]) return null;
    const out = make();
    for (const row of regions) {
      for (const f of fields) out[f] += row[kind][f];
    }
    return out;
  };
  const totalsMachines = (() => {
    if (!measured.machines) return null;
    const out = emptyMachines();
    for (const row of regions) {
      out.total += row.machines.total;
      for (const [state, n] of Object.entries(row.machines.byState)) {
        setOwn(out.byState, state, (Object.hasOwn(out.byState, state) ? out.byState[state] : 0) + n);
      }
    }
    out.byState = sortedByState(out.byState);
    return out;
  })();
  const totalsFires = (() => {
    if (!measured.fires) return null;
    const out = emptyFires();
    for (const row of regions) {
      out.total += row.fires.total;
      out.RED += row.fires.RED;
      out.AMBER += row.fires.AMBER;
      out.unknown += row.fires.unknown;
      out.sizeAtAge0 += row.fires.sizeAtAge0;
      for (const cls of ['large', 'small', 'unknown']) out.bySizeClass[cls] += row.fires.bySizeClass[cls];
    }
    return out;
  })();

  const unmappedOut = {
    units: measured.units ? unmapped.units : null,
    quests: measured.quests ? unmapped.quests : null,
    machines: measured.machines ? unmapped.machines : null,
    fires: measured.fires ? unmapped.fires : null,
    // Non-record meter entries excluded from fire derivation (see above);
    // meters have no displayed kind, so this is their only accounting.
    meters: Array.isArray(snapshot.meters)
      ? snapshot.meters.filter((r) => !isRecord(r)).length
      : null,
  };
  const noReader = {
    kinds: [...noReaderKinds], count: noReaderKinds.length, cells: noReaderKinds.length * regions.length,
  };

  return {
    at: typeof snapshot.at === 'string' && snapshot.at !== '' ? snapshot.at : null,
    regions,
    totals: {
      units: sumKind('units', emptyUnits, ['total', 'alive', 'working', 'waiting', 'stopped', 'unknown']),
      quests: sumKind('quests', emptyQuests, ['total', 'open', 'todo', 'claimed', 'blocked', 'done', 'void', 'unknown']),
      machines: totalsMachines,
      fires: totalsFires,
      unmapped: { ...unmappedOut },
      noReader: { kinds: [...noReader.kinds], count: noReader.count, cells: noReader.cells },
    },
    unmapped: unmappedOut,
    noReader,
    sources,
    input: {
      units: measured.units ? snapshot.units.length : null,
      jobs: Array.isArray(snapshot.jobs) ? snapshot.jobs.length : null,
      meters: Array.isArray(snapshot.meters) ? snapshot.meters.length : null,
      machines: measured.machines ? snapshot.machines.length : null,
      quests: measured.quests ? snapshot.quests.length : null,
      fires: measured.fires ? firesList.length : null,
    },
  };
}

/**
 * The scoreboard of `nextSnapshot` given a previous scoreboard: regions whose
 * row is unchanged reuse the previous row object (checkable by reference),
 * and when nothing at all changed the previous scoreboard itself is returned.
 * @param {object} prev a scoreboard from buildScoreboard/updateScoreboard
 * @param {import('../../src/feed/contract.js').Snapshot} nextSnapshot
 * @returns {{scoreboard: object, changedRegions: string[], totalsChanged: boolean, snapshot: object}}
 *   `changedRegions` lists, in contract order, the regions whose row changed.
 * @throws {TypeError} when prev is not a scoreboard or nextSnapshot is not an object
 */
export function updateScoreboard(prev, nextSnapshot) {
  if (!prev || typeof prev !== 'object' || !Array.isArray(prev.regions)) {
    throw new TypeError('updateScoreboard: previous scoreboard required');
  }
  const rebuilt = buildScoreboard(nextSnapshot);
  if (deepEqual(rebuilt, prev)) {
    return { scoreboard: prev, changedRegions: [], totalsChanged: false, snapshot: nextSnapshot };
  }
  const prevById = new Map(
    prev.regions.filter(isRecord).map((r) => [r.id, r]),
  );
  const changedRegions = [];
  const regions = rebuilt.regions.map((row) => {
    const old = prevById.get(row.id);
    if (old && deepEqual(old, row)) return old;
    changedRegions.push(row.id);
    return row;
  });
  const totalsChanged = !deepEqual(rebuilt.totals, prev.totals);
  return {
    scoreboard: {
      at: rebuilt.at,
      regions,
      totals: totalsChanged ? rebuilt.totals : prev.totals,
      unmapped: deepEqual(rebuilt.unmapped, prev.unmapped) ? prev.unmapped : rebuilt.unmapped,
      noReader: deepEqual(rebuilt.noReader, prev.noReader) ? prev.noReader : rebuilt.noReader,
      sources: deepEqual(rebuilt.sources, prev.sources) ? prev.sources : rebuilt.sources,
      input: deepEqual(rebuilt.input, prev.input) ? prev.input : rebuilt.input,
    },
    changedRegions,
    totalsChanged,
    snapshot: nextSnapshot,
  };
}

/**
 * Apply one feed delta (the reference applyDelta: schema/seq checked, refused
 * deltas change nothing) and update the scoreboard: only regions whose row
 * the delta actually changed get a new row object, and a delta that changes
 * no count returns the previous scoreboard itself.
 * @param {object} prev a scoreboard from buildScoreboard/updateScoreboard
 * @param {import('../../src/feed/contract.js').Snapshot & {seq?: number}} snapshotBefore
 * @param {import('../../src/feed/contract.js').Delta} delta
 * @returns {{scoreboard: object, changedRegions: string[], totalsChanged: boolean, snapshot: object}}
 *   `snapshot` is the post-delta snapshot (its seq advanced even when the
 *   scoreboard did not change).
 * @throws {import('../../src/feed/apply.js').DeltaError} on a refused delta
 */
export function applyScoreboardDelta(prev, snapshotBefore, delta) {
  const nextSnapshot = applyFeedDelta(snapshotBefore, delta);
  return updateScoreboard(prev, nextSnapshot);
}

/** One kind's text segment: counts, or `kind=no-reader` when the kind is absent. */
function segment(kind, counts, fields) {
  if (!counts) return `${kind}=no-reader`;
  const head = `${kind}=${counts.total ?? 0}`;
  return fields.length ? `${head} ${fields.map((f) => `${f}=${counts[f] ?? 0}`).join(' ')}` : head;
}

/**
 * The scoreboard as plain text: one line per region plus a TOTAL line, e.g.
 * `R4 units=20 alive=17 working=12 waiting=5 stopped=3 unknown=0 quests=3
 * open=3 todo=3 claimed=0 blocked=0 done=0 void=0 unknown=0 machines=0
 * fires=8 RED=2 AMBER=6 large=2 small=6 unknown=0 size0=14`. A no-reader kind
 * reads `kind=no-reader`, never a 0. A scoreboard without a regions array
 * renders ''; an empty regions array renders the TOTAL line only.
 * @param {object|null} scoreboard
 * @returns {string} lines joined with '\n', no trailing newline
 */
export function renderText(scoreboard) {
  if (!scoreboard || typeof scoreboard !== 'object' || !Array.isArray(scoreboard.regions)) return '';
  const line = (label, counts) => [
    label,
    segment('units', counts?.units, ['alive', 'working', 'waiting', 'stopped', 'unknown']),
    segment('quests', counts?.quests, ['open', 'todo', 'claimed', 'blocked', 'done', 'void', 'unknown']),
    segment('machines', counts?.machines, []),
    counts?.fires
      ? `fires=${counts.fires.total ?? 0} RED=${counts.fires.RED ?? 0} AMBER=${counts.fires.AMBER ?? 0} `
        + `large=${counts.fires.bySizeClass?.large ?? 0} small=${counts.fires.bySizeClass?.small ?? 0} `
        + `unknown=${counts.fires.unknown ?? 0} size0=${counts.fires.sizeAtAge0 ?? 0}`
      : 'fires=no-reader',
  ].join(' ');
  const lines = scoreboard.regions.map((row) => line(row?.id ?? '?', row));
  lines.push(line('TOTAL', scoreboard.totals));
  return lines.join('\n');
}
