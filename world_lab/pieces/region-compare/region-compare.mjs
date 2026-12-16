// Two-region compare view model (row W-world-g23 t_2612160447223420e7): side-by-side
// readings for any two regions — units, quests by stage, fires by class, machines and
// weather where present — as one pure view-model. Every compared field is a row
// {field, group, direction, a, b, delta, winner}: delta is the exact signed difference
// B − A, winner follows the stated per-field direction (see FIELDS and the README's
// DECIDED winner rule), and a side with no reader reads 'no reader yet' — never a
// fabricated 0. Fires come only from the contract's reference derivation firesFrom
// (src/feed/contract.js, "never find fewer"); weather only from the landed weather
// piece's regionWeather. Pure: no I/O, no DOM, no timers, snapshot never mutated.

import { REGIONS, REGION_IDS, QUEST_STATUS, firesFrom } from '../../src/feed/contract.js';
import { regionWeather } from '../weather/weather.mjs';

/** The cell value on the side of a field that has no reader. It is a state, never the number 0. */
export const NO_READER = 'no reader yet';

/**
 * The compared-field catalogue (frozen: the Suite port reads the same fields and
 * directions). `direction` is the winner rule: 'higher' wins ('A' when A's value is
 * strictly greater), 'lower' wins, null is neutral context — winner always null; a tie
 * or a missing side also yields no winner. No composite score is computed: regions
 * differ in size by design, so a raw-sum score would crown size, not health.
 */
export const FIELDS = Object.freeze([
  Object.freeze({ field: 'units_total', group: 'units', direction: null }),
  Object.freeze({ field: 'units_working', group: 'units', direction: 'higher' }),
  Object.freeze({ field: 'units_waiting', group: 'units', direction: null }),
  Object.freeze({ field: 'units_stopped', group: 'units', direction: 'lower' }),
  Object.freeze({ field: 'units_mean_rating', group: 'units', direction: 'higher' }),
  Object.freeze({ field: 'units_mean_score', group: 'units', direction: 'higher' }),
  Object.freeze({ field: 'units_mean_fail_rate', group: 'units', direction: 'lower' }),
  Object.freeze({ field: 'units_done_7d_mean', group: 'units', direction: 'higher' }),
  Object.freeze({ field: 'quests_total', group: 'quests', direction: null }),
  Object.freeze({ field: 'quests_todo', group: 'quests', direction: 'lower' }),
  Object.freeze({ field: 'quests_claimed', group: 'quests', direction: null }),
  Object.freeze({ field: 'quests_blocked', group: 'quests', direction: 'lower' }),
  Object.freeze({ field: 'quests_done', group: 'quests', direction: 'higher' }),
  Object.freeze({ field: 'quests_void', group: 'quests', direction: null }),
  Object.freeze({ field: 'quests_oldest_age_h', group: 'quests', direction: 'lower' }),
  Object.freeze({ field: 'fires_total', group: 'fires', direction: 'lower' }),
  Object.freeze({ field: 'fires_red', group: 'fires', direction: 'lower' }),
  Object.freeze({ field: 'fires_amber', group: 'fires', direction: 'lower' }),
  Object.freeze({ field: 'fires_meter', group: 'fires', direction: 'lower' }),
  Object.freeze({ field: 'fires_unit', group: 'fires', direction: 'lower' }),
  Object.freeze({ field: 'fires_machine', group: 'fires', direction: 'lower' }),
  Object.freeze({ field: 'fires_quest', group: 'fires', direction: 'lower' }),
  Object.freeze({ field: 'machines_total', group: 'machines', direction: null }),
  Object.freeze({ field: 'machines_ok', group: 'machines', direction: 'higher' }),
  Object.freeze({ field: 'machines_not_ok', group: 'machines', direction: 'lower' }),
  Object.freeze({ field: 'weather_load_pct', group: 'weather', direction: null }),
  Object.freeze({ field: 'weather_heat_c', group: 'weather', direction: 'lower' }),
  Object.freeze({ field: 'weather_machines_reporting_load', group: 'weather', direction: null }),
  Object.freeze({ field: 'weather_machines_reporting_heat', group: 'weather', direction: null }),
]);

/** Machine ok-states: the contract fire rule's ok set (firesFrom), reused so the compare never disagrees with the fire floor. */
const MACHINE_OK = /^(ok|up|green|fresh)$/i;

const isFiniteNum = (v) => typeof v === 'number' && Number.isFinite(v);

/** The collection list, or null when the feed handed over no such collection (absent is not empty). */
function collOf(snapshot, coll) {
  return Array.isArray(snapshot[coll]) ? snapshot[coll] : null;
}

/** Records of one region in snapshot order; malformed entries never match. */
function ofRegion(list, regionId) {
  return list.filter((rec) => rec?.region === regionId);
}

/** Mean of the finite numeric values, or null when nothing reported (never averaged as zero). */
function meanOrNull(values) {
  const xs = values.filter(isFiniteNum);
  return xs.length > 0 ? xs.reduce((a, b) => a + b, 0) / xs.length : null;
}

