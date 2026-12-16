// The asks lane for HQ (row t_2612160446498f128e, W-world-g15): the admin's open asks as one
// lane, oldest first, each with its age at a pinned read time, feeding HQ's count + oldest-age
// summary. Built on the landed shapes, never a copy of them:
// - input is the real asks-shaped record of this repo, `Quest` (src/feed/contract.js:40-41):
//   {id, region, title, status, lane, assignee, difficulty, age_h} — coverage already reads
//   snapshot quests as the open asks (pieces/coverage/inventory-r10.mjs:133-136). The reader is
//   tolerant of the standalone asks vocabulary the brief names (text/state/owner/at/answered_at)
//   because the live feed may carry asks directly one day; which word a shape uses never changes
//   the lane. No field is invented on the quest path: a quest carries no timestamp (the cut
//   converts created_at to age_h and discards it, tools/snapshot.py:172-180), so its timestamp
//   at the pinned now is derived as `now - age_h`, exactly hud questLine's age_h reading
//   (pieces/hud/format.js:187-195); a negative age_h is bad data and reads undated here,
//   a deliberate tightening of quests' clamp-at-0 (pieces/quests/quests.mjs:24-28).
// - age words and the source tail reuse hud's format.js (ageLabel: whole units, floored, a bad
//   clock reads 'unknown', a future stamp reads 'now'; sourceOf: a missing source reads
//   'unknown', never an invented one). This folder is never edited from here; importing is reuse.
// - privacy: ask text is scrubbed BEFORE it is cut (the snapshot cutter's order,
//   tools/snapshot.py:41-50, deny shapes as in test/privacy.test.mjs:10-18), then cut to at most
//   MAX_TEXT_CHARS with the ellipsis inside the cap, so a truncated preview never contains the
//   full original and no private span (email, IP, path, key name, token, money) survives the
//   scrub. Upstream scrubbing stays the primary defence; this is the belt on a ported surface.
// Pure: no clock read of its own (a pinned `now` is the caller's), input never mutated, and a
// malformed record is skipped, never thrown on — a lane is a bulk builder, like questBoard
// (pieces/quests/quests.mjs:63-82), not hud's single-line RangeError.
import { ageLabel, sourceOf } from '../hud/format.js';

/** The hard output cap for any ask text (brief rule), ellipsis included. */
export const MAX_TEXT_CHARS = 80;

// Private spans, scrubbed to a placeholder before any cut. Mirrors the repo deny shapes
// (test/privacy.test.mjs:10-18) plus the snapshot cutter's substitutions.
const PRIVATE_SPANS = [
  /[\w.+-]+@[\w-]+(?:\.[\w.]+)?/g, // email (TLD optional: person@localhost is still an address)
  /\b(?:sk|ghp|gho|xoxb|xoxp)-[A-Za-z0-9_-]{8,}/g, // token shapes
  /\bAKIA[0-9A-Z]{16}\b/g, // cloud access-key id shape
  /\b[A-Z][A-Z0-9_]*(?:_API_KEY|_KEY_ID|_KEY_SECRET|_SECRET)\b/g, // key-name shapes
  /\b\d{1,3}(?:\.\d{1,3}){3}\b/g, // IPv4
  /\b\d{3}[-. ]\d{3}[-. ]\d{4}\b/g, // phone-shaped number
  /[A-Za-z]:[\\/][^\s]*/g, // windows path
  /\/(?:Users|home)\/[^\s]*/g, // mac/linux home path
  /\$\s?-?\d[\d,]*(?:\.\d+)?/g, // money figure
];
const REDACTED = '[redacted]';

/**
 * An ask text with every private span replaced by `[redacted]`.
 * @param {unknown} text
 * @returns {string} the scrubbed text; non-string input reads as `''`
 */
export function redactAskText(text) {
  if (typeof text !== 'string') return '';
  let out = text;
  for (const rx of PRIVATE_SPANS) out = out.replace(rx, REDACTED);
  return out;
}

/**
 * An ask text safe to show: scrubbed first, then cut to at most MAX_TEXT_CHARS chars with a
 * trailing `…` inside the cap when cut — so the output never exceeds 80 chars and a truncated
 * preview never contains the full original.
 * @param {unknown} text
 * @returns {string}
 */
