# piece: inventory-r5 — the R5 THE PHONES inventory panel

STUDY-QUALITY 12-10 (stale info is poison). Sources dated; anything outside its window sits under History.

## STUDY note (FIRST-GO, five parts, written before the first code line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured in this checkout on 2026-12-16:
`ls tools/test_study_door.py` -> absent (No such file or directory), the same absence the sibling fires piece
records (`pieces/fires/README.md:7-11`). Per that precedent the note ships inside the deliverable (this file)
and the operative checks are the row CHECK, the full `node --test` suite and `python3 -m pytest -q`; no claim
is made that the named door test passes.

- **ASKS:** Build the R5 THE PHONES inventory panel as its own piece in `world_lab/pieces/inventory-r5/`:
  export `panelData(snapshot, regionId)` returning `{region, readings, fires, moves}` — readings one per
  unit/job/meter/machine/quest of the region present in the snapshot, each `{"name", "value", "source", "at"}`
  with source/at from `snapshot.sources` (never invented; a collection with no source flagged
  `missing-source`); fires exactly `firesFrom(snapshot)` filtered to the region; moves the plan section 2
  move names for the region as data only (nothing executed). Export `renderText(panel)` returning one line
  per reading `"<name> = <value> [<source> @ <at>]"`, plain text, no DOM. Tests for every rule, a bench
  printing one JSON line, and this README. No edit outside the row's FILES (this folder plus
  `world_lab/test/inventory-r5.test.mjs`); a contract change becomes a CONTRACT ASK below.
- **BEST:** Reuse the engine's contract, never rebuild it: region list, collections and `firesFrom` come from
  `src/feed/contract.js` (`REGIONS` :13-24 with R5 `phones` :18, `COLLECTIONS` :30, `firesFrom` :102-119,
  "a piece may show fires better, never find fewer" :97-98). Source lookup follows the sibling hud piece:
  sources are keyed by collection, never by region, and a missing entry yields a flagged unknown instead of
  an invented one (`pieces/hud/format.js:77-103`, `sourceOf`). Folder/bench/test conventions copy the four
  sibling pieces (one JSON bench line with `piece` first, real snapshot at module top of tests,
  `node:test` + `node:assert/strict` — `test/contract.test.mjs:1-6`, `pieces/hud/bench.mjs:20`).
  No inventory piece exists yet to copy (measured 2026-12-16: `world_lab/pieces/` holds only feed, fires,
  hud, replay), so this piece sets the inventory pattern for the other nine region rows.
- **DATA:** Measured from the real snapshot (`world_lab/data/snapshot/world.json`, cut 2026-12-15T19:34:26Z)
  on 2026-12-16: 77 units, 239 jobs, 76 meters, 5 machines, 100 quests. R5 THE PHONES holds 10 entities —
  3 units (`phone_honor`, `phone_s23`, `phone_s7`, all `phone_seat`/`working`), 5 jobs (`phone_seats`,
  `phone_adb_keep`, `phone_keep`, `phone_idle_alarm`, `phone_fill`), 2 meters (`phone_seats` value null,
  `phone_judge` value 0.813, both GREEN), 0 machines, 0 quests. Sources by collection: units `agent table`
  @ 2026-12-15T19:31:27Z, meters `vitals` @ 2026-12-15T18:43:52Z, machines `machines feed`
  @ 2026-12-10T22:09:52Z, jobs `job table` @ "" (a name but no read time), quests `board (open rows)`
  @ snapshot time. `firesFrom` on the real snapshot gives zero R5 fires (24 total; the `phones_4` machine
  fire is forced to R7 by `contract.js:112`). Plan section 2 move names are NOT in this repo: the plan lives
  at `hub engine/current/plan/world-master-plan.md` (`contract.js:2`), outside the clone — a repo-wide grep
  for move names finds none, so the moves list is named from the R5 phone operations present in the
  snapshot and confirmed via CONTRACT ASK 1 below. Environment measured 2026-12-16: node v22.23.5.
