# piece: coverage — inventory-r10 (HQ) plus one coverage report over r1..r10

Every system, agent, job, meter and open row of the world in one report: the HQ region's
inventory panel (R10, engine itself) and a join of the ten inventory panels r1..r10 that
counts, per region, the readings present against the records expected, lists the units no
region maps, and totals a single gap count in which each gap is counted once. Pure data
plus plain-text rendering, no DOM, no renderer, no loop — at rest this piece draws nothing,
so a Suite port is a copy.

**Fixed (row t_261216081229e9207d):** the multiset match no longer strips a collection prefix
off a reading name when the owning panel names readings with the record id verbatim, so a
bare id that merely looks prefixed (a unit `unit:5` beside a unit `5`, both in the region and
both emitted) is matched whole instead of being reported as one missing plus one extra.

## STUDY note (FIRST-GO, five parts, written before the first code line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured in this
checkout on 2026-12-16: that path does not exist (`tools/` holds only
`study_freshness_check.py`), the same absence the fires and inventory-r9 pieces record
(`pieces/fires/README.md:7-11`, `pieces/inventory-r9/README.md:9-13`). Per that precedent
the note ships inside the deliverable (this file) and the operative checks are the row
CHECK, the full `node --test` suite and `python3 -m pytest -q`; no claim is made that the
named door test passes.

- **ASKS:** Build `world_lab/pieces/coverage/` and `world_lab/test/coverage.test.mjs`
  (nothing else): (1) `inventory-r10` — the HQ region's readings (engine itself: focus,
  open asks count, corrections by kind) from the snapshot, like r1..r9; (2) `coverage` —
  joins inventory-r1..r10 into one report: per region readings present / missing, units
  mapped / unmapped, a single gap count. Done when: tests cover the r10 readings, the join
  counting each gap once, and unmapped units listed; the bench prints one JSON line with
  the gap count on the real snapshot; this README carries API, the measured bench numbers
  and any CONTRACT ASK; GATES.md maps each rule to the test that proves it.
