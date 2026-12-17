// Seat assignment suggester (G-42, row t_261216100137f4743e).
//
// Pure function over two inputs: board-shaped quests (stage, region, age) and seat-shaped
// workloads (open counts, alive state). The stated rule is the least open claimed+READY
// load among alive seats, ties broken by seat id in code-unit order. A seat with no
// workload input (no open counts or no alive state) reads `no reader yet`, is never
// suggested, and is counted. Every suggestion carries its reasons as data: the winner's
// and runner-up's counts and loads, the tie set, and the no-reader/ineligible seats.
//
// No I/O, no clock, no DOM, no mutation of the inputs; every result is a fresh frozen
// object so a Suite port is a copy. See README.md for the API and DECIDED/STUDY notes.

import { ALIVE } from '../../src/feed/contract.js';

/** Exact sibling marker for a seat whose workload reader has no input. */
export const NO_READER_YET = 'no reader yet';

/** Stable rule code carried by every suggestion and its reasons. */
export const RULE = 'least-open-claimed+READY';

/** Stable tie-break code carried by every suggestion's reasons. */
export const TIE_BREAK = 'seat-id';

const ALIVE_SET = new Set(ALIVE);
const ELIGIBLE_ALIVE = new Set(ALIVE.filter((state) => state !== 'stopped'));

/** Throw a prefixed TypeError: malformed input only; legitimate gaps are results. */
function fail(message) {
  throw new TypeError(`seat-assigner: ${message}`);
}

/**
 * Render a value for a fail() message without ever throwing. JSON.stringify raises a
 * TypeError on a value it cannot serialize (a BigInt, a circular reference, a throwing
 * toJSON); interpolated into a fail() message that TypeError escapes BEFORE fail() runs,
 * so the caller gets the engine's unprefixed error and never learns the seat/key the
 * refusal is about. So serialize what JSON can, and fall back to the value's type and a
 * safe text form — which keeps the promised prefixed TypeError and its field names.
 * Output is byte-identical to JSON.stringify for every currently-serializable value, so
 * no existing message, test or bench line changes.
 * @param {unknown} value
 * @returns {string} a short human-readable rendering that never throws
 */
function show(value) {
  try {
    const json = JSON.stringify(value);
    return json === undefined ? 'undefined' : json;
  } catch {
    const type = typeof value;
    try {
      return `${type} ${String(value)}`;
    } catch {
      return type;
    }
  }
}

/** Code-unit string order, the stated deterministic seat-id tie-break. */
function bySeatId(a, b) {
  if (a === b) return 0;
  return a < b ? -1 : 1;
}

/** Read one non-negative finite open count, refusing bad values by name. */
function readCount(value, seat, key) {
  if (typeof value !== 'number' || !Number.isFinite(value) || value < 0) {
    fail(`workload ${seat}: ${key} count must be a non-negative finite number (${show(value)})`);
  }
  return value;
}

/**
 * Normalize one seat-shaped workload record. Missing open counts or missing alive state
 * is a `no reader yet` gap; a stopped seat with counts is ineligible; working/waiting with
 * counts is eligible. The counts object is a fresh frozen copy of {claimed, READY}. The
 * record's `kind` is internal to the analysis and never published (see publicEligible).
 * @param {unknown} rec
 * @param {number} index
 * @returns {object} frozen normalized record
 */
