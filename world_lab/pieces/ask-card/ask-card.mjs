// The single ask detail card (world_lab/pieces/ask-card): one admin ask expanded — age at a pinned
// read time, state, owner, linked row/quest, and at most 80 chars of its text — under the wave-2
// privacy hard rule (world_lab/README.md): an ask's text is never shown beyond 80 chars and never
// quoted in full, and the shape-based privates (fund figures in $, emails, tokens, account ids,
// paths, hosts) never appear in any output field. A bare person name spelled out in free text is
// not shape-detectable; that removal stays upstream at the snapshot cut (README CONTRACT ASK 3).
//
// Built on the live asks input shape directly: the asks-lane piece (G-15) has not landed in this
// checkout and the contract carries no `asks` collection (`src/feed/contract.js:30`), so the primary
// record is the contract `Quest` (`contract.js:40-41`: id/region/title/status/lane/assignee/
// difficulty/age_h) plus the generic ask fields the brief names (owner, a timestamp, a linked row)
// wherever a shape carries them. Field precedence is documented per helper below, never invented
// silently: first name in each list wins.
//
// Privacy is scrub-then-cut, mirroring the canonical snapshot scrubber
// (`world_lab/tools/snapshot.py:28-50`, shapes and placeholder labels) and the deny shapes in
// `world_lab/test/privacy.test.mjs:10-18`. There is no exported JS scrub helper in world_lab/ to
// import (hud's 60-char cut is private), so the shapes live here and `scrubText` is exported for
// tests. Scrubbing runs before the 80-char cut, so a private string straddling the cut is still
// replaced whole. Every string field of a card — text, id, state, owner, linked_row — passes
// through the same scrub and the same 80-char cap, so no card field can carry a plant or exceed
// the cap. The piece is pure: it reads no clock (the read time is pinned by the caller), holds no
// state, and never mutates its input. A contract change this piece needs is a CONTRACT ASK in
// README.md, never an edit to src/feed/ or data/.

/** The hard cap: at most 80 chars of an ask ever appear on a card. */
export const TEXT_CAP = 80;

/** What a card's linked_row reads when the ask names no linked row/quest. */
export const NO_READER_YET = 'no reader yet';

