// The one-line world summary (row W-world-g32 t_261216044802037444): from a
// snapshot/feed-shaped read, ONE deterministic status line in a fixed
// template — seats working/alive/total, open quests by stage, fires open by
// level with the worst size class, the oldest silent seat / open quest /
// fire ages, machines loaded, and the gap count — plus the structured
// breakdown behind it, whose numbers reconcile with the line exactly.
//
// Reuse, never a redo: fires come from the contract's `firesFrom` (never
// fewer), age words from the hud piece's `ageLabel`, machine load from the
// weather piece's `machineWeather`/`loadBand`, and fire size classes from
// the fires piece's `sizeOf` base sizes. The line carries fixed labels and
// numbers only — no record id, title or `why` text — so its length is
// bounded by the template, never by the data.
//
// Pure: reads the snapshot, never mutates it, no I/O, no DOM, no timers and
// no clock of its own. The read time is pinned by the caller (`opts.at`) or
// taken from `snapshot.at`, so the same input at the same pinned time always
// renders the identical string. See README.md for the template, the slot
// definitions and every DECIDED rule (seats, silent, ages, worst size class,
// sections and gaps).

import { QUEST_STATUS, firesFrom } from '../../src/feed/contract.js';
import { ageLabel } from '../hud/format.js';
import { loadBand, machineWeather } from '../weather/weather.mjs';
import { sizeOf } from '../fires/fires.mjs';

/** The fixed line template: every slot is a number, a fixed word, an age label, or '?'. */
export const TEMPLATE = 'seats working={working} alive={alive} total={total} | quests todo={todo} claimed={claimed} blocked={blocked} | fires open={open} RED={RED} AMBER={AMBER} worst={worst} | silent={silent} | qold={qold} | fold={fold} | machines loaded={loaded} | gaps={gaps}';

/** Seat kinds (contract UNIT_KINDS minus lead/runner/server). Frozen for the Suite port. */
export const SEAT_KINDS = Object.freeze(['paid_seat', 'free_seat', 'phone_seat']);

/** Open quest stages: every contract status except the finished ones. */
const OPEN_STAGES = Object.freeze(QUEST_STATUS.filter((s) => s !== 'done' && s !== 'void'));

/** Input sections owning slots, in gap order (`at` last: it owns only ages). */
const SECTIONS = Object.freeze(['units', 'quests', 'meters', 'machines']);

/** Per-record timestamp fields, most explicit first; the first parseable wins. */
const TIME_FIELDS = Object.freeze(['created_at', 'born_at', 'last_seen_at', 'seen_at', 'updated_at', 'at', 'timestamp']);

/** The gap marker: a slot whose section (or age) is missing, never a guessed number. */
const GAP = '?';

/** Epoch-ms bounds of a representable Date (outside them toISOString throws). */
const DATE_MIN_MS = -8640000000000000;
const DATE_MAX_MS = 8640000000000000;

const inDateRange = (ms) => Number.isFinite(ms) && ms >= DATE_MIN_MS && ms <= DATE_MAX_MS;

/**
 * One timestamp value as epoch ms: an ISO string, a finite epoch-ms number,
 * or a Date; anything else (absent, unparseable, out of Date range) is null —
 * never a guessed time.
 * @param {unknown} v
 * @returns {number|null}
 */
function timeMs(v) {
  if (typeof v === 'number') return inDateRange(v) ? Math.round(v) : null;
  if (v instanceof Date) {
    const ms = v.getTime();
    return inDateRange(ms) ? ms : null;
  }
  if (typeof v === 'string' && v !== '') {
    const ms = Date.parse(v);
    return inDateRange(ms) ? ms : null;
  }
  return null;
}

/**
 * The pinned read time in epoch ms: `opts.at` when given (even when invalid —
 * an explicit pin that does not parse is unresolvable, never a silent
 * fallback), else `snapshot.at`. Null when neither resolves.
 * @param {object} snapshot
 * @param {object} opts
 * @returns {number|null}
 */
function pinnedMs(snapshot, opts) {
  if (opts && typeof opts === 'object' && opts.at !== undefined) return timeMs(opts.at);
  return timeMs(snapshot?.at);
}

/**
 * A record's own timestamp in epoch ms: the first parseable of TIME_FIELDS,
 * else null (undated — counted by the caller, never aged).
 * @param {object} rec
 * @returns {number|null}
 */
function recordMs(rec) {
  if (!rec || typeof rec !== 'object') return null;
  for (const field of TIME_FIELDS) {
    const ms = timeMs(rec[field]);
    if (ms !== null) return ms;
  }
  return null;
}

