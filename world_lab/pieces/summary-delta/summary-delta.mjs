// summary-delta (G-48): the world summary delta against the previous read.
//
// Given two world-summary reads (the landed world-summary G-32 piece's output
// shape — imported here, never edited), the delta line: the SAME bounded
// template family as the summary line, with every slot holding the signed
// change `after − before`, and a gap on either side rendered as the gap marker
// and counted — never an invented zero.
//
// Reuse, never a redo: the reads come from `summaryData`
// (pieces/world-summary/world-summary.mjs), so the two lines share their labels
// and their order and every number reconciles with the same fields the summary
// line renders. The gap grammar is snapshot-diff's ("a missing or malformed
// section is counted in gaps, never as a silent zero — an absent collection is
// not an empty one"), the sign law is region-compare's (`delta = B − A`), and
// the export shape is weather-line's (TEMPLATE, frozen SLOTS, GAP,
// MAX_LINE_CHARS, a slots map with the rendered text per slot).
//
// Pure: reads two reports, mutates neither, no I/O, no DOM, no timers and no
// clock of its own — the read times come from the reads. See README.md for the
// template, the slot table and every DECIDED rule.

import { summaryData } from '../world-summary/world-summary.mjs';

/** The fixed line template: world-summary's, slot for slot, holding signed changes. */
export const TEMPLATE = 'seats working={working} alive={alive} total={total} | quests todo={todo} claimed={claimed} blocked={blocked} | fires open={open} RED={RED} AMBER={AMBER} worst={worst} | silent={silent} | qold={qold} | fold={fold} | machines loaded={loaded} | gaps={gaps}';

/** Slot names in template order. `gaps` is last: it is this delta's own gap count. */
export const SLOTS = Object.freeze([
  'working', 'alive', 'total', 'todo', 'claimed', 'blocked',
  'open', 'RED', 'AMBER', 'worst', 'silent', 'qold', 'fold', 'loaded', 'gaps',
]);

/** The gap marker: a slot either read cannot resolve, never a guessed number. */
export const GAP = '?';

/** The worst fire size classes the summary's `worst` slot can name. */
const WORDS = Object.freeze(['RED', 'AMBER', 'none']);

/**
 * The widest token each slot can render: a signed number (a sign, the digits
 * and at most `places` decimals), a class transition (`none>AMBER`), an age
 * transition (`none>99999d`) or the gap count (at most 14: only the 14 other
 * slots can gap). Fixed text plus these widths is the whole bound.
 */
const SLOT_MAX_CHARS = Object.freeze({
  working: 8, alive: 8, total: 8, todo: 8, claimed: 8, blocked: 8,
  open: 8, RED: 8, AMBER: 8,
  worst: 9,
  silent: 13, qold: 13, fold: 13,
  loaded: 6,
  gaps: 2,
});

/** The template's fixed text (its length minus the placeholder tokens). */
const FIXED_CHARS = TEMPLATE.length - SLOTS.reduce((n, s) => n + `{${s}}`.length, 0);

/**
 * The length bound of the delta line: the template's fixed text plus the widest
 * token each slot can render. Nothing outside that vocabulary ever enters the
 * line (a number, a fixed word, an age word or the marker), so its length is
 * bounded by the template whatever the data.
 */
export const MAX_LINE_CHARS = FIXED_CHARS + SLOTS.reduce((n, s) => n + SLOT_MAX_CHARS[s], 0);

/** A finite number as a slot value; anything else (absent, a string, NaN) is no count at all. */
const num = (v) => (typeof v === 'number' && Number.isFinite(v) ? v : null);

/** One number as at most `places` decimals, trailing zeros dropped ('75', '54.5'). */
function trimN(x, places) {
  const p = 10 ** places;
  const r = Math.round(x * p) / p;
  return Number.isInteger(r) ? String(r) : r.toFixed(places).replace(/0+$/, '').replace(/\.$/, '');
}

/**
 * A signed change: `0` when nothing changed, else the sign and the magnitude
 * rounded to `places` decimals — a nonzero change that rounds to zero keeps
 * its sign and reads `+0`/`-0` while the exact value stays in the breakdown.
 */
function signedDelta(x, places) {
  if (x === 0) return '0';
  return `${x < 0 ? '-' : '+'}${trimN(Math.abs(x), places)}`;
}

/**
 * One read's slot source: the per-slot value out of a summary report, or null
 * when the read cannot resolve it. Optional chaining keeps a truncated read a
 * gap rather than a crash.
 */