// Private shapes, from tools/snapshot.py:28-50 and test/privacy.test.mjs:10-18, widened where the
// canonical shapes let a plant through (money: dot-form cents and USD-words; tokens: dash-less sk… tails,
// short separated tails, AKIA ids, UUIDs; accounts: separator-less, spaced-digit, id-word,
// punctuated and repeated-id ids (`account id: 9`/`account_id=9`/`account id - 9`/`account id id 9`),
// putting punctuation or separator runs between keyword, id word(s) and digits). The money
// pattern adds €£¥ to snapshot.py's `$`. Measured 2026-12-16: none of the widened shapes
// matches any snapshot quest title/assignee/status/id, so the live shape is unaffected.
const EMAIL = /(?:[\w.+-]+|"[^"@]+")@[\w-]+(?:\.[\w-]+)*/g;
const MONEY = /[$€£¥]\s?-?(?:\d[\d,.]*|\.\d+)/g;
const MONEY_WORD = /\b(?:USD|EUR|GBP)\s?-?\d[\d,.]*/gi;
const IPV4 = /\b\d{1,3}(?:\.\d{1,3}){3}(?::\d+)?\b/g;
const WINPATH = /[A-Za-z]:[\\/][^\s'"|,;)]*/g;
const POSIX_HOME = /(?:\/c)?\/(?:Users|home|data\/data)\/[^\s'"|,;)]*/g;
const KEYNAME = /\b[A-Z][A-Z0-9_]*(?:_API_KEY|_KEY_ID|_KEY_SECRET|_TOKEN|_SECRET)\b/g;
const TOKENISH = /\b(?:sk|ghp|gho|xoxb|xoxp)[-_][A-Za-z0-9_-]{4,}|\b(?:sk|ghp|gho|xoxb|xoxp)[A-Za-z0-9_-]{10,}/g;
const AWS_KEY_ID = /\bAKIA[0-9A-Z]{16}\b/g;
const LONG_HEX = /\b[0-9a-fA-F]{32,}\b/g;
const UUID_SHAPE = /\b[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}\b/g;
const ACCOUNT_ID = /\b(?:acct|account)[-_ =:]*(?:id[-_ =:]*)*\d[\w-]*(?:[-_ =:]*(?:id[-_ =:]*)*\d[\w-]*)*/gi;
const SPACED_DIGITS = /\b\d{4}(?:[ -]\d{4}){2,}\b/g;
const LONG_DIGITS = /\b\d{12,}\b/g;
const FUNDCTX = /\b(fund|twin|pnl|equity|balance|drawdown|gain|loss|live week|wallet|account)\b/i;
const PCT = /[-+]?\d+(?:\.\d+)?\s?%/g;

const REPLACEMENTS = [
  [EMAIL, '<email>'],
  [WINPATH, '<path>'],
  [POSIX_HOME, '<path>'],
  [IPV4, '<host>'],
  [KEYNAME, '<key>'],
  [AWS_KEY_ID, '<key>'],
  [TOKENISH, '<token>'],
  [LONG_HEX, '<token>'],
  [UUID_SHAPE, '<token>'],
  [MONEY, '<money>'],
  [MONEY_WORD, '<money>'],
  [ACCOUNT_ID, '<account>'],
  [SPACED_DIGITS, '<account>'],
  [LONG_DIGITS, '<account>'],
];

/**
 * Scrub one value for display: every private shape (email, $-figure, host, path, key name, token,
 * account id — the snapshot.py shapes) becomes a placeholder such as `<email>`, a percent figure
 * under a fund context becomes `<pct>`, and the result is hard-cut at `cap` chars (no ellipsis,
 * the snapshot.py cut precedent; `cap: Infinity` scrubs without cutting). Scrubbing runs before
 * the cut. A non-string reads as `''`, except a finite number, which stringifies — card ids and
 * links are sometimes numeric-shaped.
 */
export function scrubText(value, cap = TEXT_CAP) {
  let s;
  if (typeof value === 'string') s = value;
  else if (typeof value === 'number' && Number.isFinite(value)) s = String(value);
  else return '';
  for (const [rx, rep] of REPLACEMENTS) s = s.replace(rx, rep);
  if (FUNDCTX.test(s)) s = s.replace(PCT, '<pct>');
  const limit = cap === Number.POSITIVE_INFINITY
    ? Number.POSITIVE_INFINITY
    : (Number.isInteger(cap) && cap > 0 ? cap : TEXT_CAP);
  return s.slice(0, limit);
}

/**
 * The original-length bucket of an ask text: `'<=80'`, `'81-160'`, `'161-320'` or `'>320'`, by the
 * length of the original string before scrubbing and cutting. A truncated card carries its bucket
 * so the cut is explicit without ever quoting the full text.
 */
export function lengthBucket(originalLength) {
  const n = typeof originalLength === 'number' && Number.isFinite(originalLength) ? originalLength : 0;
  if (n <= TEXT_CAP) return '<=80';
  if (n <= 160) return '81-160';
  if (n <= 320) return '161-320';
  return '>320';
}

const isRecord = (v) => v !== null && typeof v === 'object';

/** The first field (in precedence order) holding a string or finite number, else undefined. */
function firstScalar(rec, names) {
  for (const name of names) {
    const v = rec[name];
    if (typeof v === 'string' || (typeof v === 'number' && Number.isFinite(v))) return v;
  }
  return undefined;
}

/** The first field whose scrubbed text is non-blank, scrubbed and capped — else null. */
function firstScrubbed(rec, names) {
  for (const name of names) {
    const v = rec[name];
    if (typeof v !== 'string' && !(typeof v === 'number' && Number.isFinite(v))) continue;
    const scrubbed = scrubText(v);
    if (scrubbed.trim() !== '') return scrubbed;
  }
  return null;
}

/** Parse a pinned read time or an ask timestamp: ISO string, epoch ms, or Date -> ms, else null. */
function parseTime(value) {
  if (value instanceof Date) {
    const t = value.getTime();
    return Number.isFinite(t) ? t : null;
  }
  if (typeof value === 'number' && Number.isFinite(value)) return value;
  if (typeof value === 'string' && value.trim() !== '') {
    const t = Date.parse(value);
    return Number.isNaN(t) ? null : t;
  }
  return null;
}

const TIMESTAMP_FIELDS = ['created_at', 'createdAt', 'timestamp', 'ts', 'at', 'date', 'created'];

/** The ask's own timestamp in ms: the first parseable timestamp field, else null. */
function askTimestampMs(rec) {
  for (const name of TIMESTAMP_FIELDS) {
    if (!(name in rec)) continue;
    const t = parseTime(rec[name]);
    if (t !== null) return t;
  }
  return null;
}

const LINK_FIELDS = [
  'linked_row', 'linkedRow', 'linked_quest', 'linkedQuest',
  'quest_id', 'questId', 'row_id', 'rowId', 'linked', 'link',
];

/**
 * The linked row/quest a shape names: the first link field (string, finite number, or an `{id}`
 * object) scrubbed and capped, else `'no reader yet'` — a missing link is data, counted by
 * `buildAskCards`, never an empty string pretending to be a link.
 */
function linkedRowOf(rec) {
  for (const name of LINK_FIELDS) {
    const v = rec[name];
    const candidate = isRecord(v) ? firstScalar(v, ['id', 'row_id', 'quest_id']) : v;
    if (typeof candidate !== 'string' && !(typeof candidate === 'number' && Number.isFinite(candidate))) continue;
    const scrubbed = scrubText(candidate);
    if (scrubbed.trim() !== '') return scrubbed;
  }
  return NO_READER_YET;
}

/**
 * Age at the pinned read time. Precedence: a parseable ask timestamp against a parseable `readAt`
 * (rounded to 1 decimal, the snapshot's own `age_h` convention in tools/snapshot.py, clamped at
 * >= 0 — a future stamp reads 0 but stays dated, the quests.mjs precedent); else the record's
 * finite `age_h` as carried (clamped >= 0); else undated — `age_h: null`, never a made-up 0.
 */
function ageOf(rec, readAt) {
  const pinned = parseTime(readAt);
  const born = askTimestampMs(rec);
  if (pinned !== null && born !== null) {
    const hours = Math.max((pinned - born) / 3600000, 0);
    return { age_h: Math.round(hours * 10) / 10, dated: true };
  }
  if (typeof rec.age_h === 'number' && Number.isFinite(rec.age_h)) {
    return { age_h: Math.max(rec.age_h, 0), dated: true };
  }
  return { age_h: null, dated: false };
}

/**
 * Build the privacy-capped detail card for one ask at the pinned read time `readAt` (ISO string,
 * epoch ms, or Date; never defaulted to the wall clock — the same ask at the same pinned time
 * always builds the same card). Returns exactly
 * `{id, text, truncated, original_length_bucket, age_h, dated, state, owner, linked_row}`:
 * text from the first of `text|title|body|message` holding a non-empty string (`''` when none does),
 * scrubbed then hard-cut at 80 chars with `truncated` true exactly when that cut happened;
 * state from `state|status` and owner from `owner|assignee|assigned_to|assignedTo`, scrubbed,
 * `null` when the shape carries neither; linked_row per `linkedRowOf`. A non-object ask builds
 * the empty card (no id/state/owner, undated, `no reader yet`) so batch counts always reconcile
 * with the input. The input is never mutated.
 */
export function askCard(ask, readAt) {
  const rec = isRecord(ask) ? ask : {};
  let originalText = '';
  for (const name of ['text', 'title', 'body', 'message']) {
    if (typeof rec[name] === 'string' && rec[name].length > 0) { originalText = rec[name]; break; }
  }
  const scrubbed = scrubText(originalText, Number.POSITIVE_INFINITY);
  const { age_h, dated } = ageOf(rec, readAt);
  const id = firstScrubbed(rec, ['id', 'ask_id', 'askId']);
  return {
    id,
    text: scrubbed.slice(0, TEXT_CAP),
    truncated: scrubbed.length > TEXT_CAP,
    original_length_bucket: lengthBucket(originalText.length),
    age_h,
    dated,
    state: firstScrubbed(rec, ['state', 'status']),
    owner: firstScrubbed(rec, ['owner', 'assignee', 'assigned_to', 'assignedTo']),
    linked_row: linkedRowOf(rec),
  };
}

/**
 * Build cards for a batch of asks at the pinned read time: one card per input entry, in input
 * order (malformed entries become empty undated cards), plus counts derived from the cards
 * themselves — `{asks, truncated, undated, no_link}` — so the counts reconcile with the cards by
 * construction. A non-array input gives empty cards and zero counts, never a throw. The input
 * array and its entries are never mutated.
 */
export function buildAskCards(asks, readAt) {
  if (!Array.isArray(asks)) {
    return { cards: [], counts: { asks: 0, truncated: 0, undated: 0, no_link: 0 } };
  }
  const cards = asks.map((ask) => askCard(ask, readAt));
  const counts = {
    asks: cards.length,
    truncated: cards.filter((c) => c.truncated).length,
    undated: cards.filter((c) => c.dated === false).length,
    no_link: cards.filter((c) => c.linked_row === NO_READER_YET).length,
  };
  return { cards, counts };
}

/**
 * Build cards straight from a snapshot-shaped object: `snapshot.asks` when it is an array, else
 * the live `snapshot.quests` collection. The pinned read time defaults to `snapshot.at`, then
 * `snapshot.sources.quests.at` (the cut time of the quest feed) — pass `readAt` explicitly to age
 * asks at any other pinned moment. A missing/malformed snapshot gives the empty batch.
 */
export function snapshotAskCards(snapshot, readAt) {
  if (!isRecord(snapshot)) return buildAskCards([], readAt);
  const asks = Array.isArray(snapshot.asks) ? snapshot.asks : snapshot.quests;
  const pinned = readAt !== undefined ? readAt : (snapshot.at || snapshot.sources?.quests?.at);
  return buildAskCards(asks, pinned);
}