/**
 * A quest's born time and its age at the cut: its own timestamp when it has
 * one, else derived — `age_h` is the quest's age at `snapshot.at`, so it was
 * born at `snapshot.at - age_h` (a negative or non-finite `age_h` is no age
 * at all: undated). `ageAtCutS` is age_h in seconds, kept exact so the age
 * at a pinned time is `age_h*3600 + (pinned - snapshot.at)` in seconds,
 * with no float round-trip through epoch ms.
 * @param {object} quest
 * @param {number|null} snapMs epoch ms of snapshot.at
 * @returns {{bornMs: number|null, ageAtCutS: number|null}}
 */
function questBorn(quest, snapMs) {
  const own = recordMs(quest);
  if (own !== null) return { bornMs: own, ageAtCutS: null };
  const ageH = quest && typeof quest === 'object' ? quest.age_h : null;
  if (typeof ageH === 'number' && Number.isFinite(ageH) && ageH >= 0 && snapMs !== null) {
    const bornMs = Math.round(snapMs - ageH * 3600000);
    if (inDateRange(bornMs)) return { bornMs, ageAtCutS: ageH * 3600 };
  }
  return { bornMs: null, ageAtCutS: null };
}

/**
 * Age in seconds at the pinned read time, clamped at 0 for a timestamp in
 * the pinned future (the hud/weather convention); null when the pin is
 * unresolvable.
 * @param {{bornMs: number|null, ageAtCutS: number|null}} born
 * @param {number|null} pin pinned read time in epoch ms
 * @param {number|null} snapMs epoch ms of snapshot.at
 * @returns {number|null}
 */
function ageAtPinS(born, pin, snapMs) {
  if (pin === null || born.bornMs === null) return null;
  if (born.ageAtCutS !== null && snapMs !== null) {
    return Math.max(0, born.ageAtCutS + (pin - snapMs) / 1000);
  }
  return Math.max(0, (pin - born.bornMs) / 1000);
}

/**
 * The age slot word for one "oldest" result: `none` when there are no
 * candidates (present data), `?` when candidates exist but none is dated or
 * the pin is unresolvable (never a guessed age), else the hud age label of
 * the oldest candidate's born time at the pin.
 * @param {number} candidates how many items the age ranges over
 * @param {{bornMs: number}|null} oldest the oldest dated item, if any
 * @param {number|null} pin pinned read time in epoch ms
 * @returns {string}
 */
function ageSlot(candidates, oldest, pin) {
  if (pin === null) return GAP;
  if (candidates === 0) return 'none';
  if (oldest === null) return GAP;
  return ageLabel(new Date(oldest.bornMs).toISOString(), new Date(pin).toISOString());
}

/**
 * The oldest dated item of a list: maximum age at the pin among items with a
 * born time (ties keep the first in snapshot order — the age is the same
 * either way). `dated` counts items with a born time regardless of the pin.
 * @param {{bornMs: number|null, ageAtCutS: number|null}[]} borns one per item
 * @param {number|null} pin
 * @param {number|null} snapMs
 * @returns {{dated: number, undated: number, oldestAgeS: number|null, oldest: {bornMs: number}|null}}
 */
function oldestOf(borns, pin, snapMs) {
  let dated = 0;
  let best = null;
  for (const born of borns) {
    if (born.bornMs === null) continue;
    dated += 1;
    const ageS = ageAtPinS(born, pin, snapMs);
    if (ageS !== null && (best === null || ageS > best.ageS)) best = { ageS, bornMs: born.bornMs };
  }
  return {
    dated,
    undated: borns.length - dated,
    oldestAgeS: best === null ? null : best.ageS,
    oldest: best,
  };
}

/** One decimal at most, trailing '.0' dropped ('75', '54.5') — the hud trimNum shape. */
function trim1(x) {
  const r = Math.round(x * 10) / 10;
  return Number.isInteger(r) ? String(r) : r.toFixed(1);
}

/** A slot value for the line: the number itself, or '?' when the section is missing. */
function slot(value) {
  return value === null ? GAP : String(value);
}

/**
 * The world summary of one snapshot: the structured breakdown plus its
 * one-line rendering. Pure and deterministic at the pinned read time; the
 * snapshot is never mutated.
 * @param {import('../../src/feed/contract.js').Snapshot} snapshot a feed-shaped read (absent sections are gaps; a missing/non-object snapshot throws)
 * @param {{at?: string|number|Date}} [opts] `at` pins the read time (ISO string, epoch ms or Date); default is `snapshot.at`
 * @returns {{
 *   at: string|null, line: string,
 *   seats: {kinds: string[], total: number|null, working: number|null, waiting: number|null,
 *     stopped: number|null, alive: number|null, silent: number|null, silentDated: number|null,
 *     silentUndated: number|null, oldestSilentAgeS: number|null, oldestSilentAge: string},
 *   quests: {total: number|null, open: number|null, byStage: {todo: number|null, claimed: number|null, blocked: number|null},
 *     dated: number|null, undated: number|null, oldestAgeS: number|null, oldestAge: string},
 *   fires: {complete: boolean, open: number|null, byLevel: {RED: number|null, AMBER: number|null},
 *     worstLevel: string|null, worstSize: number|null, dated: number|null, undated: number|null,
 *     oldestAgeS: number|null, oldestAge: string},
 *   machines: {total: number|null, reporting: number|null, loadPct: number|null, loadBand: string|null},
 *   units: {total: number|null, working: number|null, waiting: number|null, stopped: number|null},
 *   sections: {units: boolean, quests: boolean, meters: boolean, machines: boolean, at: boolean},
 *   gaps: {section: string}[], gapCount: number}}
 *   Numeric fields of a missing section are null (their line slots read '?');
 *   fires are complete only when all four collections are present, else their
 *   counts are null rather than a partial total presented as the whole.
 * @throws {TypeError} when snapshot is missing/not an object
 */