const SLOT_DEFS = Object.freeze({
  working: { kind: 'count', places: 0, of: (r) => r.seats?.working },
  alive: { kind: 'count', places: 0, of: (r) => r.seats?.alive },
  total: { kind: 'count', places: 0, of: (r) => r.seats?.total },
  todo: { kind: 'count', places: 0, of: (r) => r.quests?.byStage?.todo },
  claimed: { kind: 'count', places: 0, of: (r) => r.quests?.byStage?.claimed },
  blocked: { kind: 'count', places: 0, of: (r) => r.quests?.byStage?.blocked },
  open: { kind: 'count', places: 0, of: (r) => r.fires?.open },
  RED: { kind: 'count', places: 0, of: (r) => r.fires?.byLevel?.RED },
  AMBER: { kind: 'count', places: 0, of: (r) => r.fires?.byLevel?.AMBER },
  worst: {
    kind: 'word',
    // the class only when the fire set is complete; an incomplete set is a gap,
    // never a partial class presented as the world's worst
    of: (r) => {
      if (r.fires?.complete !== true) return null;
      // A missing field is not the empty class: `worstLevel === null` means "no
      // fires, complete" (data, rendered 'none'); an absent field cannot resolve
      // the class and is a gap, never a fabricated 'none'.
      const w = r.fires.worstLevel;
      if (w === undefined) return null;
      const cls = w === null ? 'none' : w;
      return WORDS.includes(cls) ? cls : null;
    },
  },
  silent: { kind: 'age', of: (r) => r.seats && { count: r.seats.silent, ageS: r.seats.oldestSilentAgeS, word: r.seats.oldestSilentAge } },
  qold: { kind: 'age', of: (r) => r.quests && { count: r.quests.open, ageS: r.quests.oldestAgeS, word: r.quests.oldestAge } },
  fold: { kind: 'age', of: (r) => r.fires && { count: r.fires.open, ageS: r.fires.oldestAgeS, word: r.fires.oldestAge } },
  loaded: { kind: 'pct', places: 1, of: (r) => r.machines?.loadPct },
});

/**
 * One read's oldest-age state: `number` (with its exact age in seconds at that
 * read's pin), `none` (the section is present and has no candidate at all) or
 * `gap` (a candidate exists but none is dated, or the section or the pin does
 * not resolve). A `none` is data, not a zero and not a gap.
 */
function ageState(entry) {
  const count = num(entry?.count);
  if (count === null) return { kind: 'gap' };
  if (count === 0) return { kind: 'none' };
  const s = num(entry?.ageS);
  const word = entry?.word;
  if (s === null || typeof word !== 'string' || word === '' || word === GAP) return { kind: 'gap' };
  return { kind: 'number', s, word };
}

/** Which side(s) of a slot could not resolve: 'before', 'after' or 'both'. */
function sideOf(bMissing, aMissing) {
  if (bMissing && aMissing) return 'both';
  return bMissing ? 'before' : 'after';
}

/** A slot the report carries for one name: the rendered text plus its evidence. */
function reportSlot(name, kind, before, after, gap, text, delta = null, extra = {}) {
  return {
    slot: name,
    kind,
    before: gap ? null : before,
    after: gap ? null : after,
    delta,
    text,
    gap,
    ...extra,
  };
}

/** A count / pct slot: the signed difference of the two reads' own numbers. */
function numericSlot(name, def, beforeRead, afterRead) {
  const b = num(def.of(beforeRead));
  const a = num(def.of(afterRead));
  if (b === null || a === null) {
    return reportSlot(name, def.kind, null, null, true, GAP);
  }
  return reportSlot(name, def.kind, b, a, false, signedDelta(a - b, def.places), a - b);
}

/** The worst-class slot: the unchanged word, the moved transition, or the marker. */
function wordSlot(name, def, beforeRead, afterRead) {
  const b = def.of(beforeRead);
  const a = def.of(afterRead);
  if (b === null || a === null) {
    return reportSlot(name, def.kind, null, null, true, GAP);
  }
  const text = b === a ? b : `${b}>${a}`;
  return reportSlot(name, def.kind, b, a, false, text, null, { moved: b !== a });
}

/** An age slot: signed seconds, `0` when both sides agree, the transition when one side has none. */
function ageSlot(name, def, beforeRead, afterRead) {
  const bs = ageState(def.of(beforeRead));
  const as = ageState(def.of(afterRead));
  if (bs.kind === 'gap' || as.kind === 'gap') {
    return reportSlot(name, def.kind, null, null, true, GAP);
  }
  if (bs.kind === 'none' && as.kind === 'none') {
    // neither read has an oldest age: the absence did not change
    return reportSlot(name, def.kind, 'none', 'none', false, '0', 0);
  }
  if (bs.kind === 'none' || as.kind === 'none') {
    // one side has no oldest age: there is no number to subtract, so the slot
    // names the move with the reads' own age words — never +<the one age we have>
    return reportSlot(name, def.kind, bs.word ?? 'none', as.word ?? 'none', false, `${bs.word ?? 'none'}>${as.word ?? 'none'}`, null, { moved: true });
  }
  return reportSlot(name, def.kind, bs.word, as.word, false, signedDelta(as.s - bs.s, 3), as.s - bs.s);
}

/**
 * Whether one read cannot resolve a slot: the same rule each slot kind uses
 * when it renders (`ageState` gap, a null word, a non-finite number). Kept
 * beside `gapEntry` so the reported gap side matches the slot that gapped.
 */
function slotMissing(name, read) {
  const def = SLOT_DEFS[name];
  if (def.kind === 'age') return ageState(def.of(read)).kind === 'gap';
  if (def.kind === 'word') return def.of(read) === null;
  return num(def.of(read)) === null;
}

