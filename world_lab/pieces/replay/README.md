# replay: the world's replay buffer

STUDY-QUALITY 12-10 (stale info is poison). Sources dated; anything outside its window sits under History.

## STUDY note (FIRST-GO, five parts, written before the first code line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured in this checkout on
2026-12-16: `find tools -name test_study_door.py` -> absent (exit 0, no hit), the same absence the fires
piece records (`pieces/fires/README.md`, STUDY note). Per that precedent the note ships inside the
deliverable (this file) and the operative checks are the row CHECK, the full `node --test` suite and
`python3 -m pytest -q`; no claim is made that the named door test passes.

- **ASKS:** Build the replay store whole in `world_lab/pieces/replay/` + `world_lab/test/replay.test.mjs`:
  keep the deltas of the last 24 h (and a snapshot every N minutes) in a ring; `seek(t)` rebuilds the world
  as it was at time t; the memory budget is stated and measured; anything older than 24 h is dropped. Bench
  `node pieces/replay/bench.mjs` prints one JSON line with worst-case seek ms and MB held for 24 h at
  1 delta/s. No edit in `src/feed/` or `data/`; a contract need goes under CONTRACT ASK. The existing
  seq-based `ReplayBuffer` (`at(seq)`, `maxDeltas`, `range()`) is the base to extend, not replace (K12).
- **BEST:** Extend what exists, measured against the alternatives. The base is the current piece
  (`replay.js`, snapshot row 2026-12-15): base snapshot + kept deltas + fold-into-base on overflow, all
  replay through the pure reference `applyDelta` (`src/feed/apply.js:12-35`, copy-on-touch). Design measured
  2026-12-16 with a throwaway prototype on this runner (node v22.23.5): 86,400 one-record deltas rotating
  over all 497 real records, heap retained after forced GC — parsed delta objects + 5-min checkpoints:
  29.3 MB, worst seek (300-delta replay) ~2-7 ms; delta JSON strings + 5-min structural checkpoints:
  23.5 MB, worst seek ~2 ms; 10-min checkpoints: 21.8 MB, ~2.6 ms; 15-min: 19.5 MB, ~3-4 ms. Plain
  (no `--expose-gc`) heapUsed delta for the string design read ~33 MB (uncollected garbage included, so
  it overstates held). Chosen: delta texts + structural checkpoints every 5 min (288/day), budget 64 MB —
  ~2x headroom over every measured variant. No library needed: stdlib `structuredClone`/`JSON` only, so
  `world_lab/package.json` deps stay untouched and the Suite port is still a copy.
- **DATA:** Real snapshot (`world_lab/data/snapshot/world.json`, cut 2026-12-15T19:34:26Z): 497 records
  (77 units, 239 jobs, 76 meters, 5 machines, 100 quests), 86,530 compact JSON bytes. Delta shape
  `{schema, at, seq, ops}` (`src/feed/contract.js:47`); `seq` is the ordering truth, `at` the time label —
  so seek needs parseable, monotonic delta times (validated at push). At 1 delta/s a 24 h window holds
  86,400 one-record deltas (~12.6 MB as JSON text in the prototype). Existing bench measured 2000 pushes
  in 236-374 ms and 200 base-replays in ~5.1 s on a phone (old README) — the no-checkpoint design's
  worst seek grows to ~86,400 applies (~2 s phone), which is why the 5-min snapshot exists.
- **PLAN:** TDD, one rule at a time, each test watched red first. (1) Constructor gains `windowMs`
  (default 24 h, stream time relative to the newest delta), `snapshotEveryMs` (default 5 min) and keeps
  `maxDeltas` (default unbounded); base `at` must parse. (2) `push` parses/monotonic-checks `delta.at`
  before `applyDelta` (refusals change nothing), stores the delta as JSON text in a head-indexed ring
  (no O(n) `shift()` per eviction), records a structural checkpoint when the snapshot interval elapses,
  then evicts: while the oldest delta is older than `windowMs` (strictly) or `maxDeltas` is exceeded,
  fold it into the base. (3) `seek(t)` accepts epoch ms / Date / ISO string, binary-searches delta times,
  and replays from base or nearest checkpoint through `applyDelta`; `at(seq)` uses the same checkpoint
  path. (4) `stats()` reports the counted held bytes. (5) Bench: 25 h at 1 delta/s rotating over all
  records, prints held count, checkpoints, heap MB held, worst seek ms and the 64 MB budget. (6) This
  README with the measured numbers, then the commit.
