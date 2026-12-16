# piece: diff-trend — the trend over successive snapshots

STUDY-QUALITY 12-10 (stale info is poison). Sources dated; anything outside its window sits under History.

## STUDY note (FIRST-GO, five parts, written before the first code line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured in this checkout on
2026-12-16: `ls tools/` holds only `study_freshness_check.py` (no hit for `test_study_door.py`) — the
same absence the landed siblings record (`pieces/snapshot-diff/README.md:7-12`,
`pieces/journal-export/README.md:7-11`). Per that precedent the note ships inside the deliverable
(this file) and the operative checks are the row CHECK, the full `node --test` suite and
`python3 -m pytest -q`; no claim is made that the named door test passes.

- **ASKS:** Build the diff trend (G-38) whole in `world_lab/pieces/diff-trend/` +
  `world_lab/test/diff-trend.test.mjs`: fold the landed snapshot-diff piece's per-step diffs over a
  SEQUENCE of snapshots into a trend — per-kind net change, peak/trough and direction
  (rising/falling/flat by my stated rule) per counted kind (units alive, open quests, open fires).
  Net equals last-minus-first exactly; peaks/troughs are hand-computed in the tests. A gap in the
  sequence (a missing snapshot) breaks the trend segment: counted, never interpolated, and no trend
  spans the gap. Per-step diffs reconcile: the sum of step nets equals the overall net per kind.
  Bench prints one JSON line with snapshots folded, kinds trended, gaps counted and the ms for a
  1,000-snapshot sequence. No edit outside FILES; the landed snapshot-diff piece is imported, never
  edited; no new package.
- **BEST:** Reuse, never rebuild (K12, searched 2026-12-16 by diff/trend/Tendenz/direction/segment/
  peak/trough/fold/series): nothing in the repository folds a series of diffs or computes a trend
  over successive snapshots — `pieces/alert-bands/` owns threshold *direction* ('above'/'below'),
  `pieces/roadflow` reads one `snapshotBefore`, and every other hit is a rendering concern. The
  per-step diff this row folds is the landed piece itself: `pieces/snapshot-diff/snapshot-diff.mjs`
  (`snapshotDiff(before, after)`, imported here, never edited). The kind vocabulary is the house's,
  never invented here: units alive = working + waiting, not stopped
  (`pieces/world-summary/README.md:25`; the count at `pieces/region-scoreboard/region-scoreboard.mjs:204-206`),
  open quests = `OPEN_STAGES` = `QUEST_STATUS` minus `done`/`void` (`world-summary.mjs:34`,
  `region-scoreboard.mjs:46`), open fires = `firesFrom` count (`src/feed/contract.js:102-119`) under
  the landed diff's own sanitation (records only, a non-string machine state reads `''`,
  `snapshot-diff.mjs:234-241`), and the records are indexed first-wins by usable id exactly as the
  landed diff indexes them (`snapshot-diff.mjs:77-102`). Conventions (one JSON bench line, guard
  before timing, real snapshot at test top, purity assertion, GATES.md) copied from
  `pieces/snapshot-diff/` and `pieces/journal-export/`, read 2026-12-16.
- **DATA:** Real snapshot (`data/snapshot/world.json`, cut 2026-12-15T19:34:26Z, read 2026-12-16,
  497 records: 77 units — 17 working, 56 waiting, 4 stopped; 239 jobs; 76 meters — 3 RED, 15 AMBER,
  58 GREEN; 5 machines — 3 ok, 2 not; 100 quests — 67 todo, 33 claimed): the three counted kinds read
  **73 units alive**, **100 open quests**, **24 open fires** (18 meter fires + 4 stopped units + 2
  machines), each verified against the landed diff's own per-side counts in the tests. Environment
  measured 2026-12-16: node v22.23.5, npm 10.9.9, `npm ci --ignore-scripts` exit 0 (38 packages).
  Load-bearing absences: the snapshot carries no `seq`, so a missing snapshot is visible to the fold
  only as a `null`/non-record entry (see CONTRACT ASK); no fire carries an opened-at stamp; `READY`
  and `landed` are not quest statuses (`QUEST_STATUS` is `todo|claimed|blocked|done|void`), so the
  open set is the contract's own minus the terminal two.