function parseWorkload(rec, index) {
  if (!rec || typeof rec !== 'object' || Array.isArray(rec)) {
    fail(`workload must be an object (index ${index})`);
  }
  const seatRaw = rec.seat !== undefined ? rec.seat : rec.id;
  if (typeof seatRaw !== 'string' || seatRaw.length === 0) {
    fail(`workload seat id must be a non-empty string (${show(seatRaw)})`);
  }
  const seat = seatRaw;

  const aliveRaw = rec.alive !== undefined ? rec.alive : rec.state;
  let alive = null;
  if (aliveRaw !== undefined && aliveRaw !== null) {
    if (typeof aliveRaw !== 'string' || !ALIVE_SET.has(aliveRaw)) {
      fail(`workload ${seat}: bad alive state ${show(aliveRaw)}`);
    }
    alive = aliveRaw;
  }

  const rawCounts = rec.open !== undefined ? rec.open
    : rec.open_counts !== undefined ? rec.open_counts
      : rec.counts;
  let counts = null;
  if (rawCounts !== undefined && rawCounts !== null) {
    if (typeof rawCounts !== 'object' || Array.isArray(rawCounts)) {
      fail(`workload ${seat}: open counts must be an object`);
    }
    const hasClaimed = Object.prototype.hasOwnProperty.call(rawCounts, 'claimed');
    const readyKey = Object.prototype.hasOwnProperty.call(rawCounts, 'READY') ? 'READY'
      : Object.prototype.hasOwnProperty.call(rawCounts, 'ready') ? 'ready'
        : null;
    if (hasClaimed || readyKey !== null) {
      const claimed = hasClaimed ? readCount(rawCounts.claimed, seat, 'claimed') : 0;
      const ready = readyKey !== null ? readCount(rawCounts[readyKey], seat, 'READY') : 0;
      counts = Object.freeze({ claimed, READY: ready });
    }
  }

  if (alive === null || counts === null) {
    return Object.freeze({ seat, kind: 'no_reader', status: NO_READER_YET, alive, counts });
  }
  const load = counts.claimed + counts.READY;
  if (!ELIGIBLE_ALIVE.has(alive)) {
    return Object.freeze({ seat, kind: 'ineligible', alive, counts, load, status: 'stopped' });
  }
  return Object.freeze({ seat, kind: 'eligible', alive, counts, load, status: 'eligible' });
}

/**
 * Publish one eligible seat as the public record the README documents:
 * {seat, alive, counts, load}. The internal classification never leaves the analysis —
 * the landed siblings rebuild published records the same way
 * (pieces/route-planner/route-planner.mjs:407-420 strips the internal kind/closed).
 * @param {object} rec internal eligible record from parseWorkload
 * @returns {object} frozen public record
 */
function publicEligible(rec) {
  return Object.freeze({ seat: rec.seat, alive: rec.alive, counts: rec.counts, load: rec.load });
}

/**
 * Normalize the workloads input once into no-reader ids, ineligible records and the
 * eligible ranking by (load, seat id). Never mutates the array or its records.
 * @param {unknown} workloads
 * @returns {object}
 */
function analyzeWorkloads(workloads) {
  if (!Array.isArray(workloads)) fail('workloads must be an array');
  const seen = new Set();
  const noReader = [];
  const ineligible = [];
  const eligible = [];
  for (let i = 0; i < workloads.length; i += 1) {
    const rec = parseWorkload(workloads[i], i);
    if (seen.has(rec.seat)) fail(`duplicate seat id ${rec.seat}`);
    seen.add(rec.seat);
    if (rec.kind === 'no_reader') noReader.push(rec.seat);
    else if (rec.kind === 'ineligible') ineligible.push(rec);
    else eligible.push(publicEligible(rec));
  }
  noReader.sort(bySeatId);
  ineligible.sort((a, b) => bySeatId(a.seat, b.seat));
  eligible.sort((a, b) => (a.load - b.load) || bySeatId(a.seat, b.seat));
  const noReaderFrozen = Object.freeze(noReader);
  return Object.freeze({
    seats_considered: workloads.length,
    eligible_seats: eligible.length,
    ineligible_seats: ineligible.length,
    no_reader_seats: noReader.length,
    no_reader: noReaderFrozen,
    ineligible: Object.freeze(ineligible.map((rec) => Object.freeze({
      seat: rec.seat, alive: rec.alive, reason: 'stopped',
    }))),
    eligible: Object.freeze(eligible),
    winner: eligible.length > 0 ? eligible[0] : null,
    runner_up: eligible.length > 1 ? eligible[1] : null,
  });
}

