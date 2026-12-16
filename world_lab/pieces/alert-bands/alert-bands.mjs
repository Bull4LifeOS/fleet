// Alert bands (row t_26121604475741c9e1, G-31): configurable warn/critical bands over the world's
// readings — machine load, seat silence age, fire age/size, open-quest age where the shapes carry
// them.
//
// Band definitions are plain data ({field, warnAt, critAt, direction}) validated at load: an inverted
// or equal band, or a field outside the registry below, is refused naming the field, and a refused set
// applies nothing (validation is all-or-nothing). Thresholds are stated data — DEFAULT_BANDS is frozen
// plain data whose numbers come from the repo's own tables (weather band edges, the quest budget
// ladder, the zombie silence limit, the seat meter's 6h target, the fires size bases) — never hidden
// constants in a code path; a caller passes different plain data to get different bands.
//
// Classification is exact and inclusive at both thresholds, in both directions. A value that is not a
// finite number (null, NaN, a string, a boolean) is NO_READER, counted as its own state and never
// ok-by-default: a reported 0 is a real reading and stays ok-side, a missing value is unknown.
//
// Everything is a pure function over reading inputs except the tracker, whose state is per instance
// (the fires piece's pattern): applyDelta reclassifies only the readings in the delta, counts
// crossings (enter-warn, enter-critical, recover back to ok, ease crit->warn; staying in-band and
// dropping to no-value count nothing), and lists current breaches oldest-first by breach entry time.
//
// Readings are {id, field, value, source?, at?, age_s?}: id names the entity (machine, unit, quest,
// fire), field names the reading stream (namespaced, so one band names exactly one stream), value is
// the number or null, and source/at/age_s carry provenance (which feed read it, when, how old at the
// snapshot cut) when the caller has it. Extraction reuses the landed pieces: machine load/heat/RAM
// from pieces/weather, fire age/size from pieces/fires over the contract's firesFrom floor.
import { firesFrom } from '../../src/feed/contract.js';
import { sizeOf } from '../fires/fires.mjs';
import { machineWeather, provenanceOf } from '../weather/weather.mjs';

/** State of a reading no feed reported a value for. It is a state, never ok and never 0. */
export const NO_READER = 'no-reader';

/** Every classification state, in severity order. */
export const STATES = Object.freeze(['ok', 'warn', 'critical', NO_READER]);

/** Band directions: 'above' warns at/above warnAt, 'below' warns at/below warnAt. */
export const DIRECTIONS = Object.freeze(['above', 'below']);

/** Crossing kinds, in the order crossings() reports them (all kinds always present, zero-filled). */
export const CROSSING_KINDS = Object.freeze(['enter-warn', 'enter-critical', 'recover', 'ease']);

/**
 * The registry of reading fields a band may name. A field outside it is refused at load: a band over
 * a stream nothing emits would classify silence as calm forever. Namespaced on purpose — the raw
 * snapshot name `value` or `age_h` means different things on different entities.
 */
export const KNOWN_FIELDS = Object.freeze([
  'machine.cpu_pct',
  'machine.gpu_pct',
  'machine.load_pct',
  'machine.heat_c',
  'machine.ram_used_pct',
  'machine.ram_free_gb',
  'machine.disk_free_gb',
  'seat.silence_h',
  'fire.age_s',
  'fire.size',
  'quest.age_h',
]);

/**
 * The default band set (frozen plain data; pass any other array to loadBands for other bands).
 * Numbers are the repo's own: weather load heavy/saturated edges 60/85 and RAM/heat edges 70/85
 * (pieces/weather THRESHOLDS), the quest ladder endpoints 24h/72h (pieces/quests budgetH), the
 * zombie silence limit 1h and the seat_no_act meter's 6h idle target, and the fires size bases
 * (a RED fire is born at size 4, doubled after an hour at 8; age warn 1h — the fires piece's young
 * edge — critical 6h, the firefx piece's ancient edge).
 */
export const DEFAULT_BANDS = Object.freeze([
  Object.freeze({ field: 'machine.cpu_pct', warnAt: 60, critAt: 85, direction: 'above' }),
  Object.freeze({ field: 'machine.gpu_pct', warnAt: 60, critAt: 85, direction: 'above' }),
  Object.freeze({ field: 'machine.load_pct', warnAt: 60, critAt: 85, direction: 'above' }),
  Object.freeze({ field: 'machine.heat_c', warnAt: 70, critAt: 85, direction: 'above' }),
  Object.freeze({ field: 'machine.ram_used_pct', warnAt: 70, critAt: 85, direction: 'above' }),
  Object.freeze({ field: 'seat.silence_h', warnAt: 1, critAt: 6, direction: 'above' }),
  Object.freeze({ field: 'fire.age_s', warnAt: 3600, critAt: 21600, direction: 'above' }),
  Object.freeze({ field: 'fire.size', warnAt: 4, critAt: 8, direction: 'above' }),
  Object.freeze({ field: 'quest.age_h', warnAt: 24, critAt: 72, direction: 'above' }),
]);

