# piece: fires — the fire layer

STUDY-QUALITY 12-10 (stale info is poison). Sources dated; anything outside its window sits under History.

## STUDY note (FIRST-GO, five parts, written before the first code line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured in this checkout on 2026-12-16:
`find tools -name test_study_door.py` -> absent (exit 0, no hit), the same absence the landing studies record
(`studies/git24-wave279-landing-1213.md:21-26`, `studies/git35-verdict-wave28-ordering-1214.md:19`). Per that
precedent the note ships inside the deliverable (this file) and the operative checks are the row CHECK, the full
`node --test` suite and `python3 -m pytest -q`; no claim is made that the named door test passes.

- **ASKS:** Build the fire layer as its own piece in `world_lab/pieces/fires/`: from `contract.firesFrom(snapshot)`
  (never fewer fires than that rule) add age (first seen, from the updates), a size that grows with age and level, a
  per-region total, and a "who is on it" link (a quest whose title names the meter, else the region). Export
  `fireState()` with `.update(snapshot, at)` -> `[{id, region, level, age_s, size, owner}]`. Tests for every rule in
  `world_lab/test/fires.test.mjs`, a bench that prints one JSON line with ms per update, and this README. No edit
  outside the row's FILES (`W-world-fires.md:31-34`); a contract change becomes a CONTRACT ASK below, never an edit
  to `src/feed/`.
- **BEST:** Reuse, never rebuild. The floor rule is the engine's own `firesFrom` (`src/feed/contract.js:102-119`,
  dated 12-15) — the piece calls it and adds around it; "a piece may show fires better, never find fewer"
  (`contract.js:97-98`). Conventions come from the three sibling pieces on origin/main (probed 2026-12-16):
  `pieces/hud/bench.mjs` (one JSON line, `piece` key first, snapshot read with `new URL(...)`), `pieces/hud/format.js`
  (role-named module, not index.mjs), `test/*.test.mjs` style (`node:test`, `node:assert/strict`, real snapshot at
  module top, sync tests — `test/contract.test.mjs:1-31`). Nothing similar exists to copy inside this burst's
  worktrees (measured: no `world_lab/pieces/` on any sibling branch), so the piece folder starts fresh but the
  conventions above are the contract.
- **DATA:** Measured from the real snapshot (`world_lab/data/snapshot/world.json`, cut 2026-12-15T19:34:26Z) with
  `firesFrom` on 2026-12-16: 24 fires = 18 meter (3 RED: card_parity R1, strength_gap R4, free_power R4; 15 AMBER) +
  4 stopped units (engine_standin, free_engine, mira in R4; site2 in R3) + 2 machines not ok (box, phones_4, both
  forced to R7 by `contract.js:113`); 0 blocked-quest fires. By region: R4 8, R8 5, R7 4, R1 2, R2 1, R3 2, R10 2
  (sums to 24). Quest titles name a meter id only twice, both incidental (broadcast, laptop_load) — no RED meter is
  named in the snapshot, so the owner link's title-match path is tested on synthetic snapshots and rule-checked over
  the real one. Environment measured 2026-12-16: node v22.23.5, npm 10.9.9, `npm ci --ignore-scripts` exit 0 from the
  local npm cache.
- **PLAN:** TDD, one rule at a time, each test watched red first. (1) `fireState(options)` returns a state object
  holding `firstSeen = Map(fireId -> epochMs)`; `.update(snapshot, at)` calls `firesFrom(snapshot)`, primes unseen
  ids at `at` (age_s = 0), ages the rest as `(now - firstSeen)/1000`, drops ids no longer burning (so a returning
  fire is born with age_s = 0 again), and returns exactly `{id, region, level, age_s, size, owner}`. (2) The size
  rule `sizeOf(level, age_s) = base[level] * (1 + age_s/3600)`, base = RED 4, AMBER 1: it grows with age and with
  level, no cap of the piece's own. (3) `.totals()` -> one `{region, fires, size}` per region in contract order,
  zeros included, sums equal to the fires. (4) Owner: a quest (any status) whose title names the fire's ref, matched
  case-insensitively with `_`/space variants, claimed first then snapshot order; else the fire's region. (5) bench:
  N updates on the real snapshot with `at` advancing one minute per call, reporting ms per update. (6) This README
  with measured numbers, then the commit.
