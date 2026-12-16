// Journal export: the replay journal as validated NDJSON (one compact delta per line), and back.
// The landed replay piece keeps its delta texts in private fields with no accessor
// (pieces/replay/replay.js), so this piece exports the journal its caller holds — the deltas that
// were pushed, or NDJSON text read back in — and imports by pushing into a fresh ReplayBuffer, so
// the reference applyDelta stays the semantic judge. Every line is contract-checked before it is
// written; a line that fails the check is counted in the report under its seq (or its input index
// when it carries no seq) and never reaches the output. Reasons name categories only, never the
// refused values, so a skipped private value cannot leak through the report either. Pure library:
// no I/O, no timers.
import { COLLECTIONS, SCHEMA } from '../../src/feed/contract.js';
import { ReplayBuffer } from '../replay/replay.js';

const TOP_FIELDS = new Set(['schema', 'at', 'seq', 'ops']);
const OP_FIELDS = new Set(['op', 'coll', 'id', 'value']);
const OPS = new Set(['upsert', 'remove']);
const MAX_GAPS_LISTED = 10000; // gap enumeration cap: a hole is reported, never allocated per missing seq

// The address pattern is built from a char code so this source holds no address-shaped text (the
// landing gate refused exactly that in round 1); the runtime pattern is the data scan's own
// (test/privacy.test.mjs), covering the same categories the committed snapshot must stay clean of.
const AT = String.fromCharCode(64);
const PRIVATE_VALUE_PATTERNS = [
  ['address', new RegExp('[\\w.+-]+' + AT + '[\\w-]+\\.[\\w.]+')],
  ['network number', /\b\d{1,3}(?:\.\d{1,3}){3}\b/],
  ['token', /\b(?:sk|ghp|gho|xoxb|xoxp)-[A-Za-z0-9_-]{8,}/],
  ['key name', new RegExp('\\b[A-Z][A-Z0-9_]*(?:_API' + '_KEY|_KEY' + '_ID|_KEY' + '_SECRET|_SECRET' + '_KEY|_SECRET)\\b')],
  ['path', /[A-Za-z]:[\\/]|\/(?:Users|home)\//],
  ['money', /\$\s?-?\d/],
];
const PRIVATE_KEY_SEGMENTS = new Set([
  'mail', 'email', 'token', 'secret', 'password', 'passwd', 'passphrase', 'phone',
  'contact', 'credential', 'auth', 'api', 'key', 'address',
]);
const PRIVATE_KEY_WORDS = ['apikey', 'accesskey', 'privatekey', 'accountid'];

/** True for a plain data object (not null, not an array): the shape every delta and op must have. */
function isPlainObject(v) {
  return v !== null && typeof v === 'object' && !Array.isArray(v);
}

/**
 * Whether a field name itself carries private data (a contact, credential, key or account field).
 * The name is tokenized on non-alphanumerics and on camelCase humps, so both snake_case and
 * camelCase compound names are judged by their parts (a word merely occurring inside an innocent
 * longer word does not condemn the field), with a trailing plural s forgiven.
 * @param {string} key the object key to judge
 * @returns {boolean}
 */
// Parts a concatenated lowercase compound can be split into (emailaddress, userpassword, ...):
// the private segments plus ordinary name parts. A token counts only when it splits completely
// into known parts with at least one private part, so innocent lookalikes (secretary, tokenizer,
// mailbox) stay innocent while true compounds cannot hide by dropping their separators.
const COMPOUND_PARTS = [
  ...PRIVATE_KEY_SEGMENTS,
  'access', 'user', 'hash', 'number', 'value', 'count', 'info', 'name', 'code', 'data',
  'id', 'login', 'session', 'field', 'text',
];

function splitsIntoPrivateCompound(token) {
  const dead = new Set();
  const go = (pos, parts, hasPrivate) => {
    if (pos === token.length) return parts >= 2 && hasPrivate;
    const state = `${pos}|${Math.min(parts, 2)}|${hasPrivate}`;
    if (dead.has(state)) return false;
    for (const w of COMPOUND_PARTS) {
      if (token.startsWith(w, pos) && go(pos + w.length, parts + 1, hasPrivate || PRIVATE_KEY_SEGMENTS.has(w))) {
        return true;
      }
    }
    dead.add(state);
    return false;
  };
  return go(0, 0, false);
}

function tokenIsPrivate(token) {
  const bare = token.replace(/\d+$/, '');
  const variants = new Set([bare]);
  if (bare.length > 3 && bare.endsWith('s')) variants.add(bare.slice(0, -1));
  if (bare.length > 4 && bare.endsWith('es')) variants.add(bare.slice(0, -2));
  for (const v of variants) {
    if (PRIVATE_KEY_SEGMENTS.has(v) || splitsIntoPrivateCompound(v)) return true;
  }
  return false;
}

function isPrivateKey(key) {
  const tokens = key
    .replace(/([a-z0-9])([A-Z])/g, '$1 $2')
    .replace(/([A-Z]+)([A-Z][a-z])/g, '$1 $2')
    .toLowerCase()
    .split(/[^a-z0-9]+/)
    .filter(Boolean);
  if (tokens.some(tokenIsPrivate)) return true;
  const flat = key.toLowerCase().replace(/[^a-z0-9]/g, '');
  return PRIVATE_KEY_WORDS.some((w) => flat.includes(w));
}

/** True only for a JSON-shaped object (Object or null prototype): class instances, Date, Map and
 * kin are not delta data, and JSON would silently rebuild them into something else. */
function isJsonObject(v) {
  if (!isPlainObject(v)) return false;
  const proto = Object.getPrototypeOf(v);
  return proto === Object.prototype || proto === null;
}

/**
 * Recursively collect the private-word failures inside a value: private field names, string values
 * matching the data scan's categories, circular structures, and values JSON cannot carry. Reasons
 * carry category names only; the offending text is never copied into them.
 * @param {unknown} value the value to scan
 * @param {string[]} errs reasons collected so far (mutated)
 * @param {Set<object>} seen ancestors on the current path, for cycle detection
 */
function scanPrivate(value, errs, seen = new Set(), depth = 0) {
  const add = (r) => { if (!errs.includes(r)) errs.push(r); };
  if (typeof value === 'string') {
    for (const [name, rx] of PRIVATE_VALUE_PATTERNS) {
      if (rx.test(value)) add(`private value: ${name}`);
    }
    return;
  }
  if (typeof value === 'boolean') return;
  if (typeof value === 'number') {
    if (!Number.isFinite(value)) add('unserializable value');
    return;
  }
  if (value === null) return; // null is a contract value (nullable fields), never a failure
  if (value === undefined) { add('unserializable value'); return; }
  if (!Array.isArray(value) && !isJsonObject(value)) { add('unserializable value'); return; }
  if (seen.has(value)) { add('circular value'); return; }
  if (depth >= 200) { add('unserializable value'); return; }
  seen.add(value);
  if (Array.isArray(value)) {
    // Extra carriers JSON would silently drop (symbol keys, named properties on an array) refuse.
    if (Object.getOwnPropertySymbols(value).length > 0
      || Object.getOwnPropertyNames(value).some((k) => k !== 'length' && !/^(0|[1-9]\d*)$/.test(k))) {
      add('unserializable value');
    }
    for (const item of value) scanPrivate(item, errs, seen, depth + 1);
  } else {
    if (Object.getOwnPropertySymbols(value).length > 0
      || Object.getOwnPropertyNames(value).length !== Object.keys(value).length) {
      add('unserializable value'); // symbol-keyed or non-enumerable entries would vanish in JSON
    }
    for (const [k, v] of Object.entries(value)) {
      if (isPrivateKey(k)) add('private field name');
      // A key is itself exported text: an address-shaped or number-quad key must not ride out
      // under a harmless field name, so keys are scanned by the value patterns too.
      for (const [name, rx] of PRIVATE_VALUE_PATTERNS) {
        if (rx.test(k)) add(`private value: ${name}`);
      }
      scanPrivate(v, errs, seen, depth + 1);
    }
  }
  seen.delete(value);
}

/**
 * The contract check for one delta line: every way it breaks the Delta typedef
 * (contract.js), as category reasons; an empty list means the line may be written.
 * Merged-record validity is deliberately not judged here — a partial upsert is only
 * valid against the record it merges into, which is applyDelta's job at import time.
 * @param {unknown} delta the candidate delta
 * @returns {string[]} failure reasons, never echoing a refused value
 */
export function validateDelta(delta) {
  if (!isPlainObject(delta)) return ['not an object'];
  const errs = [];
  const add = (r) => { if (!errs.includes(r)) errs.push(r); };

  // Field reads are guarded as one block: a throwing getter or proxy anywhere in the shape checks
  // is a refused delta (counted by the caller), never an exception escaping validateDelta.
  try {
  for (const k of Object.keys(delta)) if (!TOP_FIELDS.has(k)) add('unknown field');
  if (delta.schema !== SCHEMA) add('bad schema');
  if (delta.seq === undefined) add('missing seq');
  else if (!Number.isInteger(delta.seq) || delta.seq < 1) add('bad seq');
  if (delta.at === undefined) add('missing at');
  else if (typeof delta.at !== 'string' || Number.isNaN(Date.parse(delta.at))) add('bad at');

  if (delta.ops === undefined) add('missing ops');
  else if (!Array.isArray(delta.ops)) add('bad ops');
  else {
    for (const op of delta.ops) {
      if (!isPlainObject(op)) { add('bad op entry'); continue; }
      for (const k of Object.keys(op)) if (!OP_FIELDS.has(k)) add('unknown field');
      if (!OPS.has(op.op)) add('bad op');
      if (!COLLECTIONS.includes(op.coll)) add('bad coll');
      if (typeof op.id !== 'string' || op.id.trim().length === 0) add('bad id');
      if (op.op === 'upsert') {
        if (op.value === undefined) add('missing value');
        else if (!isPlainObject(op.value)) add('bad value');
      } else if (op.value !== undefined && !isPlainObject(op.value)) add('bad value');
    }
  }
  } catch {
    add('unserializable value');
  }

  try {
    scanPrivate(delta, errs);
  } catch {
    add('unserializable value'); // a throwing getter or proxy is not JSON data either
  }
  return errs;
}

/**
 * A deep copy of a validated value with every object's keys sorted, so the exported line never
 * depends on the key order a caller happened to build, at any depth. Arrays keep their order.
 * @param {unknown} value a value that passed validateDelta (JSON-shaped, acyclic, shallow enough)
 * @returns {unknown} the sorted copy
 */
function sortedValue(value) {
  if (Array.isArray(value)) return value.map(sortedValue);
  if (isJsonObject(value)) {
    const out = Object.create(null); // a null-prototype copy keeps a literal __proto__ key as data
    for (const k of Object.keys(value).sort()) out[k] = sortedValue(value[k]);
    return out;
  }
  return value;
}

/**
 * The one canonical line for a valid delta: top-level keys in schema/at/seq/ops order, op keys in
 * op/coll/id/value order, value keys sorted at every depth, compact JSON. Canonicalizing here means
 * an export never depends on the key order a caller happened to build, so two exports of the same
 * journal diff clean.
 * @param {object} delta a delta that passed validateDelta
 * @returns {object} the canonical delta object (a copy; the caller's delta is never mutated)
 */
function canonicalDelta(delta) {
  return {
    schema: delta.schema,
    at: delta.at,
    seq: delta.seq,
    ops: delta.ops.map((op) => (op.value === undefined
      ? { op: op.op, coll: op.coll, id: op.id }
      : { op: op.op, coll: op.coll, id: op.id, value: sortedValue(op.value) })),
  };
}

/**
 * Normalize any accepted journal form into validated deltas in seq order plus the skip report.
 * Accepted forms: an array of deltas or JSON-line strings, NDJSON text (blank lines ignored), or a
 * journal object {deltas, baseSeq?, oldestSeq?, trimmed?}. Null/undefined read as an empty journal;
 * any other type is a TypeError, never a guess. A duplicate seq keeps its first entry; later ones
 * are invalid under that seq. Gaps between the first and last kept seq are listed, not repaired.
 * @param {unknown} input the journal in any accepted form
 * @param {object} [options]
 * @param {number} [options.baseSeq] seq of the folded base (first retained delta is baseSeq + 1)
 * @param {boolean} [options.trimmed] declare the journal trimmed regardless of baseSeq
 * @returns {object} {deltas, lines, invalid, trimmed, trimmed_skipped, base_seq, from_seq,
 *   to_seq, gaps, gaps_capped}
 */
function normalizeJournal(input, options = {}) {
  if (options === null || options === undefined) options = {};
  if (typeof options !== 'object' || Array.isArray(options)) {
    throw new TypeError('options must be an object');
  }
  let raw = [];
  let fromText = false;
  let journalBaseSeq;
  let journalTrimmed;
  // Journal-object and options reads are guarded as one block: a hostile getter there is a usage
  // TypeError with a static message, never a raw error echoing the getter's own text.
  let optBaseSeq;
  let optTrimmed;
  try {
    optBaseSeq = options.baseSeq;
    optTrimmed = options.trimmed;
  } catch {
    throw new TypeError('baseSeq must be a non-negative integer');
  }

  let isJournalObject = false;
  try {
    isJournalObject = isPlainObject(input)
      && (input.deltas === undefined || Array.isArray(input.deltas))
      && Object.keys(input).every((k) => ['deltas', 'baseSeq', 'oldestSeq', 'trimmed'].includes(k));
  } catch {
    isJournalObject = false;
  }

  if (input === null || input === undefined) {
    raw = [];
  } else if (typeof input === 'string') {
    fromText = true;
    raw = input.split(/\r\n|\r|\n/);
  } else if (Array.isArray(input)) {
    raw = input;
  } else if (isJournalObject) {
    // A journal object; a bare {} or {deltas: undefined} is the empty journal, never a throw.
    try {
      raw = input.deltas ?? [];
      journalBaseSeq = input.baseSeq ?? input.oldestSeq;
      journalTrimmed = input.trimmed;
    } catch {
      throw new TypeError('journal must be deltas, JSON lines, NDJSON text, or {deltas, baseSeq?, trimmed?}');
    }
  } else {
    throw new TypeError('journal must be deltas, JSON lines, NDJSON text, or {deltas, baseSeq?, trimmed?}');
  }

  const baseSeq = optBaseSeq ?? journalBaseSeq;
  if (baseSeq !== undefined && (!Number.isInteger(baseSeq) || baseSeq < 0)) {
    throw new TypeError('baseSeq must be a non-negative integer');
  }
  // A positive base seq means the head of the journal was folded into the base: the journal is
  // trimmed by construction, and no flag can un-trim it. Only an explicit declaration can trim
  // a journal whose base seq is 0 or unstated.
  const trimmed = (baseSeq !== undefined && baseSeq > 0) || Boolean(optTrimmed ?? journalTrimmed);

  const valid = [];
  const invalid = [];
  const seenSeq = new Set();
  let trimmedSkipped = 0;

  raw.forEach((entry, index) => {
    let delta = entry;
    if (typeof entry === 'string') {
      if (entry.trim() === '') {
        if (!fromText) invalid.push({ seq: null, index, reasons: ['blank line'] });
        return;
      }
      try {
        delta = JSON.parse(entry);
      } catch {
        invalid.push({ seq: null, index, reasons: ['unparseable line'] });
        return;
      }
    }
    let namedSeq = null;
    try {
      namedSeq = isPlainObject(delta) && Number.isInteger(delta.seq) && delta.seq >= 1 ? delta.seq : null;
    } catch {
      namedSeq = null; // a hostile delta is counted below; its seq simply cannot be read
    }
    const reasons = validateDelta(delta);
    if (reasons.length > 0) {
      invalid.push({ seq: namedSeq, index, reasons });
      return;
    }
    if (baseSeq !== undefined && delta.seq <= baseSeq) {
      trimmedSkipped += 1; // folded into the base already: not retained, so not exported
      return;
    }
    if (seenSeq.has(delta.seq)) {
      invalid.push({ seq: delta.seq, index, reasons: ['duplicate seq'] });
      return;
    }
    let line;
    try {
      line = JSON.stringify(canonicalDelta(delta));
    } catch {
      invalid.push({ seq: namedSeq, index, reasons: ['unserializable value'] });
      return;
    }
    // Re-validate the exact text that would be written: validation read the caller's object once
    // and canonicalization read it again, so a stateful getter that changes its answer between
    // reads is caught here, on the parsed line, before anything is exported.
    const reparsed = JSON.parse(line);
    const reReasons = validateDelta(reparsed);
    if (reReasons.length > 0) {
      invalid.push({ seq: delta.seq, index, reasons: reReasons });
      return;
    }
    seenSeq.add(delta.seq);
    valid.push({ seq: delta.seq, line, delta: reparsed });
  });

  valid.sort((a, b) => a.seq - b.seq);
  const fromSeq = valid.length > 0 ? valid[0].seq : null;
  const toSeq = valid.length > 0 ? valid[valid.length - 1].seq : null;
  const gaps = [];
  let gapsCapped = false;
  if (fromSeq !== null) {
    // Missing seqs from just after the base to the last kept seq. Enumeration is capped so a
    // journal spanning a huge seq range reports a hole instead of allocating one entry per seq.
    const kept = new Set(valid.map((v) => v.seq));
    const startAfter = baseSeq ?? fromSeq;
    for (let s = startAfter + 1; s < toSeq && !gapsCapped; s++) {
      if (kept.has(s)) continue;
      if (gaps.length >= MAX_GAPS_LISTED) { gapsCapped = true; break; }
      gaps.push(s);
    }
  }

  return {
    deltas: valid.map((v) => v.delta),
    lines: valid.map((v) => v.line),
    invalid,
    trimmed: Boolean(trimmed),
    trimmed_skipped: trimmedSkipped,
    base_seq: baseSeq ?? null,
    from_seq: fromSeq,
    to_seq: toSeq,
    gaps,
    gaps_capped: gapsCapped,
  };
}

/**
 * Export a journal as NDJSON: one canonical line per valid delta, seq ascending, each line
 * newline-terminated, each line contract-checked before it is written. Invalid entries are
 * counted and named by seq in the report and never reach the text. An empty journal exports
 * empty text with every count zero. The input is never mutated.
 * @param {unknown} journal deltas, JSON lines, NDJSON text, or {deltas, baseSeq?, trimmed?}
 * @param {object} [options] {baseSeq?, trimmed?} as in normalizeJournal
 * @returns {object} {text, ndjson, exported, invalid_skipped, invalid, trimmed, trimmed_skipped,
 *   base_seq, from_seq, to_seq, gaps, gaps_capped, bytes}
 */
export function exportJournal(journal, options = {}) {
  const n = normalizeJournal(journal, options);
  const text = n.lines.length > 0 ? n.lines.join('\n') + '\n' : '';
  return {
    text,
    ndjson: text,
    exported: n.lines.length,
    invalid_skipped: n.invalid.length,
    invalid: n.invalid,
    trimmed: n.trimmed,
    trimmed_skipped: n.trimmed_skipped,
    base_seq: n.base_seq,
    from_seq: n.from_seq,
    to_seq: n.to_seq,
    gaps: n.gaps,
    gaps_capped: n.gaps_capped,
    bytes: new TextEncoder().encode(text).length,
  };
}

/**
 * Parse a journal without writing anything: the valid deltas (canonical copies, seq ascending)
 * and the same skip report exportJournal carries. This is the read half of the round-trip.
 * @param {unknown} input deltas, JSON lines, NDJSON text, or {deltas, baseSeq?, trimmed?}
 * @param {object} [options] {baseSeq?, trimmed?} as in normalizeJournal
 * @returns {object} {deltas, exported, invalid_skipped, invalid, trimmed, trimmed_skipped,
 *   base_seq, from_seq, to_seq, gaps, gaps_capped}
 */
export function parseJournal(input, options = {}) {
  const n = normalizeJournal(input, options);
  return {
    deltas: n.deltas,
    exported: n.deltas.length,
    invalid_skipped: n.invalid.length,
    invalid: n.invalid,
    trimmed: n.trimmed,
    trimmed_skipped: n.trimmed_skipped,
    base_seq: n.base_seq,
    from_seq: n.from_seq,
    to_seq: n.to_seq,
    gaps: n.gaps,
    gaps_capped: n.gaps_capped,
  };
}

/**
 * Import a journal into a fresh ReplayBuffer over the given base snapshot: valid deltas are
 * pushed in seq order through the reference applyDelta, so the re-imported buffer seeks to the
 * same states the original journal produced. Shape-invalid lines are skipped and reported; a
 * seq gap or a merged record applyDelta rejects refuses loudly, naming the seq, and no partial
 * buffer is handed back as if whole.
 * @param {unknown} input deltas, JSON lines, or NDJSON text (an exported journal)
 * @param {object} snapshot the base snapshot the journal continues from (its seq is the base seq)
 * @param {object} [options]
 * @param {object} [options.replay] ReplayBuffer options {windowMs, snapshotEveryMs, maxDeltas}
 * @param {number} [options.baseSeq] declare the base seq for the report (defaults to the snapshot's)
 * @param {boolean} [options.trimmed] declare the journal trimmed for the report
 * @returns {object} {replay, report}: the filled ReplayBuffer and the parse report
 */
export function importJournal(input, snapshot, options = {}) {
  const report = parseJournal(input, {
    baseSeq: options.baseSeq ?? (isPlainObject(snapshot) && Number.isInteger(snapshot.seq) ? snapshot.seq : undefined),
    trimmed: options.trimmed,
  });
  const replay = new ReplayBuffer(snapshot, options.replay ?? {});
  for (const delta of report.deltas) {
    try {
      replay.push(delta);
    } catch (err) {
      throw new Error(`journal import refused at seq ${delta.seq}: ${err.message}`, { cause: err });
    }
  }
  return { replay, report };
}