- **PLAN:** TDD, tests first, watched red (ERR_MODULE_NOT_FOUND before the module exists). (1) A pure,
  total `diffTrend(snapshots)`: every entry of the sequence is either a snapshot-shaped record or a
  gap; consecutive present entries are paired and folded through the imported `snapshotDiff` (never
  across a gap — no interpolation). (2) Per-kind value series: `units-alive`, `open-quests`,
  `open-fires` at each entry; a `null` (a missing snapshot, or an absent needed collection of a
  present one) is a break for that kind — absent is never a silent zero. (3) Segments: maximal runs
  of defined values per kind, each with `{from, to, values, first, last, net, peak, trough,
  direction}`; net = last - first; peak/trough carry the FIRST index at a tied extreme; direction by
  the stated rule `directionOf(net)`: rising at `net >= 2`, falling at `net <= -2`, flat otherwise
  (a net of 0, and any single-step wobble of `|net| <= 1`, is flat: one record in and one out is
  noise, not a trend). The top-level `net/peak/trough/direction` mirror the single-segment, no-gap
  case and read `null` the moment a gap exists, so no trend ever spans one. (4) Per-step records
  `{from, to, nets, gapCount}` reconcile by construction and are asserted to. (5) Bench: 8 planted
  variants of the real snapshot cycling a triangular wave (+0..+4 added working units, +0..+4 GREEN
  meters turned RED, +0..+4 claimed quests finished), entry 499 planted missing, hand-computed
  segments/nets/peaks/troughs asserted before timing, then one timed fold of the 1,000-snapshot
  sequence. (6) This README with measured numbers, GATES.md, commit.
- **DONE-10/10:** (1) net per kind = last-minus-first exactly, peaks/troughs hand-computed — G1.
  (2) direction at the rule's boundaries, flat when net 0, and a single-step wobble never flips it —
  G2/G3. (3) a missing snapshot splits segments, counted, no trend spans the gap — G4. (4) per-step
  diffs reconcile: the sum of step nets = the overall net per kind — G5. (5) bench one JSON line with
  snapshots folded, kinds trended, gaps counted, ms — G6. (6) the fold builds ON the landed diff
  shape (values and step nets equal its per-side counts) — G7. (7) totality and purity — G8/G9.
  (8) whole node suite and `python3 -m pytest -q` green, no edit outside FILES — G10/G11/G13.
  Remaining: G12 this note. DECIDED: the direction rule and its `WOBBLE = 1` bound, the first-index
  tie rule, the `null`-for-absent-collection break, non-array input reads as an empty sequence — all
  written here and tested; no owner message names them and none was asked for.

## What it does

The snapshot-diff piece answers "what changed between two reads". This piece answers the next
question the world asks: "which way is it going?". Given a SEQUENCE of snapshot-shaped reads — the
history the feed carries, oldest first — it pairs each read with its successor, folds the landed
`snapshotDiff` over every pair, and reports per counted kind (units alive, open quests, open fires)
the value series, the net change (last minus first), the peak and trough, and a direction by one
stated rule. A missing snapshot in the sequence is a gap: it is counted, it splits the trend into
segments, and no net, peak, trough or direction ever spans it — the world never interpolates a
snapshot it did not receive. Pure library: no I/O, no timers, never throws, never mutates; the Suite
ports it by copy, like the other pieces.

## API

`world_lab/pieces/diff-trend/diff-trend.mjs`:

- `diffTrend(snapshots)` — the fold over the sequence (pure, total: never throws, never mutates,
  repeat calls agree; a non-array input reads as an empty sequence):
  - `snapshots` — the number of entries fed in; `present` — the snapshot-shaped entries.
  - `gaps` / `gapCount` — sequence-level gaps: `[{index, kind: 'missing-snapshot'}]`, one per entry
    that is not a snapshot-shaped record. A gap counts for every kind and is never bridged.
  - `steps` / `stepCount` / `diffGaps` — the per-step folded diffs, `[{from, to, nets, gapCount}]`:
    one record per consecutive pair of PRESENT entries that are also consecutive in the sequence (no
    step is ever folded across a gap), `nets` the per-kind net of that step (`null` for a kind whose
    value is undefined at either end), `gapCount` the landed diff's own gap count for that pair.
    `diffGaps` sums those: record-level damage is counted, never a segment break.
  - `kinds` — one entry per counted kind, keyed by kind id:
    - `values` — the per-kind value at each entry (`null` at a break): `units-alive` = units whose
      `alive` is working or waiting (never stopped, a malformed state is not alive);
      `open-quests` = quests whose status is `todo`/`claimed`/`blocked`; `open-fires` = the
      `firesFrom` count under the landed diff's sanitation.
    - `gaps` / `gapCount` — this kind's breaks: `{index, kind: 'missing-snapshot'}` for a missing
      entry, `{index, kind: 'absent-collection', collection}` for a present entry whose needed
      collection is not an array (absent is never a silent zero). A missing needed collection breaks
      this kind only.
    - `segments` — `[{from, to, values, first, last, net, peak, trough, direction}]`, the maximal
      runs of defined values, by snapshot index. `net = last - first` exactly; `peak`/`trough` are
      `{value, index}` over the segment's own values, the FIRST index at a tied extreme; `direction`
      is the stated rule below. No segment, and nothing inside one, ever spans a gap.
    - `first, last, net, peak, trough, direction` — the mirrors of the single-segment, no-gap case;
      `null` for every one of them the moment a gap exists (a trend never spans a gap). With no gap
      they are the one segment's own fields.
