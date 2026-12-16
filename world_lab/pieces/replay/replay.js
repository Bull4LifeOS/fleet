// ReplayBuffer: the world's replay store (the feed sends one snapshot on connect, then numbered deltas).
// It keeps the deltas of the last 24 h in a ring plus a structural snapshot every 5 minutes, so the admin
// can scrub back and see the world as it was at any kept time (seek(t)) or seq (at(seq)). seek/at start
// from the base or the nearest checkpoint at or before the target and replay the short remainder through
// the reference applyDelta, so their cost stays bounded by the snapshot interval, not by the window.
// Deltas older than the window (24 h of stream time, relative to the newest delta) are folded into the
// base snapshot and dropped. Deltas are stored as compact JSON texts: that is what bounds the memory
// (see README: 24 h at 1 delta/s measured under the stated 64 MB budget). Pure in-memory; no I/O, no timers.
import { applyDelta } from '../../src/feed/apply.js';
import { SCHEMA } from '../../src/feed/contract.js';

/** Default retention: the last 24 hours of stream time. */
export const REPLAY_WINDOW_MS = 24 * 60 * 60 * 1000;
/** Default checkpoint cadence: one structural snapshot every 5 minutes of stream time. */
export const REPLAY_SNAPSHOT_EVERY_MS = 5 * 60 * 1000;

/**
 * Read a time in any of the forms a caller may hand us (epoch ms, a Date, an ISO string) as epoch ms.
 * Throws TypeError when the value names no time: a replay store cannot order what it cannot read, so it
 * refuses loudly instead of guessing a position in the ring.
 * @param {unknown} t the time to read
 * @param {string} what whose time it is, for the refusal message
 * @returns {number} epoch milliseconds
 */
function parseTime(t, what) {
  const ms = typeof t === 'number' ? t
    : t instanceof Date ? t.getTime()
    : typeof t === 'string' ? Date.parse(t)
    : Number.NaN;
  if (!Number.isFinite(ms)) throw new TypeError(`${what} is not a time (${t})`);
  return ms;
}

/** Index of the last entry of the sorted `times[lo..hi)` that is <= tMs, or lo - 1 when there is none. */
function lastIndexAtOrBefore(times, lo, hi, tMs) {
  let a = lo;
  let b = hi;
  while (a < b) {
    const m = (a + b) >> 1;
    if (times[m] <= tMs) a = m + 1;
    else b = m;
  }
  return a - 1;
}

export class ReplayBuffer {
  #base; // snapshot at #baseSeq (the oldest kept state; also the implicit first checkpoint)
  #baseSeq; // seq of #base
  #baseAtMs; // epoch ms of #base.at
  #texts = []; // compact JSON text of each pushed delta, from #head on; texts[i] moves its seq to seq + 1
  #times = []; // epoch ms of each delta in #texts, same order (non-decreasing: push refuses backwards times)
  #head = 0; // index of the oldest kept delta in #texts/#times; slots before it are dropped (compacted later)
  #deltaBytes = 0; // sum of the kept texts' lengths: the exact counted size of the delta ring
  #checkpoints = []; // {seq, atMs, snap} structural snapshots, one per snapshotEveryMs of stream time
  #lastCheckpointAtMs; // epoch ms of the newest checkpoint (base time until the first one is recorded)
  #newest; // snapshot at #seq, kept incrementally so push costs one applyDelta, not a replay
  #seq; // seq of #newest
  #newestAtMs; // epoch ms of the newest delta (the base time before any push)
  #windowMs; // keep deltas whose age (newestAtMs - deltaAtMs) is not greater than this
  #snapshotEveryMs; // stream-time spacing between checkpoints
  #maxDeltas; // optional hard cap on kept deltas (Infinity by default: the time window is the bound)