/**
 * Normalize one board-shaped quest. Empty quest input (null, undefined, {}, [], or a record
 * with none of stage/status/region/age) reads null; malformed non-empty values throw.
 * @param {unknown} quest
 * @returns {object|null} frozen {id, stage, region, age_h} or null
 */
function parseQuest(quest) {
  if (quest === undefined || quest === null) return null;
  if (Array.isArray(quest)) {
    if (quest.length === 0) return null;
    fail('quest must be a single object; use suggestAssignments for a list');
  }
  if (typeof quest !== 'object') fail('quest must be an object');
  if (Object.keys(quest).length === 0) return null;

  const rawStage = quest.stage !== undefined ? quest.stage : quest.status;
  if (rawStage !== undefined && rawStage !== null
    && (typeof rawStage !== 'string' || rawStage.length === 0)) {
    fail(`quest stage must be a non-empty string (${show(rawStage)})`);
  }
  const rawRegion = quest.region;
  if (rawRegion !== undefined && rawRegion !== null && typeof rawRegion !== 'string') {
    fail(`quest region must be a string (${show(rawRegion)})`);
  }
  const rawAge = quest.age_h !== undefined ? quest.age_h : quest.age;
  if (rawAge !== undefined && rawAge !== null
    && (typeof rawAge !== 'number' || !Number.isFinite(rawAge) || rawAge < 0)) {
    fail(`quest age must be a non-negative finite number (${show(rawAge)})`);
  }
  const rawId = quest.id;
  if (rawId !== undefined && rawId !== null && typeof rawId !== 'string') {
    fail(`quest id must be a string (${show(rawId)})`);
  }
  const normalized = {
    id: rawId === undefined || rawId === null ? null : rawId,
    stage: rawStage === undefined || rawStage === null ? null : rawStage,
    region: rawRegion === undefined || rawRegion === null ? null : rawRegion,
    age_h: rawAge === undefined || rawAge === null ? null : rawAge,
  };
  if (normalized.stage === null && normalized.region === null && normalized.age_h === null) {
    return null;
  }
  return Object.freeze(normalized);
}

/** Frozen reasons object shared by every suggestion path, so the shape never varies. */
function buildReasons({ quest, winner, runnerUp, tied, loadGap, tieBreakApplied, analysis, detail }) {
  return Object.freeze({
    rule: RULE,
    tie_break: TIE_BREAK,
    quest,
    winner,
    runner_up: runnerUp,
    winner_counts: winner === null ? null : winner.counts,
    runner_up_counts: runnerUp === null ? null : runnerUp.counts,
    load_gap: loadGap,
    tied_with_winner: Object.freeze(tied),
    tie_break_applied: tieBreakApplied,
    seats_considered: analysis.seats_considered,
    eligible_seats: analysis.eligible_seats,
    ineligible_seats: analysis.ineligible_seats,
    no_reader_seats: analysis.no_reader_seats,
    no_reader: analysis.no_reader,
    ineligible: analysis.ineligible,
    detail,
  });
}

/** Build one frozen suggestion for a normalized quest and workload analysis. */
function buildSuggestion(questInput, analysis) {
  const quest = parseQuest(questInput);
  if (quest === null) {
    const reasons = buildReasons({
      quest: null,
      winner: null,
      runnerUp: null,
      tied: [],
      loadGap: null,
      tieBreakApplied: false,
      analysis,
      detail: 'empty quest input: no seat suggested',
    });
    return Object.freeze({
      seat: null, winner: null, runner_up: null, reason: 'no-quest', quest: null, reasons,
    });
  }
  if (analysis.winner === null) {
    const reasons = buildReasons({
      quest,
      winner: null,
      runnerUp: null,
      tied: [],
      loadGap: null,
      tieBreakApplied: false,
      analysis,
      detail: 'no eligible alive seat with workload input',
    });
    return Object.freeze({
      seat: null, winner: null, runner_up: null, reason: 'no-eligible-seat', quest, reasons,
    });
  }
  const winner = analysis.winner;
  const runnerUp = analysis.runner_up;
  const tied = analysis.eligible
    .filter((rec) => rec.load === winner.load)
    .map((rec) => rec.seat);
  const loadGap = runnerUp === null ? null : runnerUp.load - winner.load;
  const tieBreakApplied = tied.length > 1;
  const detail = runnerUp === null
    ? `least open claimed+READY load: ${winner.seat} (load ${winner.load}); no runner-up`
    : `least open claimed+READY load: ${winner.seat} (load ${winner.load}) vs runner-up `
      + `${runnerUp.seat} (load ${runnerUp.load})`;
  const reasons = buildReasons({
    quest,
    winner,
    runnerUp,
    tied,
    loadGap,
    tieBreakApplied,
    analysis,
    detail,
  });
  return Object.freeze({
    seat: winner.seat,
    winner,
    runner_up: runnerUp,
    reason: RULE,
    quest,
    reasons,
  });
}