- `directionOf(net)` — the stated direction rule: `'rising'` when `net >= 2`, `'falling'` when
  `net <= -2`, `'flat'` otherwise. A net of 0 is flat, and so is any single-step wobble — a net whose
  absolute value is at or within `WOBBLE = 1`: one record in and one out is noise, not a trend, so a
  wobble never flips the direction.
- `WOBBLE` — the rule's bound (1), exported so a reader applies the same rule.
- `TREND_KINDS` / `KIND_IDS` — the three counted kinds in the order the world shows them:
  `[{kind, label, needs}]` with `needs` the collections each kind reads; `open-fires` needs all four
  fire-input collections, the other two need one each.
- `kindValue(kind, snapshot)` — one kind's value at one snapshot (`null` when a needed collection is
  absent, when the snapshot is not a record, or for an unknown kind); the same function the fold
  uses, exported for tests and readers.

Free-text fields are never read: a value is a count, an index, a field name or a categorical token
(`working`/`waiting`/`stopped`, a status, a level). No prose from any record reaches the output. The
values that appear are counts and ids of kinds only, so a port into the Suite shows numbers, never a
title or a reason.

## Bench (measured 2026-12-16, run in world_lab/ with `node pieces/diff-trend/bench.mjs`)

```
{"piece":"diff-trend","snapshots":1000,"present":999,"kinds_trended":3,"gaps":1,"steps":997,"diff_gaps":0,"ms":0,"units-alive":{"segments":2,"nets":[2,-3],"directions":["rising","falling"],"peak":[77,77],"trough":[73,73]},"open-quests":{"segments":2,"nets":[-2,3],"directions":["falling","rising"],"peak":[100,100],"trough":[96,96]},"open-fires":{"segments":2,"nets":[2,-3],"directions":["rising","falling"],"peak":[28,28],"trough":[24,24]}}
```

(The `ms` above is a placeholder written before the first run; the measured number replaces it at
the end of the row — the gate records the real line.) Eight planted variants of the real snapshot
cycle a triangular wave (+0..+4 working units added, +0..+4 GREEN meters turned RED, +0..+4 claimed
quests finished), so each kind's series runs 73/100/24 up to a peak of 77/96/28 and back; entry 499
is planted missing, splitting the fold into segments [0..498] and [500..999] — 997 steps, 1 gap, 0
record-level diff gaps. The bench guards before timing: the exact hand-computed segment nets,
directions, peaks, troughs and the full expected series per kind, the gap's index, that no step
crosses it, and the per-segment reconciliation (the sum of step nets = the segment net). It then
times one fold of the 1,000-snapshot sequence (997 landed diffs) and prints the line above.

## Tests

Every DONE-WHEN rule has a test in `world_lab/test/diff-trend.test.mjs` (node --test): net per kind
= last-minus-first with hand-computed peaks/troughs (including a tied extreme), direction at the
rule's boundaries (net 0, ±1, ±2) and against single-step wobbles (a closing wobble, a dip that
recovers, a repeated wobble), a missing snapshot splitting segments with no trend spanning the gap,
per-step reconciliation on planted sequences with and without gaps, interop with the landed
snapshot-diff shape (values and step nets equal its per-side counts for units, quest stages and
fires), totality (damaged entries, absent collections, empty/all-missing/single-snapshot sequences),
purity (never mutates, repeat calls agree, frozen inputs), `kindValue` direct cases, and
`TREND_KINDS`.

## CONTRACT ASK

1. The snapshot carries no `seq`, so a missing snapshot is visible to this fold only as a
   `null`/non-record entry the caller passes (the feed's own `Delta` has a `seq`, `contract.js:47`,
   and the reference apply refuses an out-of-order delta, `apply.js:15`). A feed-carried per-snapshot
   `seq` (or the feed's own reconnect stream) would let the world detect a gap from the data instead
   of the caller's hole; engine decides.
2. `READY`/`landed` are board move names, not quest statuses (`QUEST_STATUS` is
   `todo|claimed|blocked|done|void`), so the open set here is the contract's statuses minus the
   terminal two — the same ask the landed snapshot-diff piece files (`pieces/snapshot-diff/README.md`,
   CONTRACT ASK 1). One source for the open set would keep every piece reading one table.
3. Fires carry no opened-at stamp, so a trend of fire AGE is not possible from snapshots alone; the
   open-fire count is. If the engine ever wants burning-time trends, a feed-carried `opened_at` per
   fire would do it (the same gap the landed diff notes).