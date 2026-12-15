// ReplayBuffer: the world's replay store (the feed sends one snapshot on connect, then numbered deltas).
// It keeps a base snapshot and the deltas applied after it, so the admin can scrub back and see the world as
// it was at any kept seq. at(seq) replays the kept deltas from the base through the reference applyDelta. When
// maxDeltas is exceeded the oldest delta is folded into the base snapshot (re-based): at(oldestSeq) still
// answers and the buffer never holds more than maxDeltas deltas. Pure in-memory; no I/O, no timers.
import { applyDelta } from '../../src/feed/apply.js';
import { SCHEMA } from '../../src/feed/contract.js';

export class ReplayBuffer {
  #base; // snapshot at #baseSeq (the oldest kept state)
  #baseSeq; // seq of #base
  #deltas = []; // deltas after #base, in order: #deltas[i] moves seq #baseSeq + i to #baseSeq + i + 1
  #newest; // snapshot at #seq, kept incrementally so push costs one applyDelta, not a replay
  #seq; // seq of #newest
  #maxDeltas;

  constructor(snapshot, { maxDeltas = 5000 } = {}) {
    if (!snapshot || snapshot.schema !== SCHEMA) throw new TypeError(`snapshot schema is not ${SCHEMA}`);
    if (!Number.isInteger(maxDeltas) || maxDeltas < 0) {
      throw new RangeError(`maxDeltas must be a non-negative integer (${maxDeltas})`);
    }
    const baseSeq = snapshot.seq ?? 0; // the base snapshot has seq 0 unless it carries one
    if (!Number.isInteger(baseSeq) || baseSeq < 0) {
      throw new TypeError(`snapshot seq must be a non-negative integer (${snapshot.seq})`);
    }
    this.#maxDeltas = maxDeltas;
    this.#baseSeq = baseSeq;
    this.#seq = baseSeq;
    // Clone on the way in: neither later caller mutation of the input nor our own folds may rewrite it.
    this.#base = structuredClone(snapshot);
    this.#newest = this.#base;
  }

  get seq() {
    return this.#seq;
  }

  get oldestSeq() {
    return this.#baseSeq;
  }

  push(delta) {
    // applyDelta refuses out-of-order or invalid deltas with DeltaError before anything here changes,
    // so a refused push leaves seq, the newest state and the kept deltas exactly as they were.
    const next = applyDelta(this.#newest, delta);
    this.#newest = next;
    this.#seq = next.seq;
    // Store a copy: the caller may reuse or mutate the delta object after pushing.
    this.#deltas.push(structuredClone(delta));
    while (this.#deltas.length > this.#maxDeltas) {
      const oldest = this.#deltas.shift();
      this.#base = applyDelta(this.#base, oldest);
      this.#baseSeq += 1;
    }
    return this.#seq;
  }

  at(seq) {
    if (!Number.isInteger(seq) || seq < this.#baseSeq || seq > this.#seq) {
      throw new RangeError(`seq ${seq} outside kept range [${this.#baseSeq}, ${this.#seq}]`);
    }
    // Clone on the way out: a returned snapshot is the caller's to render or mutate.
    if (seq === this.#baseSeq) return structuredClone(this.#base);
    if (seq === this.#seq) return structuredClone(this.#newest);
    let snap = this.#base;
    for (let i = 0; i < seq - this.#baseSeq; i++) snap = applyDelta(snap, this.#deltas[i]);
    return structuredClone(snap);
  }

  range() {
    return { from_at: this.#base.at, to_at: this.#newest.at, count: this.#deltas.length };
  }
}