  /**
   * @param {object} snapshot the base world snapshot (schema SCHEMA, parseable `at`)
   * @param {object} [options]
   * @param {number} [options.windowMs=REPLAY_WINDOW_MS] stream-time retention window; Infinity keeps all
   * @param {number} [options.snapshotEveryMs=REPLAY_SNAPSHOT_EVERY_MS] checkpoint spacing in stream time
   * @param {number} [options.maxDeltas=Infinity] optional cap on kept deltas, folded into the base as before
   */
  constructor(snapshot, { maxDeltas = Infinity, windowMs = REPLAY_WINDOW_MS, snapshotEveryMs = REPLAY_SNAPSHOT_EVERY_MS } = {}) {
    if (!snapshot || snapshot.schema !== SCHEMA) throw new TypeError(`snapshot schema is not ${SCHEMA}`);
    if (!(maxDeltas === Infinity || (Number.isInteger(maxDeltas) && maxDeltas >= 0))) {
      throw new RangeError(`maxDeltas must be a non-negative integer or Infinity (${maxDeltas})`);
    }
    if (!(typeof windowMs === 'number' && windowMs > 0)) {
      throw new RangeError(`windowMs must be a positive number of milliseconds (${windowMs})`);
    }
    if (!(typeof snapshotEveryMs === 'number' && snapshotEveryMs > 0)) {
      throw new RangeError(`snapshotEveryMs must be a positive number of milliseconds (${snapshotEveryMs})`);
    }
    const baseSeq = snapshot.seq ?? 0; // the base snapshot has seq 0 unless it carries one
    if (!Number.isInteger(baseSeq) || baseSeq < 0) {
      throw new TypeError(`snapshot seq must be a non-negative integer (${snapshot.seq})`);
    }
    this.#maxDeltas = maxDeltas;
    this.#windowMs = windowMs;
    this.#snapshotEveryMs = snapshotEveryMs;
    this.#baseSeq = baseSeq;
    this.#seq = baseSeq;
    this.#baseAtMs = parseTime(snapshot.at, 'snapshot at');
    this.#newestAtMs = this.#baseAtMs;
    this.#lastCheckpointAtMs = this.#baseAtMs;
    // Clone on the way in: neither later caller mutation of the input nor our own folds may rewrite it.
    this.#base = structuredClone(snapshot);
    this.#newest = this.#base;
  }

  /** Seq of the newest kept state. */
  get seq() {
    return this.#seq;
  }

  /** Oldest seq at(seq) can still answer (the folded base). */
  get oldestSeq() {
    return this.#baseSeq;
  }