export function truncateAskText(text) {
  const clean = redactAskText(text);
  // Cut by code point, never by UTF-16 unit: a naive slice can split a surrogate pair and
  // emit a lone surrogate. The cap counts characters (code points), ellipsis included.
  const points = [...clean];
  if (points.length <= MAX_TEXT_CHARS) return clean;
  return `${points.slice(0, MAX_TEXT_CHARS - 1).join('')}…`;
}

// Normalized states. The quest vocabulary (todo/claimed/blocked) and the asks vocabulary
// (open) are the same bucket: the cut only ever carries open rows (tools/snapshot.py:167).
const OPEN_WORDS = new Set(['open', 'todo', 'claimed', 'blocked']);
const ANSWERED_WORDS = new Set(['answered']);
const CLOSED_WORDS = new Set(['closed', 'done', 'void']);

// The JS Date range (±8.64e15 ms): outside it `toISOString()` throws RangeError, and this
// piece's contract is to never throw on a bad stamp — out-of-range reads as unparseable.
const MAX_DATE_MS = 8.64e15;
// Largest usable age_h: derived timestamps and age_s (age_h * 3600) stay inside the Date range.
const MAX_AGE_H = 2_400_000_000;

/** Epoch ms for an ISO string / epoch-ms number / Date, or NaN when unparseable or out of range. */
function parseTime(value) {
  if (value instanceof Date) return value.getTime();
  if (typeof value === 'number') {
    return Number.isFinite(value) && Math.abs(value) <= MAX_DATE_MS ? value : NaN;
  }
  if (typeof value === 'string') return Date.parse(value);
  return NaN;
}

/** True when an epoch-ms value is safe to hand to `toISOString()` (finite, in Date range). */
function validMs(ms) {
  return typeof ms === 'number' && Number.isFinite(ms) && Math.abs(ms) <= MAX_DATE_MS;
}

/**
 * A record's usable age in hours: a finite, non-negative `age_h` inside the Date range, else
 * null. A negative age is bad data, not a fresh ask: here it reads unknown (undated), a
 * deliberate tightening of the quests clamp (pieces/quests/quests.mjs:24-28 clamps at 0).
 */
function usableAgeH(rec) {
  return typeof rec.age_h === 'number' && Number.isFinite(rec.age_h)
    && rec.age_h >= 0 && rec.age_h <= MAX_AGE_H
    ? rec.age_h
    : null;
}

/**
 * The first present value among `keys` on a record, else null. A nullish word and a blank
 * string (empty or whitespace-only) are both absent — the piece's own convention for state
 * (`''` reads null above), id and owner (cleanOwner). Present means non-blank, so a blank
 * `state` never masks a real `status`: with `''` counted present, `{state:'', status:'done'}`
 * read as a missing word, bucketed open, and a closed ask leaked into the open lane with
 * closed_count 0 (the PHONE-REVIEW defect this row fixes).
 * @param {object} rec
 * @param {string[]} keys the words to try, in order
 * @returns {unknown} the first non-blank value, else null
 */
function pick(rec, keys) {
  for (const k of keys) {
    const value = rec[k];
    if (value != null && !(typeof value === 'string' && value.trim() === '')) return value;
  }
  return null;
}

/**
 * What an owner word may print: scrubbed, trimmed, capped like ask text; empty reads as null
 * (absent), never an invented owner.
 * @param {unknown} raw
 * @returns {string|null}
 */
function cleanOwner(raw) {
  if (typeof raw !== 'string') return null; // a non-string owner word is bad data, never coerced
  const s = truncateAskText(raw).trim();
  return s === '' ? null : s;
}

/**
 * Extract the ask records and the snapshot (for source/now) from any accepted input shape:
 * an asks array, a snapshot (reads its `quests`), or an `{asks}` / `{quests}` wrapper.
 * Anything else reads as no records.
 */
function extract(input) {
  if (Array.isArray(input)) return { records: input, snapshot: null };
  if (input && typeof input === 'object') {
    if (Array.isArray(input.asks)) return { records: input.asks, snapshot: null };
    if (Array.isArray(input.quests)) return { records: input.quests, snapshot: input };
  }
  return { records: [], snapshot: null };
}