- **DONE-10/10:** (1) every RED meter of the snapshot is a fire — test + gate G1; a meter turning GREEN by a delta
  puts its fire out — test + gate G2. (2) age grows across updates and resets when a fire goes out and comes back —
  tests + gate G3. (3) region totals equal the sum of their fires — test + gate G4. (4) `node pieces/fires/bench.mjs`
  prints one JSON line with ms per update at the snapshot size — gate G6. (5) `npm ci --ignore-scripts &&
  node --test "test/*.test.mjs"` passes and `python3 -m pytest -q` passes with no edit outside FILES — gates G7/G8.
  Remaining gates: G5 the whole piece test file, G9/G10 this README, G11 the commit.

## API

`world_lab/pieces/fires/fires.mjs`:

- `fireState()` -> a fire state instance:
  - `.update(snapshot, at?)` -> `Fire[]` (`{id, region, level, age_s, size, owner}`), one entry per fire of
    `firesFrom(snapshot)` plus nothing fewer; `at` is an ISO time or epoch ms (default: `snapshot.at`);
    `age_s` is seconds since the update that first saw the fire (0 at birth, reset when a fire goes out and comes
    back), `size` follows the size rule, `owner` is the id of a quest whose title names the fire (claimed first,
    then snapshot order) else the fire's region id.
  - `.totals()` -> `{region, fires, size}[]` for every region in contract order: `fires` counts the region's fires
    and `size` sums them, so a total is exactly its fires.
  - `.fires()` -> the last update's fire list; `.seen()` -> the live first-seen map (fireId -> epoch ms).
- `sizeOf(level, age_s)` -> the size rule, exported for benches and tests.

The piece never edits the engine's contract or snapshot; it adds nothing outside `pieces/fires/` and its test file.

## Bench (measured 2026-12-16, run in world_lab/ with `node pieces/fires/bench.mjs`)

```
{"piece":"fires","updates":2000,"ms_per_update":0.404,"cold_ms_per_update":0.328,"fires_seen":47333,
 "fires_in_snapshot":24,"snapshot":{"units":77,"jobs":239,"meters":76,"machines":5,"quests":100}}
```

At the snapshot size (the real world cut 2026-12-15: 77 units, 239 jobs, 76 meters, 5 machines, 100 quests): one
update is 0.40 ms warm (one live fireState, a deterministic 3-stage rotation that pays for a fire going out, a
fire being born and the set returning unchanged) and 0.33 ms cold (a fresh fireState per update, the priming
path). The rotation found 24 fires in the real snapshot, the same count as the reference rule - the bench's
guard refuses to print a rate for a shrunken fire set. The first version re-normalized every quest title once
per fire (24 fires x 100 titles); indexing the titles once per update took the update from 2.31 ms to 0.40 ms
(measured both, same bench), which is why the quest index exists.

## Tests

Every rule of the brief has a test in `world_lab/test/fires.test.mjs` (node --test, the repo's convention): the
RED-meter floor and the GREEN-by-delta put-out, age growth and reset, the size rule (age and level), region totals
equal to their fires, the owner link (title match and region fallback), the six-field fire shape, `at` formats,
non-negative age, and purity over the input snapshot.

## CONTRACT ASK

1. The contract itself names a fire kind it does not compute: "a stale source is a fire" (`src/feed/contract.js:6`;
   the snapshot's machines feed is 4.9 days old and its jobs feed names no read time at all). This piece keeps the
   contract's four kinds (meter/unit/machine/quest) so ids and shapes stay stable; a `source` fire kind with its own
   staleness threshold belongs in `firesFrom` — engine decides.
2. `firesFrom` hardcodes a machine fire's region to `R7` (`src/feed/contract.js:113`) instead of the machine record's
   own `region`; the pieces inherit the record's region. Unifying them is an engine change.
3. A meter's `why` text names units, rows and files but never the meter itself, and quest titles name meter ids only
   incidentally — the owner link is a token match, so a title that names a meter in other words ("strength gap" for
   `strength_gap`) needs the space-variant match this piece implements; a structured `meter.owner` field on the feed
   would make the link exact. Engine decides whether the feed carries it.