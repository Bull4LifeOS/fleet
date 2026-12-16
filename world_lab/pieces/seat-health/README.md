# piece: seat-health — alive / waiting / stopped / undated rollup, longest silent seat

The fleet health summary the world shows for its seats: given the snapshot/feed seat
shapes, it partitions every seat into exactly one bucket — `alive` (the contract's
`working`), `waiting`, `stopped`, or `undated` (no parseable timestamp) — in total
and per region, and names the longest-silent seat and its silence at a pinned read
time. Pure aggregation: reads the input shapes, invents no timestamp and no state.
Pure data plus plain-text rendering, no DOM, no loop — at rest this piece draws
nothing, so a Suite port is a copy.

## STUDY note (FIRST-GO, five parts, written before the first code line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured in
this checkout on 2026-12-16: that path does not exist (`tools/` holds only
`study_freshness_check.py`), the same absence the landed coverage/fires pieces record
(`pieces/coverage/README.md:12-18`). Per that precedent the note ships inside the
deliverable (this file) and the operative checks are the row CHECK, the full
`node --test` suite and `python3 -m pytest -q`; no claim is made that the named door
test passes.

- **ASKS:** Build `world_lab/pieces/seat-health/` and
  `world_lab/test/seat-health.test.mjs` (nothing else): the seat health rollup
  (G-26) from the snapshot/feed seat shapes — alive/working/waiting/stopped counts,
  longest-silent seat + duration at a pinned read time, per-region splits, a seat
  with no timestamp counted `undated` (never assumed alive or dead), and
  `apply(delta)` moving exactly one bucket per changed seat. Done when the six
  DONE-WHEN lines of the brief hold (partition sums per region and in total on
  planted fixtures + the real snapshot; exact longest-silent with deterministic
  id tie-break; delta moves one bucket; unparseable/missing timestamps are
  `undated` and excluded from longest-silent; bench prints one JSON line; the
  world_lab node suite and `python3 -m pytest -q` pass with no edit outside FILES).