/** The gap entry for one unresolvable slot: which side(s) the marker stands for. */
function gapEntry(name, beforeRead, afterRead) {
  return { slot: name, side: sideOf(slotMissing(name, beforeRead), slotMissing(name, afterRead)) };
}

/**
 * The delta of two world-summary reads: the line and its breakdown, slot for slot.
 *
 * `delta = after − before`, so `delta(b, a)` negates `delta(a, b)` exactly: a
 * number negates, a class or age transition mirrors (from and to swap), a gap
 * stays a gap (it is symmetric) and the gap count is identical.
 *
 * @param {object} before the previous read (`summaryData`'s output shape)
 * @param {object} after the current read
 * @returns {{at: {before: string|null, after: string|null, same: boolean}, line: string,
 *   slots: {[slot]: {slot: string, kind: string, before: *, after: *, delta: number|null, text: string, gap: boolean}},
 *   changed: number, gaps: {slot: string, side: string}[], gapCount: number,
 *   inputGaps: {before: number|null, after: number|null}, sections: {before: object|null, after: object|null}}}
 *   `slots[name].text` is exactly the token the line renders for that slot; a
 *   gap slot's `text` is the marker and it is counted in `gaps`; `changed`
 *   counts the slots that moved (a gap is unknown, never counted as moved).
 * @throws {TypeError} when either read is missing or not an object
 */
export function summaryDelta(before, after) {
  assertRead(before, 'before');
  assertRead(after, 'after');

  const slots = {};
  const gaps = [];
  let changed = 0;
  for (const name of SLOTS) {
    if (name === 'gaps') continue; // rendered last, from this delta's own count
    const def = SLOT_DEFS[name];
    const s = def.kind === 'word' ? wordSlot(name, def, before, after)
      : def.kind === 'age' ? ageSlot(name, def, before, after)
        : numericSlot(name, def, before, after);
    slots[name] = s;
    if (s.gap) gaps.push(gapEntry(name, before, after));
    else if (s.kind === 'word' ? s.moved : s.text !== '0') changed += 1;
  }
  // the gap count itself: always a number, never a marker (world-summary's rule)
  slots.gaps = reportSlot('gaps', 'gaps', num(before.gapCount), num(after.gapCount), false, '0', null);

  const line = TEMPLATE
    .replace('{working}', slots.working.text)
    .replace('{alive}', slots.alive.text)
    .replace('{total}', slots.total.text)
    .replace('{todo}', slots.todo.text)
    .replace('{claimed}', slots.claimed.text)
    .replace('{blocked}', slots.blocked.text)
    .replace('{open}', slots.open.text)
    .replace('{RED}', slots.RED.text)
    .replace('{AMBER}', slots.AMBER.text)
    .replace('{worst}', slots.worst.text)
    .replace('{silent}', slots.silent.text)
    .replace('{qold}', slots.qold.text)
    .replace('{fold}', slots.fold.text)
    .replace('{loaded}', slots.loaded.text)
    .replace('{gaps}', String(gaps.length));
  // the gaps slot carries this delta's own count, so the line and the map agree
  slots.gaps.text = String(gaps.length);
  slots.gaps.delta = null;

  return {
    at: {
      before: numStr(before.at),
      after: numStr(after.at),
      same: before.at === after.at && before.at !== undefined,
    },
    line,
    slots,
    changed,
    gaps,
    gapCount: gaps.length,
    inputGaps: { before: num(before.gapCount), after: num(after.gapCount) },
    sections: { before: before.sections ?? null, after: after.sections ?? null },
  };
}

/** A read's read time as the read reports it (an ISO string, else null). */
function numStr(v) {
  return typeof v === 'string' && v !== '' ? v : null;
}

/** A read must at least be an object: a missing or malformed read is refused, never a zeroed delta. */
function assertRead(read, side) {
  if (!read || typeof read !== 'object' || Array.isArray(read)) {
    throw new TypeError(`summaryDelta: a world-summary read required (${side})`);
  }
}

/**
 * The delta line alone (see `summaryDelta` for the breakdown).
 * @param {object} before the previous world-summary read
 * @param {object} after the current world-summary read
 * @returns {string} the bounded delta line
 * @throws {TypeError} when either read is missing or not an object
 */
export function renderSummaryDelta(before, after) {
  return summaryDelta(before, after).line;
}

/**
 * Read two snapshots and delta the reads: `opts.at` pins BOTH reads at one time
 * (the default is each snapshot's own `at`), so the age slots measure the
 * world's change and not two different clocks. Same report as `summaryDelta`.
 * @param {import('../../src/feed/contract.js').Snapshot} beforeSnapshot
 * @param {import('../../src/feed/contract.js').Snapshot} afterSnapshot
 * @param {{at?: string|number|Date}} [opts] `at` pins the read time of both reads
 * @returns {object} the summaryDelta report of the two reads
 * @throws {TypeError} when a snapshot is missing or not an object
 */
export function readSummaryDelta(beforeSnapshot, afterSnapshot, opts = {}) {
  const options = opts && typeof opts === 'object' ? opts : {};
  return summaryDelta(summaryData(beforeSnapshot, options), summaryData(afterSnapshot, options));
}