- **DONE-10/10:** (1) `seek(t)` deep-equals stepwise `applyDelta` at 50 random t — gate G1. (2) 24 h at
  1 delta/s held under the stated 64 MB budget, measured by counted delta bytes, a conservative
  counted bound, heap delta in the test and the bench number — gate G2. (3) age > 24 h dropped, boundary
  pinned by test (exactly 24 h still seekable) — gate G3. (4) bench prints one JSON line with
  `seek_worst_ms` and `mb_held` — gate G4. (5) `cd world_lab && npm ci --ignore-scripts &&
  node --test "test/*.test.mjs"` and `python3 -m pytest -q` pass, no edit outside FILES — gates G6-G8.

## What it does

The live feed sends one snapshot on connect, then numbered deltas. This piece is the replay store behind the
admin's scrub-back: it keeps the deltas of the last 24 h in a ring (stored as compact JSON texts) plus a
structural snapshot every 5 minutes, and returns the world as it was at any kept time (`seek(t)`) or seq
(`at(seq)`), rebuilt through the reference `applyDelta`. Pure in-memory library, no I/O, no timers; the
Suite ports it later by copy.

**Memory budget (stated): 64 MB held for 24 h at 1 one-record delta/s.** Measured three ways below: the
bench's plain heapUsed growth (~33-46 MB across runs on the bench runner, uncollected garbage included so
it overstates held), a conservative counted bound (stored delta texts 12.56 MB + one full serialized
snapshot copy per checkpoint 289 x 86,530 B = 23.8 MB, total ~36.4 MB; structural sharing in memory costs
less), and retained heap after a forced GC of the shipped buffer itself: 30,387,480 bytes (28.98 MB) for
24 h at 1 delta/s, byte-identical across two runs (2026-12-16, bench runner). All
three stay under 64 MB. (A raw heapUsed delta inside a busy test process is not used as evidence: it
counts GC slack and heap expansion — one run read 86 MB of growth for 29 MB retained.) Multi-record deltas scale the text row roughly linearly; `stats().delta_bytes`
lets a caller watch that row directly.

## API

```js
import { ReplayBuffer, REPLAY_WINDOW_MS, REPLAY_SNAPSHOT_EVERY_MS } from './replay.js';

const buffer = new ReplayBuffer(snapshot, {
  windowMs = REPLAY_WINDOW_MS,               // 24 h of stream time (Infinity keeps everything)
  snapshotEveryMs = REPLAY_SNAPSHOT_EVERY_MS, // checkpoint every 5 min of stream time
  maxDeltas = Infinity,                       // optional hard cap on kept deltas
});
buffer.push(delta);   // applies delta through the reference applyDelta; returns the new seq
buffer.seq;           // seq of the newest kept state (base snapshot seq 0 unless it carries one)
buffer.oldestSeq;     // oldest seq at() can still answer (the folded base)
buffer.at(seq);       // the snapshot as it was after delta number seq
buffer.seek(t);       // the world as it was at time t (epoch ms, Date or ISO string): every kept delta
                      // with at <= t applied to the base snapshot before them
buffer.atTime(t);     // alias of seek(t)
buffer.range();       // { from_at, to_at, count }: at strings of oldest/newest kept states, deltas kept
buffer.stats();       // { seq, oldest_seq, count, checkpoints, from_at, to_at, delta_bytes }:
                      // delta_bytes is the exact counted length of the stored delta texts
```

- The constructor refuses a snapshot whose schema is not `SCHEMA` or whose `at` does not parse (the
  contract already requires a parseable `at`), and clones the input: later mutation of the caller's
  snapshot (or of a snapshot returned by `at()`/`seek()`) never rewrites the buffer, and pushes never
  mutate the input snapshot.
- `push` checks the delta's time first (unparseable -> `TypeError`, backwards -> `RangeError`; equal
  times are kept), then goes through `applyDelta` (`../../src/feed/apply.js`) on the JSON round-trip
  copy it stores, so out-of-order or invalid deltas throw its `DeltaError` and change nothing: seq, the
  newest state and the kept deltas are exactly as before.
- Eviction is by stream time, not wall clock (the library has no timers): relative to the newest delta,
  a delta whose age is strictly greater than `windowMs` is folded into the base snapshot and dropped.
  Exactly `windowMs` old is still kept and still seekable. `maxDeltas`, when finite, folds the same way
  (the original behaviour). `at(oldestSeq)` still answers after folding; `seek(t)` additionally refuses
  times older than the window edge (newest delta time minus `windowMs`) even though the folded base
  state sits up to one delta interval past that edge.