- **PLAN:** TDD, one rule at a time, each test watched red first. (1) `panelData(snapshot, regionId)` in
  `panel.mjs`: validate the region against contract `REGION_IDS`, walk `COLLECTIONS` in contract order,
  keep records with `region === regionId`, name each reading `<singular>:<id>` (unit/job/meter/machine/
  quest, mirroring `firesFrom` ids so the `phone_seats` job/meter collision stays distinct), value = the
  record's state field (unit `alive`, job `enabled`, meter `value`, machine `state`, quest `status`),
  source/at copied from `snapshot.sources[collection]`; when a collection's source has no name or no read
  time, copy the name if recorded, set `at: null` (never invented) and flag `missingSource: true` with
  source `missing-source` only when no name is recorded. (2) fires = `firesFrom(normalised snapshot)`
  filtered to the region — the reference rule itself, never a reimplementation. (3) moves = a frozen
  per-region data table (R5 only in this piece; other regions `[]`), returned as a fresh copy so nothing
  executes and callers cannot poison the table. (4) `renderText(panel)` joins one
  `"<name> = <value> [<source> @ <at>]"` line per reading. (5) bench builds all ten regions' panels and
  prints one JSON line with the R5 reading count and ms per all-ten build, guarded against a shrunk count.
  (6) This README's measured numbers, then the commit.
- **DONE-10/10:** (1) `panelData` lists every R5 entity and none from other regions, counts cross-checked
  against the snapshot in the test — gate G1. (2) every reading carries source/at from `snapshot.sources`;
  a source-less collection yields a `missing-source`-flagged reading, never a made-up one — gates G2/G3.
  (3) fires are exactly the region fires from `firesFrom`; moves are strings only, nothing executed —
  gates G4/G5. (4) `renderText` emits one shaped line per reading — gate G6. (5) bench prints one JSON
  line `{"piece": "inventory-r5", ...}` with R5 readings and ms for all ten regions — gate G7.
  (6) `cd world_lab && npm ci --ignore-scripts && node --test "test/*.test.mjs"` passes and
  `python3 -m pytest -q` passes with no edit outside FILES — gates G8/G9/G10. Remaining: G11 this README
  (API + measured numbers), G12 the commit.

## API

`world_lab/pieces/inventory-r5/panel.mjs`:

- `panelData(snapshot, regionId)` -> `{region, readings, fires, moves}`:
  - `region` — the region id echoed back (`'R5'` for this piece; any contract id `R1`..`R10` builds).
  - `readings` — one entry per unit/job/meter/machine/quest record of the region present in the
    snapshot, in contract collection order then snapshot order, each exactly
    `{name, value, source, at}`. `name` is `<singular>:<id>` (`unit:`, `job:`, `meter:`, `machine:`,
    `quest:` — mirroring `firesFrom` ids, so the `phone_seats` job and meter stay distinct) and
    `value` is the record's state field (unit `alive`, job `enabled`, meter `value`, machine
    `state`, quest `status`; a null meter value stays null). `source`/`at` are copied from
    `snapshot.sources[<collection>]` — sources are keyed by collection, never by region.
  - Missing source: when a collection's source has no name or no read time, a recorded name is kept
    (`job table`), `at` becomes `null` (never an invented time) and the reading gains
    `missingSource: true`; with no recorded name at all, `source` reads `'missing-source'`. Clean
    readings carry exactly the four keys; flagged ones carry the flag as a fifth. On the cut
    snapshot the five R5 job readings are flagged this way (`sources.jobs.at` is `""`).
  - `fires` — `firesFrom(snapshot)` filtered to this region, exactly the contract rule's fires
    (the contract assigns every machine fire region R7 regardless of the record's own region,
    so a machine fire never burns in R5).
  - `moves` — the region's move names as a fresh string array, data only; nothing is executed.
    Only R5 carries moves in this piece (see CONTRACT ASK 1); other regions return `[]` until
    their own inventory pieces land.
  Throws `TypeError` for a missing snapshot and `RangeError` for a non-contract region id.
  Missing collections/sources in a partial snapshot read as empty/flagged, never invented.
