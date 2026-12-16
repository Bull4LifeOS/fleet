# piece: inventory-r2 — the R2 THE BOT AND THE FUND inventory panel

## STUDY note (FIRST-GO, five parts, written before the first code line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; it is absent in this checkout
(measured 2026-12-16: no such file under `tools/`), so per the `pieces/fires/README.md` precedent the note
ships inside this deliverable and the operative checks are the row CHECK and the full test suites.

- **ASKS:** Build the R2 inventory panel as its own piece in `world_lab/pieces/inventory-r2/`: export
  `panelData(snapshot, regionId)` -> `{region, readings, fires, moves}` where readings are one entry per
  unit/job/meter/machine/quest of the region present in the snapshot, each `{name, value, source, at}`
  with source/at from `snapshot.sources` (never invented; a collection with no source flags
  `missing-source`); fires are `firesFrom(snapshot)` filtered to the region; moves are the plan section 2
  move names for the region as data only (this piece executes nothing and proposes no action on the bot or
  the fund — R2 is read-only). Export `renderText(panel)` -> one line per reading,
  `"<name> = <value> [<source> @ <at>]"`, plain text, no DOM. Tests for every rule, a bench printing one
  JSON line, and this README. No edit outside the row's FILES; a contract change goes under CONTRACT ASK.
- **BEST:** Reuse the engine's contract, never rebuild it: `REGIONS`/`REGION_IDS`/`COLLECTIONS` and
  `firesFrom` come from `world_lab/src/feed/contract.js` (the same import sibling pieces use, e.g.
  `pieces/fires/fires.mjs`); source lookup follows the `pieces/hud/format.js` convention — sources are
  keyed by collection, never by region, and a missing entry is flagged, never guessed. Conventions (folder
  layout, role-named module, bench JSON line, test style) copy the four landed pieces on main.
- **DATA:** Measured 2026-12-16 from the real snapshot (`world_lab/data/snapshot/world.json`, cut
  2026-12-15T19:34:26Z, 77 units / 239 jobs / 76 meters / 5 machines / 100 quests): R2 has exactly 6
  entities — 1 unit (`bot`, alive `waiting`), 4 jobs (`funding_daily`, `twin_weekly`, `bot_measures`,
  `sim_fidelity_daily`, all enabled), 1 meter (`live_stale`, value 0, AMBER), 0 machines, 0 quests.
  `snapshot.sources` names all five collections; `jobs` names "job table" with an empty `at` (kept
  faithfully, never filled in). No per-region move list exists anywhere in this checkout (searched
  2026-12-16: the plan cited at `contract.js:2` is external and absent; R2's canonical region name is
  "The bot and the fund (read only)"), so no move name is invented — see CONTRACT ASK.
- **PLAN:** TDD, one rule at a time, each test watched red first. (1) `panelData` over the five contract
  collections in contract order: one reading per entity of the region, `name` = record id, `value` = the
  record's headline field per collection (units `alive`, jobs `enabled`, meters `value`, machines `state`,
  quests `status`), `source`/`at` from `snapshot.sources[collection]` or the `missing-source` flag.
  (2) `fires` = `firesFrom(snapshot)` filtered to the region; `moves` = the region's data-only move names
  (R2: none, read-only). (3) `renderText` joins one formatted line per reading. (4) bench: time building
  all ten regions' panels on the real snapshot, guard on the total reading count. (5) this README with
  measured numbers, then the row CHECK and commit.
- **DONE-10/10:** (1) R2 panel lists exactly the 6 R2 entities and no others, counts cross-checked against
  the snapshot in the test. (2) Every reading's source/at equals `snapshot.sources` for its collection; a
  synthetic no-source collection reads `missing-source`/`null`, never a made-up source — tests. (3) `fires`
  deep-equals `firesFrom(snapshot)` filtered to R2 (`meter:live_stale`); `moves` are strings only — tests.
  (4) `renderText` emits one `"<name> = <value> [<source> @ <at>]"` line per reading, exact-line tests.
  (5) `node pieces/inventory-r2/bench.mjs` prints one JSON line with R2 readings and ms to build all ten
  panels. (6) `cd world_lab && npm ci --ignore-scripts && node --test "test/*.test.mjs"` and
  `python3 -m pytest -q` pass with no edit outside FILES.