const finiteOrNull = (v) => (typeof v === 'number' && Number.isFinite(v) ? v : null);
const isBreach = (state) => state === 'warn' || state === 'critical';

/**
 * Validate plain-data band definitions into a frozen band set. Every definition needs a known
 * `field`, finite numeric `warnAt`/`critAt`, and a `direction`; above needs warnAt < critAt, below
 * needs warnAt > critAt (inverted or equal bands are refused), and a field may appear once. Any
 * refusal throws naming the field and applies nothing — no partial set is returned. The input is
 * never mutated; only the four band keys are kept.
 * @param {{field:string, warnAt:number, critAt:number, direction:string}[]} defs
 * @returns {ReadonlyArray<{field:string, warnAt:number, critAt:number, direction:string}>}
 */
export function loadBands(defs) {
  if (!Array.isArray(defs)) throw new TypeError('alert-bands: band definitions must be an array');
  const seen = new Set();
  const out = [];
  for (const def of defs) {
    if (!def || typeof def !== 'object' || Array.isArray(def)) {
      throw new Error('alert-bands: every band definition must be an object with a field');
    }
    const { field, warnAt, critAt, direction } = def;
    if (typeof field !== 'string' || field === '') {
      throw new Error('alert-bands: every band definition needs a field name');
    }
    if (!KNOWN_FIELDS.includes(field)) {
      throw new Error(`alert-bands: unknown field "${field}"`);
    }
    if (seen.has(field)) {
      throw new Error(`alert-bands: duplicate band for field "${field}"`);
    }
    seen.add(field);
    if (finiteOrNull(warnAt) === null || finiteOrNull(critAt) === null) {
      throw new Error(`alert-bands: invalid band for field "${field}": warnAt and critAt must be finite numbers`);
    }
    if (!DIRECTIONS.includes(direction)) {
      throw new Error(`alert-bands: invalid band for field "${field}": direction must be "above" or "below"`);
    }
    if (direction === 'above' && !(warnAt < critAt)) {
      throw new Error(`alert-bands: inverted or equal band for field "${field}": warnAt ${warnAt} must be below critAt ${critAt} for direction "above"`);
    }
    if (direction === 'below' && !(warnAt > critAt)) {
      throw new Error(`alert-bands: inverted or equal band for field "${field}": warnAt ${warnAt} must be above critAt ${critAt} for direction "below"`);
    }
    out.push(Object.freeze({ field, warnAt, critAt, direction }));
  }
  return Object.freeze(out);
}

/** Classify a finite value against one validated band; thresholds are inclusive in both directions. */
function classifyValue(value, band) {
  if (band.direction === 'above') {
    if (value >= band.critAt) return 'critical';
    if (value >= band.warnAt) return 'warn';
    return 'ok';
  }
  if (value <= band.critAt) return 'critical';
  if (value <= band.warnAt) return 'warn';
  return 'ok';
}

/**
 * The state of one value under one band: 'ok' | 'warn' | 'critical' | 'no-reader'. The band is
 * validated first (an inverted band throws naming its field, exactly as at load). A value that is
 * not a finite number is NO_READER — never ok-by-default.
 * @param {*} value the reading value
 * @param {{field:string, warnAt:number, critAt:number, direction:string}} band
 */
export function classifyReading(value, band) {
  const [valid] = loadBands([band]);
  const v = finiteOrNull(value);
  return v === null ? NO_READER : classifyValue(v, valid);
}

/** One reading classified: value normalized to a finite number or null, band named or null. */
function classifyOne(raw, bandByField) {
  const field = raw?.field ?? null;
  const band = typeof field === 'string' ? bandByField.get(field) ?? null : null;
  const value = finiteOrNull(raw?.value);
  const state = band === null || value === null ? NO_READER : classifyValue(value, band);
  return {
    id: raw?.id ?? null,
    field,
    value,
    state,
    reason: band === null ? 'no-band' : value === null ? 'no-value' : null,
    band: band === null ? null : { ...band },
    source: raw?.source ?? null,
    at: raw?.at,
    age_s: finiteOrNull(raw?.age_s),
  };
}

