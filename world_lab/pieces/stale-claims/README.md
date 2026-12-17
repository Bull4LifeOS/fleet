# piece: stale-claims — stale claimed quests from the journal (W-world-g44)

STUDY-QUALITY 12-10 (stale info is poison). Sources dated; anything outside its window sits under History.

## STUDY note (FIRST-GO, five parts, written before the first code edit on this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured in this checkout on
2026-12-16: `ls tools/test_study_door.py` -> absent, the same absence the quests piece records
(`pieces/quests/README.md`, STUDY note). Per that precedent the note ships inside the deliverable
(this file) and the operative checks are the row CHECK, the full `node --test "test/*.test.mjs"`
suite and `python3 -m pytest -q`; no claim is made that the named door test passes.

- **ASKS:** Build the stale-claims piece in `world_lab/pieces/stale-claims/`: from journal stage
  events (contract deltas, `src/feed/contract.js:46-47`) list claimed quests whose stage has not
  moved for longer than a stated threshold (last stage-change time per quest), oldest-stale first
  with seat, stage and dwell-at-read-time. Threshold is data, stated in README.md, boundary tested
  both sides. Quests with no stage history are "no reader yet", counted, never called stale by
  guess. Tests for every rule in `world_lab/test/stale-claims.test.mjs`, a bench that prints one
  JSON line, and this README. No edit outside FILES; never edit `world_lab/src/feed/` or
  `world_lab/data/` — a contract need becomes a CONTRACT ASK below.
- **BEST:** Reuse-after-audit, not rewrite. Stage history is read by reusing `stageHistoryFromDeltas`
  from the quest-card piece (`pieces/quest-card/quest-card.mjs:181-212`), never editing its folder;
  regions/statuses come from the engine contract (`QUEST_STATUS`, `contract.js:29`) not a copy here.
  Boundary convention follows the in-tree stale/overdue precedent: strict `>` (dwell == threshold is
  not stale), unknown/unreadable dwell is null and never treated as stale
  (`superleader/fleet_aging.py:431`, `superleader/status.py:483`, `pieces/perf-hud/perf-hud.mjs:122`,
  `pieces/quests/quests.mjs:47-52`). The row brief's wave-2 brief and engine charter
  (`engine/current/plan/world-wave2-brief.md`, charter 12-16) are referenced by the row but absent
  from this clone, so this piece is built against the row's self-contained DONE WHEN and FILES.
- **DATA:** Measured 2026-12-16 on this clone. Real snapshot `world_lab/data/snapshot/world.json`
  (cut 2026-12-15T19:34:26Z): 100 open quests, 33 claimed / 67 todo / 0 blocked. The snapshot holds
  only current `status`/`age_h` (filing age, `tools/snapshot.py:163-180`); it carries no journal, so
  claim-dwell staleness is measured on a synthetic journal in the bench and tests, not on the
  snapshot. Bench: 40 quests x 10,000-event journal, pinned read time; claimed_quests_read 14,
  stale_count 6, no_reader_count 23, ms ~109 per aggregation (see Bench). Boundary measured:
  dwell == 48h not stale, dwell 50h stale, dwell_h exact at the pinned read time.
- **PLAN:** TDD, one rule at a time, each test watched red first. (1) `staleClaims(input, opts?)`
  reusing `stageHistoryFromDeltas`: collect quest ids from baseSnapshot + coll=quests delta ops,
  read each history, stale iff status 'ok', current stage 'claimed', and finite `current_dwell_h`
  strictly greater than `threshold_h`; no-history -> no-reader counted, never stale; non-claimed
  current stages never appear. (2) Ordering: longest-stale first, tie-break by id ascending; dwell
  exact at pinned read time. (3) Re-claim restarts dwell from the new claim event; a quest that
  moved stage recently drops off. (4) Bench: 10,000-event journal, one JSON line `piece` first,
  guarded (throws before printing if counts wrong), ms for one aggregation. (5) This README with
  measured numbers, then the commit.
- **DONE-10/10:** (1) planted quest crosses threshold at/after boundary both sides, non-claimed
  never appear — tests pass; (2) ordering longest-stale first, tie-break by id, dwell exact at
  pinned read time — tests pass; (3) recently-moved quest drops off, re-claimed restarts dwell —
  tests pass; (4) no-stage-history quests counted no-reader, never stale — tests pass;
  (5) `node pieces/stale-claims/bench.mjs` prints one JSON line `{"piece": "stale-claims", ...}`
  with claimed_quests_read, stale_count, no_reader_count, ms for a 10,000-event journal — verified;
  (6) `node --test "test/*.test.mjs"` and `python3 -m pytest -q` pass with no edit outside FILES
  — verified; (7) this STUDY note ships in this README; (8) README states API and measured numbers;
  (9) work committed on the row branch.

## What it does

