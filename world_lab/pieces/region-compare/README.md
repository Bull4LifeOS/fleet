# piece: region-compare — two-region compare view model (W-world-g23)

Side-by-side readings for any two of the ten regions as one pure view-model: for every
compared field, side A's value, side B's value, the exact signed delta (B − A), and the
winner by the stated per-field rule below. A field a side has no reader for reads
`'no reader yet'` on that side — never a fabricated 0. Builds on the contract shapes and
the landed `fires` / `weather` derivations; the G-18 scoreboard/readings piece named in
the brief had not landed when this row started (searched 2026-12-16: no `scoreboard`,
`readings` or `compare` folder in `pieces/`, no `G-18` anywhere in `world_lab/`), so this
piece reads the snapshot shapes directly, per the brief's fallback. No DOM, no I/O in the
core module: at rest it draws nothing, and a Suite port is a copy.

## STUDY note (FIRST-GO, five parts, written before the first code line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured in this
checkout on 2026-12-16: that path does not exist (`tools/` holds only
`study_freshness_check.py`), the same absence the coverage, fires and inventory pieces
record (`pieces/coverage/README.md:12-18`). Per that precedent the note ships inside the
deliverable (this file) and the operative checks are the row CHECK, the full
`node --test` suite and `python3 -m pytest -q`; no claim is made that the named door
test passes.

- **ASKS:** Build `world_lab/pieces/region-compare/` and
  `world_lab/test/region-compare.test.mjs` (nothing else): `compare(snapshot, aId, bId)`
  over any two of the ten regions — units, quests by stage, fires by class, machines and
  weather where present — as per-field rows `{field, a, b, delta, winner}`, with delta
  the exact signed difference (B − A), winner by a stated per-field rule, and missing
  fields marked `'no reader yet'` per lacking side (never a fabricated 0). Plus a bench
  printing one JSON line (pairs compared, fields per pair, no-reader count, ms for all
  45 pairs) and this README. Done when the six DONE-WHEN lines of the row hold under
  test: all 45 pairs complete; swap mirrors deltas/winners; missing-both counted and
  missing-one-side never 0; self-compare all-zero/no-winner; bench line; full suites
  green with no edit outside FILES.
- **BEST:** Reuse, never redo: region ids and collections from
  `src/feed/contract.js` (`REGIONS` lines 13-24, `REGION_IDS` line 25, `QUEST_STATUS`
  line 29, `COLLECTIONS` line 30); fires **only** via the reference derivation
  `firesFrom` (contract lines 102-119: "a piece may show fires better, never find
  fewer"), counted by level and by `source` class; weather **only** via the landed
  weather piece's `regionWeather` (mean load of reporting machines, hottest reporting
  heat, reporting counts) so the clamp/component rules are not re-invented. The
  null-vs-zero grammar follows the landed pieces: a count derived from a present
  collection may be a real 0 (a region with no fires is zero, `pieces/fires/fires.mjs`
  totals), while a mean/max over possibly-absent values is `null` when nothing reported
  — never averaged as zero (`pieces/weather/weather.mjs:5-6,105-110,180-183`); a missing
  headline value reads `null`, never invented (inventory panels). Two sibling shortcuts
  are deliberately not copied: `quests`' `oldest_h` defaulting to 0 with no quests, and
  treating a missing collection as empty for winner eligibility.
