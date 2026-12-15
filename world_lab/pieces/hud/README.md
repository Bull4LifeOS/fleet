# HUD text layer (world_lab/pieces/hud)

Pure formatting functions that turn a meter, a machine or a quest of the real
snapshot (`data/snapshot/world.json`, schema `b4l-world/1`) into the short
strings the HUD shows — always with the source name and how old the reading
is. No I/O, no globals, no mutation of the snapshot. The Suite ports this
piece by copy.

## API (`format.js`)

```js
export function ageLabel(iso, nowIso)
  // '12s', '5m', '3h', '2d' — largest whole unit, never rounds up (floor).
  // 'now' when the reading is under 1 s old (or in the future: clock skew).
  // 'unknown' when iso is missing/empty/not a date, or nowIso is not a date.
  // nowIso may be an ISO string, epoch ms, or a Date.

export function compact(n)
  // 950 -> '950', 1200 -> '1.2k', 15300 -> '15k', 2400000 -> '2.4M'
  // null / undefined / NaN / non-finite -> '-'; negatives keep the sign.
  // Under 1000 the value prints as given. Scaled (k/M/B): below 10 one decimal
  // (trailing '.0' dropped: 1000 -> '1k', 1200 -> '1.2k'); from 10 a whole
  // number (15300 -> '15k'). That is what the brief's table requires.

export function sourceOf(snapshot, region)
  // The snapshot.sources entry {name, at} that fed a collection.
  // Sources in the real data are keyed by COLLECTION (see src/feed/contract.js:
  // units, meters, machines, jobs, quests) — never by region — so the second
  // argument is a collection key ('meters' | 'machines' | 'quests' | ...).
  // A region record/key is also accepted for back-compat: a region whose key
  // is also a collection key ('machines', R7) resolves to that collection;
  // any other region key has no named per-region source and yields
  // {name:'unknown', at:null}. Never invents a source.
  // Real values: meters -> {name:'vitals', ...},
  // machines -> {name:'machines feed', ...}, quests -> {name:'board (open rows)', ...}.

export function meterLine(snapshot, meterId, nowIso)
  // '<label>  <value>  <level>  [src <name>, <age> old]'
  // label = meter id humanised: underscores to spaces, first letter upper
  // ('card_parity' -> 'Card parity'). value = compact(meter.value).
  // e.g. 'Card parity  64  RED  [src vitals, 50m old]'
  // Unknown meter id throws RangeError.

export function machineLine(snapshot, machineId, nowIso)
  // '<id>  cpu <cpu_pct>%  ram <free>/<total> GB  disk <free> GB free  [src <name>, <age> old]'
  // Any null reading prints '-' (never 0, never invented):
  // cpu null -> 'cpu -'; ram both null -> 'ram -'; one-sided -> 'ram -/X GB';
  // disk null -> 'disk -'. Numbers print as recorded (one decimal, '.0' dropped).
  // e.g. 'laptop  cpu 86.7%  ram 9.2/31.7 GB  disk 175.3 GB free  [src machines feed, 4d old]'
  // Unknown machine id throws RangeError.

export function questLine(snapshot, questId, nowIso)
  // '<status>  d<difficulty>  <assignee or ->  <title>  [age <age_h>h]'
  // Title cut to 60 chars with a trailing ellipsis when longer.
  // Empty/missing assignee prints '-'; difficulty null prints 'd-';
  // age_h null prints '[age unknown]'; age_h prints as recorded + 'h'.
  // e.g. 'todo  d2  -  [D2] AUDIT-FIX tools/land.py: 1 findings  [age 4.3h]'
  // Unknown quest id throws RangeError.
```

## Bench (measured)

`node pieces/hud/bench.mjs` (from `world_lab/`) formats every meter, machine
and quest of the real snapshot 200 times and prints one JSON line. Snapshot at
cut: 76 meters + 5 machines + 100 quests = 181 lines per pass, so
`200 * 181 = 36200` lines.

```
{"piece":"hud","lines":36200,"ms":263}
{"piece":"hud","lines":36200,"ms":254}
{"piece":"hud","lines":36200,"ms":250}
```

Measured on this phone (Termux, Node v26.13.1), three runs: 263 ms, 254 ms,
250 ms for 36200 lines (~145 lines/ms, ~6.9 µs/line). The bench uses the
snapshot's own `at` as the reference clock, so ages are stable run to run.
Re-run it to get your own numbers; expect ms to vary with load.

## Tests

`world_lab/test/hud.test.mjs` (node:test, on the REAL snapshot, hand-written
expected strings; reference clock fixed at the snapshot cut `2026-12-15T19:34:26Z`):

```
cd world_lab && node --test --test-isolation=none test/hud.test.mjs
# 7 tests, all pass; the full lab suite (contract/apply/privacy + hud) is 16/16.
```

## CONTRACT ASK

None blocking. Two naming notes for engine, recorded so a porter does not
re-derive them:

1. **Sources are per-collection, not per-region.** `snapshot.sources` keys are
   the collection names (`units`, `meters`, `machines`, `jobs`, `quests`)
   with `{name, at}` — as the brief anticipated ("use snapshot.sources and
   region.key naming as the real data has it"). There is no per-region source
   in the snapshot: meters in R1/R4/R7/R8… are all fed by `sources.meters`
   ('vitals'), machines (all R7) by `sources.machines` ('machines feed'),
   quests by `sources.quests` ('board (open rows)'). `sourceOf` therefore
   resolves by collection and returns `{name:'unknown', at:null}` for any
   region key that is not also a collection key, rather than inventing a
   per-region name. If engine later names per-region sources, `sourceOf` is
   the one place to change.
2. **Quest ages are durations, not timestamps.** A quest carries `age_h`
   (hours at cut) and no born/cut timestamp, so `questLine` prints
   `[age <age_h>h]` from the record itself and does not re-derive an age from
   `nowIso` (the parameter is accepted for a uniform HUD signature). If a live
   feed later carries a quest `at`/born time, `questLine` can switch to
   `ageLabel` without changing its output shape for whole hours.