Reads journal stage events (contract deltas filtered to `coll === 'quests'`) and, for every quest
(id from the base snapshot and from delta ops), reports the claimed quests whose stage has not
moved for longer than the stated threshold at a pinned read time. Output is ordered oldest-stale
first (deterministic tie-break by id) with seat (the quest's assignee), stage and dwell-at-read-time.

Rules carried by the piece:
- A quest is stale iff it has at least one stage event (`status: 'ok'`), its current stage is
  `'claimed'`, and `current_dwell_h` is a finite number strictly greater than `threshold_h`.
- Quests with no stage history read `'no reader yet'`, are counted (`no_reader_count`), and are
  never listed as stale — staleness is never guessed.
- Non-claimed current stages (todo, blocked, done, void, or removed) never appear.
- A re-claimed quest restarts its dwell from the new claim event; a quest that moved stage recently
  drops off the list.
- Unknown/unreadable dwell (read pin missing or earlier than the last event) reads as not stale.
- Pure: no I/O, no wall clock (read time pinned by the caller, defaulting to the snapshot cut),
  no state; frozen output; inputs never mutated.
- Threshold is data: `STALE_THRESHOLD_H = 48` hours, stated here, strict `>`; configurable per call
  via `opts.threshold_h` (an unusable threshold falls back to the stated default).

## API

`world_lab/pieces/stale-claims/stale-claims.mjs`:

- `STALE_THRESHOLD_H` — `48` (hours), the stated default threshold.
- `NO_READER` — `'no-reader'`; `NO_READER_YET` — `'no reader yet'`; `CLAIMED` — `'claimed'`.
- `staleClaims(input, opts?)` (aliases: `staleClaimedQuests`, `buildStaleClaims`)
  -> frozen result. `input` is a contract delta array or an object carrying `deltas`/`journal`/
  `events`/`ops`, plus optional `baseSnapshot`, `at`/`readAt`, `threshold_h`. `opts`: same keys.
  Result: `{quests_read, claimed_read, stale_count, no_reader_count, threshold_h, read_at,
  stale: [{id, seat, stage, dwell_h, read_at}]}`.
  - `quests_read` — every quest read (base snapshot ids + delta op ids).
  - `claimed_read` — quests with stage history whose current stage is 'claimed' (evaluated for staleness).
  - `stale_count` — subset of `claimed_read` whose dwell strictly exceeds `threshold_h`.
  - `no_reader_count` — quests with no stage history (counted, never stale).
  - `stale` — ordered longest-stale first, tie-broken by id ascending; each entry: `{id, seat,
    stage: 'claimed', dwell_h, read_at}` (seat is the base snapshot quest's `assignee`, or null).
- Default export object: `{staleClaims, staleClaimedQuests, buildStaleClaims, STALE_THRESHOLD_H,
  NO_READER, NO_READER_YET, CLAIMED}`.

## Bench (measured 2026-12-16)

Run: `node pieces/stale-claims/bench.mjs` (from world_lab/) prints one JSON line:

{"piece":"stale-claims","quests_read":40,"claimed_quests_read":14,"stale_count":6,
 "no_reader_count":23,"threshold_h":48,"read_at":"2026-12-24T08:00:00.000Z","ms":109.04,
 "ms_per_run":109.04,"quests_seen":200,"events":10000,"quests":40,
 "snapshot":{"units":77,"jobs":239,"meters":76,"machines":5,"quests":40}}

A 40-quest x 10,000-event journal aggregates in ~109 ms in this run (the JSON shape and the guard
are the contract, not the last digit). The bench's guard refuses to print a rate unless
quests_read == 40, claimed_read == 14, stale_count == 6 and no_reader_count == 23, so the measured
rate is a rate for a correct result.

## Tests

`world_lab/test/stale-claims.test.mjs` (node --test): threshold stated and strict boundary both
sides (dwell == 48h not stale, dwell above it stale), non-claimed stages never appear, ordering
longest-stale first with deterministic tie-break by id, dwell exact at pinned read time, recently
moved quest drops off, re-claimed restarts dwell from the new claim event, no-stage-history quests
counted no-reader and never stale, mixed-pool counts/ordering/seat, unknown/unreadable dwell never
stale, object input form, input non-mutation and frozen output, and bench single JSON line.

## CONTRACT ASK

None. The piece reads the contract delta shape (`src/feed/contract.js:46-47`) and `QUEST_STATUS`
(`contract.js:29`) and reuses `stageHistoryFromDeltas` from the quest-card piece; no contract or
feed change is needed. If the feed later carries per-quest `claimed_at` or claim durations, the
threshold should be re-derived from claim-to-complete times; engine decides.

## History

- 2026-12-16: piece built (row t_261216100143072021). Boundary convention strict `>` per the
  in-tree stale/overdue precedent (superleader/fleet_aging.py, superleader/status.py,
  pieces/perf-hud, pieces/quests).
- 2026-12-17: fixed a single contract delta as the input object having its `at` (the delta's event timestamp) misread as the pinned read time, which zeroed dwell and hid stale quests; the ops carrier now takes its read pin from `opts.at` or the snapshot cut.
