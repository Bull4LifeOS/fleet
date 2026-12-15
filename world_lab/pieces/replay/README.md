# replay: the world's replay buffer

The live feed sends one snapshot on connect, then numbered deltas. This piece is the replay store behind the
admin's scrub-back: it keeps a base snapshot and the deltas applied after it, and returns the world as it was
at any kept sequence number. Pure in-memory library, no I/O; the Suite ports it later by copy.

## API

```js
import { ReplayBuffer } from './replay.js';

const buffer = new ReplayBuffer(snapshot, { maxDeltas = 5000 });
buffer.push(delta);   // applies delta through the reference applyDelta; returns the new seq
buffer.seq;           // seq of the newest kept state (base snapshot seq 0 unless it carries one)
buffer.oldestSeq;     // oldest seq at() can still answer
buffer.at(seq);       // the snapshot as it was after delta number seq
buffer.range();       // { from_at, to_at, count }: at strings of oldest/newest kept states, deltas kept
```

- The constructor refuses a snapshot whose schema is not `SCHEMA`, and clones the input: later mutation of the
  caller's snapshot (or of a snapshot returned by `at()`) never rewrites the buffer, and pushes never mutate
  the input snapshot.
- `push` goes through `applyDelta` (`../../src/feed/apply.js`), so out-of-order or invalid deltas throw its
  `DeltaError` and change nothing: seq, the newest state and the kept deltas are exactly as before.
- When `maxDeltas` is exceeded the oldest delta is folded into the base snapshot (re-based): `at(oldestSeq)`
  still answers, `oldestSeq` moves up, and the buffer never holds more than `maxDeltas` deltas.
- `at(seq)` for seq outside `[oldestSeq, seq]` throws `RangeError`. Inside, it replays the kept deltas from
  the base through `applyDelta`, so cost grows with distance from the base.

## Bench (measured on a phone, Node, real snapshot)

`bench.mjs`: 2000 pushes of small one-record deltas on the real snapshot with `maxDeltas` 5000, then 200
`at()` calls at random kept seqs. Two runs:

```
{"piece":"replay","deltas":2000,"push_ms":374.07,"at_ms":5145.37}
{"piece":"replay","deltas":2000,"push_ms":235.61,"at_ms":5084.03}
```

Push is cheap (one `applyDelta` per push). `at()` replays from the base, so 200 random kept seqs over 2000
kept deltas cost about 5 s: a scrub target seconds in the past is fast, the far end of a long buffer is slow
in proportion to its distance from the base.

## Tests

`world_lab/test/replay.test.mjs` (node:test, on the real snapshot): fresh `at(0)` deep-equals the input and
push never mutates it; three pushes (upsert unit alive, remove quest, upsert meter level) match stepwise
`applyDelta`; out-of-order and invalid deltas throw and change nothing; with `maxDeltas` 5 and 12 pushes,
seq is 12, oldestSeq is 7, count is 5, `at(7)` answers correctly and `at(6)` throws `RangeError`; future seq
throws `RangeError`; `range()` is right after pushes and after trimming.

## CONTRACT ASK

None. The buffer needs only the existing `SCHEMA` and `applyDelta` (pure, refuses out-of-order deltas).
One note for the port: re-basing relies on `applyDelta` never mutating its input, which the reference apply
guarantees; if a future apply ever mutated in place, the fold would need a clone first.