/**
 * The asks lane for HQ from an asks array or a snapshot.
 *
 * State is read from `state` or `status` and normalized: `open|todo|claimed|blocked` -> open,
 * `answered` -> answered, `closed|done|void` -> closed. DECIDED: a missing/empty state reads
 * open (an ask handed to this lane is open unless it says otherwise); an unrecognized non-empty
 * state is its own bucket, excluded from the lane and counted — never silently called open.
 * Owner is `owner` or `assignee` (empty -> null). Text is `text`, `title`, `body` or `question`,
 * always through {@link truncateAskText}. A timestamp is `at|created_at|createdAt|timestamp|date`;
 * quest records carry none, so a finite `age_h` derives it as `now - age_h` at the pinned now.
 * An ask with neither a parseable timestamp nor a finite `age_h` is undated: `age_s: null`,
 * `age_label: 'unknown'`, sorted last in input order — never aged 0, never thrown on.
 *
 * Duplicate ids keep the first occurrence within the same state bucket only, so an id first
 * seen closed does not swallow a later open record of the same id; every open ask appears
 * exactly once per id. Records with no id have no identity to dedupe by and each appears.
 * Non-object entries are skipped and counted as `malformed_skipped`; `asks_in` counts object
 * records only, so for an array input `input length = asks_in + malformed_skipped`.
 *
 * @param {unknown} input an asks array, a snapshot, or `{asks}` / `{quests}`
 * @param {{now?: string|number|Date}} [options] pinned read time; a snapshot's own `at` is the
 *   default. A bad/missing now makes clock ages unknown while `age_h` readings still stand.
 * @returns {{lane: {id: string|null, preview: string, state: 'open', raw_state: string|null,
 *   owner: string|null, at: string|null, at_source: 'carried'|'age_h'|null,
 *   age_s: number|null, age_label: string, undated: boolean}[],
 *   summary: {asks_in: number, open_count: number, answered_count: number, closed_count: number,
 *   unknown_state_count: number, duplicates_dropped: number, malformed_skipped: number,
 *   undated_count: number, oldest_age_s: number|null, oldest_age_label: string|null,
 *   oldest_id: string|null, answered_today_count: number|null},
 *   source: {name: string, at: string|null}, now: string|null}}
 */