- `renderText(panel)` -> one `"<name> = <value> [<source> @ <at>]"` line per reading, joined with
  `\n`, no trailing newline, empty string for no readings. Pure text over `panel.readings` — no DOM,
  no renderer — so a Suite port is a copy. Null values/times print as `null`.
- `MOVES_BY_REGION` — the frozen per-region move table (`R5`: `wake_phone_seat`, `fill_phone_seat`,
  `keep_phone_awake`, `phone_adb_keepalive`, `check_phone_idle`), returned by `panelData` as a copy.

The R5 panel of the cut snapshot renders (source times as cut 2026-12-15):

```
unit:phone_honor = working [agent table @ 2026-12-15T19:31:27Z]
unit:phone_s23 = working [agent table @ 2026-12-15T19:31:27Z]
unit:phone_s7 = working [agent table @ 2026-12-15T19:31:27Z]
job:phone_seats = false [job table @ null]
job:phone_adb_keep = false [job table @ null]
job:phone_keep = true [job table @ null]
job:phone_idle_alarm = true [job table @ null]
job:phone_fill = false [job table @ null]
meter:phone_seats = null [vitals @ 2026-12-15T18:43:52Z]
meter:phone_judge = 0.813 [vitals @ 2026-12-15T18:43:52Z]
```

## Bench (measured 2026-12-16, run in world_lab/ with `node pieces/inventory-r5/bench.mjs`)

```
{"piece":"inventory-r5","region":"R5","readings":10,"regions":10,"reps":200,"ms":0.76,"snapshot":{"units":77,"jobs":239,"meters":76,"machines":5,"quests":100}}
```

At the snapshot size (the real world cut 2026-12-15: 77 units, 239 jobs, 76 meters, 5 machines,
100 quests): building all ten regions' panels (plus rendering the R5 panel) takes 0.76 ms mean per
all-ten build over 200 reps (repeated runs on the bench machine measured 0.56–1.0 ms depending on
load). `readings` is
the R5 panel's reading count (10 = 3 units + 5 jobs + 2 meters + 0 machines + 0 quests), guarded
in the bench against the count cross-checked straight from the snapshot, and the ten panels' fires
are guarded to partition `firesFrom` exactly. Each `panelData` call runs the contract's `firesFrom`
once, so an all-ten build pays that rule ten times — the honest cost of the per-region API.

## Tests

Every rule of the brief has a test in `world_lab/test/inventory-r5.test.mjs` (11 tests, node --test,
the repo's convention): R5 completeness cross-checked against the snapshot (and none from other
regions), source/at provenance per collection, the missing-source flag (deleted source and blank
name), fires exactly from `firesFrom` (real and synthetic, including the R7 machine quirk), moves
strings-only and copy-fresh, the renderText shape (real lines plus a hand-built panel), per-collection
values (including machine/quest synthetics), unknown-region/missing-snapshot rejection, the
all-ten-regions partition of readings and fires, malformed-record tolerance, and snapshot purity.

## CONTRACT ASK

1. Plan section 2 move names for R5: the plan file (`hub engine/current/plan/world-master-plan.md`,
   `contract.js:2`) is outside this repo, so this piece names R5 moves from the phone operations present in
   the snapshot (the `phone_fill`, `phone_keep`, `phone_adb_keep`, `phone_idle_alarm`, `phone_seats` jobs).
   Engine: confirm or replace `MOVES_BY_REGION.R5` with the plan's exact names — it is one data table.
2. The jobs source records a name but no read time (`sources.jobs.at` is `""` in the cut), so job readings
   cannot show an age; a feed row with the jobs read time (or a `source` fire kind for a dateless/stale
   source, as the fires piece also asks) belongs in the contract — engine decides. Engine: also confirm
   this piece's flag shape for an incomplete source — a fifth `missingSource: true` key with the recorded
   name kept and `at: null`, versus the literal `source: "missing-source"` for every incomplete source.
3. `firesFrom` hardcodes a machine fire's region to `R7` (`contract.js:112`) instead of the machine
   record's own `region`; a phones machine's fire therefore never lands in R5. Unifying them is an engine
   change (also flagged by the fires piece).
