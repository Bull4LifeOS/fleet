# region-scoreboard (W-world-g18)

Per-region scoreboard over the world snapshot/feed shape: one row per contract
region R1..R10 plus a totals row, counting units (by `alive`), open quests (by
stage), fires (by level and by size class) and machines, with every number's
source named from `snapshot.sources`. Totals reconcile exactly with the input
counts; a kind with no reader is `null` (no-reader), never a measured 0.

## STUDY note

ASKS:
- G18 brief (2026-12-16): per-region counts from snapshot/feed shapes — units
  alive/working, open quests by stage, fires by size class, machines — one row
  per region R1..R10 plus a totals row reconciling exactly with input totals.
- DONE WHEN 1: all 10 regions exactly once; totals (units, quests by stage,
  fires by class, machines) reconcile exactly with input counts.
- DONE WHEN 2: a region with zero of a kind shows 0 with its source named; a
  missing input kind is counted as no-reader, never as 0-measured.
- DONE WHEN 3: applying a delta updates only the affected region row + totals;
  a no-change delta changes nothing.
- DONE WHEN 4: pure function of its input (same input, same rows, twice).
- DONE WHEN 5: `node pieces/region-scoreboard/bench.mjs` prints one JSON line
  with regions, unit/quest/fire totals, no-reader count and ms to build.
- DONE WHEN 6: `node --test "test/*.test.mjs"` and `python3 -m pytest -q` pass
  with no edit outside `pieces/region-scoreboard/` + its test file.

BEST:
- The landed pure-aggregation pieces are the pattern to copy, not reinvent:
  `quests` (pre-seeded zero buckets per contract region, regions imported from
  the contract), `coverage` (independent plain-count oracle, unmapped records
  listed instead of dropped, missing-source readings reported), and
  `inventory-r1..r10` (per-collection source/at from `snapshot.sources`, with
  `missing-source` sentinels). Delta handling mirrors the reference
  `applyDelta` in `src/feed/apply.js` (seq-checked, copy-on-touch) and the
  rebuild-then-reuse-unchanged-rows shape used by landed stateful pieces.
  Fires come only from the contract's `firesFrom` ("a piece may show fires
  better, never find fewer", contract.js:97-98); size bases mirror
  `pieces/fires/fires.mjs:17` (RED 4, AMBER 1 at age 0).

DATA: (all read live in this checkout, 2026-12-16)
- Snapshot `world_lab/data/snapshot/world.json`, cut 2026-12-15T19:34:26Z
  (`at` field): 77 units, 239 jobs, 76 meters, 5 machines, 100 quests.
  Totals: units working 17 / waiting 56 / stopped 4; quests
  todo 67 / claimed 33 (open-rows cut: done/void 0 by construction);
  machines GREEN 3 / RED 2, all in R7; derived fires 24 (RED 3, AMBER 21).
- Contract `world_lab/src/feed/contract.js:13-30`: `REGIONS` R1..R10,
  `ALIVE`, `LEVELS`, `QUEST_STATUS`, `COLLECTIONS`; `firesFrom` at :102-119.
- Sources in the snapshot: units `agent table` @2026-12-15T19:31:27Z, meters
  `vitals` @2026-12-15T18:43:52Z, machines `machines feed`
  @2026-12-10T22:09:52Z, quests `board (open rows)` @snapshot time, jobs
  `job table` @"" (empty — jobs are not a scoreboard kind, so this hole is
  reported in CONTRACT ASK, not counted here).
- No `no-reader` concept exists in the tree (grep: no hits in snapshot,
  contract or pieces); this piece defines it (DECIDED below) from the brief.
- Library surface: Node >=22 builtins only (`node:test`, `node:assert`),
  packages exactly as pinned in `world_lab/package.json` (no new deps).

PLAN:
1. Tests first (RED): reconciliation oracle over the real snapshot, zero-with-
   source, missing-kind no-reader, unmapped/unknown vocabularies, delta
   affected-rows + no-change identity, purity/shuffle, bench JSON line.
2. `region-scoreboard.mjs`: `buildScoreboard(snapshot)` pure builder,
   `updateScoreboard(prev, nextSnapshot)` reusing unchanged row objects,
   `applyScoreboardDelta(prev, snapshotBefore, delta)` via the reference
   `applyDelta`, `sizeClassOf(level)`, `baseSizeOf(level)`,
   `renderText(scoreboard)`.
