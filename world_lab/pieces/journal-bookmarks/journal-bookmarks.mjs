// Named journal bookmarks (row t_261216071614fcf5a4): named seq/time marks over the landed replay
// journal (pieces/replay/replay.js). The replay piece keeps the journal's deltas in a ring and folds
// what ages out into its base snapshot, so a saved mark can outlive the seq it names. That is the one
// hard rule this piece exists to enforce: a mark whose seq has been trimmed is reported as 'trimmed'
// with the oldest retained seq and NOTHING is ever sought for it — the time route can still answer at
// a shared delta time (the feed may send equal times, as the replay tests pin) and answering it would
// land the admin on a newer state than the mark names.
//
// What this piece is: a pure in-memory store over any object that speaks the replay piece's reader
// API (`seq`, `oldestSeq`, `at(seq)`), with add/list/goto/delete and a plain-data serialise/parse pair.
// It never writes the journal, never holds a copy of it (every call reads the journal's live seq and
// oldestSeq, so a fold that happens after a mark is saved is seen by the next goto), and never needs a
// clock: a mark's time is the `at` of the state at its seq, read once at add time.
//
// Refusal discipline follows the sibling pieces (scene-presets' refuse-never-clamp): a name or note
// that breaks a rule is refused with the rule named, and a refused add changes nothing. Reports, not
// exceptions, for every state a caller must render (duplicate, future seq, trimmed, not found), and
// exceptions only for a caller bug (a name that is not a string, a seq that is not an integer).

/** Serialised envelope format tag, written by serialize() and required by parse(). */
export const BOOKMARK_FORMAT = 'journal-bookmarks/1';

/** The stored bookmark shape version. */
export const BOOKMARK_VERSION = 1;

/**
 * The note cap, counted in Unicode code points (a surrogate pair is one character to whoever typed
 * it). A note over the cap is refused with the counted length named — never truncated, because a
 * silently cut note would quote the admin wrongly.
 */
export const NOTE_LIMIT = 80;

/** Every status a report can carry, so callers and tests compare names instead of string literals. */
export const STATUS = Object.freeze({
  CREATED: 'created',
  MOVED: 'moved',
  DUPLICATE: 'duplicate',
  REFUSED: 'refused',
  FOUND: 'found',
  TRIMMED: 'trimmed',
  AHEAD: 'ahead',
  MISMATCH: 'mismatch',
  NOT_FOUND: 'not-found',
  DELETED: 'deleted',
});

/** The bookmark keys a report carries, in canonical order. */
const BOOKMARK_KEYS = Object.freeze(['name', 'seq', 'time', 'note']);

function isPlainObject(v) {
  return v !== null && typeof v === 'object' && !Array.isArray(v);
}

/** Refuse any key of `obj` outside `allowed`, naming the full dotted path of the offender. */
function refuseUnknownKeys(obj, allowed, path) {
  for (const k of Object.keys(obj)) {
    if (!allowed.includes(k)) throw new TypeError(`${path ? `${path}.` : ''}${k}: unknown field`);
  }
}

/** Count characters the way the admin typed them: one Unicode code point is one character. */
function countChars(text) {
  return [...text].length;
}

/**
 * Validate a bookmark name. A name that is not a string is a caller bug (TypeError); a blank name is
 * a range error. The name is stored exactly as given, never trimmed: two names that differ by
 * whitespace are two marks, and trimming would silently merge them.
 * @param {unknown} name
 * @param {string} [path] the dotted path to name in a refusal message
 * @returns {string}
 */
function parseName(name, path = 'name') {
  if (typeof name !== 'string') throw new TypeError(`${path} must be a string`);
  if (name.trim() === '') throw new RangeError(`${path} must be a non-empty name`);
  return name;
}

/**
 * Apply the note rule. A wrong type throws (a caller bug); an over-long note is a data refusal the
 * caller may want to act on, so it comes back as {ok:false, limit, length} rather than a throw.
 * @param {unknown} note
 * @returns {{ok: true, note: string|null} | {ok: false, limit: number, length: number}}
 */
function noteRule(note) {
  if (note === undefined || note === null) return { ok: true, note: null };
  if (typeof note !== 'string') throw new TypeError('a note must be a string or null');
  const length = countChars(note);
  if (length > NOTE_LIMIT) return { ok: false, limit: NOTE_LIMIT, length };
  return { ok: true, note };
}

