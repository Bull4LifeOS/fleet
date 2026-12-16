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
