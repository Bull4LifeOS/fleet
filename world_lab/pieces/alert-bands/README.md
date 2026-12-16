# piece: alert-bands — warn/critical bands over the world's readings

Configurable warn/critical bands over the world's readings (machine load, seat silence age, fire
age/size, open-quest age where the shapes carry them): every reading is classified
`ok`/`warn`/`critical`/`no-reader`, crossings are counted, and the current breach list is
oldest-first. Band definitions are plain data (`{field, warnAt, critAt, direction}`) validated at
load; pure functions over reading inputs, and a delta reclassifies only the changed readings.

Fixed (phone-review row t_261216074230626ae3): readingsFromFires now skips a fire record with no usable id (missing, null or empty-string id) instead of pushing id:null readings that made tracker.applyDelta refuse the whole delta with 'needs an id'.

STUDY-QUALITY 12-10 (stale info is poison). Sources dated; anything outside its window sits under History.

## STUDY note (FIRST-GO, five parts, written before the first code line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured in this checkout on
2026-12-16: `ls tools/test_study_door.py` -> absent, `tools/` holds only `study_freshness_check.py`, the
same absence the sibling pieces record (`pieces/fires/README.md:7-11`, `pieces/weather/README.md:7-11`).
Per that precedent the note ships inside the deliverable (this file) and the operative checks are the row
CHECK, the full `node --test` suite and `python3 -m pytest -q`; no claim is made that the named door
test passes. No external source is used: every threshold below is taken from data already in this
repository (the weather bands, the quest budget ladder, the seat meters, the zombie silence limit), all
read 2026-12-16, and the only API surface is `node:` stdlib, so the dated-source windows need no web
research — a deliberately empty BEST-external section, recorded here instead of a stale citation.

- **ASKS:** Build the alert-bands piece (row t_26121604475741c9e1, G-31) in
  `world_lab/pieces/alert-bands/` + `world_lab/test/alert-bands.test.mjs`, no edit outside those FILES.
  DONE WHEN: (1) every reading classifies exactly, boundary values tested both sides of warn-at and
  crit-at in both directions; (2) crossings counted exactly (ok->warn, warn->crit, crit->ok recoveries)
  over a planted sequence, staying in-band counts no crossing; (3) inverted/equal band definitions and
  unknown fields refused at load with the field named, a refused set applies nothing; (4) a reading
  with no value classifies `no-reader` and is counted, never ok-by-default; (5) `node
  pieces/alert-bands/bench.mjs` prints one JSON line with readings classified, crossings by kind,
  no-reader count and ms per 1,000 readings; (6) the full `node --test` suite and `python3 -m pytest -q`
  pass. Current breach list oldest-first; a delta reclassifies only the changed readings.
- **BEST:** Reuse the landed pieces, never rebuild them (probed 2026-12-16): machine load/heat/RAM
  bands and the derived `load_pct`/`ram_used_pct` come from `pieces/weather/weather.mjs`
  (`THRESHOLDS:25-43`, `machineWeather:115-162` — mean of present cpu/gpu/ram components, missing
  named never averaged as zero); fires and their size rule from `pieces/fires/fires.mjs` (`sizeOf:29-34`,
  base RED 4 / AMBER 1 growing per hour) over the contract's `firesFrom` floor
  (`src/feed/contract.js:102-119`); quest age budgets from `pieces/quests/quests.mjs` (`budgetH:16-27`,
  24h/48h/72h ladder). Crossing/boundary test style follows `test/weather.test.mjs` (both sides of every
  edge, invalid values a sentinel never zero) and `test/fires.test.mjs` (born/reborn statefulness);
  bench style follows `pieces/weather/bench.mjs` (snapshot via `new URL(...)`, guards that throw before
  printing, one JSON line, `piece` first). No generic band table exists anywhere (measured: `band` has
  no hits in `world_lab/src/`, one comment in `superleader/ledger.py`), so the band registry and the
  crossing tracker are new here; everything they classify is imported, not re-derived.