3. `bench.mjs`: independent-count guard before timing, one JSON line.
4. README measured numbers + GATES.md; full node + pytest suites green.

DONE-10/10: (measured 2026-12-16; see GATES.md for the evidence lines)
- [x] 10 regions exactly once; totals reconcile on real + synthetic inputs.
- [x] Zero cells show 0 with source named; missing kinds are no-reader nulls.
- [x] Delta touches only affected rows + totals; no-change delta is identity.
- [x] Pure: double build deep-equals, input unmutated, order-independent.
- [x] Bench prints the required one-line JSON with honest guard + ms.
- [x] Full `node --test` and `pytest -q` green; edits only in FILES.

## DECIDED

DECIDED: no-reader means the collection array itself is missing/non-array
(for the derived `fires` kind: any of meters/units/machines/quests missing).
A present array with a missing/empty source name still measures counts; its
source reads `missing-source` (the inventory panels' sentinel). A no-reader
kind cell is `null`, never 0, and is counted once per missing kind globally
(`noReader.count`, cells = count x 10 regions).

DECIDED: records in no contract region, and non-object array entries, are
counted in `unmapped` per kind instead of being dropped or thrown on, so
`sum(region totals) + unmapped == input array length` always (when the kind
is measured). Duplicate ids count per array entry (multiset), matching the
array-length reconciliation. Unknown `alive`/`status`/`level` values count in
an `unknown` bucket; a machine with no usable `state` counts under
`byState["(missing)"]`. Nothing is silently dropped. Fires are derived over
record entries only (`firesFrom` dereferences entries: a null throws, a
primitive mints a phantom undefined-region fire); excluded non-record
entries are counted in `unmapped` — for meters (not a displayed kind) that
is `unmapped.meters`, non-record entries only.

DECIDED: fire size class is the age-0 class from the fires piece's base size
(RED -> `large`, base 4; AMBER -> `small`, base 1; anything else `unknown`,
base 0). Age-dependent sizing is stateful (first-seen) and would break the
pure-function rule; `sizeAtAge0` exposes the age-0 total (33 on the snapshot).

DECIDED: machine fires keep the contract's hardcoded R7 region
(contract.js:112) — the scoreboard never re-derives a different fire set.

DECIDED: the fires kind's source has no read time of its own — `at` is the
`missing-source` sentinel and provenance is `derivedFrom` +
`derivedSources` (the four input collections' `{name, at}`). Snapshot `at`
sits only on the board's top-level `at`: every live delta advances it, and
putting it on rows would mark every row changed on every delta.

## API

Module `region-scoreboard.mjs` (ESM, named exports, no I/O):

- `buildScoreboard(snapshot)` -> `{at, regions, totals, unmapped, noReader, sources, input}`.
  `regions` holds exactly one row per contract region in contract order:
  `{id, key, name, units, quests, machines, fires, sources, noReader}` where
  a measured kind cell is its count object and a no-reader kind cell is
  `null`:
  - `units`: `{total, alive, working, waiting, stopped, unknown}`
    (alive = working + waiting; unknown `alive` values count in `unknown`)
  - `quests`: `{total, open, todo, claimed, blocked, done, void, unknown}`
    (open = todo + claimed + blocked; unknown statuses count in `unknown`)
  - `machines`: `{total, byState}` (states verbatim, sorted keys; a machine
    with no usable `state` counts under `"(missing)"`)
  - `fires`: `{total, RED, AMBER, unknown, bySizeClass: {large, small, unknown}, sizeAtAge0}`
  - `sources[kind]`: `{name, at, status}` with status `measured` or
    `no-reader`; fires adds `derivedFrom`/`derivedSources` (see DECIDED).
  `totals` sums the rows per kind (null when no-reader) plus `unmapped` and
  `noReader: {kinds, count, cells}`. `unmapped[kind]` counts records in no
  contract region (null when no-reader; plus `unmapped.meters` counting
  non-record meter entries excluded from fire derivation), so for every
  measured kind `sum(regions) + unmapped == input length`. `input` holds the raw lengths
  of all five collections plus the derived fires length (null when absent).
  Throws `TypeError` without a snapshot object; a partial snapshot object
  builds no-reader rows instead of throwing.
- `updateScoreboard(prev, nextSnapshot)` -> `{scoreboard, changedRegions, totalsChanged, snapshot}`:
  builds the next board reusing the previous row objects for unchanged
  regions; a fully equal snapshot returns `prev` itself.
- `applyScoreboardDelta(prev, snapshotBefore, delta)` -> same shape: runs
  the reference `applyDelta` first (refused deltas throw `DeltaError` and
  change nothing), then updates. A count-noop delta at the same `at`
  returns `prev` itself; at a later `at` it returns a board whose rows and
  totals are all reused and only `at` advanced. `snapshot` in the result
  always carries the advanced `seq`.
- `sizeClassOf(level)` -> `'large'` (RED) | `'small'` (AMBER) | `null`;
  `baseSizeOf(level)` -> 4 | 1 | 0 (age-0 bases, cf. `pieces/fires`).
- `renderText(scoreboard)` -> one line per region plus a `TOTAL` line
  (no-reader kinds read `kind=no-reader`); `''` for an absent board.
- `SCOREBOARD_KINDS`: frozen `['units', 'quests', 'machines', 'fires']`.

## Bench

`node pieces/region-scoreboard/bench.mjs` (from `world_lab/`) guards its
totals and every region row against plain counts over the snapshot (throws
instead of printing a lying rate), then times 200 builds. Measured
2026-12-16 on this runner (ms varies per run/machine):

```json
{"piece":"region-scoreboard","regions":10,"units":77,"quests":100,"fires":24,"machines":5,"units_by_alive":{"alive":73,"working":17,"waiting":56,"stopped":4,"unknown":0},"quests_by_stage":{"open":100,"todo":67,"claimed":33,"blocked":0,"done":0,"void":0,"unknown":0},"fires_by_level":{"RED":3,"AMBER":21,"unknown":0},"fires_by_size_class":{"large":3,"small":21,"unknown":0},"no_reader":0,"no_reader_cells":0,"no_reader_kinds":[],"unmapped":{"units":0,"quests":0,"machines":0,"fires":0,"meters":0},"at":"2026-12-15T19:34:26Z","reps":200,"ms":0.54,"snapshot":{"units":77,"jobs":239,"meters":76,"machines":5,"quests":100}}
```

## Tests

`world_lab/test/region-scoreboard.test.mjs` (24 tests, `node --test`):
reconciliation against independent plain-count oracles plus literal totals
for the 2026-12-15 cut; zero-with-source; missing-kind no-reader (machines
and meters deletions, empty snapshot); missing-source flagging; unmapped
and unknown-vocabulary accounting (including a `__proto__` machine state);
delta affected-rows (status change, region move, meter-created fire,
remove, jobs-only), no-change identity (same-`at` and later-`at`), refused
delta; purity (double build, unmutated input, shuffled input); `renderText`;
and the bench JSON line spawned as a subprocess. Run:
`cd world_lab && node --test test/region-scoreboard.test.mjs`.

## CONTRACT ASK

1. Machine fires are hardcoded to region R7 in `firesFrom`
   (`src/feed/contract.js:112`) regardless of the machine record's region,
   so a machine recorded outside R7 counts as unmapped in `machines` but
   burns in R7. Inherited as-is (DECIDED above); flagged here like the
   sibling pieces' standing asks.
2. The snapshot's `sources.jobs.at` is `""` (jobs feed names no read time).
   Jobs are not a scoreboard kind, so this piece neither counts nor hides
   it; a feed-level fix (or an explicit `at: null` convention) belongs to
   the contract.
3. "A stale source is a fire" (`contract.js:6`) is not computed by
   `firesFrom`; this scoreboard reports sources but derives no staleness
   fires. If the feed wants staleness fires, it needs a rule (threshold +
   region for a collection-level source) in the contract first.

## History

- Fix t_261216074232d7f7a6: `baseSizeOf(level)` now requires a primitive string level, so a non-string level that property-key coercion would turn into `'RED'`/`'AMBER'` (e.g. `['RED']`, `new String('RED')`) takes base 0 like every unknown level, and `sizeAtAge0` again equals large*4 + small*1.
