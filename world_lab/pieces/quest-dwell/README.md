# piece: quest-dwell — quest stage dwell histogram from the journal

STUDY-QUALITY 12-10 (stale info is poison). Sources dated; anything outside its window sits under History.

## What it does

Aggregates the landed replay journal's stage events (reusing the quest-card piece's
`stageHistoryFromDeltas` shape, never editing its folder) into a dwell-time distribution per stage:
a bucketed histogram with stated bucket edges, median and p90 per stage where samples exist, and
still-open (censored) dwells counted separately. Stage regressions (re-opened) start a new dwell
record and are counted. Pure aggregation over journal-shaped input: no I/O, no wall clock, no
state; frozen output; inputs never mutated.

## API

`world_lab/pieces/quest-dwell/quest-dwell.mjs`:

- `BUCKET_EDGES` — frozen `[1, 6, 24]` (hours).
- `BUCKET_LABELS` — frozen `['<1h', '1-6h', '6-24h', '>=24h']`.
- `NO_READER` — `'no-reader'`.
- `NO_READER_YET` — `'no reader yet'`.
- `questDwellHistogram(input, opts?)` (aliases: `questDwell`, `dwellHistogram`, `buildQuestDwell`,
  `questStageDwell`, `aggregateQuestDwell`, `computeQuestDwell`, `summarizeQuestDwell`, ...)
  -> frozen result. `input` is a contract delta array or an object carrying `deltas`/`journal`/`events`;
  `opts`: `{ baseSnapshot, at/readAt/readTime, baseAt, fromStatus, edges/buckets, labels }`.
  Result: `{ quests_read, completed_dwells, completed_dwells_per_stage, censored, undated,
  regressions, stages, bucket_edges, bucket_labels }`. Each stage: `{ count, values, buckets,
  median, p90, status, no_reader, ... }`. A stage with fewer than 2 samples reports `NO_READER`
  for median/p90.
- `bucketForDwell(hours, edges?)` -> `{ index, label, edges, labels }`.

## Fixed in this row (t_261217025129291085)

Fixed (row t_261217025129291085, 2026-12-17): `normalize()` now treats all bucket-edge and label alias spellings as one opts group over one input group, so any `opts` alias wins over any conflicting `input` alias instead of an input key of higher lookup order overriding a differently spelled opts key.

## STUDY note (FIRST-GO, five parts, written before the first code line of this row)

`tools/test_study_door.py` is absent in this checkout, as the previous note records; the operative checks are the row CHECK (`node --test` suite in `world_lab/`) and the regression test below.

- **ASKS:** Fix only the phone-review defect in `world_lab/pieces/quest-dwell/` + `world_lab/test/quest-dwell.test.mjs`: `opts` no longer reliably overrides object `input` for bucket edges/labels when the two use different accepted alias spellings, because `normalize()` merges input aliases per key into `o` and `edgesFrom()`/the labels line pick by fixed alias order. Reproduce with a RED node test, fix minimally, keep every other file/test unchanged, and state the fix in one line here.
- **BEST:** Resolve the whole opts edge-alias group and the whole input edge-alias group separately, coalescing opts first, and do the same for labels (the pattern used by `journal-export`). In `normalize()`, skip copying any input edge/label aliases when `opts` supplies at least one alias in that group.
- **DATA:** `edgesFrom` (`quest-dwell.mjs:40`) reads `edges ?? buckets ?? bucketEdges ?? bucket_edges ?? bucketEdgesHours`; labels (`:130-132`) read `labels` then `bucketLabels`. `normalize()` copies input aliases one key at a time at `:111-117`, so `input.bucketEdges` lands in `o.bucketEdges` while `opts.bucket_edges` stays in `o.bucket_edges`, and canonical-first lookup picks the input value. The existing test at `test/quest-dwell.test.mjs:129-135` covers only the same alias spelling.
- **PLAN:** (1) Add a regression test in `world_lab/test/quest-dwell.test.mjs` looping every pair of accepted edge alias spellings (and both label alias spellings) on `input` vs `opts`, asserting the opts value wins, including the quoted `input.bucketEdges` + `opts.bucket_edges` case. Run it RED. (2) Guard the input alias copy in `normalize()` by opts-group presence for edges and labels. (3) Run the piece test and full `node --test "test/*.test.mjs"` suite green.
- **DONE-10/10:** (1) regression test fails on the old line and passes on the fix; (2) all other tests in the full suite stay green; (3) only `world_lab/pieces/quest-dwell/` and `world_lab/test/quest-dwell.test.mjs` changed; (4) this README states the fix in one line.

## Fixed in this row (t_2612170011348d5fcb)

Fixed (row t_2612170011348d5fcb, 2026-12-17): the object-input path of `normalize()` now copies `bucketEdges`, `bucket_edges`, `bucketEdgesHours` and `bucketLabels` from the input object into the options it builds, so those aliases are honored the same way when passed inside `input` as when passed via `opts`.

## STUDY note (FIRST-GO, five parts, written before the first code line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured in this checkout
2026-12-17 that file is absent, the same absence sibling rows record. The operative checks are the
row CHECK, the full `node --test` suite, `python3 -m pytest -q` and the regression test below.

- **ASKS:** Fix only the phone-review defect in `world_lab/pieces/quest-dwell/` + `world_lab/test/quest-dwell.test.mjs`: edge/label alias keys passed inside the `input` object (`bucketEdges`, `bucket_edges`, `bucketEdgesHours`, `bucketLabels`) are silently ignored while the same keys in `opts` are honored. Reproduce with a RED node test, fix minimally, keep every other file/test unchanged, and state the fix in one line here.
- **BEST:** Extend the existing `normalize()` input-object copy block (lines 111-113) to copy the missing aliases with the same `o.key = o.key ?? input.key` precedence pattern already used for `edges`, `buckets` and `labels`; no new module, no rewrite of `edgesFrom` or the labels line.
- **DATA:** `edgesFrom` (line 40) reads `edges`, `buckets`, `bucketEdges`, `bucket_edges`, `bucketEdgesHours`; the labels line (126-128) reads `labels` and `bucketLabels`. `normalize` copies only `edges`, `buckets`, `labels` from the input object, so the four named aliases are lost from `input` but survive the `{ ...opts }` clone.
- **PLAN:** (1) Add a regression test in `world_lab/test/quest-dwell.test.mjs` passing each edge alias plus `bucketLabels` inside the input object, asserting custom edges/labels and bucket counts, and asserting the existing `opts` path still works. Run it RED on the current piece. (2) Add the four input-alias copy lines in `normalize()`. (3) Run the piece test and the full `node --test "test/*.test.mjs"` suite green.
- **DONE-10/10:** (1) regression test fails before the fix on the old line and passes after; (2) all other tests in the full suite stay green; (3) only `world_lab/pieces/quest-dwell/` and `world_lab/test/quest-dwell.test.mjs` changed; (4) this README states the fix in one line.

## Bench (measured 2026-12-16)

Run: `node pieces/quest-dwell/bench.mjs` (from world_lab/) prints one JSON line:

{"piece":"quest-dwell","quests_read":100,"events":10000,"completed_dwells":10000,
 "completed_dwells_per_stage":{"todo":3400,"claimed":3300,"blocked":0,"done":3300,"void":0},
 "censored":100,"regressions":3300,"ms":~180}

Building the histogram over a 10,000-event journal takes ~180 ms in these runs.

## Tests

`world_lab/test/quest-dwell.test.mjs` (node --test): bucket sums and boundaries both sides,
median/p90 hand-computed values, no-reader for <2 samples, censored exclusion, regression count,
bench single JSON line.