export function buildAsksLane(input, options = {}) {
  const { records, snapshot } = extract(input);
  const nowGiven = options && options.now !== undefined;
  const nowMs = nowGiven
    ? parseTime(options.now)
    : parseTime(snapshot?.at);
  const nowValid = Number.isFinite(nowMs);

  const seenIds = new Set(); // `${bucket}:${id}` — dedupe is per state bucket (see docstring)
  const open = []; // {entry, tsMs, seq}
  let asksIn = 0;
  let answered = 0;
  let closed = 0;
  let unknownState = 0;
  let duplicatesDropped = 0;
  let malformedSkipped = 0;
  let answeredFieldCarried = false;
  let answeredToday = 0;
  const todayUtc = nowValid ? new Date(nowMs).toISOString().slice(0, 10) : null;

  records.forEach((rec, seq) => {
    if (!rec || typeof rec !== 'object' || Array.isArray(rec)) {
      malformedSkipped += 1; // malformed: skip and count it, never throw
      return;
    }
    asksIn += 1;

    const rawStateValue = pick(rec, ['state', 'status']);
    const rawState = rawStateValue == null || rawStateValue === '' ? null : String(rawStateValue);
    const word = rawState === null ? '' : rawState.trim().toLowerCase();
    let bucket;
    if (word === '' || OPEN_WORDS.has(word)) bucket = 'open';
    else if (ANSWERED_WORDS.has(word)) bucket = 'answered';
    else if (CLOSED_WORDS.has(word)) bucket = 'closed';
    else bucket = 'unknown';

    const idRaw = rec.id;
    const id = idRaw == null || idRaw === '' ? null : String(idRaw);
    if (id !== null) {
      const key = `${bucket}:${id}`;
      if (seenIds.has(key)) { duplicatesDropped += 1; return; }
      seenIds.add(key);
    }

    if (bucket === 'answered') answered += 1;
    else if (bucket === 'closed') closed += 1;
    else if (bucket === 'unknown') unknownState += 1;

    // Answered-today counts answered asks only, on the pinned now's UTC date. A closed_at is a
    // closure, not an answer, and an open ask carrying a stray answered_at is not an answer.
    const answeredRaw = pick(rec, ['answered_at', 'answeredAt']);
    if (answeredRaw !== null) {
      answeredFieldCarried = true;
      const answeredMs = parseTime(answeredRaw);
      if (bucket === 'answered' && todayUtc !== null && validMs(answeredMs)
        && new Date(answeredMs).toISOString().slice(0, 10) === todayUtc) {
        answeredToday += 1;
      }
    }

    if (bucket !== 'open') return;

    const ageH = usableAgeH(rec);
    const explicitMs = parseTime(pick(rec, ['at', 'created_at', 'createdAt', 'timestamp', 'date']));
    const explicitValid = Number.isFinite(explicitMs);
    const derivedMs = ageH !== null && nowValid ? nowMs - ageH * 3_600_000 : null;
    const tsMs = explicitValid ? explicitMs : (validMs(derivedMs) ? derivedMs : null);
    // 'carried' = the record's own timestamp; 'age_h' = derived from age_h at the pinned now
    // (the quest shape's only clock); null = undated, no timestamp either way.
    const atSource = explicitValid ? 'carried' : (tsMs !== null ? 'age_h' : null);
    const undated = tsMs === null && ageH === null;

    let ageS = null;
    if (explicitValid && nowValid) ageS = Math.max(0, Math.floor((nowMs - explicitMs) / 1000));
    else if (ageH !== null) ageS = Math.round(ageH * 3600);

    // hud's ageLabel over the pinned clock; with no usable clock, the same whole-unit rule
    // applied to the record's own age_s duration (epoch + duration reads back that duration).
    const ageLabelText = ageS === null
      ? 'unknown'
      : (tsMs !== null && nowValid
        ? ageLabel(new Date(tsMs).toISOString(), nowMs)
        : ageLabel(new Date(0).toISOString(), ageS * 1000));

    const textRaw = pick(rec, ['text', 'title', 'body', 'question']) ?? '';
    open.push({
      entry: {
        id,
        preview: truncateAskText(textRaw),
        state: 'open',
        raw_state: rawState,
        owner: cleanOwner(pick(rec, ['owner', 'assignee'])),
        at: tsMs === null ? null : new Date(tsMs).toISOString(),
        at_source: atSource,
        age_s: ageS,
        age_label: ageLabelText,
        undated,
      },
      tsMs,
      seq,
    });
  });

  const byIdThenSeq = (a, b) => {
    const ai = a.entry.id ?? '';
    const bi = b.entry.id ?? '';
    return ai < bi ? -1 : ai > bi ? 1 : a.seq - b.seq;
  };
  if (nowValid) {
    // Oldest first = smallest timestamp first (age_h-derived stamps land on the same clock);
    // id breaks a timestamp tie so the order is canonical. Undated last, input order.
    open.sort((a, b) => {
      if (a.tsMs === null && b.tsMs === null) return a.seq - b.seq;
      if (a.tsMs === null) return 1;
      if (b.tsMs === null) return -1;
      return a.tsMs !== b.tsMs ? a.tsMs - b.tsMs : byIdThenSeq(a, b);
    });
  } else {
    // No usable clock: durations are the only comparable ages. Known ages oldest-first, then
    // timestamp-only asks in timestamp order, then undated — never mixed-epoch comparisons.
    const rank = (o) => (o.entry.age_s !== null ? 0 : o.tsMs !== null ? 1 : 2);
    open.sort((a, b) => {
      const ra = rank(a);
      const rb = rank(b);
      if (ra !== rb) return ra - rb;
      if (ra === 0 && a.entry.age_s !== b.entry.age_s) return b.entry.age_s - a.entry.age_s;
      if (ra === 1 && a.tsMs !== b.tsMs) return a.tsMs - b.tsMs;
      return ra === 2 ? a.seq - b.seq : byIdThenSeq(a, b);
    });
  }
  const lane = open.map((o) => o.entry);

  let oldest = null;
  for (const e of lane) {
    if (e.age_s !== null && (oldest === null || e.age_s > oldest.age_s)) oldest = e;
  }

  return {
    lane,
    summary: {
      asks_in: asksIn,
      open_count: lane.length,
      answered_count: answered,
      closed_count: closed,
      unknown_state_count: unknownState,
      duplicates_dropped: duplicatesDropped,
      malformed_skipped: malformedSkipped,
      undated_count: lane.filter((e) => e.undated).length,
      oldest_age_s: oldest === null ? null : oldest.age_s,
      oldest_age_label: oldest === null ? null : oldest.age_label,
      oldest_id: oldest === null ? null : oldest.id,
      // null = the shape carries no answered timestamp anywhere (absent, never an invented 0);
      // a bad pinned now makes "today" unknowable the same way.
      answered_today_count: answeredFieldCarried && todayUtc !== null ? answeredToday : null,
    },
    source: snapshot ? sourceOf(snapshot, 'quests') : { name: 'unknown', at: null },
    now: nowValid ? new Date(nowMs).toISOString() : null,
  };
}