/**
 * Classify a batch of readings against a band set (default DEFAULT_BANDS, validated by loadBands).
 * A reading whose field has no band classifies NO_READER with reason 'no-band' — counted, never
 * silently ok, and never a crash of the batch. Returns the classified readings (input order) and
 * per-state counts {total, ok, warn, critical, noReader}.
 * @param {Array<{id?:string, field?:string, value?:*, source?:string, at?:string, age_s?:number}>} readings
 * @param {ReadonlyArray<object>} [bands]
 */
export function classifyReadings(readings, bands = DEFAULT_BANDS) {
  if (!Array.isArray(readings)) throw new TypeError('alert-bands: readings must be an array');
  const bandByField = new Map(loadBands(bands).map((b) => [b.field, b]));
  const classified = readings.map((r) => classifyOne(r, bandByField));
  const counts = { total: classified.length, ok: 0, warn: 0, critical: 0, noReader: 0 };
  for (const r of classified) counts[r.state === NO_READER ? 'noReader' : r.state] += 1;
  return { readings: classified, counts };
}

/** The crossing kind of a state transition, or null when the transition counts no crossing. */
function crossingKind(from, to) {
  if (to === 'critical' && from !== 'critical') return 'enter-critical';
  if (to === 'warn' && from === 'critical') return 'ease';
  if (to === 'warn' && (from === 'none' || from === NO_READER || from === 'ok')) return 'enter-warn';
  if (to === 'ok' && (from === 'warn' || from === 'critical')) return 'recover';
  return null;
}

/** Epoch ms of a breach-entry time (ISO string or epoch number), or null when it names no time. */
function entryMs(at) {
  if (typeof at === 'number' && Number.isFinite(at)) return at;
  if (typeof at === 'string' && at !== '') {
    const ms = Date.parse(at);
    if (!Number.isNaN(ms)) return ms;
  }
  return null;
}

/**
 * A stateful alert tracker over one band set (default DEFAULT_BANDS): per-reading state and crossing
 * counts across applyDelta calls, the way a live map holds state while it redraws. A delta
 * reclassifies only the readings it carries; unchanged readings keep their state, counts and breach
 * entry. Crossings: entering warn or critical from ok/no-value/first-sighting counts enter-warn /
 * enter-critical (a direct ok->critical jump counts enter-critical only), warn/critical -> ok counts
 * recover, critical -> warn counts ease; staying in-band and any transition into no-value count
 * nothing. A first sighting already breaching counts as entering the breach. Delta readings must
 * carry an id, and one delta may not repeat an id+field — both refuse the whole delta unchanged.
 * @param {ReadonlyArray<object>} [bands]
 * @returns {{
 *   applyDelta: (readings: Array<object>) => {classified: object[], crossings: object[], counts: object, breaches: object[]},
 *   breaches: () => object[],
 *   counts: () => {total:number, ok:number, warn:number, critical:number, noReader:number},
 *   crossings: () => {total:number, 'enter-warn':number, 'enter-critical':number, recover:number, ease:number},
 *   bands: () => ReadonlyArray<object>,
 *   drop: (id: string, field?: string) => number,
 *   reset: () => void,
 * }}
 */