- **BEST:** Follow the landed sibling pieces exactly, never redo them: ESM
  role-named module with named exports (`pieces/coverage/coverage.mjs:118`),
  pure `snapshot -> report` builder plus a bound state object whose `apply`
  mutates only its own state (`pieces/units/units.mjs` apply-delta family,
  `pieces/scene/scene.mjs:385`), atomic refusal — validate the whole delta before
  committing anything (the universal rule across feed consumers), sequential op
  semantics, deterministic tie-breaks stated as rules not engine sort stability.
  Deltas are the contract's (`src/feed/contract.js:46-47`: `{schema, at, seq,
  ops}` of `{op:'upsert'|'remove', coll, id, value?}`; seats are `units` rows),
  applied merge-style like the reference `src/feed/apply.js:26` without copying
  its full-record validator (this piece tracks seats only — DECIDED below).
  No external library or web source is needed: aggregation over `Date.parse`
  (native, stdlib only per the row rules) — the repo's own contract, snapshot and
  sibling pieces (read 2026-12-16) are the deciding sources, so no freshness
  window applies beyond them.
- **DATA:** Measured 2026-12-16 from the real snapshot
  (`world_lab/data/snapshot/world.json`, cut 2026-12-15, `at`
  2026-12-15T19:34:26Z, node v22.23.5): 77 units = the world's agents
  (`world_lab/README.md:6` "UNITS are the agents (77…)"), `alive` working 17 /
  waiting 56 / stopped 4; kinds free_seat 9 + paid_seat 12 + phone_seat 3 = 24
  seat-kinds (working 15 / waiting 5 / stopped 4), runner 50, lead 3; units per
  region R4 20, R6 50, R5 3, R3 2, R2 1, R10 1. **No per-seat timestamp exists in
  the contract** (`contract.js:33-35` Unit has no time field; zero
  `last_seen|lastSeen|updated_at` hits in `world_lab/` outside this piece's own
  files, grepped 2026-12-16 before this piece was written) — the only unit time the
  shape carries is the collection source `sources.units.at` =
  2026-12-15T19:31:27Z (179 s before the snapshot pin), the same collection time
  every inventory panel stamps on unit readings
  (`pieces/inventory-r4/README.md:49-51`). So on the cut snapshot every seat
  shares that one timestamp, silence at the pin is a uniform 179 s, and the
  longest-silent seat is the tie-break (smallest id) — a per-seat `last_seen`
  is a CONTRACT ASK below, never invented here.
- **PLAN:** TDD, tests first, each watched red. (1) `seat-health.mjs`:
  `seatHealth(input, options?)` pure builder over a snapshot, a `{seats}` object
  or a bare seat array — per-seat timestamp fields in a documented precedence,
  else the snapshot's `sources.units.at`; buckets partition by construction
  (undated first, then alive/waiting/stopped; a dated seat with an unknown state
  is refused, never guessed); `longest_silent` over dated seats at or before the
  pinned read time, ties by smallest id; per-region splits for R1..R10 plus any
  extra region present. (2) `createSeatHealth(input, options?)`:
  `{report(), apply(delta), seats()}` — `apply` takes a contract delta (or an
  ops array / single op), merges upserts sequentially, honours seq/at, refuses
  atomically (a refused delta changes nothing), and a state change moves exactly
  one count bucket. (3) `bench.mjs`: guards the partition sums against the real
  snapshot before timing, prints one JSON line. (4) This README's measured
  numbers, GATES.md, full suites, commit scoped to FILES.
- **DONE-10/10:** (1) partition sums exact per region + total, fixtures and
  snapshot — gate G1. (2) longest-silent exact at a pinned time, ties by id —
  gate G2. (3) `apply(delta)` moves exactly one bucket, others unchanged,
  refused deltas change nothing — gate G3. (4) missing/unparseable timestamps
  are `undated`, excluded from longest-silent, never guessed — gate G4. (5)
  bench one JSON line with seats in, per-state counts, longest silent seconds,
  undated count, ms — gate G5. (6) `renderText` lines — gate G6. (7) input
  shapes/options (bare array, `{seats}`, snapshot; kinds filter; explicit pin
  refusals) — gate G7. (8) purity (input never mutated, repeat calls agree) —
  gate G8. (9) full `node --test` + `python3 -m pytest -q`, no edit outside
  FILES — gates G9/G10. (10) checker + reviewer sub-agent re-read of the diff
  against the brief before done — gate G11.

DECIDED (what a "seat" is): every unit of the snapshot is a seat of the world —
the snapshot's agents are its units (`world_lab/README.md:6`, brief: "77
agents"), so the primary rollup counts all 77 units whatever their `kind`. The
`*_seat`-kind subset (24 on the cut) is available via the `kinds` option and is
also printed by the bench as `seat_kind_counts`, so neither reading of "seat" is
hidden. A bare array input is taken as the caller's seat list as-is (the caller
filters; this piece does not second-guess a list it was handed).

DECIDED (buckets partition): `alive + waiting + stopped + undated === seats_in`
always, per region and in total, by construction — each seat lands in exactly
one bucket: `undated` first if its timestamp is missing/unparseable (its state
is then not counted in any state bucket, per the brief's "never assumed alive or
dead"), else by state (`working`/`alive` → `alive`, `waiting`, `stopped`). A dated
seat's state text is the first of `alive`, `state`, `status` that is not absent
(a missing or JSON `null` field falls through to the next, fix row
t_261216093234693916). A dated seat whose state is missing/unknown is refused
with a `TypeError` naming the seat (the contract can never produce one: `ALIVE`
is validated at `contract.js:27,56`) rather than bucketed by a guess. `working`
is reported as an alias of the `alive` count only, never a fifth bucket.

DECIDED (timestamps): a seat's timestamp is the first present field of
`last_seen, lastSeen, seen_at, last_seen_at, updated_at, updatedAt, timestamp,
at` (present = not `undefined` and not `null`; a JSON `null` carries no timestamp
so the next field decides; an unparseable first-present field makes the seat
`undated` — no fall-through past an unparseable value, no guessing). Strings parse
via `Date.parse`, finite numbers are epoch ms, `Date` objects use their time.
Snapshot seats with no per-seat field inherit `sources.units.at` (the collection
read time every sibling panel stamps on unit readings); array seats inherit
`options.sourceAt` when given. An explicit `sourceAt`/`readTime` option that
does not parse is refused, never silently dropped. A seat timestamp after the
read time is dated (its state bucket counts) but cannot be silent yet, so it is
excluded from longest-silent rather than clamped to 0.

DECIDED (read time): explicit `options.readTime` (alias `at`) wins and must
parse; else a snapshot input's `at`; else none — with no read time the counts
are still exact and `longest_silent` is `null` (a duration with no pin would be
invented). The bench pins the snapshot's own `at`.

DECIDED (apply): `apply(delta)` accepts a contract delta `{schema?, at?, seq?,
ops}`, an ops array, or a single op. Schema (when present) must be the contract
schema; `seq` (when both the delta and the held state carry one) must be exactly
the next integer, mirroring `src/feed/apply.js:15`; `at` advances the pinned
read time. Ops apply sequentially to a clone (a second op on a seat sees the
first op's merged record); `remove` of an unknown id is a no-op; known
non-`units` collections are skipped after op/id validation (they cannot move a
seat bucket, and their values are not inspected), unknown collections/ops throw.
The whole result is revalidated before committing — a
refused delta changes nothing. Validation here is seat-scoped (id, state-if-dated,
timestamp): a Suite delta carries full Unit records, which merge unchanged, but
a minimal seat record (`{id, alive, last_seen}`) is accepted too.

DECIDED (bench numbers): measured below after the build; the bench guards the
partition (total and per region) and the seat-kind subset against counts
derived straight off the snapshot before printing, and refuses to print (throws)
on any mismatch.

## API

`world_lab/pieces/seat-health/seat-health.mjs` (ESM, named exports, no I/O, no
DOM, no timers — a Suite port is a copy):

- `SEAT_BUCKETS` — frozen `['alive', 'waiting', 'stopped', 'undated']`, the
  report's bucket order.
- `SEAT_TIME_FIELDS` — frozen timestamp-field precedence:
  `['last_seen', 'lastSeen', 'seen_at', 'last_seen_at', 'updated_at', 'updatedAt', 'timestamp', 'at']`.
- `parseSeatTime(value)` -> epoch ms or `null`: `Date.parse` for strings
  (trimmed; empty reads `null`), finite numbers verbatim as epoch ms, `Date`
  objects by their time; everything else `null`.
- `seatHealth(input, options?)` -> one report (pure; the input is never mutated):
  - `input`: a snapshot (its `units`), a `{seats}` object, or a bare seat array.
    A non-object input, a non-array `units`/`seats`, a non-object seat, a
    seat with no non-empty string `id`, or duplicate ids throw `TypeError`.
    An object with neither field reads as zero seats.
  - `options.readTime` (alias `options.at`) pins the read time and must parse
    (`null` pins nothing, explicitly); `options.sourceAt` supplies the fallback
    timestamp for seats carrying no timestamp field (`null` removes the
    fallback); `options.kinds` (array of strings) keeps only seats of those
    kinds, applied before id/state validation. Bad explicit values throw
    `TypeError`; snapshot-carried bad values date/pin nothing and are reported,
    never repaired.
  - report: `{seats_in, counts, working, undated_count, read_time,
    read_time_ms, longest_silent, longest_silent_id, longest_silent_seconds,
    regions}` where `counts` is the partition `{alive, waiting, stopped,
    undated}` (summing to `seats_in`), `working` is the same number as
    `counts.alive` under the contract's state name, `read_time` is the pinned
    read time as ISO (`null` when unpinned), `longest_silent` is
    `{id, region, seconds}` or `null`, and `regions` maps every contract region
    R1..R10 (zero-filled, contract order) plus any extra region present (inserted
    sorted; integer-like region names follow ordinary JS object key order, a
    `__proto__` region still lists as its own key via `Object.fromEntries`)
    to `{region, seats, counts, longest_silent}` with the same four-bucket
    partition per region.
- `createSeatHealth(input, options?)` -> `{report(), seats(), apply(delta)}`:
  - `report()` rebuilds the `seatHealth` report from the held seats at the held
    read time; `seats()` lists the (kinds-kept) held seats normalised
    (`{id, region, kind, alive, bucket, seen_ms, seen_at}` — `alive` is the raw
    state text or `null`, `kind` the raw kind string or `null`).
  - `apply(delta)` accepts a contract delta `{schema?, at?, seq?, ops}`, an ops
    array, or a single op (which may carry `at`/`seq` like a delta), and returns
    the committed report. Schema (when present) must be `b4l-world/1`; `seq`
    (when present) must be exactly the held seq + 1 (held seq starts at the
    snapshot's `seq`, else 0, and advances by one per applied delta); `at`
    (when present) must parse and becomes the new read time. Ops run
    sequentially on a clone: `upsert` merges `{...held, ...value, id}`,
    `remove` of an unknown id is a no-op, known non-`units` collections are
    skipped after op/id validation (their values are not inspected), and
    anything malformed (unknown collection/op, bad id/value, dated seat with
    unknown state in the result) throws with nothing committed — the held seats
    and read time are untouched. A kinds-filtered seat held dormant is the merge
    base when a later upsert promotes it into the kept set, and remove by id
    deletes the dormant copy too.
- `renderText(report)` -> a `seat-health seats=.. alive=.. waiting=.. stopped=..
  undated=.. working=.. read_time=..` summary line, one
  `R<n> seats=.. alive=.. …` line per region in report order, and a
  `longest_silent=<id> <seconds>s` line (`longest_silent=none` when no seat can
  be silent), joined with `\n`, no trailing newline. An absent report renders `''`.

## Bench (measured 2026-12-16, run in world_lab/ with `node pieces/seat-health/bench.mjs`, node v22.23.5)

```
{"piece":"seat-health","seats_in":77,"counts":{"alive":17,"waiting":56,"stopped":4,"undated":0},"working":17,"undated_count":0,"longest_silent_id":"altair","longest_silent_seconds":179,"longest_silent":{"id":"altair","region":"R4","seconds":179},"read_time":"2026-12-15T19:34:26.000Z","read_time_ms":1797363266000,"at":"2026-12-15T19:34:26Z","source_at":"2026-12-15T19:31:27Z","regions":{"R1":{"seats":0,"alive":0,"waiting":0,"stopped":0,"undated":0,"longest_silent_id":null,"longest_silent_seconds":null},"R2":{"seats":1,"alive":0,"waiting":1,"stopped":0,"undated":0,"longest_silent_id":"bot","longest_silent_seconds":179},"R3":{"seats":2,"alive":1,"waiting":0,"stopped":1,"undated":0,"longest_silent_id":"site","longest_silent_seconds":179},"R4":{"seats":20,"alive":12,"waiting":5,"stopped":3,"undated":0,"longest_silent_id":"altair","longest_silent_seconds":179},"R5":{"seats":3,"alive":3,"waiting":0,"stopped":0,"undated":0,"longest_silent_id":"phone_honor","longest_silent_seconds":179},"R6":{"seats":50,"alive":0,"waiting":50,"stopped":0,"undated":0,"longest_silent_id":"git1","longest_silent_seconds":179},"R7":{"seats":0,"alive":0,"waiting":0,"stopped":0,"undated":0,"longest_silent_id":null,"longest_silent_seconds":null},"R8":{"seats":0,"alive":0,"waiting":0,"stopped":0,"undated":0,"longest_silent_id":null,"longest_silent_seconds":null},"R9":{"seats":0,"alive":0,"waiting":0,"stopped":0,"undated":0,"longest_silent_id":null,"longest_silent_seconds":null},"R10":{"seats":1,"alive":1,"waiting":0,"stopped":0,"undated":0,"longest_silent_id":"engine","longest_silent_seconds":179}},"seat_kinds_in":24,"seat_kind_counts":{"alive":15,"waiting":5,"stopped":4,"undated":0},"reps":200,"ms":0.194,"ms_per_build":0.194,"total_ms":38.8}
```

On the real snapshot the partition is alive 17 + waiting 56 + stopped 4 +
undated 0 = 77 seats (per region: R2 1 waiting, R3 1 alive + 1 stopped, R4
12 alive + 5 waiting + 3 stopped, R5 3 alive, R6 50 waiting, R10 1 alive).
`undated` is 0 on the cut because every unit inherits the collection time
`sources.units.at` 2026-12-15T19:31:27Z, which parses — per-seat silence does
not exist in the contract yet (CONTRACT ASK 1), so silence at the snapshot pin
2026-12-15T19:34:26Z is a uniform 179 s and the longest-silent pick is the
smallest id, `altair` (R4). The seat-kind subset prints alongside: 24 seats,
alive 15 + waiting 5 + stopped 4 + undated 0. Building the rollup takes roughly
0.12–0.35 ms per build across runs on this machine (200 reps each; the run
quoted above measured 0.194 ms). The bench guard
re-derives every bucket, per-region split, the silent pick and the seat-kind
subset straight off the snapshot and refuses to print (throws) on any mismatch,
checked before timing, so the rate cannot describe a shrunken rollup.

## Tests

`world_lab/test/seat-health.test.mjs` (node --test, 20 tests): the partition
sums on planted fixtures per region and in total (undated precedence, future-dated
state bucket, zero-filled regions); longest-silent exactness at a pinned time with
the id tie-break and per-region picks; `apply(delta)` moving exactly one bucket
(contract delta with seq/at advancing the pin, untouched seats/regions unchanged)
plus atomic refusals (seq gap, bad schema/collection, dated unknown state mid-delta),
remove/new-seat/no-op-remove moves; undated seats (missing, garbage, null,
first-present-field precedence) excluded from the silent pick; `parseSeatTime`
and the frozen constants; the real snapshot cross-checked against an independent
walk (77 seats, 17/56/4/0, 179 s uniform silence, seat-kind subset 24); renderText
shape; input shapes (snapshot/`{seats}`/bare array, collection-time inheritance);
the kinds filter; bad explicit pin/source and malformed-seat refusals; purity
(inputs and deltas never mutated, repeat calls agree, fresh report objects);
state-field precedence (alive > state > status, working/alive one bucket);
future-dated and unpinned reports (silent pick `null`, counts still exact);
unknown/missing region grouping beside R1..R10 (including a `__proto__` region
listed as its own key); dormant-seat promotion merging onto the held base and
removal by id; out-of-range numeric timestamps counting undated; the bench
counting dated seats whose state is in `state`/`status` instead of `alive`
(a temp-mirror snapshot spawn — the fix-row regression test below); a JSON
`null` state field falling through to the next of `alive`/`state`/`status` in
both the piece and the bench oracle, while a dated seat with every state field
null/missing is still refused; and a JSON `null` timestamp field falling through
to the next timestamp field or collection fallback, while an unparseable
first-present timestamp still reads undated.

## CONTRACT ASK

1. **A per-seat timestamp on Unit.** The contract's Unit (`contract.js:33-35`)
   has no `last_seen`/`updated_at`, so on the cut snapshot every seat shares the
   collection time `sources.units.at` and longest-silent is a 77-way tie broken
   by id. Engine: add a per-seat last-seen (ISO string, `null` when unknown) to
   the Unit record and its validator (`contract.js:55-58`); this piece already
   reads `last_seen` first when present, so the cut would light up per-seat
   silence with no piece change.
2. **Name the seat set.** The contract has one `units` collection and the
   brief's "seat" reads both as all agents and as the `*_seat` kinds. This piece
   counts all units by default and reports the kind subset alongside (DECIDED
   above); if engine wants one canonical definition for the Suite port, carry it
   in the contract (e.g. a `SEAT_KINDS` constant next to `UNIT_KINDS`).

## STUDY note (fix row t_26121607523769ae90, before first code edit, 2026-12-16)

- **ASKS:** Fix only the phone-review defect in `pieces/seat-health/bench.mjs`: the
  bench throws `bench broken` on a dated seat whose state is in `state` or `status`
  instead of the contract field `alive`. Reproduce with a node test in
  `../../test/seat-health.test.mjs` that is RED on the current bench line and GREEN
  after the fix; every other piece, `src/feed/`, `data/` and existing test stays
  exactly as it is; the piece README records what was fixed in one line.
- **BEST:** Mirror the module's own rule, independently re-derived in the bench (the
  bench guard exists to check the module, so it must not import the module's helper):
  raw state is the first of `alive`, `state`, `status` that is not `undefined`
  (`seat-health.mjs:71-76` — `!== undefined`, so a present `null` does not fall
  through like `??` would), `undated` takes the bucket first, then
  `working`/`alive` -> `alive`, else `waiting`/`stopped` verbatim
  (`seat-health.mjs:107-114`). Sibling pieces read `alive` only for the contract
  snapshot and offer no reusable seat helper (readers, 2026-12-16), so none is copied.
  DECIDED: inline the precedence in the bench rather than exporting `rawStateOf`, to
  keep the bench an independent oracle and change no public API.
- **DATA:** `bench.mjs:36` reads only `u.alive`, so a dated seat carrying state only
  in `state`/`status` gets `bucket === undefined`; `expected[undefined] += 1` makes
  that count `NaN`, the guard at `bench.mjs:63-82` then throws `bench broken` and the
  bench exits 1 on correct module output. The cut snapshot passes today because all
  77 units carry `alive` (working 17 / waiting 56 / stopped 4), and the module test
  at `../../test/seat-health.test.mjs:332-341` already proves the module buckets
  `state`/`status` seats correctly — the bench oracle, not the module, is at fault.
- **PLAN:** TDD. Add one bench test that copies `bench.mjs`, `seat-health.mjs` and
  `src/feed/contract.js` into a temp mirror of the layout the bench hardcodes
  (`../../data/snapshot/world.json`), plants dated seats with state only in
  `state`/`status` (`working` via `state`, `alive` via `status`, `waiting` via
  `status`, `stopped` via `state`), an `alive`-over-`state` precedence seat and an
  undated `state` seat, spawns the bench and asserts its one JSON line's counts.
  Watch it RED (`bench broken`), fix the bench bucket line and its comment, watch
  GREEN, then run the piece test file, the real bench, the full node suite and
  `python3 -m pytest -q`; a checker and a reader re-read the diff against this brief.
- **DONE-10/10:** the new test fails on the old line and passes on the fix (revert
  re-checked RED); the real-snapshot bench still prints one JSON line with the same
  counts; the full `node --test "test/*.test.mjs"` suite and `python3 -m pytest -q`
  pass; this README carries the one-line fix under History; no file outside
  `pieces/seat-health/` and `../../test/seat-health.test.mjs` is edited.

## History

- Fixed the bench oracle (`bench.mjs:37-38`) bucketing a dated seat by `u.alive` only, so a seat whose state is in `state` or `status` produced bucket `undefined` (`expected.undefined` NaN) and a false `bench broken` exit 1; it now reads raw state with the module's `alive` > `state` > `status` precedence and maps `working`/`alive` to the `alive` bucket.
- Fixed the state/status fallback in both the piece and the bench oracle treating only `undefined` as absent: a JSON `null` state field blocked the fallback (yielding a `null` bucket and `expected.null = NaN` in the bench), so `alive`/`state`/`status` now each fall through when missing or `null` (fix row t_261216093234693916).
- Fixed the timestamp chain applying the same null-means-absent rule: a JSON `null` first-present timestamp no longer blocks the later field or collection fallback (yielding an `undated` seat and `expected.undated` inflation in the bench), so `SEAT_TIME_FIELDS` now each fall through when missing or `null` (fix row t_2612161940557618f1).
