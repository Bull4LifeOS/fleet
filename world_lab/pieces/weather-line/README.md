# weather-line: one bounded weather line per region

Row `t_26121607160905d118` (SL-X W-world-g36). From a feed-shaped read (the snapshot or the feed
server's deltas), **ONE bounded text line per region** for HUD/label use: `{region} load={load}
heat={heat} machines={machines} gaps={gaps} age={age}`, plus the structured breakdown behind it,
whose numbers reconcile with the line exactly. Built on the landed weather piece's own per-region
output shape (`pieces/weather`'s `regionWeather`, imported, never edited) — the same input at the
same pinned read time always renders the identical line. Pure: no I/O, no DOM, no timers, no clock
of its own; the snapshot is never mutated.

## STUDY note

**ASKS:** the brief's DONE WHEN, one line each: (1) the line for each region contains exactly the
stated slots, reconciling with the weather breakdown (load/heat/machines/gaps) asserted in tests;
(2) a region with missing weather renders the gap marker in its slot and increments the gap count,
and removing one region's input flips only its line; (3) the line is deterministic at a pinned read
time and length-bounded, asserted across planted extremes; (4) ages in the line compute from the
weather input timestamps, and undated weather is counted, never shown as fresh; (5) the bench prints
one JSON line {"piece":"weather-line",...} with regions lined, gaps counted and the ms to build all
10 lines; (6) `npm ci --ignore-scripts && node --test "test/*.test.mjs"` passes in world_lab and
`python3 -m pytest -q` passes with no edit outside FILES.

**BEST:** the landed `world-summary` (G-32) is the one existing single-bounded-line piece: fixed
template + `.replace` per slot, gap marker `?` for a missing section, the pinned-read-time rule
(`opts.at` else `snapshot.at`, an unresolvable pin never silently falling back), and "fixed labels
and numbers only — no record id, title or `why` text — so its length is bounded by the template".
`region-scoreboard` (G-18) supplies the per-region row discipline (one row per contract region, from
the contract's own `REGION_IDS`); `ask-lane` supplies the length cap (MAX_TEXT_CHARS with the
ellipsis inside the cap); `hud`'s `ageLabel` supplies the age word; `weather` supplies every
reading. No other repository module builds a weather line, and none was edited.

**DATA:** the pinned snapshot `world.json` (cut 2026-12-15T19:34:26Z; 77 units, 239 jobs, 76 meters,
5 machines, 100 open quests). All 5 machines sit in R7 ("The machines"): laptop (load 58.03, busy),
desktop (79.03, heavy), box (46.33, busy), phones_4 (34.69, busy), runners_5 (no reading); no
machine carries any temperature field, so heat is missing on every region; `sources.machines` is
"machines feed" read 2026-12-10T22:09:52Z = 422 674 s (4.9 d) before the cut. R1..R6, R8..R10 hold
no machines at all. Measured (not assumed): R7 load 54.52% busy, 4 of 5 machines reporting load,
1 no-reading machine, heat no-reading.

**PLAN:** (a) compose `regionWeather` per contract region into a fixed-slot template, never
re-deriving a reading; (b) a missing element (load, heat, age, or one no-reading machine) renders
`?` and counts one gap; (c) the age is computed from the weather input's own timestamp against the
pinned read time, clamped at 0, `?` + counted when undated; (d) a hard `MAX_LINE_CHARS` cap cuts any
over-long line with the ellipsis inside it; (e) tests first (red on the missing module), then the
module, then the bench and this README.

**DONE-10/10:** (1) slots exactly the stated template, slot-by-slot reconciliation with the weather
breakdown in tests; (2) gap marker and gap count per missing element, flip isolation both ways;
(3) determinism at a pinned read time plus the length cap asserted across planted extremes (20-digit
heat, 10 000 machines, epoch-extreme pins, a 500-char source name, a collections-less snapshot);
(4) ages from the weather input timestamps, undated counted and never fresh; (5) bench prints its
one JSON line with regions lined / gaps counted / ms; (6) the whole world_lab suite green and the
outer pytest suite untouched and green. Every function added has a test; no file outside FILES
changed.

## DECIDED

- **One slot per weather element, and the gap count is the count of missing ones.** For a region,
  `gaps` = load missing (1) + heat missing (1) + age undated/unpinnable (1) + one per machine with
  no load reading. On the pinned cut: R7 = heat + `runners_5` = 2; every machine-less region = load +
  heat = 2; total 20. Each `?` in a line is a counted gap, so the line and the breakdown can never
  disagree.
- **A machine-less region is not zeroed.** Its `machines=0` is a real count of the collection, while
  its load and heat read `?`: absent data is a visible gap, never a fabricated calm reading.
- **The machines slot is `total/reporting-load`** (`5/4` on the cut), and `0` when the region holds
  no machines. The no-reading machines themselves live in the gap count and the breakdown, so the
  slot stays two short numbers.
- **The age is the weather input's own age**, computed in this piece from `regionWeather.at` against
  the pinned read time (clamped at 0 for a future read), because the weather piece stamps every
  reading with the *collection* provenance. A collection-level age is honest for a machine-less
  region too: the weather of R1 is as old as the feed that carries none of it.
- **An unresolvable pin is not a fallback.** `opts.at` that does not parse (and a snapshot with no
  `at`) makes every age `?` and counts one gap per region, rather than silently re-pinning to `now`.
- **The cap is hard, not aspirational.** Values are naturally short (load is 0–100, bands are fixed
  words), but a 20-digit heat or a huge machine count would not be; `capLine` cuts at
  `MAX_LINE_CHARS = 96` with the ellipsis inside the cap, so the bound holds for any input.

## API

- `TEMPLATE` — `'{region} load={load} heat={heat} machines={machines} gaps={gaps} age={age}'`.
  `SLOTS` (frozen) — `['region','load','heat','machines','gaps','age']`. `GAP` — `'?'`.
  `MAX_LINE_CHARS` — 96.
- `capLine(line)` — the line at the cap: unchanged when ≤ 96 chars, else the first 95 chars + `…`.
- `regionWeatherData(snapshot, regionId = 'R7', opts = {})` — the region's data: `{region, line, at
  (pinned read time, full ISO or null), source, dated (the weather input carried a readable time),
  age_s (clamped at 0, null when undated or unpinned), slots {load {text, band, pct}, heat {text,
  band, c}, machines {text, total, reporting}, gaps {text, count}, age {text, age_s, dated}},
  weather {machines_total, machines_reporting_load, machines_reporting_heat,
  no_reading_machines[], load_pct, load_band, heat_c, heat_band, at, age_s} (the weather piece's own
  breakdown), gaps [{slot:'load'|'heat'|'age'} | {slot:'machine', id}], gapCount}`. Throws
  `TypeError` on a missing/non-object snapshot and `RangeError('unknown region <id>')` on an id
  outside the contract's ten.
- `regionWeatherLine(snapshot, regionId = 'R7', opts = {})` — the line alone.
- `weatherLines(snapshot, opts = {})` — `{at, regions[10] (contract order), lines[10], gapCount}`,
  the bench surface and the HUD's whole-region read.
- `opts.at` pins the read time (ISO string, epoch ms or Date); default is `snapshot.at`.

## Bench

`node pieces/weather-line/bench.mjs` (from world_lab/) prints one JSON line. Measured 2026-12-16 on
the pinned cut (Node v22.23.5):

```
{"piece":"weather-line","regions":10,"regions_lined":10,"gap_count":20,"line":"R7 load=busy 54.5% heat=? machines=5/4 gaps=2 age=4d","max_line_chars":96,"max_line_len":52,"ms":0.057,"ms_per_build":0.057,"reps":1000,"snapshot":{"units":77,"jobs":239,"meters":76,"machines":5,"quests":100}}
```

Mean 0.051–0.057 ms to build all ten lines (measured 2026-12-16, three consecutive runs; the
longest of the ten real lines is 52 chars, well inside the 96-char cap). The guards recount
the regions lined, the R7 gap count over every gap source the piece implements (load, heat, the
age slot when the weather input is undated or the pinned read time does not resolve, and one per
no-reading machine), the gap total, every machine-less region's zero machine count, the cap and
the determinism before any timing, and throw rather than print a lying rate.

## Tests

`world_lab/test/weather-line.test.mjs` — 17 tests: the template's exact slots; R7's slots
reconciling with the weather breakdown on the real snapshot (load 54.52% busy, heat gap,
machines 5/4, gaps 2 = heat + `runners_5`); all ten lines in contract order; a machine-less region
rendering `?` and counting it; removing one region's input flipping only its line (both directions);
determinism at a pinned read time (ISO, epoch-ms and Date pins; an unresolvable pin counting a gap);
planted extremes inside the cap (a 99-char natural line cut to the hand-derived expected 96); ages
computed from the weather input timestamps; undated weather counted and never fresh; unknown region
ids refused; the snapshot never mutated; the composition rule (weather piece imported, no clock, no
randomism); the all-regions entry adding up; and the bench's guard: its independent recount of R7's
gaps stays equivalent to the gap rule the piece implements on a cut with no R7 load and on a cut
whose read time cannot be resolved, and the bench keeps printing its one JSON line on the real cut.

## CONTRACT ASK

1. **A temperature field on Machine** — heat reads `?` on every region of the pinned cut, for the
   same reason the weather piece (G-04) filed: the contract Machine shape (`src/feed/contract.js`)
   carries no temperature, only `gpu_pct`. Filed there; unchanged here — the line already shows the
   gap and counts it.
2. **Per-machine read times** — every age in the line is the machines collection's provenance age
   (`sources.machines`), exactly as `regionWeather` stamps its readings, because the contract
   records no per-machine time. A per-machine `at` would age a single machine, not a region's line.
3. **Machines outside R7** — only R7 holds machines in the cut, so the other nine lines are gap
   lines by construction. Nothing is wrong with the piece; if machines appear elsewhere the same
   line renders their weather.

## History

- 2026-12-16: first build (row t_26121607160905d118). Composes `pieces/weather`'s `regionWeather`,
  `pieces/hud`'s `ageLabel` and the contract's `REGION_IDS`; adds no reading of its own.
- 2026-12-16: bench fix (row t_261216112552da5f32, phone review): the bench's independent recount
  of R7's gaps now covers the load gap and the age gap the piece implements, not only heat and the
  no-reading machines, so a cut with a missing load or an unresolvable read time no longer throws
  on a correct piece. The piece itself is unchanged.