- **BEST:** Reuse the nine sibling panels exactly as they are — never redo them, never
  edit them: call each piece's `panelData(snapshot, ownRegionId)` once for its own region
  (moves and readings provenance are per-owner; calling one generic piece for all ten
  regions would lose the other owners' move tables and count the same record repeatedly).
  The ten region ids, the five collections and `firesFrom` come from
  `src/feed/contract.js` (`COLLECTIONS` line 30, R10 HQ at line 23, `firesFrom` lines
  102-119). The panel shape `{region, readings, fires, moves}` with one
  `{name, value, source, at}` reading per record is the sibling contract (the
  `region` field's type and the reading-name prefixes vary per piece — the DATA
  bullet below lists the divergences the join normalises).
- **DATA:** Measured 2026-12-16 from the real snapshot (`data/snapshot/world.json`, cut
  2026-12-15T19:34:26Z, at HEAD 08ca410): 497 records (77 units, 239 jobs, 76 meters,
  5 machines, 100 quests), all with a valid contract region, so units mapped 77/77 and
  unmapped 0. R10 holds 7: 1 unit (`engine`, alive working), 3 jobs (`superleader`,
  `sl_measures` enabled; `memory_lint_feed` disabled), 3 meters (`memory_use` 71 AMBER,
  `memory_health` 308 AMBER, `retro_age` 1.7 GREEN), 0 machines, 0 quests; R10 fires 2
  (the two AMBER meters). Sources are per collection; jobs names `job table` with an
  empty read time, so every jobs reading carries no read time in every sibling panel.
  Three HQ items the brief names have no snapshot field of their own: focus (closest real
  field is the engine unit's `row_now` text as cut), open asks (derivable: snapshot quests
  are the open rows, so the count is the quests whose region is R10 — 0 as cut), and
  corrections by kind (no corrections collection exists in the contract, whose five
  collections `apply.js` also whitelists — CONTRACT ASK below, never invented). Sibling
  divergences the join must normalise (measured by reading r1..r9): `region` is a string
  in some panels and an object in others; reading names are bare ids, `<collection>/<id>`
  (r4), `<singular>:<id>` (r5) or `<collection>:<id>` (r7); values differ per piece
  (r4 composites, r9 model names) so the join compares counts and ids, never values;
  empty read times appear as `''`, `null` or `'missing-source'` depending on the piece.
- **PLAN:** TDD, tests first, each watched red. (1) `inventory-r10.mjs`:
  `panelData(snapshot, regionId = 'R10')` generic over the ten regions like its siblings
  (bare-name readings, raw headline values, named sources keep their `at` verbatim,
  unnamed flagged `missing-source`/`null`, fires = `firesFrom` filtered, moves `[]`
  DECIDED below) plus `renderText(panel)` and `hqData(snapshot)` returning
  `{focus, openAsks, correctionsByKind}` honestly from the snapshot fields above.
  (2) `coverage.mjs`: `coverageData(snapshot)` calls each owning panel once, independently
  derives the expected records per region from the snapshot, matches readings to records
  as multisets on normalised ids, and reports per-region present/expected/missing/extra,
  units mapped/unmapped (listed), missing-source reading counts, fires, moves, the HQ
  summary, and one `gapCount` whose categories are disjoint by construction (unmapped
  records, missing readings, extra readings — each counted once; provenance holes and the
  absent corrections collection are reported, not counted as entity gaps, DECIDED below).
  Plus `renderText(report)`. (3) `bench.mjs`: guard present == expected against the real
  snapshot before timing, time the full join, print one JSON line with the gap count.
  (4) This README's measured numbers, GATES.md, full suite, commit scoped to FILES.
- **DONE-10/10:** (1) r10 readings: all 7 R10 entities listed, none foreign, counts
  cross-checked — gate G1. (2) r10 source/at incl. the missing-source flag, never
  invented — gate G2. (3) r10 fires exactly `firesFrom` filtered; moves strings only —
  gate G3. (4) `hqData` focus/open-asks/corrections honest (null, never invented) —
  gate G4. (5) coverage join per-region present/expected/missing over r1..r10 — gate G5.
  (6) each gap counted once; unmapped units listed and counted once — gates G6/G7.
  (7) bench one JSON line with the gap count on the real snapshot — gate G8. (8) full
  `node --test` suite and `python3 -m pytest -q` pass, no edit outside FILES — gates
  G9/G10. (9) STUDY note and README sections with measured numbers — gates G11/G12.
  (10) independent checker + reviewer re-read of the diff against the brief before done.

DECIDED (gap definition): a gap is an entity of the snapshot the world does not show —
a record no region maps (invalid/missing region, or malformed), a valid-region record
its owning panel did not emit, or a panel reading matching no record. The three
categories are disjoint (a record is in exactly one), so the total counts each gap
once by construction. A reading whose collection source is incomplete is present in
the world with a visible hole; it is counted in `missingSourceReadings` (239 on the
real snapshot: every jobs reading, one collection-level hole), not as an entity gap.

DECIDED (hq corrections): no corrections collection exists in the contract or the
snapshot, so `hqData` returns `correctionsByKind: null` (absent, distinct from an
empty map claiming zero known corrections). Engine supplies the feed row or the
contract gains a collection — CONTRACT ASK 1.

DECIDED (r10 moves): `[]`, like r7/r9 — the plan section 2 move list is not in this
repo, so no names are invented here (CONTRACT ASK 2).

## STUDY note (FIRST-GO, five parts, written before the first code line of the fix row t_261216081229e9207d)

The kit preamble names `tools/test_study_door.py` as this note's check; measured in this
checkout on 2026-12-16: that path does not exist (`tools/` holds only
`study_freshness_check.py`), the same absence the original row's note above and the
fires and inventory-r9 pieces record. Per that precedent the note ships inside the
deliverable (this file) and the operative checks are the row CHECK, the full
`node --test` suite and `python3 -m pytest -q`; no claim is made that the named door
test passes.

- **ASKS:** Fix only the defect a phone seat named on the coverage piece's whole diff,
  checked because its QUOTE is a real line of it: "Hint-first matching steals a bare
  prefixed-looking id when its stripped id exists in the hinted collection: R10 units
  `['unit:5','5']`, both present and emitted, are reported as one missing plus one extra"
  (QUOTE: `if (collectionHint) idx = unmatched.findIndex((e) => e.id === rid &&
  e.collection === collectionHint);`, `coverage.mjs`). Reproduce it with a node test in
  `world_lab/test/coverage.test.mjs`, make it green, keep every other test green, and
  say in one line in this README what was fixed. Nothing else changes.
- **BEST:** The existing three-step cascade (hint, then full name, then stripped id)
  is the shape to keep — it is what lets a prefixed reading (r4 `<collection>/`, r5
  `<singular>:`, r7 `<collection>:`) name its own collection when an id repeats across
  collections. The one thing to correct is *when* the first step may fire: only for a
  panel that really prefixes, because the seven bare-name panels (r1,r2,r3,r6,r8,r9 and
  the r10 shipped here) emit the record id verbatim, so a bare id that merely looks
  prefixed must never be stripped. Ownership is already known per region — `OWNERS`
  (`coverage.mjs:50-53`) names the panel that emits each region's readings — so the fix
  carries that one naming fact beside it rather than re-deriving any rule.
- **DATA:** Read off the diff and the panels at HEAD: `parseReadingName` always strips
  any known prefix (`coverage.mjs:73-81`, `PREFIXES` `:59-63`), and the matcher tries
  the hint first (`:191`). Reading `'unit:5'` parses to `{id:'5', collectionHint:'units'}`
  and matches the *unit `5`* record; the bare reading `'5'` then matches nothing and the
  *unit `unit:5`* record stays unmatched — one missing plus one extra, exactly the named
  defect. Which panel emits bare names was read per region from its own module: r1
  `panel.js:89`, r2 `panel.js:77`, r3 `panel.mjs:81`, r6 `panel.mjs:68`, r8 `panel.js:86`,
  r9 `inventory-r9.mjs:99`, the r10 in this piece `inventory-r10.mjs:112` all push
  `name: rec.id`; only r4 `panel.mjs:102` (`${coll}/${rec.id}`), r5 `panel.mjs:104`
  (`${SINGULAR[coll]}:${rec.id}`) and r7 `inventory.mjs:77` (`${coll}:${rec.id}`) prefix.
  The real snapshot has no colon or slash in any id (`data/snapshot/world.json`), so the
  live bench gap count is unaffected either way.
- **PLAN:** TDD, the test first, watched red. (1) Add a node test in
  `world_lab/test/coverage.test.mjs` that puts units `['unit:5','5']` in R10 and asserts
  the join reports no missing and no extra reading for that region (it fails on the old
  line: one missing, one extra). (2) Add one test that puts the same two ids in every
  region R1..R10, so a prefixed panel's hint still resolves and a bare panel's id still
  matches whole — it fails on the old line only where a panel prefixes. (3) Fix
  `coverage.mjs`: record per region whether its owning panel prefixes a name, and let
  `parseReadingName` return the name verbatim for a bare-name panel. (4) Update the two
  comments that describe the order, add the gate to GATES.md, keep the bench guard
  unchanged, run the row CHECK and the full suites.
- **DONE-10/10:** (1) the R10 defect reproduces red then goes green — gate G16. (2) all
  ten regions pair `['unit:5','5']` with zero missing and zero extra — gate G17. (3) a
  prefixed reading still names its own collection, never stealing a same-named record —
  gate G17 (same test, other regions). (4) no other test in `world_lab/test/` moves —
  gates G18/G10. (5) the bench still prints one JSON line with gap count 0 on the real
  snapshot — gate G18. (6) the piece README carries the one-line fix statement and this
  note — gate G19. (7) the edit touches only `coverage.mjs`, the README, GATES.md and
  `test/coverage.test.mjs` — gate G20. (8) `python3 -m pytest -q` green — gate G10.
  (9) the tests were watched red before the fix (TDD) — evidence quoted on the row.
  (10) independent checker + reviewer re-read of the diff against the brief before done.

DECIDED (name forms): a reading's name is either the record id verbatim (seven of the
ten owning panels) or a known collection prefix plus the id (r4, r5, r7). The join
therefore asks its owner which form it emits instead of guessing from the name's
appearance: guessing is exactly the defect, because a bare id and a prefixed name look
the same. The per-region form is the same per-region knowledge `OWNERS` already
carries, restated next to the panel it describes.