/**
 * The journal reader this piece needs: `seq` (the newest kept state), `oldestSeq` (the oldest seq
 * at() can still answer) and `at(seq)`. Duck-typed on purpose so a test can drive the store with a
 * fake journal and the real replay piece stays the production reader.
 * @param {unknown} journal
 * @returns {{seq: number, oldestSeq: number, at: Function}}
 */
function requireJournal(journal) {
  const ok = isPlainObject(journal)
    && typeof journal.at === 'function'
    && Number.isInteger(journal.seq)
    && Number.isInteger(journal.oldestSeq);
  if (!ok) throw new TypeError('a bookmark store needs the replay journal (seq, oldestSeq, at(seq))');
  return journal;
}

/** A fresh plain copy of a bookmark: the store never hands out its own objects. */
function copyBookmark(b) {
  return { name: b.name, seq: b.seq, time: b.time, note: b.note };
}

/** list() order: by seq, then by name in code-unit order (never localeCompare, which varies by host). */
function compareBookmarks(a, b) {
  if (a.seq !== b.seq) return a.seq - b.seq;
  return a.name < b.name ? -1 : a.name > b.name ? 1 : 0;
}

export class JournalBookmarks {
  #journal;
  #byName = new Map(); // name -> {name, seq, time, note}; insertion order is never the read order

  /**
   * @param {object} journal the replay journal to mark (see requireJournal)
   */
  constructor(journal) {
    this.#journal = requireJournal(journal);
  }

  /** {oldest_seq, head_seq}: the journal's live retention range, read on every call. */
  #window() {
    return { oldest_seq: this.#journal.oldestSeq, head_seq: this.#journal.seq };
  }