  /** Number of deltas currently kept in the ring. */
  #kept() {
    return this.#texts.length - this.#head;
  }

  /**
   * Apply and keep one delta; returns the new seq.
   * The delta's time must parse and must not go backwards (equal times are kept): seek binary-searches
   * the ring by time. The stored copy is the JSON round-trip of the delta, so caller mutation after the
   * push cannot rewrite history, and the state we apply is exactly the state a later replay applies.
   * A refused delta (bad time, backwards time, or any DeltaError from applyDelta) changes nothing.
   * @param {import('../../src/feed/contract.js').Delta} delta the next delta (seq must continue the newest)
   * @returns {number} the new newest seq
   */
  push(delta) {
    const atMs = parseTime(delta?.at, 'delta at');
    if (atMs < this.#newestAtMs) {
      throw new RangeError(`delta at ${delta.at} is before the newest kept time: times must not go backwards`);
    }
    const text = JSON.stringify(delta);
    // applyDelta refuses out-of-order or invalid deltas with DeltaError before anything here changes,
    // so a refused push leaves seq, the newest state and the kept deltas exactly as they were.
    const next = applyDelta(this.#newest, JSON.parse(text));
    this.#newest = next;
    this.#seq = next.seq;
    this.#newestAtMs = atMs;
    this.#texts.push(text);
    this.#times.push(atMs);
    this.#deltaBytes += text.length;
    if (atMs - this.#lastCheckpointAtMs >= this.#snapshotEveryMs) {
      // Structural checkpoint: applyDelta is pure and copy-on-touch, so keeping this reference costs the
      // records the interval actually changed and later pushes can never mutate it.
      this.#checkpoints.push({ seq: this.#seq, atMs, snap: next });
      this.#lastCheckpointAtMs = atMs;
    }
    this.#evict();
    return this.#seq;
  }

  /**
   * Fold every delta that aged out of the window (or over a maxDeltas cap) into the base and drop it.
   * The base time may sit up to one delta interval past the window edge; seek() enforces the edge itself.
   */
  #evict() {
    while (this.#kept() > 0) {
      const oldestAtMs = this.#times[this.#head];
      const overWindow = this.#newestAtMs - oldestAtMs > this.#windowMs;
      const overCap = this.#kept() > this.#maxDeltas;
      if (!overWindow && !overCap) break;
      const text = this.#texts[this.#head];
      this.#texts[this.#head] = undefined; // release the string for the GC before dropping the slot
      this.#deltaBytes -= text.length;
      this.#base = applyDelta(this.#base, JSON.parse(text));
      this.#baseSeq += 1;
      this.#baseAtMs = oldestAtMs;
      this.#head += 1;
    }
    // Checkpoints at or before the base say nothing the base does not; drop them.
    while (this.#checkpoints.length > 0 && this.#checkpoints[0].seq <= this.#baseSeq) {
      this.#checkpoints.shift();
    }
    // Amortised compaction: reclaim the dropped prefix in one splice, not one shift per eviction.
    if (this.#head >= 16384 && this.#head * 2 >= this.#texts.length) {
      this.#texts.splice(0, this.#head);
      this.#times.splice(0, this.#head);
      this.#head = 0;
    }
  }

  /**
   * The snapshot at a kept seq, rebuilt from the nearest checkpoint at or before it (or the base).
   * Assumes seq is inside [oldestSeq, seq]; callers validate. Cloned on the way out.
   */
  #stateAtSeq(seq) {
    if (seq === this.#baseSeq) return structuredClone(this.#base);
    if (seq === this.#seq) return structuredClone(this.#newest);
    let snap = this.#base;
    let fromSeq = this.#baseSeq;
    let lo = 0;
    let hi = this.#checkpoints.length;
    while (lo < hi) {
      const m = (lo + hi) >> 1;
      if (this.#checkpoints[m].seq <= seq) lo = m + 1;
      else hi = m;
    }
    if (lo > 0) {
      snap = this.#checkpoints[lo - 1].snap;
      fromSeq = snap.seq;
    }
    for (let s = fromSeq + 1; s <= seq; s++) {
      snap = applyDelta(snap, JSON.parse(this.#texts[this.#head + (s - this.#baseSeq - 1)]));
    }
    return structuredClone(snap);
  }

  /**
   * The snapshot as it was after a kept seq (the original seq API).
   * @param {number} seq a seq in [oldestSeq, seq]
   * @returns {object} a copy of that state, the caller's to render or mutate
   */
  at(seq) {
    if (!Number.isInteger(seq) || seq < this.#baseSeq || seq > this.#seq) {
      throw new RangeError(`seq ${seq} outside kept range [${this.#baseSeq}, ${this.#seq}]`);
    }
    return this.#stateAtSeq(seq);
  }

  /**
   * The world as it was at time t: the state after every kept delta with at <= t, applied to the base
   * snapshot before them. t may be epoch ms, a Date or an ISO string. Times older than the window edge
   * (newest delta time minus windowMs) or after the newest delta throw RangeError: older states have
   * been dropped, and the future has not been pushed yet.
   * @param {number|Date|string} t the time to scrub to
   * @returns {object} a copy of that state, the caller's to render or mutate
   */
  seek(t) {
    const tMs = parseTime(t, 'seek time');
    const edgeMs = Math.max(this.#baseAtMs, this.#newestAtMs - this.#windowMs);
    if (tMs < edgeMs || tMs > this.#newestAtMs) {
      throw new RangeError(`seek time ${new Date(tMs).toISOString()} outside kept range `
        + `[${new Date(edgeMs).toISOString()}, ${new Date(this.#newestAtMs).toISOString()}]`);
    }
    const idx = lastIndexAtOrBefore(this.#times, this.#head, this.#texts.length, tMs);
    const targetSeq = idx < this.#head ? this.#baseSeq : this.#baseSeq + (idx - this.#head) + 1;
    return this.#stateAtSeq(targetSeq);
  }

  /** Alias for seek(t), for callers that read better as atTime. */
  atTime(t) {
    return this.seek(t);
  }

  /** {from_at, to_at, count}: at strings of the oldest/newest kept states and the deltas kept. */
  range() {
    return { from_at: this.#base.at, to_at: this.#newest.at, count: this.#kept() };
  }

  /**
   * Counted size of what is held, for the memory budget: the exact byte length of the stored delta
   * texts (delta_bytes, in UTF-16 code units of the compact JSON) plus how many deltas and checkpoints
   * are retained. Heap held is larger than delta_bytes by the checkpoint structure; the bench measures
   * that directly and the README states the budget against both numbers.
   */
  stats() {
    return {
      seq: this.#seq,
      oldest_seq: this.#baseSeq,
      count: this.#kept(),
      checkpoints: this.#checkpoints.length,
      from_at: this.#base.at,
      to_at: this.#newest.at,
      delta_bytes: this.#deltaBytes,
    };
  }
}