- **DATA:** Measured 2026-12-16 from the real snapshot (`world_lab/data/snapshot/world.json`, cut
  2026-12-15T19:34:26Z): 77 units (24 `*_seat`: 12 paid, 9 free, 3 phone), 239 jobs, 76 meters,
  5 machines, 100 open quests (67 todo, 33 claimed, `age_h` null on 0; 6 at >= 262.9h, the next oldest
  18.9h — the empty age gap the quests ladder was placed in). Machines: cpu_pct null on 1/5, gpu_pct
  null on 3/5, ram fields null on 1/5 (runners_5 reports nothing), disk_free_gb null on 2/5, and no
  temperature field on any machine. Units carry no per-seat timestamp at all (the builder drops them),
  so seat silence is a no-reader on this snapshot; the only silence numbers in the repo are the
  `seat_no_act` meter's target prose ("0 running seats idle 6 h") and `superleader/zombie.py:45-50`
  (`DEFAULT_SILENCE_LIMIT_SECONDS = 3600`). Fires on this snapshot: 24 by `firesFrom` (18 meters,
  4 stopped units, 2 machines, 0 blocked quests); the contract Fire carries no age or size — those
  exist only in the fires piece's cross-update state. Meter `value` is null on 15/76 and meter targets
  are heterogeneous prose, so meters get no field band (see CONTRACT ASK).
- **PLAN:** TDD, one rule at a time, each test watched red first. (1) `loadBands(defs)` validates plain
  data into a frozen set: known field (the registry), finite warnAt/critAt, direction above/below,
  warnAt<critAt above resp. warnAt>critAt below, no duplicate fields; any refusal names the field and
  applies nothing (all-or-nothing, no partial set). (2) `classifyReading(value, band)` — inclusive
  boundaries both directions, non-finite/non-number values are `no-reader`, never ok.
  `classifyReadings(readings, bands)` maps a batch with per-state counts. (3) `createAlertTracker(bands)`
  keeps per-reading state; `applyDelta(readings)` reclassifies only the delta, counts crossings
  (enter-warn, enter-critical, recover, ease — first sighting in a breach counts as entering it,
  staying counts nothing, `->no-reader` counts nothing), and `breaches()` lists current warn/critical
  oldest-first by entry time. (4) `readingsFromWorld(snapshot, opts)` extracts real readings (machine
  fields via weather's `machineWeather`, seat silence, open-quest age, fire age/size via the fires
  rule) each naming source, read time and age. (5) bench: real snapshot pass through the tracker plus
  a labelled synthetic escalation+recovery delta, timing `classifyReadings` for ms per 1,000 readings.
  (6) `python3 -m pytest -q` and the full node suite green, this README's measured numbers, the commit.
- **DONE-10/10:** (1) exact classification both directions at both boundaries — gates G1; (2) planted
  crossings counted exactly, staying counts none — G2; (3) inverted/equal/unknown refused naming the
  field, refused set applies nothing — G3; (4) no-value readings are `no-reader` and counted — G4;
  (5) real-snapshot extraction matches an independent recomputation, delta reclassifies only changed
  readings, breach list oldest-first — G5/G10; (6) bench one JSON line with readings, crossings by
  kind, no-reader count, ms per 1,000 — G6; (7) `node --test test/alert-bands.test.mjs` green — G5b;
  (8) full node suite green — G7; (9) pytest green, no edit outside FILES — G8; (10) this STUDY note
  and README API/Bench/Tests/CONTRACT ASK sections ship, work committed — G9/G11.

## DECIDED

DECIDED: crossing kinds are `enter-warn`, `enter-critical`, `recover`, `ease` (crit->warn partial
recovery, still breaching) - the brief names three kinds; a fourth for the crit->warn step keeps
`recover` meaning "back to ok" and every transition counted exactly once or not at all, stated here and
in the API below. DECIDED: a first sighting already in warn/critical counts as entering it - a tracker
that stays silent on a breach it is born seeing would miss the alert the piece exists to raise.
DECIDED: fields are namespaced (`machine.cpu_pct`, `quest.age_h`, `fire.age_s`, `seat.silence_h`) -
the same raw name means different things on different entities (`value` on a meter vs a machine), and
a band names exactly one reading stream. DECIDED: default thresholds are stated data taken from the
repo's own numbers (weather band edges 60/85 and 70/85, the quest ladder endpoints 24h/72h, zombie
1h and the seat meter's 6h idle horizon, the fires size bases 4/8, firefx's 6h ancient edge) - any
operator can pass different plain data.

## API