  /** The `at` string of the state at a kept seq: a mark's time, and the goto time cross-check. */
  #stateTime(seq) {
    const state = this.#journal.at(seq);
    return isPlainObject(state) && typeof state.at === 'string' ? state.at : null;
  }

  /**
   * Replace the whole store from a validated map (parse's landing site): every check has already
   * passed, so this cannot fail and leaves no half-loaded store behind.
   */
  #load(byName) {
    this.#byName = byName;
  }

  /**
   * Name a mark at a seq (the journal head by default) and record the time of the state at that seq.
   * The third argument is either the note or an options object {note, overwrite}.
   *
   * Rules, each reported (never thrown) so a caller can render them: a name that already exists is
   * a duplicate and is refused unless overwrite is asked for (a silent re-point would quietly change
   * a mark a seat already saved, which is the lie scene-presets refuses); a seq past the journal head
   * is a future seq and is refused with the valid range named; a seq below the oldest retained seq is
   * already trimmed and is refused, so a dead mark cannot be created; a note over NOTE_LIMIT code
   * points is refused with the counted length. Every refusal changes nothing.
   * @param {string} name
   * @param {number} [seq] defaults to the journal head
   * @param {string|null|object} [note] the note, or {note, overwrite}
   * @param {object} [options] {overwrite: boolean}
   * @returns {object} the report {status, name, bookmark, replaced, window} (+ refusal fields)
   */
  add(name, seq, note, options) {
    const label = parseName(name);
    let noteArg = note;
    let opts = options;
    if (opts !== undefined && opts !== null && !isPlainObject(opts)) {
      throw new TypeError('options must be an object {overwrite}');
    }
    opts = opts ?? {};
    if (typeof note === 'string' || note === undefined || note === null) {
      noteArg = note; // the positional note form
    } else if (isPlainObject(note)) {
      opts = note; // add(name, seq, {note, overwrite})
      noteArg = undefined;
    } else {
      throw new TypeError('a note must be a string, null, or an options object {note, overwrite}');
    }
    refuseUnknownKeys(opts, ['note', 'overwrite'], 'options');

    const window_ = this.#window();
    const target = seq === undefined || seq === null ? window_.head_seq : seq;
    if (typeof target !== 'number') throw new TypeError('seq must be a number, or null for the journal head');
    if (!Number.isInteger(target) || target < 0) {
      throw new RangeError(`seq must be a non-negative integer (${target})`);
    }
    const noteChecked = noteRule(noteArg ?? opts.note);
    if (!noteChecked.ok) {
      return {
        status: STATUS.REFUSED, name: label, reason: 'note-too-long', bookmark: null,
        limit: noteChecked.limit, length: noteChecked.length, window: window_,
      };
    }
    if (target > window_.head_seq) {
      return {
        status: STATUS.REFUSED, name: label, reason: 'future-seq', requested_seq: target,
        valid_range: { oldest_seq: window_.oldest_seq, head_seq: window_.head_seq },
        bookmark: null, window: window_,
      };
    }
    if (target < window_.oldest_seq) {
      return {
        status: STATUS.REFUSED, name: label, reason: 'trimmed-seq', requested_seq: target,
        bookmark: null, window: window_,
      };
    }

    const existing = this.#byName.get(label) ?? null;
    if (existing && opts.overwrite !== true) {
      return {
        status: STATUS.DUPLICATE, name: label, bookmark: copyBookmark(existing), replaced: null, window: window_,
      };
    }
    const bookmark = { name: label, seq: target, time: this.#stateTime(target), note: noteChecked.note };
    this.#byName.set(label, bookmark);
    return {
      status: existing ? STATUS.MOVED : STATUS.CREATED,
      name: label,
      bookmark: copyBookmark(bookmark),
      replaced: existing ? copyBookmark(existing) : null,
      window: window_,
    };
  }

  /** Every mark as plain data, seq-sorted (ties by name): fresh copies, a fresh array, every call. */
  list() {
    return [...this.#byName.values()].sort(compareBookmarks).map(copyBookmark);
  }

  /** The mark under a name, or null. */
  get(name) {
    const label = parseName(name);
    const found = this.#byName.get(label) ?? null;
    return found ? copyBookmark(found) : null;
  }

  /** Whether a name is taken. */
  has(name) {
    const label = parseName(name);
    return this.#byName.has(label);
  }

  /**
   * Seek to a named mark: the state as it was at that seq, read through the journal's at(seq) (the
   * exact route — the replay piece's seq is the ordering truth, and two deltas may share a time, so a
   * time seek could land past the mark).
   *
   * A mark whose seq the journal has folded away reports 'trimmed' with the oldest retained seq and
   * seeks nowhere: no state, and the journal's seek(t) is not called at all, so a still-seekable time
   * can never answer with a newer state. A mark past the journal head reports 'ahead'; an unknown name
   * reports 'not-found'. When the journal's state at a kept seq no longer carries the time recorded
   * with the mark, the report is 'mismatch': these marks belong to a different journal, and showing
   * that state anyway would be a silent wrong seek. The two times agree exactly when they are equal,
   * so the cross-check reads a null on either side (a state that carries no time at all, or a mark
   * whose recorded time is null) as that same disagreement — never as a FOUND.
   * @param {string} name
   * @returns {object} the report {status, name, bookmark, window} (+ state / reason / times)
   */
  goto(name) {
    const label = parseName(name);
    const window_ = this.#window();
    const bookmark = this.#byName.get(label) ?? null;
    if (!bookmark) {
      return { status: STATUS.NOT_FOUND, name: label, bookmark: null, window: window_ };
    }
    if (bookmark.seq > window_.head_seq) {
      return {
        status: STATUS.AHEAD, name: label, bookmark: copyBookmark(bookmark),
        reason: 'seq-ahead-of-journal', window: window_,
      };
    }
    if (bookmark.seq < window_.oldest_seq) {
      return { status: STATUS.TRIMMED, name: label, bookmark: copyBookmark(bookmark), window: window_ };
    }
    const state = this.#journal.at(bookmark.seq);
    const stateTime = isPlainObject(state) && typeof state.at === 'string' ? state.at : null;
    // PHONE-REVIEW fix (row t_2612161042346c78a8): the two times agree exactly when they are equal,
    // so a null on either side — a state that carries no time ({seq:n}, {at:null}, null) or a mark
    // recorded with a null time — is the docstring's disagreement: 'mismatch', never a silent FOUND.
    if (stateTime !== bookmark.time) {
      return {
        status: STATUS.MISMATCH, name: label, bookmark: copyBookmark(bookmark),
        recorded_time: bookmark.time, state_time: stateTime, window: window_,
      };
    }
    return { status: STATUS.FOUND, name: label, bookmark: copyBookmark(bookmark), state, window: window_ };
  }

  /**
   * Remove a mark. Non-destructive and idempotent (the Mercurial rule: deleting a bookmark removes the
   * bookmark, never what it points at), so deleting a name that is not there reports 'not-found' with
   * count 0 instead of failing.
   * @param {string} name
   * @returns {object} {status, name, bookmark, count, window}
   */
  delete(name) {
    const label = parseName(name);
    const window_ = this.#window();
    const existing = this.#byName.get(label) ?? null;
    if (!existing) {
      return { status: STATUS.NOT_FOUND, name: label, bookmark: null, count: 0, window: window_ };
    }
    this.#byName.delete(label);
    return { status: STATUS.DELETED, name: label, bookmark: copyBookmark(existing), count: 1, window: window_ };
  }

  /** The whole store as plain data (seq-sorted, so the text is stable and comparable). */
  serialize() {
    return { format: BOOKMARK_FORMAT, version: BOOKMARK_VERSION, bookmarks: this.list() };
  }

  /** JSON.stringify(store) writes the same envelope. */
  toJSON() {
    return this.serialize();
  }

  /**
   * Read a serialised envelope (a plain object or its JSON text) back into a store over `journal`.
   * Strict: the format tag and version must match, unknown fields are refused with the dotted path
   * named, and the same name/seq/time/note rules as add() apply, so a payload add() would refuse
   * cannot enter through the back door. A mark for a seq the journal has since folded away is kept
   * (that is the brief's 'trimmed' case): only add() refuses a dead seq, and the envelope carries no
   * journal identity, because a re-based journal must still be able to load its old marks and answer
   * 'trimmed' — the per-mark time is the provenance, checked by goto().
   * @param {string|object} input
   * @param {object} journal
   * @returns {JournalBookmarks}
   */
  static parse(input, journal) {
    const reader = requireJournal(journal);
    let data = input;
    if (typeof data === 'string') {
      try {
        data = JSON.parse(data);
      } catch {
        throw new TypeError('the bookmark text is not JSON');
      }
    }
    if (!isPlainObject(data)) throw new TypeError('a bookmark document must be an object or its JSON text');
    refuseUnknownKeys(data, ['format', 'version', 'bookmarks'], '');
    if (data.format !== BOOKMARK_FORMAT) {
      throw new RangeError(`format must be ${BOOKMARK_FORMAT} (got ${JSON.stringify(data.format)})`);
    }
    if (data.version !== BOOKMARK_VERSION) {
      throw new RangeError(`version must be ${BOOKMARK_VERSION} (got ${JSON.stringify(data.version)})`);
    }
    if (!Array.isArray(data.bookmarks)) throw new TypeError('bookmarks must be an array');
    const byName = new Map();
    data.bookmarks.forEach((entry, i) => {
      const path = `bookmarks[${i}]`;
      if (!isPlainObject(entry)) throw new TypeError(`${path} must be an object`);
      refuseUnknownKeys(entry, BOOKMARK_KEYS, path);
      const name = parseName(entry.name, `${path}.name`);
      if (typeof entry.seq !== 'number') throw new TypeError(`${path}.seq must be a number`);
      if (!Number.isInteger(entry.seq) || entry.seq < 0) {
        throw new RangeError(`${path}.seq must be a non-negative integer`);
      }
      if (entry.time !== null && typeof entry.time !== 'string') {
        throw new TypeError(`${path}.time must be a string or null`);
      }
      if (entry.note !== null && typeof entry.note !== 'string') {
        throw new TypeError(`${path}.note must be a string or null`);
      }
      const noteChecked = noteRule(entry.note);
      if (!noteChecked.ok) {
        throw new RangeError(`${path}.note is ${noteChecked.length} code points, over the ${noteChecked.limit} limit`);
      }
      if (byName.has(name)) throw new RangeError(`${path}.name duplicates bookmark ${JSON.stringify(name)}`);
      byName.set(name, { name, seq: entry.seq, time: entry.time, note: noteChecked.note });
    });
    const marks = new JournalBookmarks(reader);
    marks.#load(byName);
    return marks;
  }
}