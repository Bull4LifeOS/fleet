# piece: snapshot-index — timeline index over journal exports

STUDY-QUALITY 12-10 (stale info is poison). Sources dated; anything outside its window sits under History.

## STUDY note (FIRST-GO, five parts, written before the first code line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured in this checkout on 2026-12-16: `ls tools/` holds only `study_freshness_check.py` (no hit for `test_study_door.py`), the same absence the landed siblings record (`pieces/snapshot-diff/README.md:7-12`, `pieces/journal-export/README.md:7-11`, `pieces/world-summary/README.md:41-48`). Per that precedent the note ships inside the deliverable (this file) and the operative checks are the row CHECK (`cd world_lab && npm ci --ignore-scripts && node --test "test/*.test.mjs" && node pieces/snapshot-index/bench.mjs`), the full `node --test` suite and `python3 -m pytest -q`; no claim is made that the named door test passes.

- **ASKS:** Build the snapshot timeline index (G-45) whole in `world_lab/pieces/snapshot-index/` + `world_lab/test/snapshot-index.test.mjs`: an index over exported journal reads in the landed journal-export piece's NDJSON shape (one delta line per read, `{schema, at, seq, ops}` from `src/feed/contract.js:47`). Per retained read the index carries seq range, time range, counts (units/quests/fires) and a one-line digest; it is searchable by time range and kind; trimmed-away ranges report as gaps with the oldest-retained seq, and a query into a gap returns the gap verdict, never a nearest-read guess. An export line failing the contract check (`validateDelta` from `pieces/journal-export/journal-export.mjs`, imported, never edited) is counted with its seq named and absent from the index. Per-read counts reconcile with the export lines they came from, asserted in tests. `node pieces/snapshot-index/bench.mjs` (run in `world_lab/`) prints one JSON line `{"piece":"snapshot-index", ...}` with reads indexed, lines read, invalid lines and ms to index a 10,000-line export. Pure library: no I/O of its own (the bench reads the snapshot), no timers; a Suite port is a copy. No edit outside FILES (`world_lab/pieces/snapshot-index/`, `world_lab/test/snapshot-index.test.mjs`); `src/feed/` and `data/` untouched (a contract gap goes under CONTRACT ASK below).
- **BEST:** Reuse, never rebuild (K12, searched 2026-12-16 by `index`/`timeline`/`gap`/`seq range`/`search`): `pieces/journal-export/` already normalizes any journal form (deltas, lines, NDJSON text, `{deltas, baseSeq?, trimmed?}`), dedupes by seq (first wins), sorts ascending, trims at a base seq, lists missing seqs as gaps and reports every invalid line with its seq and index (`normalizeJournal`, `journal-export.mjs:257-402`, exposed through `parseJournal`); `validateDelta` (`:167-207`) is the contract check for one line. This piece imports both (never edits them) and adds the index layer: one entry per retained read, seq/time ranges, op-based counts, digest, kind/collections search, gap verdicts, and the trimmed gap naming the oldest-retained seq. `snapshot-diff` (`snapshotDiff`), `diff-trend` (trend over snapshots) and `world-summary` (one summary line per read) were checked — none builds a searchable timeline index with gap verdicts over a journal export, so this piece is new. No new package: `world_lab/package.json` (type module, node >=22) suffices.
- **DATA:** Real snapshot (`data/snapshot/world.json`, cut 2026-12-15T19:34:26Z, read 2026-12-16): 77 units, 239 jobs, 76 meters, 5 machines, 100 quests (497 records). Delta shape `{schema, at, seq, ops}` (`contract.js:47`); `seq` must continue strictly (`apply.js:12-15`), so a missing seq is a gap, never interpolated. Environment measured 2026-12-16: node v22.23.5, npm 10.9.9, `npm ci --ignore-scripts` exit 0.
- **PLAN:** TDD, one rule at a time, each test watched red first. (1) `buildIndex(journal, options?)` over the journal-export forms: valid deltas become index entries `{seq, seqRange, at, atMs, timeRange, kind, collections, counts, digest}` in seq order; invalid lines counted with seq named, absent; duplicates (later per seq) invalid and named; baseSeq trims (`<= baseSeq` excluded, `trimmed_skipped` counted, `trimmed: true`); gaps = missing seqs plus the trimmed gap `{kind:'trimmed', seqRange:[1,baseSeq], oldestRetainedSeq}`. (2) `queryReads(index, {fromSeq,toSeq,fromTime,toTime,kind,collections?})` — time inclusive both sides (boundaries tested both ways), kind in `upsert|remove|mixed|empty`, collections = read touches every named collection; overlapping seq-window gaps returned as gap verdicts. (3) `readAt(index, {seq|time})` — exact seq: read, gap verdict (trimmed/missing/outside-index, never a nearest read), exact time: read or none. (4) counts reconcile: each read's `counts` equals an independent recount of the ops in its source line. (5) Bench: 10,000 planted one-record deltas, time `buildIndex`, guards exact counts, one JSON line. (6) This README's measured numbers, GATES.md, full suites, commit scoped to FILES.
- **DONE-10/10:** (1) planted export indexes exactly its retained ranges, seq ascending — gate G1. (2) time-range query returns exactly the overlapping reads, inclusive boundaries both sides — gate G2. (3) invalid lines counted with seqs named and absent from the index — gate G3. (4) trimmed range reports as a gap with oldest-retained seq; query into a gap returns the gap verdict — gate G4. (5) per-read counts reconcile with their export lines — gate G5. (6) kind/collections search exact — gate G6. (7) empty journal exports empty with zeros, never throws — gate G7. (8) bench one JSON line with reads indexed, lines read, invalid lines, ms for 10,000 lines — gate G8. (9) full node suite + pytest green, no edit outside FILES — gates G9/G10. (10) STUDY note shipped with all five parts before the first code line — gate G11. (11) independent checker + reviewer re-read of the diff against the brief before done — gate G12. DECIDEDs (no owner message names them; the brief's words decide): read = one exported delta line; seq range/time range are the read's own `[seq, seq]` / `[atMs, atMs]`; counts count the read's ops — `units` ops on `units`, `quests` ops on `quests`, `fires` ops on the fire-determining collections (`units`, `meters`, `machines`, `quests`, fire-relevant changes in this read, never derived state fires); kind is the op mix (`upsert`/`remove`/`mixed`/`empty`); digest is one ASCII line `seq N @ <at> | <kind> | units U, quests Q, fires F`, no free text; gaps are never interpolated and never guess a nearest read.

## STUDY note (FIRST-GO, five parts, fix row t_26121700410819b3e7)

- **ASKS:** Fix the dead invalid-entry reason guard at `world_lab/test/snapshot-index.test.mjs:131`: `badShape` is planted without a `schema` field, so `typeof badShape.schema === 'string'` is always false and the assertion that invalid-entry reasons never echo a schema value never runs; a reason echoing the real schema value from `badSeq` would pass unchecked. Reproduce with a test red on the old line, fix it, keep every other test green, and say in one line in this README what was fixed.
- **BEST:** Reuse the existing test file and piece; no new module or tool (searched `tools/` by `study`: only `study_freshness_check.py`, no `test_study_door.py`). `validateDelta` in `pieces/journal-export/journal-export.mjs:165-207` returns category reasons (`bad schema`, `bad ops`, ...) and never echoes values; `snapshot-index.mjs` imports it unchanged. The guard belongs in the test: it must check a real schema string, never a missing field.
- **DATA:** `badSeq` carries `schema: SCHEMA` (`b4l-world/1`, `src/feed/contract.js:10`); `badShape` lacks `schema` (seq 4 missing-schema case); the planted NDJSON invalid entries carry only category reasons. Node v22.23.5, npm 10.9.9.
- **PLAN:** TDD: (1) add a guard helper that requires a real non-empty string schema and asserts no invalid reason includes it, plus a test that the guard throws on an echoing reason and on an undefined schema (RED before the helper exists); (2) replace the dead inline `badShape.schema` condition with the helper called on the real `badSeq.schema`; (3) run `cd world_lab && node --test "test/*.test.mjs"` and `python3 -m pytest -q`; (4) add the one-line fix note, commit scoped to the piece dir and this test file.
- **DONE-10/10:** (1) guard runs against the real schema value from `badSeq` and fails on an echoed schema; (2) new test fails on the old line and passes on the fix; (3) every other test stays green; (4) README states the fix in one line.

## What it does

The index turns a journal export (the NDJSON the journal-export piece writes, one contract-checked delta per line) into a searchable timeline: one entry per retained read with its seq range, time range, per-read counts (units/quests/fires) and a one-line digest. It can be queried by time range (inclusive on both sides) and by kind, and it names every gap — trimmed-away ranges (with the oldest-retained seq) and missing seqs — instead of skipping them silently or guessing a nearest read. Invalid lines are counted, named by seq, and never indexed. Pure data in, pure data out: no I/O, no timers, input never mutated.

## DECIDED

- A retained read is one valid, non-trimmed export line; its seq range and time range are `[seq, seq]` and `[atMs, atMs]`.
- `counts.units` = ops on `units` in the read; `counts.quests` = ops on `quests`; `counts.fires` = ops on `units|meters|machines|quests` (the collections whose values determine fires — fire-relevant changes in this read, never derived fires, which need full state).
- `kind` = `upsert` (all ops upsert), `remove` (all remove), `mixed` (both), `empty` (no ops).
- Digest = `seq <seq> @ <at> | <kind> | units <u>, quests <q>, fires <f>` — one line, counts and keywords only, no record text.
- Duplicate seq keeps the first entry; later duplicates are invalid, named by that seq, absent from the index.
- A base seq trims everything at or below it: excluded, counted as `trimmed_skipped`, reported as `trimmed: true` plus a gap `{kind:'trimmed', seqRange:[1,baseSeq], oldestRetainedSeq:<first retained seq>}`.
- Missing seqs between retained reads are gaps `{kind:'missing', seq:<n>}`; gaps are never interpolated.
- Time-range queries are inclusive on both boundaries; a query into a gap returns `{verdict:'gap', gap}` and never the nearest read.
- All times are epoch ms; `at` is kept as the original ISO string.

## API

`world_lab/pieces/snapshot-index/snapshot-index.mjs` (pure ESM, no I/O):

```js
import { buildIndex, queryReads, readAt } from './snapshot-index.mjs';
```

- `buildIndex(journal, options?)` -> `Index`
  - `journal`: deltas (`Delta[]`), JSON-line strings (`string[]`), NDJSON text (blank lines ignored), or a journal object `{deltas, baseSeq?, oldestSeq?, trimmed?}` — the same forms the journal-export piece parses (`parseJournal`). Null/undefined read as an empty journal.
  - `options`: `{ baseSeq?: number, trimmed?: boolean }` as in `parseJournal`.
  - Returns `{ piece, reads, linesRead, invalid, invalidEntries, trimmed, trimmedSkipped, base_seq, from_seq, to_seq, gaps, gapCount, gapsCapped }`.
  - `reads[i] = { seq, seqRange: [seq, seq], at, atMs, timeRange: [atMs, atMs], kind, collections, counts: {units, quests, fires}, digest }` in seq order.
  - `gaps` = `{kind:'missing', seq}` for each missing retained seq plus `{kind:'trimmed', seqRange:[1,baseSeq], oldestRetainedSeq}` when a base seq folded the head; sorted by start seq.
  - `linesRead = exported + invalid + trimmedSkipped` — every raw line accounted for.
  - The input is never mutated; invalid lines are never in `reads`.

- `queryReads(index, options?)` -> `{ reads, gaps, total }`
  - `options`: `{ fromSeq?, toSeq?, fromTime?, toTime?, kind?, collections? }`. Times are ISO strings or epoch ms (unparseable throws `TypeError`); time match is inclusive on both boundaries (`fromTime <= atMs <= toTime`); `kind` is one of `upsert|remove|mixed|empty`; `collections` requires the read to touch every named collection.
  - `gaps` = index gaps whose seq range overlaps `[fromSeq, toSeq]` (only when a seq window is given — a missing seq carries no time, so it cannot be placed in a time window); each as `{verdict:'gap', gap}`.

- `readAt(index, {seq?|time?})` -> `{verdict:'gap', gap} | {verdict:'read', read} | {verdict:'none'}`
  - By seq: the read at that exact seq, or a gap verdict naming the gap (trimmed / missing / outside-index — never a nearest read).
  - By time (`atMs`): the read at that exact time, or `{verdict:'none'}` (a time between reads is not a seq gap).

## Bench (measured 2026-12-16, run in `world_lab/` with `node pieces/snapshot-index/bench.mjs`)

```
{"piece":"snapshot-index","planted":10000,"lines_read":10000,"reads_indexed":10000,"invalid_lines":0,"index_10000_ms":284.59}
{"piece":"snapshot-index","planted":10000,"lines_read":10000,"reads_indexed":10000,"invalid_lines":0,"index_10000_ms":294.01}
{"piece":"snapshot-index","planted":10000,"lines_read":10000,"reads_indexed":10000,"invalid_lines":0,"index_10000_ms":282.33}
```

At the snapshot size the bench plants 10,000 one-record deltas rotating over every real record
(77 units, 239 jobs, 76 meters, 5 machines, 100 quests) and times `buildIndex` alone; three runs
on this runner (node v22.23.5) took 282-294 ms with identical counts every run. The bench guard
refuses to print unless exactly 10,000 reads are indexed, 10,000 lines read, 0 invalid lines,
every digest matches the documented shape, and every `seqRange`/`timeRange` is `[x, x]`.

## Tests

`world_lab/test/snapshot-index.test.mjs` (node --test): retained ranges exactly as planted; time-range query exact overlap with inclusive boundaries both sides; invalid lines counted with seq named and absent; trimmed gap with oldest-retained seq; gap verdict on query into a gap (trimmed, missing, outside-index) and no nearest read; per-read counts reconciled against independent op recounts; kind and collections search exact; empty journal in every form with zeros and no throw; duplicate seq first-wins; digest shape and determinism; input never mutated; full `node --test` suite and `python3 -m pytest -q` green with no edit outside FILES.

## CONTRACT ASK

None: the piece imports `parseJournal` and `validateDelta` from the landed journal-export piece (`pieces/journal-export/journal-export.mjs`, never edited) and the contract shapes from `src/feed/contract.js` (never edited); no contract change is needed. If engine later wants index-time derived state counts (units/quests/fires totals after replaying each delta), that needs a base snapshot and `applyDelta` — a feed-owned addition, requested here, not built.

## Fixes

- 2026-12-17: fixed the dead invalid-entry reason guard in `world_lab/test/snapshot-index.test.mjs` (it checked `badShape.schema`, a field never planted) to check the real `badSeq.schema` value and developed a guard test that fails if any invalid reason echoes it.
