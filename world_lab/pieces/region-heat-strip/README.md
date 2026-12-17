# piece: region-heat-strip — per-region heat strip from journal and machines

STUDY-QUALITY 12-10 (stale info is poison). Sources dated; anything outside its window sits under History.

## STUDY note (FIRST-GO, five parts, written before the first code line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured in this checkout on
2026-12-16 it is absent (`tools/` holds only `study_freshness_check.py`), the same absence the sibling
pieces record. Per that precedent the note ships inside the deliverable (this file) and the operative
checks are the row CHECK, the full `node --test` suite and `python3 -m pytest -q`; no claim is made
that the named door test passes.

- **ASKS:** Build ONE piece, `world_lab/pieces/region-heat-strip/` +
  `world_lab/test/region-heat-strip.test.mjs`: for each contract region R1..R10 a compact heat
  strip — load/heat samples over time from the landed weather piece's shape (`machineWeather`,
  `pieces/weather`) plus the replay journal's machine deltas where present — as sampled points
  `(time, value, source, kind)` the scene can draw as a strip. Each region's strip lists exactly its
  samples in time order; other regions' samples never leak in. A region/machine with no samples is
  an empty strip counted `no reader yet`, never zeros and never an interpolated line. A cap bounds
  each strip; past it the oldest samples are trimmed and the oldest trimmed sample is named. Adding
  one sample updates only that region's strip, the rest byte-identical. Pure aggregation: reads the
  snapshot and a journal, never mutates them, no clock, no DOM, no I/O. `node
  pieces/region-heat-strip/bench.mjs` prints one JSON line with regions, samples total, no-reader
  count and ms for a 10,000-sample journal.
- **BEST:** Build on the landed pieces, never redo them: sample values come from
  `pieces/weather/weather.mjs` `machineWeather` (load = mean of present cpu/gpu/ram-used clamped
  0-100, heat from the first finite temperature field, missing = no sample), region ids and wording
  from `src/feed/contract.js` `REGIONS`, collection provenance (`source`/`at`/`age_s`, incl. the
  `missing-source` rule) from `pieces/weather`/`pieces/machine-cards`, and the journal dialect
  (direct `{seq, at, machine}` entries or replay-delta `{seq, at, ops}` machine upserts) from
  `pieces/fire-card` `normalizeJournal`. The downsample rule (keep newest, drop oldest, name the
  oldest trimmed) mirrors `pieces/fire-history` `curveForFire`. Only the packages in
  `world_lab/package.json`; never edit `src/feed/` or `data/`.
- **DATA:** (all read live in this checkout, 2026-12-16)
  - Snapshot `world_lab/data/snapshot/world.json`, cut 2026-12-15T19:34:26Z: 77 units, 239 jobs,
    76 meters, 5 machines, 100 quests; all 5 machines are in R7, 4 report load (laptop, desktop,
    box, phones_4) and `runners_5` reports none; no temperature field exists on Machine, so heat is
    a gap on every machine in the cut.
  - Contract `src/feed/contract.js:13-30`: `REGIONS` R1..R10.
  - Machines source: "machines feed" @2026-12-10T22:09:52Z, age 422674 s at snapshot time.
  - Library surface: Node >=22 builtins only (`node:test`, `node:assert`), packages exactly as
    pinned in `world_lab/package.json` (no new deps).
- **PLAN:** TDD, each test watched red first. (1) Pure: `DEFAULT_MAX_SAMPLES`, `SAMPLE_KINDS`,
  `NO_READER_YET`; `machineSamples` (load only, load+heat, mean-of-components, no-telemetry yields
  none, null machine yields none, no id → source null); `buildStrips` (one strip per contract region
  in contract order, time order, no leaking across regions, journal-delta machine upserts bucketed
  by machine region, unknown-region readings skipped, cap/downsample with oldest trimmed named,
  under-cap trims nothing, empty strip no-reader never zeros, real snapshot R7 = 4 load samples,
  other regions no-reader, provenance pass-through, invalid maxSamples refused, determinism,
  input purity). (2) `addSample` (one sample updates only its region, other strips byte-identical by
  reference, re-sorts into time order, re-trims past the cap, refuses bad state/unreadable time,
  unknown region returns the same state). (3) Bench: 10,000-sample journal, one JSON line,
  independent recount guards, determinism. (4) README with measured numbers, GATES.md, then the
  commit.
- **DONE-10/10:** (1) cap + downsample tested, oldest trimmed named — test + gate G1. (2) each
  region exactly its samples in time order, no leaking — test + gate G2. (3) no samples → empty
  strip counted no-reader, never zeros; bench prints the count — test + gate G3. (4) one new sample
  updates only its region, others byte-identical — test + gate G4. (5) bench prints one JSON line
  with regions, samples total, no-reader count, ms for a 10,000-sample journal — gate G5. (6)
  full `node --test "test/*.test.mjs"` green — gate G6. (7) row CHECK end to end (npm ci, tests,
  bench) — gate G7. (8) `python3 -m pytest -q` passes, no edit outside FILES — gate G8. (9) no
  committed file outside the row's FILES — gate G9. (10) STUDY note ships with all five parts —
  gate G10. (11) work committed on the row branch — gate G11.