- **DATA:** Measured 2026-12-16 directly from the real snapshot
  (`data/snapshot/world.json`, cut `2026-12-15T19:34:26Z`): 77 units, 239 jobs, 76
  meters, 5 machines, 100 quests over regions R1..R10 (45 unordered pairs). Units by
  region: R1 0, R2 1, R3 2, R4 20, R5 3, R6 50, R7 0, R8 0, R9 0, R10 1 — so unit means
  have no reporter in R1/R7/R8/R9, R6's 50 runners report `score` (49) but no `rating`
  or `fail_rate`, and R2/R5 report no `fail_rate` at all. Quests (source "board (open
  rows)"): R1 38, R3 1, R4 3, R6 2, R7 3, R8 51, R9 2, and none in R2/R5/R10; stages
  present are todo/claimed only (blocked/done/void count 0 in this cut). Fires derived
  by `firesFrom`: 24 total (R4 8, R8 5, R7 4, R1/R3/R10 2, R2 1, R5/R6/R9 0). Machines:
  all 5 in R7 (3 ok/GREEN, 2 not-ok/RED; 4 report load components, the runners machine
  reports none). Weather: the contract `Machine` carries no temperature field, so heat
  has no reader on any region of this cut (the weather piece's standing CONTRACT ASK).
  Sources are per collection; `jobs.at` is empty in the cut (this piece compares no job
  fields, so that hole does not enter the rows).
- **PLAN:** TDD, tests first, each watched red. (1) `region-compare.mjs`:
  `regionReadings(snapshot, regionId)` deriving the 29-field catalogue (below) per
  region with the missing-vs-zero grammar above; `compare(snapshot, aId, bId)` turning
  two readings into rows `{field, group, direction, a, b, delta, winner}` (missing cell
  = `'no reader yet'`, delta `null` unless both sides present, winner per direction,
  `null` on tie/neutral/missing) plus a summary counting no-reader cells and
  missing-both fields; `compareAllPairs(snapshot)` for the 45 unordered pairs;
  `renderText(result)` plain-text lines. Unknown region → `RangeError`, missing
  snapshot → `TypeError` (house split). (2) Tests pinning every DONE-WHEN line against
  the real snapshot (hand-checked literals plus independent re-derivation from the raw
  collections and from `firesFrom`/`regionWeather`) and synthetic snapshots for the
  missing-collection, absent-source and direction edges. (3) `bench.mjs` guarding the
  pair/field/no-reader counts against the snapshot before timing 200 full 45-pair
  sweeps and printing one JSON line. (4) This README's measured numbers, `GATES.md`,
  full suites, independent checker + reviewer, commit scoped to FILES.
- **DONE-10/10:** (1) all 45 pairs yield complete 29-field rows, missing marked per
  side — gate G1. (2) deltas exact signed differences; swap negates and mirrors —
  gate G2. (3) missing-both reads `'no reader yet'` both sides and is counted;
  missing-one-side never fabricates 0 — gates G3, G4. (4) self-compare: zero deltas
  wherever a value exists, no winner anywhere — gate G5. (5) bench prints one JSON
  line with pairs, fields per pair, no-reader count and ms — gate G9. (6) full
  `node --test` suite passes — gate G10. (7) `python3 -m pytest -q` passes, no edit
  outside FILES — gates G11, G15. (8) hand-checked real-snapshot readings (units,
  quests by stage, fires by class, machines, weather) — gate G6. (9) STUDY note, API,
  bench numbers, CONTRACT ASK in this README — gates G12, G13. (10) independent
  checker + reviewer re-read of the diff against the brief before done — gate G16.

DECIDED (winner rule, stated once here and in the `FIELDS` table):
winner is per field, never a composite score (no landed precedent composites regions,
and region sizes differ by design — R6 holds 50 units, R3 holds 1 quest — so a raw-sum
score would crown size, not health). Direction per field: **higher** wins for
`units_working`, `units_mean_rating`, `units_mean_score`, `units_done_7d_mean`,
`quests_done`, `machines_ok`; **lower** wins for `units_stopped`,
`units_mean_fail_rate`, `quests_todo`, `quests_blocked`, `quests_oldest_age_h`, every
`fires_*` field, `machines_not_ok`, `weather_heat_c` (heat is strain: cooler wins);
**neutral** (context/denominator, winner always `null`) for totals
(`units_total`, `units_waiting`, `quests_total`, `quests_claimed`, `quests_void`,
`machines_total`), `weather_load_pct` (busy is not bad — the weather bands say a load
reading is a condition, not a fault), and the `weather_machines_reporting_*` counts.
A neutral field, a tie, or a missing side ⇒ winner `null` (no winner). Real derived
zeros are eligible values (0 fires can win a lower-is-better field).

DECIDED (missing vs zero): a *count* over a present collection is a real number,
including 0 (a region with no units has `units_total` 0; `quests_done` counts 0 in
this open-rows cut — see CONTRACT ASK 2). A *mean/max* is `null` — compared as
`'no reader yet'` — when no record of the region reported the underlying numeric:
unit means with no units or no reporters of that field (all 50 R6 runners lack
`rating`/`fail_rate`), `quests_oldest_age_h` with no age-reporting quest, weather
load/heat with no reporting machine. A missing/non-array collection makes its
dependent fields `null` the same way (fires need meters+units+machines+quests all
present, since `firesFrom` reads all four). Delta is `null` whenever either side is
missing: a difference against no-reader is never printed as 0.

DECIDED (complete rows vs DONE-WHEN 1/3): every pair returns all 29 rows, each cell a
number or `'no reader yet'` — that is the completeness the row can honestly promise,
because DONE-WHEN 3 requires fields missing on *both* sides to exist and be counted
(`weather_heat_c` on this cut; unit means for pairs of unit-less regions). A literally
"present on at least one side for every field of every pair" catalogue would have to
drop weather and every mean, contradicting DONE-WHEN 3 and the brief's own field list.

DECIDED (self-compare): `compare(s, r, r)` returns identical A/B values, so every
present delta is exactly 0 and every winner is `null`; a no-reader field keeps delta
`null` rather than fabricating a measured 0 (same rule as missing-vs-zero above).

DECIDED (delta sign): `delta = B − A` ("B minus A"), so swapping the arguments negates
every delta and mirrors every winner A↔B. The bench aggregates follow the same names.

## API

`world_lab/pieces/region-compare/region-compare.mjs` (pure: no I/O, no DOM, no timers;
the snapshot is never mutated):

- `NO_READER` — the string `'no reader yet'`: the cell value on a side with no reader.
- `FIELDS` — frozen catalogue of the 29 compared fields, each
  `{field, group, direction}` with `direction` `'higher' | 'lower' | null` (neutral),
  in display order: units (8), quests (7), fires (7), machines (3), weather (4).
- `regionReadings(snapshot, regionId)` -> `{region, values}`: `region` is a copy of
  `{id, key, name}` from the snapshot's own `regions` list, else the contract's
  `REGIONS`; `values` maps every `FIELDS` entry to a finite number or `null`
  (no reader — see DECIDED missing-vs-zero). Unknown id throws `RangeError`;
  a missing/non-object snapshot throws `TypeError`.
  Field derivations (all filtered to `record.region === regionId`):
  - units: `units_total`, `units_working`/`units_waiting`/`units_stopped` by `alive`;
    `units_mean_rating`/`units_mean_score`/`units_mean_fail_rate`/`units_done_7d_mean`
    are means over the region's units reporting that numeric field, `null` if none do.
  - quests: `quests_total` and counts by `status` for every contract stage
    (`todo`, `claimed`, `blocked`, `done`, `void`); `quests_oldest_age_h` is the max
    reporting `age_h`, `null` if none report.
  - fires: `firesFrom(snapshot)` filtered to the region — `fires_total`, by level
    (`fires_red`, `fires_amber`) and by class/source (`fires_meter`, `fires_unit`,
    `fires_machine`, `fires_quest`); machine fires carry region R7 by the contract
    rule, inherited unchanged. All seven are `null` if any of
    meters/units/machines/quests is not an array or carries a malformed
    (non-object) entry, since `firesFrom` assumes contract-shaped records.
  - machines: `machines_total`, `machines_ok` (state matches
    `/^(ok|up|green|fresh)$/i`, the contract fire rule's ok-set), `machines_not_ok`.
  - weather: from the landed weather piece's `regionWeather(snapshot, regionId)` —
    `weather_load_pct` (mean load of reporting machines), `weather_heat_c` (hottest
    reporting machine), `weather_machines_reporting_load`,
    `weather_machines_reporting_heat`. All four `null` when the machines collection
    is absent; load/heat additionally `null` when no machine reported them (the
    reporting counts stay real integers then, including 0).
- `compare(snapshot, aId, bId)` -> `{a, b, rows, summary}`: `a`/`b` are the two
  region objects `{id, key, name}`; `rows` is one
  `{field, group, direction, a, b, delta, winner}` per `FIELDS` entry, where `a`/`b`
  are numbers or `NO_READER`, `delta` is `b − a` or `null`, and `winner` is `'A'`,
  `'B'` or `null` per the DECIDED winner rule. `summary` is
  `{fields, no_reader_cells, no_reader_both_fields, no_reader_a, no_reader_b,
  present_both, winners: {A, B, none}}` — `no_reader_both_fields` counts the rows
  missing on both sides (DONE-WHEN 3's counted fields, per pair).
- `compareAllPairs(snapshot)` -> `{pairs, summary}`: one `compare` per unordered pair
  in contract order (45 for R1..R10), plus an aggregate `summary`
  `{pairs, fields_per_pair, no_reader_count, no_reader_both_count, winners}` where
  `no_reader_count` sums `no_reader_cells` over all pairs.
- `renderText(result)` -> a header line
  (`<A id> (<A key>) vs <B id> (<B key>)`) plus one line per row
  (`<field> A=<a> B=<b> delta=<delta> winner=<A|B|->`), missing cells and deltas
  rendered as `no reader yet`, joined with `\n`, no trailing newline.

## Bench (measured 2026-12-16, run in world_lab/ with `node pieces/region-compare/bench.mjs`)

```
{"piece":"region-compare","pairs":45,"fields_per_pair":29,"no_reader_count":378,"no_reader_both_count":127,"reps":200,"ms_all_pairs":2.065,"ms_per_pair":0.046}
```

At the snapshot size (77 units, 239 jobs, 76 meters, 5 machines, 100 quests) one full
45-pair sweep (29 fields per pair, 1305 rows) takes roughly 2.0–2.5 ms idle (2.065 ms
measured above; 1.997–2.513 ms across four runs on this machine, node v22.23.5; slower
under parallel load in the checker run).
`no_reader_count` counts missing *cells* over all 45 pairs: the per-region no-reader
field counts on this cut are R1 6, R2 4, R3 2, R4 2, R5 4, R6 4, R7 5, R8 6, R9 6,
R10 3 (42 region-fields; each region sits in 9 pairs, so 42 × 9 = 378 cells — widths
are the unit means with no reporter, oldest-quest-age where a region has no quests,
weather load where no machine reported, and heat everywhere). Of those, 127 pair-fields
are missing on *both* sides (`no_reader_both_count`), counted independently in the
bench guard by recounting the rows before any timing is printed. `ms_all_pairs` is the
mean over 200 reps of one complete 45-pair sweep; the guard refuses to print unless
the pair count, fields per pair and both no-reader counts match that recount.

## Tests

`world_lab/test/region-compare.test.mjs` (node --test): every DONE-WHEN line against
the real snapshot plus synthetic snapshots for the missing-collection and direction
edges; purity (snapshot never mutated, repeat calls agree); refusals.

## Fix row t_261216070235740a1f (W-world-fix region-compare)

- **ASKS:** regionReadings/compare must not crash with RangeError when one region has
  ~2,000,000 quests with finite `age_h`; `quests_oldest_age_h` must return the max finite
  age instead. Fix only that defect; every other piece, src/feed/, data/ and existing
  test stays as-is.
- **BEST:** Replace the spread `Math.max(...xs)` (region-compare.mjs pre-fix :80) with a fused
  single-pass loop keeping the existing `isFiniteNum` filter and the null-on-no-reporter
  rule (null sentinel, `Math.max(max, v)` accumulation — preserves -0/+0 and negative
  maxima, no O(n) intermediate array, no argument-count limit). Loop idiom matches
  pieces/picking, minimap, layout and region-scoreboard single-pass aggregates;
  `meanOrNull` in the same file already uses reduce, but loop avoids a second pass.
- **DATA:** Verified in this checkout: `maxOrNull` at region-compare.mjs:77-81 (pre-fix) is the
  only spread-max in this piece; its sole caller is :146-147 (pre-fix; :149-150 post-fix) for `quests_oldest_age_h`;
  `isFiniteNum` (:59) filters NaN/Infinity/non-numbers before the max today. Real
  snapshot is tiny (100 quests), so the defect is latent there and needs a synthetic
  2,000,000-quest test. Repo-wide, weather.mjs:183 has the same shape over machines —
  out of scope for this row (FILES limits the fix to region-compare).
- **PLAN:** TDD: add a RED test in test/region-compare.test.mjs constructing
  2,000,000 R1 quests via the existing `synth`/`quest` helpers with a planted known max
  (never a spread oracle in the test), asserting `quests_total` and
  `quests_oldest_age_h` via one `regionReadings` call; watch it throw RangeError; then
  apply the loop fix; re-run the piece test, the full world_lab suite and
  `python3 -m pytest -q`.
- **DONE-10/10:** (1) RED test fails on old line with RangeError — G17. (2) Test passes
  on fix with exact planted max and total — G17. (3) Semantics preserved: null when no
  finite age reports, negative/finite filtering unchanged (existing tests) — G18.
  (4) Full world_lab suite green — G19. (5) `python3 -m pytest -q` green — G20.
  (6) README one-line fix note — G21. (7) No edit outside FILES — G22. (8) Bench still
  prints one JSON line — G23. (9) Independent checker + reviewer re-read diff — G24.
  (10) Commit scoped to FILES with row id — G22.

Fixed: `quests_oldest_age_h` no longer crashes with RangeError at ~2,000,000 finite ages — `maxOrNull` now scans in a loop instead of spreading into `Math.max(...xs)`.

## CONTRACT ASK

1. **A temperature field on machines.** The contract `Machine` has no heat field
   (`src/feed/contract.js:38-39`), already asked by the weather piece, so
   `weather_heat_c` is `'no reader yet'` on both sides of every pair on this cut.
   Engine: add a heat reading (e.g. `heat_c`, nullable like the other telemetry) to
   the machines feed; the compare then picks it up through `regionWeather` unchanged.
2. **Completed quests beyond the open-rows cut.** `quests_done`/`quests_void` count
   0 because the snapshot's quests source is "board (open rows)"
   (`data/snapshot/world.json` sources) — the reader exists for the collection, but
   the cut carries no finished rows, so no region can ever win `quests_done` from
   this snapshot. Engine: a done-rows source (or a per-region done count with
   source/at) if completion should be comparably real.
3. **The G-18 scoreboard/readings shape, when it lands.** This piece re-derives
   per-region readings from the contract collections because G-18 was absent at
   build time. Engine: confirm the landed shape's field names so the Suite port can
   read G-18 readings directly instead of this piece's catalogue.