- `at(seq)` and `seek(t)` start from the base or the nearest checkpoint at or before the target and
  replay at most one snapshot interval (5 min of stream time = 300 deltas at 1/s) through `applyDelta`,
  instead of replaying from the base every time. Outside the kept range both throw `RangeError`; a
  `seek` time that names no moment throws `TypeError`.
- Checkpoints are structural, never cloned: `applyDelta` is pure and copy-on-touch, so a checkpoint
  reference costs only the records its interval changed and later pushes cannot mutate it.

## Bench (measured 2026-12-16 on the bench runner, Node v22.23.5, real snapshot)

`bench.mjs`: 25 h of one-record deltas at 1 delta/s rotating over all 497 real records with the default
buffer, then `seek()` at every worst-case target (the seq just before each kept checkpoint) plus the
window edge and the newest state; the largest single seek is reported. Five runs:

```
{"piece":"replay","deltas":90000,"held":86401,"checkpoints":289,"push_ms":1036.61,"seek_worst_ms":6.62,"mb_held":32.64,"delta_mb":12.56,"budget_mb":64}
{"piece":"replay","deltas":90000,"held":86401,"checkpoints":289,"push_ms":877.33,"seek_worst_ms":7.35,"mb_held":32.69,"delta_mb":12.56,"budget_mb":64}
{"piece":"replay","deltas":90000,"held":86401,"checkpoints":289,"push_ms":1366.32,"seek_worst_ms":10.61,"mb_held":45.75,"delta_mb":12.56,"budget_mb":64}
{"piece":"replay","deltas":90000,"held":86401,"checkpoints":289,"push_ms":944.87,"seek_worst_ms":10.15,"mb_held":46.05,"delta_mb":12.56,"budget_mb":64}
{"piece":"replay","deltas":90000,"held":86401,"checkpoints":289,"push_ms":826.08,"seek_worst_ms":5.34,"mb_held":46.26,"delta_mb":12.56,"budget_mb":64}
```

After 25 h the buffer holds exactly one 24 h window plus the boundary delta (86,401 deltas, 289
checkpoints). Worst-case seek replays at most 299 deltas (one seq before a checkpoint, back to the
previous one): 5.3-10.6 ms including the clone-out of
the full snapshot (runs vary with GC pauses; the typical worst seek in the 2026-12-16 prototype,
without the clone-out accounting differences, was ~2 ms). `mb_held` is plain heapUsed growth, garbage
included: 32.6 MB when a major GC had just run, ~46 MB at the heap plateau. The counted texts are
12.56 MB (`delta_mb`); the conservative counted bound including checkpoints is ~36.4 MB (see above).
All stay under the stated 64 MB budget. (The previous design measured on a phone 2026-12-15: 2000
pushes in 236-374 ms and 200 base-replays in ~5.1 s, with worst seek growing without bound as the
buffer grew; the 5-minute snapshot is what caps it now.)

## Tests

`world_lab/test/replay.test.mjs` (node:test, on the real snapshot): the original seq rules (fresh
`at(0)`, mutation isolation, schema/`seq` refusals, stepwise equality, `maxDeltas` re-basing, `range()`);
plus `seek(t)` deep-equals stepwise `applyDelta` at 50 seeded random t in ISO/ms/Date forms (and halfway
between deltas); seek bounds and junk-time refusals; the window boundary (exactly `windowMs` old kept,
1 ms older dropped; the default 24 h window dropping at 24 h + 1 s); unparseable/backwards push times
refused atomically, equal times kept; `at(seq)` exact at every seq with 3 s checkpoints; `stats()`
counted bytes and constructor validation; seek-result mutation isolation; and 24 h at 1 delta/s under
the 64 MB budget (counted bound, stored-text size, and retained heap after a forced GC in a child
process all asserted) with the 25th hour
dropped to the window edge.

## CONTRACT ASK

None. The buffer needs only the existing `SCHEMA` and `applyDelta` (pure, refuses out-of-order deltas),
and a parseable snapshot `at`, which `validateSnapshot` already requires. Two notes for the port:
re-basing and checkpoints rely on `applyDelta` never mutating its input, which the reference apply
guarantees — if a future apply ever mutated in place, the fold and the checkpoints would need a clone
first; and delta times must be non-decreasing in seq for `seek(t)` to binary-search the ring (the feed
sends stream time, so this holds, but a jittery clock upstream would surface as a refused push, never a
silent mis-ordering).