## API

`world_lab/pieces/coverage/inventory-r10.mjs`:

- `panelData(snapshot, regionId = 'R10')` -> `{region, readings, fires, moves}`:
  - `region`: a copy of the region object `{id, key, name}` from the snapshot's own
    `regions` list, else the contract's `REGIONS`. Unknown id throws `RangeError`;
    a missing/non-object snapshot throws `TypeError`.
  - `readings`: one `{name, value, source, at}` per unit/job/meter/machine/quest of
    the region, in contract collection order then snapshot order. `name` is the record
    id; `value` is the record's headline field as cut (unit `alive`, job `enabled`,
    meter `value`, machine `state`, quest `status`; missing reads `null`).
    `source`/`at` come from `snapshot.sources[collection]`: a named source keeps its
    name and `at` verbatim (the real jobs feed's empty `at` stays `''`); a collection
    naming no source yields `{source: 'missing-source', at: null}` — never invented.
  - `fires`: exactly `firesFrom(snapshot)` filtered to the region.
  - `moves`: `[]` (DECIDED above; strings-only data, nothing executed anywhere here).
  The snapshot is never mutated; missing collections read as empty.
- `hqData(snapshot)` -> `{focus, openAsks, correctionsByKind}`: `focus` is the engine
  unit's `row_now` text as cut (or `null` when no unit id `engine` is present);
  `openAsks` counts quests (the snapshot's open rows) whose region is R10;
  `correctionsByKind` is `null` (no such collection in the contract — CONTRACT ASK 1).
- `renderText(panel)` -> one `"<name> = <value> [<source> @ <at>]"` line per reading,
  joined with `\n`, no trailing newline; an empty/absent readings list renders `''`.

`world_lab/pieces/coverage/coverage.mjs`:

- `coverageData(snapshot)` -> one report:
  - `regions`: one entry per contract region R1..R10, in contract order:
    `{id, region, expected, present, counts, missing, extra, fires, moves,
    unitsMapped, missingSourceReadings}` — `expected`/`counts` are derived directly
    from the snapshot's records (all records, malformed ones aside), `present` is the
    owning panel's reading count, `missing`/`extra` list the records/readings the
    multiset match on normalised ids could not pair (`{collection, id}` for missing,
    `{name}` for extra), `fires`/`moves` are the owning panel's counts, and
    `unitsMapped` counts the region's units (every unit of a valid region is mapped).
  - how a reading is matched to a record: in the name form its owning panel writes.
    `OWNERS` (`coverage.mjs:57-73`) records, per region, whether that panel puts a
    collection prefix before the record id (r4 `<collection>/`, r5 `<singular>:`,
    r7 `<collection>:`) or names the reading with the record id verbatim (r1,r2,r3,r6,
    r8,r9 and the r10 here). A prefixing panel's reading matches by the prefix's
    collection first, then the whole name, then the stripped id; a verbatim panel's
    reading matches by its whole name and is never stripped. Stripping is not decided
    from the name's appearance, because a bare id and a prefixed name look the same —
    which is the defect the fix row removed (a unit `unit:5` beside a unit `5`).
  - `unmappedUnits`: `[{id, region}]` for every unit whose region is no contract
    region (or malformed) — listed, never dropped.
  - `unmappedRecords`: `[{collection, id, region}]` for every such record of any
    collection, each exactly once (the unmapped units are its `units` subset).
  - `totals`: `{records, recordsMapped, readingsPresent, readingsMissing,
    readingsExtra, units, unitsMapped, unitsUnmapped, fires, moves,
    missingSourceReadings}` over the whole snapshot.
  - `hq`: the `hqData(snapshot)` summary (see above).
  - `gaps`: the disjoint gap entries (`{kind, collection, id, region}` /
    `{kind: 'extra-reading', region, name}`) and `gapCount` = `gaps.length`.
  A missing/non-object snapshot throws `TypeError`. The snapshot is never mutated.
- `renderText(report)` -> one line per region
  (`R1 present=.. expected=.. missing=.. extra=.. fires=.. moves=.. units_mapped=.. missing_source=..`),
  then a `TOTAL` line (including `gaps=..` and the `unmapped_units` id list) and an
  `HQ` line (`focus`, `open_asks`, `corrections=missing`), joined with `\n`.
  An absent report renders `''`.

Both modules are pure (no I/O, no DOM, no timers, no requestAnimationFrame, nothing
executed), so at rest the piece draws nothing and a Suite port is a copy.

## Bench (measured 2026-12-16, run in world_lab/ with `node pieces/coverage/bench.mjs`, node v22.23.5)

```
{"piece":"coverage","regions":10,"readings_present":497,"readings_expected":497,"records":497,"gap_count":0,"unmapped_units":0,"missing_source_readings":239,"fires":24,"hq_open_asks":0,"reps":200,"ms_per_report":1.749}
```

At the snapshot size (77 units, 239 jobs, 76 meters, 5 machines, 100 quests): all 497
records are present in exactly one region panel, so the gap count on the real snapshot
is **0** — every system, agent, job, meter and open row is in the world. The 239
`missing_source_readings` are the jobs readings whose collection names no read time
(CONTRACT ASK 3), reported separately from entity gaps. Building the full ten-panel
join takes roughly 1–2.5 ms per report (0.966–2.531 ms across runs on this machine);
each of the ten owning panels scans the snapshot and derives its fires, which is the
join's whole cost. The bench guard refuses to print unless the record and present
counts match the snapshot-derived totals (and the gap count equals its disjoint
parts), checked before timing, so the rate cannot describe a shrunken join. At rest the piece
schedules nothing: no timers, no animation-frame loop and no loop of any kind (the
only occurrence of the scheduling vocabulary in the two modules is the header
comment's own negation).

## Tests

`world_lab/test/coverage.test.mjs` (node --test): the r10 readings cross-checked
against the real snapshot, source/at and the missing-source flag, fires exactly the
filtered `firesFrom` set, moves strings only, `hqData` (focus proxy, open-asks count,
corrections absent-as-null, synthetic cases), renderText shapes, unknown-region and
missing-snapshot refusals, purity — and the coverage join: per-region
present/expected/missing over the real snapshot (497 records, every region exact),
each gap counted once on a synthetic snapshot with unmapped records, unmapped units
listed, missing-source readings reported but not counted as entity gaps, fires/moves
totals, renderText lines, purity — and (fix row t_261216081229e9207d) the matching a
reading name really gets: R10 units `['unit:5','5']` both present and both emitted are
neither missing nor extra, the same two ids in every region R1..R10 pair in all ten
(a prefixing panel still strips, a verbatim panel does not), and a prefixed reading
still names its own collection beside a repeated id (`unit:5` and `meter:5`).

## CONTRACT ASK

1. **A corrections feed for HQ.** `hqData`'s corrections-by-kind cannot be derived:
   the contract fixes five collections (`src/feed/contract.js:30`) and the delta
   applier refuses any other (`src/feed/apply.js`). Engine: cut a corrections source
   (per-kind counts with source/at, like the five collections) into the snapshot, or
   add the collection to the contract; `hqData` then reads it instead of `null`.
   Likewise a real `focus` field for the engine unit would replace the `row_now`
   proxy (the cut truncates that text).
2. **The per-region move lists (plan section 2).** No move list exists in this repo
   (the plan lives on the hub, `src/feed/contract.js:2`), so r10 returns `moves: []`
   rather than invented names, and the coverage `moves` total sums only what the
   owning pieces name. Engine: carry a `MOVES` map in the contract keyed by region id.
3. **`snapshot.sources.jobs.at` is empty.** Every jobs reading in every panel carries
   no read time (239 of 497 readings): the coverage report counts them as
   `missingSourceReadings`. If the cut stamps the jobs read time, the count clears.
4. **`firesFrom` hardcodes a machine fire's region to R7** (`src/feed/contract.js:112`),
   already asked by sibling pieces; coverage inherits it through the panels unchanged.