export function createAlertTracker(bands = DEFAULT_BANDS) {
  const loaded = loadBands(bands);
  const bandByField = new Map(loaded.map((b) => [b.field, b]));
  /** key (id NUL field) -> current classified entry plus its breach-entry time/sequence */
  const records = new Map();
  const tally = { total: 0, 'enter-warn': 0, 'enter-critical': 0, recover: 0, ease: 0 };
  let seq = 0;

  function counts() {
    const out = { total: 0, ok: 0, warn: 0, critical: 0, noReader: 0 };
    for (const r of records.values()) {
      out.total += 1;
      out[r.state === NO_READER ? 'noReader' : r.state] += 1;
    }
    return out;
  }

  function breaches() {
    const list = [...records.values()].filter((r) => isBreach(r.state));
    list.sort((a, b) => {
      const am = entryMs(a.since_at);
      const bm = entryMs(b.since_at);
      const ak = am === null ? Infinity : am;
      const bk = bm === null ? Infinity : bm;
      if (ak !== bk) return ak - bk;
      return a.since_seq - b.since_seq;
    });
    return list.map((r) => ({
      id: r.id, field: r.field, value: r.value, state: r.state, reason: r.reason,
      band: r.band === null ? null : { ...r.band },
      source: r.source, at: r.at, age_s: r.age_s,
      since_at: r.since_at, since_seq: r.since_seq,
    }));
  }

  /**
   * Apply one delta of changed readings. The whole delta is classified before any state changes,
   * so a delta that fails to classify changes nothing. Returns the delta's classified readings
   * (only the changed ones), its crossings, and the tracker's current counts and breach list.
   */
  function applyDelta(readings) {
    if (!Array.isArray(readings)) throw new TypeError('alert-bands: readings must be an array');
    const classified = readings.map((r) => classifyOne(r, bandByField));
    // A delta reading needs an identity (the tracker keys state by id+field, like the contract keys
    // records by id): a missing id, or the same id+field twice in one delta, refuses the whole delta
    // before anything changes — silently merging them would invent crossings no reading made.
    const deltaKeys = new Set();
    for (const entry of classified) {
      if (entry.id === null || entry.id === '') {
        throw new Error(`alert-bands: delta reading for field "${entry.field}" needs an id`);
      }
      const key = `${entry.id}\u0000${entry.field ?? ''}`;
      if (deltaKeys.has(key)) {
        throw new Error(`alert-bands: duplicate reading "${entry.id}" field "${entry.field}" in one delta`);
      }
      deltaKeys.add(key);
    }
    const crossings = [];
    for (const entry of classified) {
      const key = `${entry.id ?? ''}\u0000${entry.field ?? ''}`;
      const prev = records.get(key);
      const from = prev === undefined ? 'none' : prev.state;
      const kind = crossingKind(from, entry.state);
      if (kind !== null) {
        crossings.push({ id: entry.id, field: entry.field, from, to: entry.state, kind, value: entry.value, at: entry.at });
        tally.total += 1;
        tally[kind] += 1;
      }
      let since_at = null;
      let since_seq = null;
      if (isBreach(entry.state)) {
        if (prev !== undefined && isBreach(prev.state)) {
          since_at = prev.since_at;
          since_seq = prev.since_seq;
        } else {
          since_at = entry.at ?? null;
          seq += 1;
          since_seq = seq;
        }
      }
      records.set(key, { ...entry, band: entry.band === null ? null : { ...entry.band }, since_at, since_seq });
    }
    return { classified, crossings, counts: counts(), breaches: breaches() };
  }

  /**
   * Forget tracked readings whose entity went away: drop(id) drops every field of that id,
   * drop(id, field) one reading stream. A delta only ever lists changes, so absence alone is never
   * guessed as removal — the caller drops explicitly (the feed's remove ops). Dropping counts no
   * crossing (it is not a recovery to ok) and returns how many readings were dropped; a reading
   * that returns later is a first sighting again.
   */
  function drop(id, field) {
    let dropped = 0;
    for (const key of [...records.keys()]) {
      const [rid, rfield] = key.split('\u0000');
      if (rid === String(id) && (field === undefined || rfield === String(field))) {
        records.delete(key);
        dropped += 1;
      }
    }
    return dropped;
  }

  return {
    applyDelta,
    breaches,
    counts,
    crossings: () => ({ ...tally }),
    bands: () => loaded,
    drop,
    reset: () => {
      records.clear();
      tally.total = 0;
      for (const k of CROSSING_KINDS) tally[k] = 0;
      seq = 0;
    },
  };
}

/**
 * Provenance of one snapshot collection, weather's rule generalized: the collection's named source
 * and read time only when it names both, else 'missing-source' with age_s null — a time is never
 * invented. age_s is the snapshot cut minus the source read time, clamped at 0.
 */
function provenanceFor(snapshot, coll) {
  const e = snapshot?.sources?.[coll];
  const named = typeof e?.name === 'string' && e.name !== '' && typeof e?.at === 'string' && e.at !== '';
  const at = typeof e?.at === 'string' ? e.at : '';
  let age_s = null;
  const readMs = Date.parse(at);
  const snapMs = Date.parse(snapshot?.at ?? '');
  if (named && !Number.isNaN(readMs) && !Number.isNaN(snapMs)) age_s = Math.max(0, (snapMs - readMs) / 1000);
  return { source: named ? e.name : 'missing-source', at, age_s };
}

/**
 * Fire readings from fire states (the fires piece's update output: {id, age_s, size} per fire).
 * Each fire yields a fire.age_s and a fire.size reading; a component a state does not carry is a
 * null value reading (NO_READER when classified), never 0. A fire record with no usable id (a
 * missing, null or empty-string id) is skipped, exactly as a machine, unit or quest with no usable
 * id is in readingsFromWorld: a reading the tracker cannot key by id would make applyDelta refuse
 * the whole delta with 'needs an id'.
 * @param {Array<{id?:string, age_s?:number, size?:number}>} fires
 * @param {{source?:string, at?:string, age_s?:number|null}} [provenance]
 */