`world_lab/pieces/alert-bands/alert-bands.mjs` (imports the contract's `firesFrom`, weather's
`machineWeather`/`provenanceOf`, and fires' `sizeOf` — a Suite port copies those three pieces with it):

- `loadBands(defs)` -> a frozen validated band set. Each def is plain data
  `{field, warnAt, critAt, direction}`; `field` must be in `KNOWN_FIELDS`, thresholds must be finite
  numbers, direction `above` (warn at/above warnAt) or `below` (warn at/below warnAt), warnAt strictly
  inside critAt in the direction's sense. Inverted/equal bands, unknown fields, duplicates, bad
  directions and non-finite thresholds throw naming the field; validation is all-or-nothing, so a
  refused set applies nothing and returns nothing. Input is never mutated; only the four keys are kept.
- `classifyReading(value, band)` -> `'ok' | 'warn' | 'critical' | 'no-reader'` for one value under one
  band (validated as at load). Boundaries are inclusive: exactly warnAt is warn, exactly critAt is
  critical, in both directions. A non-finite/non-number value is `'no-reader'`, never ok.
- `classifyReadings(readings, bands = DEFAULT_BANDS)` -> `{readings, counts}`: each
  `{id, field, value, source?, at?, age_s?}` classified in input order (`value` normalized to a finite
  number or null), counts `{total, ok, warn, critical, noReader}`. A field with no band in the set
  classifies `'no-reader'` with `reason: 'no-band'`; a null value classifies `'no-reader'` with
  `reason: 'no-value'` (no-band wins when both apply). Both are counted, neither is ok.
- `createAlertTracker(bands = DEFAULT_BANDS)` -> a tracker with:
  - `.applyDelta(readings)` -> `{classified, crossings, counts, breaches}`: reclassifies only the
    delta readings (the whole delta is classified and key-validated before any state changes: a
    reading with no id, or the same id+field twice in one delta, refuses the delta whole), counts its crossings
    (`{id, field, from, to, kind, value, at}`), and returns current totals and the breach list.
    Crossing kinds: `enter-warn` and `enter-critical` on entering a breach from ok/no-value/first
    sighting (a direct ok->critical jump counts enter-critical only; a first sighting already
    breaching counts as entering), `recover` on warn/critical -> ok, `ease` on critical -> warn.
    Staying in-band and any transition into no-value count nothing.
  - `.breaches()` -> current warn/critical readings oldest-first by breach entry (the reading's `at`
    when it entered the breach; escalation/ease keep the entry time; untimed or unparseable entries
    sort last in entry order), each with `since_at`/`since_seq`.
  - `.counts()` -> current `{total, ok, warn, critical, noReader}` over every tracked reading.
  - `.crossings()` -> cumulative `{total, 'enter-warn', 'enter-critical', recover, ease}`.
  - `.bands()` -> the loaded frozen band set; `.reset()` -> clears state and crossing counts.
  - `.drop(id, field?)` -> how many tracked readings were forgotten (every field of `id`, or one
    stream): for entities that went away, since a delta only lists changes and absence is never
    guessed as removal. Dropping counts no crossing; a returning reading is a first sighting again.
- `readingsFromWorld(snapshot, opts?)` -> the real readings of one contract snapshot, each naming
  its collection source, read time and age at the cut: per machine `machine.cpu_pct`,
  `machine.gpu_pct`, `machine.load_pct` (weather's mean of present components), `machine.ram_used_pct`,
  `machine.heat_c`; per seat-kind unit `seat.silence_h` (read from `silence_h`, else `silent_h`, when
  a feed carries either; null while neither exists); per open quest `quest.age_h` (a negative age
  clamps to 0, the quests piece's usable-age rule); per fire
  `fire.age_s`/`fire.size` (from `opts.fires` fire states when supplied — sourced `fires` at the
  snapshot cut — else the contract's `firesFrom` at birth: age 0, base size). Missing values are null readings; records with no usable
  id are skipped; missing collections read as empty; a non-object snapshot throws.
- `readingsFromFires(fires, provenance?)` -> `fire.age_s`/`fire.size` readings from fire states
  (`{id, age_s, size}`), the helper `readingsFromWorld` uses for caller-supplied states. A fire
  record with no usable id is skipped, exactly as a machine, unit or quest with no usable id is:
  a reading the tracker cannot key by id would refuse the whole delta with 'needs an id'.
- Data exports: `NO_READER` (`'no-reader'`), `STATES`, `DIRECTIONS`, `CROSSING_KINDS`,
  `KNOWN_FIELDS` (the 11 bandable streams, including `machine.ram_free_gb`/`machine.disk_free_gb`
  for caller-defined floor bands the defaults do not use — extraction emits the derived
  `machine.ram_used_pct` pressure instead, and disk has no total to derive one from), and `DEFAULT_BANDS` (the frozen default
  plain data described in the STUDY note).

The piece never edits the engine's contract or snapshot; it adds nothing outside
`pieces/alert-bands/` and its test file.

## Bench (measured 2026-12-16, run in world_lab/ with `node pieces/alert-bands/bench.mjs`)

```
{"piece":"alert-bands","readings":197,"states":{"ok":148,"warn":5,"critical":9,"no-reader":35},"crossings":{"enter-warn":5,"enter-critical":14,"recover":14,"ease":0},"breaches":14,"no_reader":35,"ms_per_1000_readings":0.269,"reps":2000,"snapshot":{"units":77,"jobs":239,"meters":76,"machines":5,"quests":100}}
```

At the real snapshot size (77 units, 239 jobs, 76 meters, 5 machines, 100 quests; cut
2026-12-15T19:34:26Z) the extraction yields 197 readings: 5 machines x 5 fields + 24 seats +
100 open quests + 24 fires x 2. Of these, 148 classify ok, 5 warn (desktop load, laptop RAM
pressure, the 3 RED fires at their birth size 4), 9 critical (2 machine cpu, 1 machine gpu, the
6 quests aged past 72h) and 35 carry no value (11 machine: runners_5 reports nothing, 5 readings; gpu_pct null on box and
phones_4, 2; heat_c on the other four machines, 4; 24 seat silence — the snapshot has no per-seat
timestamp). The bench guards refuse
to print unless state counts sum to the readings and the breach count matches warn+critical.
Crossings come from one tracker over three passes — the real readings, a synthetic escalation
(every warn moved to its crit edge: +5 enter-critical), a synthetic recovery (every breach moved
just inside ok: +14 recover) — so `enter-critical` 14 and `recover` 14 reconcile exactly with the
14 real breaches; the synthetic passes are labelled in the bench and claim nothing about the world.
Classifying the 197 readings costs 0.27 ms per 1,000 readings (0.27–0.50 across three runs,
2,000 timed passes each after a warmup).

## Tests

Every rule of the brief has a test in `world_lab/test/alert-bands.test.mjs` (31 tests, `node --test`):
exact classification on both sides of warnAt and critAt in both directions (boundary-inclusive,
reported 0 is ok), malformed values never ok, batch counts including no-band fields, default bands
valid frozen data with every stated number and the exact field registry pinned, inverted/equal/
unknown/duplicate/bad-direction bands refused naming the field, a refused set applying nothing
(existing tracker keeps its bands), `classifyReading` validating its band, load purity (frozen copy,
input untouched, returned bands cannot rewrite tracker state), no-value readings `no-reader` and
counted, the planted crossing sequence (enter-warn, warn->crit, ease, crit->ok recover, ok->crit
jump, born-breaching, value-vanish) counted exactly, staying in-band counting nothing, warn->ok
recovery leaving the breach list, a delta reclassifying only the changed readings with repeated or
id-less keys refused whole, dropping a vanished reading, breaches oldest-first by entry time
(escalation/ease do not move an entry, recovery resets it, epoch-ms times sort with ISO times),
tracker reset, machine readings with derived load/RAM and provenance age, seat/quest extraction
edge values (silent_h fallback, negative-age clamp, non-numeric age), fire readings caller-supplied
and at birth, id-less/null/empty-string/non-object fire records skipped with a fire delta no longer
refusing the whole delta (phone-review fix row t_261216074230626ae3), and the real-snapshot counts
matched by an independent recomputation written in the
test from the snapshot alone (197 readings; 35 no-reader). Run: `cd world_lab && node --test test/alert-bands.test.mjs`.

## CONTRACT ASK

1. Per-seat silence age: units carry no `last_seen`/`silence_h` (the snapshot builder drops unit
   timestamps), so `seat.silence_h` is a null reading for all 24 seats. The extraction already reads
   `silence_h` else `silent_h` when a feed carries either; a `last_seen_at` unit field would turn
   those 24 counted no-readers into classified readings.
2. Machine temperature: `Machine` carries no heat field, so `machine.heat_c` is null on 5/5 machines
   (the weather piece files the same ask). One numeric temperature field per machine closes it.
3. Fire age/size in the contract: `Fire` carries neither; a single snapshot reads every fire at
   birth (age 0, base size) and age bands only bite when the caller supplies the fires piece's
   cross-update states via `opts.fires`. A `born_at` on the contract Fire would let any snapshot
   carry real fire ages.
4. Per-meter numeric bands: meter `value` is null on 15/76 and each meter's `target` is prose in its
   own unit, so no field band can classify meters. Numeric warn/critical thresholds carried per
   meter (engine-parsed upstream, like `level` already is) would make `meter.value` bandable.
5. Quest age is filing age: `age_h` counts from creation, not from claim (no `claimed_at`), so a
   `quest.age_h` breach cannot tell a long-unpicked todo from a long-claimed row. The quests piece
   files the same ask for its sitting detector.