/** Maximum of the finite numeric values, or null when nothing reported. Single pass: spreading ~2M finite values into Math.max throws RangeError (argument limit). */
function maxOrNull(values) {
  let max = null;
  for (const v of values) {
    if (isFiniteNum(v)) max = max === null ? v : Math.max(max, v);
  }
  return max;
}

function assertSnapshot(snapshot) {
  if (!snapshot || typeof snapshot !== 'object') {
    throw new TypeError('region-compare: snapshot must be an object');
  }
}

/**
 * The region object {id, key, name} for a contract region id: a copy from the
 * snapshot's own regions list when it carries the id, else the contract's REGIONS.
 * @throws {RangeError} on an id outside the contract's ten regions
 */
function regionOf(snapshot, regionId) {
  if (!REGION_IDS.includes(regionId)) {
    throw new RangeError(`region-compare: unknown region ${JSON.stringify(regionId)}`);
  }
  const own = Array.isArray(snapshot.regions)
    ? snapshot.regions.find((r) => r?.id === regionId)
    : undefined;
  const src = own ?? REGIONS.find((r) => r.id === regionId);
  return { id: src.id, key: src.key, name: src.name };
}

/**
 * One region's readings over the FIELDS catalogue. Counts derived from a present
 * collection are real numbers including 0; a mean/max with no reporter — and every
 * field whose collection is absent (fires need meters+units+machines+quests all
 * present, since firesFrom reads all four) — is null: the compare's 'no reader yet'.
 * @param {import('../../src/feed/contract.js').Snapshot} snapshot
 * @param {string} regionId one of the contract's ten region ids
 * @returns {{region: {id: string, key: string, name: string}, values: Record<string, number|null>}}
 */
export function regionReadings(snapshot, regionId) {
  assertSnapshot(snapshot);
  const region = regionOf(snapshot, regionId);
  const values = {};

  // Units: counts by alive state, means over reporting units only.
  const units = collOf(snapshot, 'units');
  const ownUnits = units === null ? null : ofRegion(units, regionId);
  values.units_total = ownUnits === null ? null : ownUnits.length;
  values.units_working = ownUnits === null ? null
    : ownUnits.filter((u) => u?.alive === 'working').length;
  values.units_waiting = ownUnits === null ? null
    : ownUnits.filter((u) => u?.alive === 'waiting').length;
  values.units_stopped = ownUnits === null ? null
    : ownUnits.filter((u) => u?.alive === 'stopped').length;
  values.units_mean_rating = ownUnits === null ? null
    : meanOrNull(ownUnits.map((u) => u?.rating));
  values.units_mean_score = ownUnits === null ? null
    : meanOrNull(ownUnits.map((u) => u?.score));
  values.units_mean_fail_rate = ownUnits === null ? null
    : meanOrNull(ownUnits.map((u) => u?.fail_rate));
  values.units_done_7d_mean = ownUnits === null ? null
    : meanOrNull(ownUnits.map((u) => u?.done_7d));

  // Quests: total plus a count per contract stage; oldest reporting age.
  const quests = collOf(snapshot, 'quests');
  const ownQuests = quests === null ? null : ofRegion(quests, regionId);
  values.quests_total = ownQuests === null ? null : ownQuests.length;
  for (const stage of QUEST_STATUS) {
    values[`quests_${stage}`] = ownQuests === null ? null
      : ownQuests.filter((q) => q?.status === stage).length;
  }
  values.quests_oldest_age_h = ownQuests === null ? null
    : maxOrNull(ownQuests.map((q) => q?.age_h));

  // Fires: exactly the contract derivation filtered to the region, by level and class.
  // firesFrom assumes contract-shaped records, so a malformed (non-object) entry in any
  // of the four collections makes the fires no-reader instead of crashing the compare.
  const meters = collOf(snapshot, 'meters');
  const machines = collOf(snapshot, 'machines');
  const clean = (list) => list.every((rec) => rec !== null && typeof rec === 'object');
  const fireable = meters !== null && units !== null && machines !== null && quests !== null
    && clean(meters) && clean(units) && clean(machines) && clean(quests);
  const ownFires = fireable ? firesFrom(snapshot).filter((f) => f.region === regionId) : null;
  values.fires_total = ownFires === null ? null : ownFires.length;
  values.fires_red = ownFires === null ? null : ownFires.filter((f) => f.level === 'RED').length;
  values.fires_amber = ownFires === null ? null
    : ownFires.filter((f) => f.level === 'AMBER').length;
  for (const source of ['meter', 'unit', 'machine', 'quest']) {
    values[`fires_${source}`] = ownFires === null ? null
      : ownFires.filter((f) => f.source === source).length;
  }

  // Machines: total plus ok / not-ok by the contract fire rule's ok set.
  const ownMachines = machines === null ? null : ofRegion(machines, regionId);
  const isOk = (m) => typeof m?.state === 'string' && MACHINE_OK.test(m.state);
  values.machines_total = ownMachines === null ? null : ownMachines.length;
  values.machines_ok = ownMachines === null ? null : ownMachines.filter(isOk).length;
  values.machines_not_ok = ownMachines === null ? null
    : ownMachines.filter((m) => !isOk(m)).length;

  // Weather: the landed weather piece's region reading for this region (its machines
  // are the region's machines by the feed's mapping), absent machines ⇒ no reader.
  if (machines === null) {
    values.weather_load_pct = null;
    values.weather_heat_c = null;
    values.weather_machines_reporting_load = null;
    values.weather_machines_reporting_heat = null;
  } else {
    const weather = regionWeather(snapshot, regionId);
    values.weather_load_pct = weather.load_pct;
    values.weather_heat_c = weather.heat_c;
    values.weather_machines_reporting_load = weather.machines_reporting_load;
    values.weather_machines_reporting_heat = weather.machines_reporting_heat;
  }

  return { region, values };
}