/**
 * Suggest the seat for one board-shaped quest over seat-shaped workloads.
 * Pure: never mutates either input; returns a fresh frozen suggestion. Empty quest input
 * returns `seat: null`, `reason: 'no-quest'` (never a guessed seat). No eligible alive
 * seat with workload input returns `seat: null`, `reason: 'no-eligible-seat'`.
 *
 * @param {object|null} quest  board-shaped quest ({id?, stage|status, region, age_h|age})
 * @param {object[]} workloads  seat-shaped workloads ({seat|id, alive|state, open|open_counts|counts})
 * @returns {object} frozen suggestion with seat, winner, runner_up, reason, quest, reasons
 */
export function suggestSeat(quest, workloads) {
  const analysis = analyzeWorkloads(workloads);
  return buildSuggestion(quest, analysis);
}

/**
 * Suggest seats for a list of board-shaped quests over one seat-shaped workload input.
 * Pure and frozen like suggestSeat; empty quest input returns suggestions: [], suggestion:
 * null and reason: 'no-quests', with the workload counts still reported.
 *
 * @param {object[]|null|undefined} quests  board-shaped quests to assign
 * @param {object[]} workloads  seat-shaped workloads
 * @returns {object} frozen batch result (suggestions, suggestion, seat, reason, reasons, counts)
 */
export function suggestAssignments(quests, workloads) {
  const analysis = analyzeWorkloads(workloads);
  let list;
  if (quests === undefined || quests === null) list = [];
  else if (!Array.isArray(quests)) fail('quests must be an array');
  else list = quests;

  if (list.length === 0) {
    const reasons = buildReasons({
      quest: null,
      winner: null,
      runnerUp: null,
      tied: [],
      loadGap: null,
      tieBreakApplied: false,
      analysis,
      detail: 'empty quest input: no suggestions',
    });
    return Object.freeze({
      suggestions: Object.freeze([]),
      suggestion: null,
      seat: null,
      reason: 'no-quests',
      reasons,
      suggestions_made: 0,
      seats_considered: analysis.seats_considered,
      eligible_seats: analysis.eligible_seats,
      ineligible_seats: analysis.ineligible_seats,
      no_reader_seats: analysis.no_reader_seats,
      no_reader: analysis.no_reader,
    });
  }

  const suggestions = Object.freeze(list.map((quest) => buildSuggestion(quest, analysis)));
  const first = suggestions[0];
  const anySeat = suggestions.some((s) => s.seat !== null);
  const reason = anySeat ? RULE
    : suggestions.every((s) => s.reason === 'no-quest') ? 'no-quests' : 'no-eligible-seat';
  return Object.freeze({
    suggestions,
    suggestion: first,
    seat: first.seat,
    reason,
    reasons: first.reasons,
    suggestions_made: suggestions.length,
    seats_considered: analysis.seats_considered,
    eligible_seats: analysis.eligible_seats,
    ineligible_seats: analysis.ineligible_seats,
    no_reader_seats: analysis.no_reader_seats,
    no_reader: analysis.no_reader,
  });
}