## DECIDED

- DECIDED: a sample is `{time, value, source, kind}` where `time` is the reading's time (journal
  entry `at` or `snapshot.at`, normalized to ISO), `value` is `load_pct` or `heat_c` from
  `machineWeather`, `source` is the machine id, and `kind` is `load` or `heat`. A machine with no
  load component and no temperature field yields no samples — a gap is an absence, never a zero; a
  reported 0 stays a real 0 reading.
- DECIDED: every contract region R1..R10 gets exactly one strip, in contract order, even when it
  holds no machines; a strip with no samples is `{samples: [], count: 0, noReader: true}` and is
  counted `noReader`, never filled with zeros or an interpolated line.
- DECIDED: the cap is `DEFAULT_MAX_SAMPLES = 1000` samples per region strip. Past it the oldest
  samples are dropped (newest kept), `trimmed` names the oldest dropped sample and `dropped` counts
  them; under the cap `trimmed` is null and nothing is dropped.
- DECIDED: `addSample` is immutable and reference-stable: it returns a new state in which only the
  touched region's strip is a new object; every other region's strip is the same reference
  (byte-identical). Unknown-region readings and unreadable times are refused; an unreadable time
  throws, matching the replay store's "refuse loudly" stance.
- DECIDED: times are sorted ascending (oldest first) so a scene can draw the strip left to right;
  equal times keep insertion order (stable sort).

## API

`world_lab/pieces/region-heat-strip/region-heat-strip.mjs`:

- `DEFAULT_MAX_SAMPLES` (1000), `SAMPLE_KINDS` (`['load','heat']`), `NO_READER_YET` ('no reader yet').
- `machineSamples(machine, at, sourceId?)` -> clean samples `[{time, value, source, kind}]` from one
  machine reading at time `at`, using the weather piece's `machineWeather`. Pure; never mutates the
  machine.
- `buildStrips(snapshot, journal, options?)` -> `{regions, totalSamples, noReaderCount,
  maxSamples, source, at, age_s}`: one strip per contract region in contract order. Each strip is
  `{region, key, name, samples[], count, noReader, trimmed (sample|null), dropped, source, at,
  age_s}`. `samples`/`maxSamples` defaults to 1000. Throws `RangeError` on a bad `maxSamples` and
  `TypeError` on a journal entry with no parseable time. Pure: inputs never mutated, deterministic.
- `addSample(state, reading)` -> new state: applies one machine reading `{at, machine}` to its
  region's strip (time order, cap re-applied); every other region's strip keeps its reference.
  Returns `{regions, totalSamples, noReaderCount, maxSamples, source, at, age_s}`.

## Bench (measured 2026-12-16, run in world_lab/ with `node pieces/region-heat-strip/bench.mjs`)

```
{"piece":"region-heat-strip","regions":10,"samples":8500,"no_reader_count":0,"max_samples":1000,"r7_count":1000,"r7_dropped":1504,"r7_trimmed":"2026-12-15T19:34:26.000Z","ms":46.186,"journal":10000,"snapshot":{"units":77,"jobs":239,"meters":76,"machines":5,"quests":100}}
```

buildStrips over a 10,000-sample journal (2,500 R7 machine readings driving R7 past the 1,000 cap,
7,500 across the other nine regions, plus the snapshot's 4 load-reporting R7 machines at
snapshot.at) costs **46.2 ms** in the recorded run. R7 is trimmed to 1,000 samples (1,504 dropped,
oldest trimmed named); every other region is under the cap and names nothing; no region is
no-reader. The bench independently recounts every number (per-region sample counts via
machineSamples, the cap, the drops, time order, determinism) and throws rather than print a lying
rate.

Real snapshot with no journal (measured 2026-12-16): R7 holds 4 load samples (runners_5 reports
none), the other 9 regions are empty strips counted no-reader; `no_reader_count: 9`,
`source: "machines feed"`, `age_s: 422674`.

## Tests

Every rule above has a test in `world_lab/test/region-heat-strip.test.mjs` (`node --test`, the repo
convention): the constants and sample kinds, load/heat/mean samples from the weather shape, each
region exactly its samples in time order with no leaking, journal-delta machine upserts bucketed by
region, unknown-region readings skipped, cap/downsample with the oldest trimmed named, under-cap no
trim, empty strips counted no-reader never zeros, the real-snapshot R7 count, addSample reference
stability (byte-identical untouched regions), re-sorting and re-trimming, refusals, determinism and
input purity. 18 tests.

## CONTRACT ASK

None: the piece reads only existing shapes (`REGIONS`/`REGION_IDS` from `src/feed/contract.js`,
`machineWeather` from `pieces/weather`, collection provenance from `snapshot.sources.machines`, the
journal dialect from `pieces/fire-card`) and never edits them.

## History

- Fixed: replay-delta journal readings now accept only `op.op === 'upsert'` on the machines collection, so remove/other ops never emit phantom load/heat samples.