/** The winner of one field: 'A'/'B' strictly by the stated direction, else null (neutral, tie, or a missing side). */
function winnerOf(direction, a, b) {
  if (direction === null || a === null || b === null || a === b) return null;
  if (direction === 'higher') return a > b ? 'A' : 'B';
  return a < b ? 'A' : 'B';
}

/**
 * Compare two regions side by side. Rows follow FIELDS order; a missing cell is the
 * NO_READER string, delta is B − A or null when either side is missing (never a
 * fabricated 0), and swapping aId/bId negates every delta and mirrors every winner.
 * @param {import('../../src/feed/contract.js').Snapshot} snapshot
 * @param {string} aId first region (side A)
 * @param {string} bId second region (side B)
 * @returns {{a: object, b: object, rows: object[], summary: object}}
 */
export function compare(snapshot, aId, bId) {
  const left = regionReadings(snapshot, aId);
  const right = regionReadings(snapshot, bId);
  const rows = FIELDS.map((def) => {
    const av = left.values[def.field];
    const bv = right.values[def.field];
    return {
      field: def.field,
      group: def.group,
      direction: def.direction,
      a: av === null ? NO_READER : av,
      b: bv === null ? NO_READER : bv,
      delta: av === null || bv === null ? null : bv - av,
      winner: winnerOf(def.direction, av, bv),
    };
  });
  const summary = {
    fields: rows.length,
    no_reader_cells: rows.filter((r) => r.a === NO_READER).length
      + rows.filter((r) => r.b === NO_READER).length,
    no_reader_both_fields: rows.filter((r) => r.a === NO_READER && r.b === NO_READER).length,
    no_reader_a: rows.filter((r) => r.a === NO_READER).length,
    no_reader_b: rows.filter((r) => r.b === NO_READER).length,
    present_both: rows.filter((r) => r.delta !== null).length,
    winners: {
      A: rows.filter((r) => r.winner === 'A').length,
      B: rows.filter((r) => r.winner === 'B').length,
      none: rows.filter((r) => r.winner === null).length,
    },
  };
  return { a: left.region, b: right.region, rows, summary };
}

/**
 * Compare every unordered pair of the contract's ten regions (45 pairs, contract
 * order) with an aggregate summary: pairs compared, fields per pair, the total
 * no-reader cell count over all pairs, and winner totals.
 * @param {import('../../src/feed/contract.js').Snapshot} snapshot
 * @returns {{pairs: object[], summary: object}}
 */
export function compareAllPairs(snapshot) {
  assertSnapshot(snapshot);
  const pairs = [];
  for (let i = 0; i < REGION_IDS.length; i += 1) {
    for (let j = i + 1; j < REGION_IDS.length; j += 1) {
      pairs.push(compare(snapshot, REGION_IDS[i], REGION_IDS[j]));
    }
  }
  const summary = {
    pairs: pairs.length,
    fields_per_pair: FIELDS.length,
    no_reader_count: pairs.reduce((n, p) => n + p.summary.no_reader_cells, 0),
    no_reader_both_count: pairs.reduce((n, p) => n + p.summary.no_reader_both_fields, 0),
    winners: {
      A: pairs.reduce((n, p) => n + p.summary.winners.A, 0),
      B: pairs.reduce((n, p) => n + p.summary.winners.B, 0),
      none: pairs.reduce((n, p) => n + p.summary.winners.none, 0),
    },
  };
  return { pairs, summary };
}

/**
 * Render one compare result as plain text: a header line
 * (`<A id> (<A key>) vs <B id> (<B key>)`) plus one line per row
 * (`<field> A=<a> B=<b> delta=<delta> winner=<A|B|->`) with missing cells and deltas
 * shown as 'no reader yet'. An absent/malformed result renders ''.
 * @param {object} result a compare() result
 * @returns {string}
 */
export function renderText(result) {
  if (!result || typeof result !== 'object' || !result.a || !result.b
    || !Array.isArray(result.rows)) {
    return '';
  }
  const lines = [`${result.a.id} (${result.a.key}) vs ${result.b.id} (${result.b.key})`];
  for (const row of result.rows) {
    lines.push(`${row.field} A=${row.a} B=${row.b} `
      + `delta=${row.delta === null ? NO_READER : row.delta} winner=${row.winner ?? '-'}`);
  }
  return lines.join('\n');
}
