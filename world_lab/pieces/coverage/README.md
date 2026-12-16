# piece: coverage — inventory-r10 (HQ) plus one coverage report over r1..r10

Every system, agent, job, meter and open row of the world in one report: the HQ region's
inventory panel (R10, engine itself) and a join of the ten inventory panels r1..r10 that
counts, per region, the readings present against the records expected, lists the units no
region maps, and totals a single gap count in which each gap is counted once. Pure data
plus plain-text rendering, no DOM, no renderer, no loop — at rest this piece draws nothing,
so a Suite port is a copy.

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
totals, renderText lines, purity.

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