export function summaryData(snapshot, opts = {}) {
  if (!snapshot || typeof snapshot !== 'object' || Array.isArray(snapshot)) {
    throw new TypeError('summaryData: snapshot required');
  }
  const options = opts && typeof opts === 'object' ? opts : {};
  const pin = pinnedMs(snapshot, options);
  const snapMs = timeMs(snapshot.at);

  const present = {
    units: Array.isArray(snapshot.units),
    quests: Array.isArray(snapshot.quests),
    meters: Array.isArray(snapshot.meters),
    machines: Array.isArray(snapshot.machines),
    at: pin !== null,
  };
  const gaps = [
    ...SECTIONS.filter((s) => !present[s]).map((section) => ({ section })),
    ...(present.at ? [] : [{ section: 'at' }]),
  ];

  // --- seats and all units (the units section) ---
  let seats;
  let unitsBlock;
  if (present.units) {
    const seatList = snapshot.units.filter((u) => u && typeof u === 'object' && SEAT_KINDS.includes(u.kind));
    const countAlive = (list, alive) => list.filter((u) => u && typeof u === 'object' && u.alive === alive).length;
    const silentList = seatList.filter((u) => u.alive === 'waiting' || u.alive === 'stopped');
    const silentAges = oldestOf(
      silentList.map((u) => ({ bornMs: recordMs(u), ageAtCutS: null })),
      pin,
      snapMs,
    );
    seats = {
      kinds: [...SEAT_KINDS],
      total: seatList.length,
      working: countAlive(seatList, 'working'),
      waiting: countAlive(seatList, 'waiting'),
      stopped: countAlive(seatList, 'stopped'),
      alive: countAlive(seatList, 'working') + countAlive(seatList, 'waiting'),
      silent: silentList.length,
      silentDated: silentAges.dated,
      silentUndated: silentAges.undated,
      oldestSilentAgeS: silentAges.oldestAgeS,
      oldestSilentAge: ageSlot(silentList.length, silentAges.oldest, pin),
    };
    unitsBlock = {
      total: snapshot.units.length,
      working: countAlive(snapshot.units, 'working'),
      waiting: countAlive(snapshot.units, 'waiting'),
      stopped: countAlive(snapshot.units, 'stopped'),
    };
  } else {
    seats = {
      kinds: [...SEAT_KINDS], total: null, working: null, waiting: null, stopped: null,
      alive: null, silent: null, silentDated: null, silentUndated: null,
      oldestSilentAgeS: null, oldestSilentAge: GAP,
    };
    unitsBlock = { total: null, working: null, waiting: null, stopped: null };
  }

  // --- open quests by stage (the quests section) ---
  let quests;
  if (present.quests) {
    const openList = snapshot.quests.filter(
      (q) => q && typeof q === 'object' && OPEN_STAGES.includes(q.status),
    );
    const borns = openList.map((q) => questBorn(q, snapMs));
    const ages = oldestOf(borns, pin, snapMs);
    quests = {
      total: snapshot.quests.length,
      open: openList.length,
      byStage: Object.fromEntries(OPEN_STAGES.map((s) => [s, openList.filter((q) => q.status === s).length])),
      dated: ages.dated,
      undated: ages.undated,
      oldestAgeS: ages.oldestAgeS,
      oldestAge: ageSlot(openList.length, ages.oldest, pin),
    };
  } else {
    quests = {
      total: null, open: null,
      byStage: Object.fromEntries(OPEN_STAGES.map((s) => [s, null])),
      dated: null, undated: null, oldestAgeS: null, oldestAge: GAP,
    };
  }

  // --- fires (derived; owned jointly by the four collections) ---
  const firesComplete = SECTIONS.every((s) => present[s]);
  let fires;
  if (firesComplete) {
    // firesFrom trusts record fields; hand it the object records only, so a
    // malformed (null/non-object) entry is skipped, never a crash.
    const objectsOf = (list) => list.filter((r) => r && typeof r === 'object');
    const derived = firesFrom({
      ...snapshot,
      units: objectsOf(snapshot.units),
      meters: objectsOf(snapshot.meters),
      machines: objectsOf(snapshot.machines),
      quests: objectsOf(snapshot.quests),
    });
    const byId = (list) => {
      const m = new Map();
      for (const rec of list) {
        if (rec && typeof rec === 'object' && typeof rec.id === 'string' && !m.has(rec.id)) m.set(rec.id, rec);
      }
      return m;
    };
    const sources = {
      meter: byId(snapshot.meters),
      unit: byId(snapshot.units),
      machine: byId(snapshot.machines),
      quest: byId(snapshot.quests),
    };
    const bornOfFire = (fire) => {
      const rec = sources[fire.source]?.get(fire.ref);
      if (!rec) return { bornMs: null, ageAtCutS: null };
      return fire.source === 'quest'
        ? questBorn(rec, snapMs)
        : { bornMs: recordMs(rec), ageAtCutS: null };
    };
    const borns = derived.map(bornOfFire);
    const ages = oldestOf(borns, pin, snapMs);
    const { oldestAgeS, oldest: oldestBorn } = ages;
    let worstSize = null;
    derived.forEach((fire, i) => {
      const ageS = ageAtPinS(borns[i], pin, snapMs);
      if (ageS !== null) {
        const size = sizeOf(fire.level, ageS);
        if (worstSize === null || size > worstSize) worstSize = size;
      }
    });
    const reds = derived.filter((f) => f.level === 'RED').length;
    fires = {
      complete: true,
      open: derived.length,
      // AMBER by subtraction keeps open = RED + AMBER even if a malformed
      // feed level reaches firesFrom (contract-valid feeds carry RED/AMBER).
      byLevel: { RED: reds, AMBER: derived.length - reds },
      worstLevel: derived.length === 0 ? null : (reds > 0 ? 'RED' : 'AMBER'),
      worstSize,
      dated: ages.dated,
      undated: ages.undated,
      oldestAgeS,
      oldestAge: ageSlot(derived.length, oldestBorn, pin),
    };
  } else {
    fires = {
      complete: false, open: null, byLevel: { RED: null, AMBER: null },
      worstLevel: null, worstSize: null, dated: null, undated: null,
      oldestAgeS: null, oldestAge: GAP,
    };
  }

  // --- machines loaded (the machines section, weather load rule) ---
  let machines;
  if (present.machines) {
    const loads = snapshot.machines
      .map((m) => machineWeather(m && typeof m === 'object' ? m : {}).load_pct)
      .filter((v) => v !== null);
    const loadPct = loads.length > 0 ? loads.reduce((a, b) => a + b, 0) / loads.length : null;
    machines = {
      total: snapshot.machines.length,
      reporting: loads.length,
      loadPct,
      loadBand: loadBand(loadPct),
    };
  } else {
    machines = { total: null, reporting: null, loadPct: null, loadBand: null };
  }

  // --- the line: fixed labels and slot values only, never record text ---
  const worst = !fires.complete ? GAP : (fires.worstLevel ?? 'none');
  const loaded = machines.loadPct === null ? GAP : `${trim1(machines.loadPct)}%`;
  const line = TEMPLATE
    .replace('{working}', slot(seats.working))
    .replace('{alive}', slot(seats.alive))
    .replace('{total}', slot(seats.total))
    .replace('{todo}', slot(quests.byStage.todo))
    .replace('{claimed}', slot(quests.byStage.claimed))
    .replace('{blocked}', slot(quests.byStage.blocked))
    .replace('{open}', slot(fires.open))
    .replace('{RED}', slot(fires.byLevel.RED))
    .replace('{AMBER}', slot(fires.byLevel.AMBER))
    .replace('{worst}', worst)
    .replace('{silent}', seats.oldestSilentAge)
    .replace('{qold}', quests.oldestAge)
    .replace('{fold}', fires.oldestAge)
    .replace('{loaded}', loaded)
    .replace('{gaps}', String(gaps.length));

  return {
    at: pin === null ? null : new Date(pin).toISOString(),
    line,
    seats,
    quests,
    fires,
    machines,
    units: unitsBlock,
    sections: present,
    gaps,
    gapCount: gaps.length,
  };
}

/**
 * The one-line world summary alone (see `summaryData` for the breakdown).
 * @param {import('../../src/feed/contract.js').Snapshot} snapshot
 * @param {{at?: string|number|Date}} [opts] `at` pins the read time; default is `snapshot.at`
 * @returns {string} the fixed-template status line
 * @throws {TypeError} when snapshot is missing/not an object
 */
export function renderSummary(snapshot, opts = {}) {
  return summaryData(snapshot, opts).line;
}