## API

`world_lab/pieces/inventory-r2/panel.js`:

- `panelData(snapshot, regionId)` -> `{region, readings, fires, moves}`:
  - `region` — a copy of the region record `{id, key, name}` (from `snapshot.regions`, else the contract's
    `REGIONS`). An unknown region id throws `RangeError`; a missing snapshot throws `TypeError`.
  - `readings` — one entry per unit/job/meter/machine/quest of this region present in the snapshot, in
    contract collection order (`units, jobs, meters, machines, quests`), snapshot order within a
    collection. Each reading is exactly `{name, value, source, at}`: `name` is the record id, `value` is
    the record's headline field (`alive` for units, `enabled` for jobs, `value` for meters, `state` for
    machines, `status` for quests — copied as-is, `null` stays `null`, never computed), and
    `source`/`at` are `snapshot.sources[collection].name` / `.at` verbatim. A collection whose source
    entry is absent or has no name yields `source: "missing-source"`, `at: null` — flagged, never invented
    (an empty `at` with a named source, as the snapshot's jobs feed, is kept empty).
    `MISSING_SOURCE` exports the flag string.
  - `fires` — `firesFrom(snapshot)` filtered to this region, exactly.
  - `moves` — the move names for this region as plain strings, data only; nothing is executed. R2 is
    read-only, so its list is empty (see CONTRACT ASK). A fresh array is returned per call.
- `renderText(panel)` -> one line per reading, `"<name> = <value> [<source> @ <at>]"`, joined with `\n`
  (no trailing newline; an empty panel renders `""`). Plain text, no DOM, no renderer. A panel without a
  readings array throws `TypeError`.

The piece never mutates the snapshot it reads, and never proposes an action on the bot or the fund.

## Bench (measured 2026-12-16, run in world_lab/ with `node pieces/inventory-r2/bench.mjs`, node v22.23.5)

```
{"piece":"inventory-r2","readings":6,"regions":10,"reps":2000,"ms_build_all_10":0.084,"ms_per_panel":0.008,"snapshot":{"units":77,"jobs":239,"meters":76,"machines":5,"quests":100}}
```

Three runs measured 0.082–0.084 ms to build all ten regions' panels on the real snapshot (2000 reps
each, timer around the builds only), i.e. about 0.008 ms per panel. `readings` is the R2 panel's count
(6: 1 unit, 4 jobs, 1 meter). The bench guards itself: it refuses to print a rate unless the R2 panel
matches the snapshot's R2 entity count and the ten panels together carry exactly one reading per
snapshot entity (497).

## Tests

Every rule above has a test in `world_lab/test/inventory-r2.test.mjs` (node --test, the repo's convention):
R2 counts cross-checked against the snapshot, no entity from another region, source/at equality per
collection, the empty jobs `at` kept faithful, missing-source flagging on synthetic snapshots, fires
exactly the filtered reference rule, moves strings-only, exact render lines and line-shape, unknown-region
and bad-input errors, purity over the input snapshot, and an empty-region panel.

## CONTRACT ASK

1. Per-region move names (plan section 2) are not in this checkout: the plan file cited at
   `src/feed/contract.js:2` is external, and `REGIONS` carries only `id`/`key`/`name`. This piece therefore
   invents no move name — R2, whose canonical name is "The bot and the fund (read only)", returns
   `moves: []`. If plan section 2 names data-only moves for R2 (or any region), the list belongs in the
   contract (e.g. a `moves` field per region) and this piece will read it from there.
2. `firesFrom` hardcodes a machine fire's region to `R7` (`src/feed/contract.js:113`) instead of the
   machine record's own `region`; this panel inherits that rule unchanged.
3. The snapshot's `sources.jobs.at` is an empty string (`"job table"` names no read time), so job readings
   render `[job table @ ]`. The feed naming the jobs read time (or omitting the entry, which this panel
   flags `missing-source`) belongs to the snapshot cut, not to this piece.