export function readingsFromFires(fires, provenance = {}) {
  if (!Array.isArray(fires)) throw new TypeError('alert-bands: fires must be an array');
  const { source = 'fires', at = undefined, age_s = null } = provenance ?? {};
  const out = [];
  for (const fire of fires) {
    if (!fire || typeof fire.id !== 'string' || fire.id === '') continue;
    const id = fire.id;
    out.push(
      { id, field: 'fire.age_s', value: finiteOrNull(fire?.age_s), source, at, age_s },
      { id, field: 'fire.size', value: finiteOrNull(fire?.size), source, at, age_s },
    );
  }
  return out;
}

/**
 * The world's readings from one contract snapshot, each naming its source, read time and age:
 * machine cpu/gpu/load/ram-used/heat per machine (weather's machineWeather: load is the mean of
 * the present components, missing components are null values, never averaged as zero), seat silence
 * per seat-kind unit (the snapshot carries no per-seat timestamp, so these are null values until the
 * feed carries one — see CONTRACT ASK), open-quest age per todo/claimed/blocked quest, and fire
 * age/size per fire (caller-supplied fire states via opts.fires, else the contract's firesFrom at
 * birth: age 0, size the fires piece's base for its level). Records with no usable id are skipped;
 * missing collections read as empty. The input snapshot is never mutated.
 * @param {import('../../src/feed/contract.js').Snapshot} snapshot
 * @param {{fires?: Array<{id?:string, age_s?:number, size?:number}>}} [opts]
 */
export function readingsFromWorld(snapshot, opts = {}) {
  if (!snapshot || typeof snapshot !== 'object' || Array.isArray(snapshot)) {
    throw new TypeError('alert-bands: snapshot must be an object');
  }
  const out = [];
  const machineProv = provenanceOf(snapshot);
  const machines = Array.isArray(snapshot.machines) ? snapshot.machines : [];
  for (const m of machines) {
    if (!m || typeof m.id !== 'string' || m.id === '') continue;
    const w = machineWeather(m, machineProv);
    const fields = [
      ['machine.cpu_pct', w.cpu_pct],
      ['machine.gpu_pct', w.gpu_pct],
      ['machine.load_pct', w.load_pct],
      ['machine.ram_used_pct', w.ram_used_pct],
      ['machine.heat_c', w.heat_c],
    ];
    for (const [field, value] of fields) {
      out.push({ id: m.id, field, value: finiteOrNull(value), source: machineProv.source, at: machineProv.at, age_s: machineProv.age_s });
    }
  }
  const unitProv = provenanceFor(snapshot, 'units');
  const units = Array.isArray(snapshot.units) ? snapshot.units : [];
  for (const u of units) {
    if (!u || typeof u.id !== 'string' || u.id === '' || typeof u.kind !== 'string' || !u.kind.endsWith('_seat')) continue;
    const silence = finiteOrNull(u.silence_h) ?? finiteOrNull(u.silent_h);
    out.push({ id: u.id, field: 'seat.silence_h', value: silence, source: unitProv.source, at: unitProv.at, age_s: unitProv.age_s });
  }
  const questProv = provenanceFor(snapshot, 'quests');
  const quests = Array.isArray(snapshot.quests) ? snapshot.quests : [];
  for (const q of quests) {
    if (!q || typeof q.id !== 'string' || q.id === '') continue;
    if (q.status !== 'todo' && q.status !== 'claimed' && q.status !== 'blocked') continue;
    const age = finiteOrNull(q.age_h);
    out.push({ id: q.id, field: 'quest.age_h', value: age === null ? null : Math.max(0, age), source: questProv.source, at: questProv.at, age_s: questProv.age_s });
  }
  const supplied = opts?.fires;
  if (supplied !== undefined) {
    out.push(...readingsFromFires(supplied, {
      source: 'fires',
      at: typeof snapshot.at === 'string' ? snapshot.at : undefined,
      age_s: 0,
    }));
  } else {
    const shim = {
      meters: Array.isArray(snapshot.meters) ? snapshot.meters : [],
      units,
      machines,
      quests,
    };
    const at = typeof snapshot.at === 'string' ? snapshot.at : undefined;
    for (const f of firesFrom(shim)) {
      out.push(
        { id: f.id, field: 'fire.age_s', value: 0, source: 'firesFrom', at, age_s: 0 },
        { id: f.id, field: 'fire.size', value: sizeOf(f.level, 0), source: 'firesFrom', at, age_s: 0 },
      );
    }
  }
  return out;
}
