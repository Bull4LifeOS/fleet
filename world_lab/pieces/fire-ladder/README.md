# piece: fire-ladder — the fire age ladder

STUDY-QUALITY 12-10 (stale info is poison). Sources dated; anything outside its window sits under History.

## STUDY note (FIRST-GO, five parts, written before the first code line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured in this checkout on
2026-12-16: `find tools -name test_study_door.py` -> absent (exit 0, no hit), the same absence the
fires piece records (`pieces/fires/README.md:7-11`, `studies/git24-wave279-landing-1213.md:21-26`,
`studies/git35-verdict-wave28-ordering-1214.md:19`). Per that precedent the note ships inside the
deliverable (this file) and the operative checks are the row CHECK, the full `node --test` suite
and `python3 -m pytest -q`; no claim is made that the named door test passes.

- **ASKS:** Build the fire age ladder (G-43) as its own piece in `world_lab/pieces/fire-ladder/`:
  open fires bucketed by size class (`<1h`, `<6h`, `<24h`, `older` — the landed fire-card piece's
  classes) at a pinned read time, oldest first per bucket with a deterministic id tie-break; per-
  bucket counts reconcile to the open-fire total; undated fires counted separately, never bucketed
  by guess; cleared fires never appear; advancing the pinned read time moves fires between buckets
  exactly when they cross. Tests for every rule in `world_lab/test/fire-ladder.test.mjs`, a bench
  printing one JSON line (`piece`, open fires, per-bucket counts, undated count, ms to ladder
  10,000 planted fires), and this README with measured numbers. No edit outside the row's FILES
  (`W-world-g43.md: FILES`); a contract change need goes here under CONTRACT ASK, never to
  `src/feed/` or `data/`.
- **BEST:** Reuse, never rebuild. The size-class edges and labels come from the landed fire-card
  piece (`sizeClassForAge`, `pieces/fire-card/fire-card.mjs:71-78`: edges belong to the older
  class — exactly 1h is `<6h`, exactly 24h is `older` — and an unknown age is `null`, never
  invented). First-seen tracking comes from the landed fires piece (`fireState`: `.update` primes
  first-seen, `.seen()` returns the fireId -> epoch ms map, `.fires()` the current set; the floor
  rule "a piece may show fires better, never find fewer", `src/feed/contract.js:97-98`). The ladder
  holds one fire view: `update(snapshot, at)` records first-seen across updates (a fire that goes
  out and comes back is born new), `ladder({at})` buckets current fires by
  `age = pinnedReadMs - firstSeenMs` at the pinned read time. Conventions: `node:test` +
  `node:assert/strict` sync tests reading the real snapshot at module top
  (`test/fires.test.mjs:3-11`), bench one JSON line with `piece` first (`pieces/fires/bench.mjs:1,
  54-68`). Nothing similar exists to copy inside this burst's worktrees (measured: no
  `world_lab/pieces/fire-ladder/` on any sibling branch; `fire-history` (g33) is not landed), so
  the piece folder starts fresh but the conventions above are the contract.
- **DATA:** Measured from this checkout on 2026-12-16: the real snapshot
  `world_lab/data/snapshot/world.json` cut 2026-12-15T19:34:26Z (77 units, 239 jobs, 76 meters, 5
  machines, 100 quests); `firesFrom` yields 24 fires = 18 meter (3 RED: card_parity R1,
  strength_gap R4, free_power R4; 15 AMBER) + 4 stopped units + 2 machines (`fires/README.md:28-31`,
  `src/feed/contract.js:102-118`). All 24 share one first-seen (born at one update), so at any
  pinned read time they sit in one bucket; the ladder test pins them all to `<6h` at a +2 h read
  with `age_ms` 7_200_000. Environment measured 2026-12-16: node v22.23.5, npm 10.9.9, `npm ci
  --ignore-scripts` exit 0 from the local npm cache (`fires/README.md:34-35`). The wave-2 brief
  (`engine/current/plan/world-wave2-brief.md`) and the `queue-ahead` rule are not in this checkout
  (measured: no `engine/` directory; zero repo matches for `fire-ladder`, `fire age ladder`,
  `queue-ahead`), so this piece's rules come from `W-world-g43.md` and `world_lab/README.md:15-33`.
- **PLAN:** TDD, one rule at a time, each test watched red first: (1) the ladder holds every open
  fire, counts sum to dated, dated + undated == open. (2) bucket boundaries on both sides
  (exactly 1h/6h/24h and one ms below). (3) oldest first per bucket; ties by id ascending;
  distinct birth times order by age. (4) undated with no pinned read time: undated == open,
  buckets empty, no guessed ages. (5) cleared fires never appear; rebirth resets first-seen. (6)
  advancing the pinned read time moves fires exactly at crossings. (7) the real snapshot ladders
  at its size (24 fires, all `<6h` at +2 h, `age_ms` 7_200_000). (8) determinism across reads.
  Then `bench.mjs` (10,000 planted fires, ms per ladder, guard refusing a shrunken set), then this
  README with measured numbers, then the commit.
- **DONE-10/10:** (1) every DONE WHEN rule has a test in `world_lab/test/fire-ladder.test.mjs` —
  red first, then green. (2) `cd world_lab && npm ci --ignore-scripts && node --test
  "test/*.test.mjs"` passes with `# fail 0` and the pass count (quoted). (3) `node
  pieces/fire-ladder/bench.mjs` prints one JSON line `{"piece":"fire-ladder",...}` with open,
  counts, undated and ms to ladder 10,000 (quoted). (4) `python3 -m pytest -q` passes with no
  edit outside FILES (quoted via `git status`/`git show --name-only`). (5) this README carries the
  STUDY note, API and measured numbers (quoted). (6) the commit touches only `pieces/fire-ladder/`
  and `test/fire-ladder.test.mjs` (quoted via `git show --name-only`).

## API

`world_lab/pieces/fire-ladder/ladder.mjs`:

- `SIZE_CLASSES` — `['<1h', '<6h', '<24h', 'older']`, the fire-card piece's classes, young to old.
- `ladderState()` -> `{ update, ladder, fires, seen }`
  - `.update(snapshot, at?)` -> the current open fires (`firesFrom(snapshot)`, never fewer);
    first-seen is recorded per fire across updates; a fire that goes out and comes back is born
    new; entries are `{id, region, level, age_s, size, owner}` (the fires piece's enriched shape).
  - `.ladder({at, readAt, now?})` -> `{piece, pinned_at, buckets, counts, dated, undated, open}`:
    `buckets` is `{'<1h': [], '<6h': [], '<24h': [], 'older': []}`, each entry `{id, region,
    level, age_ms, age_s}`, oldest first per bucket, ties broken deterministically by id; `counts`
    sums to `dated`; `dated + undated.length === open`. Without a pinned read time every open fire
    is undated, the buckets are empty and `pinned_at` is null — never a guessed age.
  - `.fires()` -> the last update's fire list; `.seen()` -> a copy of the first-seen map
    (fireId -> epoch ms).
- `sizeClassForAge` is imported from the fire-card piece and not redefined here: `<1h` below one
  hour, `<6h` below six, `<24h` below twenty-four, else `older`; the edges belong to the older
  class; a null/unknown age reads as `null`.

## Bench (measured in this checkout on 2026-12-16, run in world_lab/ with `node pieces/fire-ladder/bench.mjs`)

```
{"piece":"fire-ladder","planted":10000,"ladder_calls":50,"ms_per_ladder":2.548,"open":10006,
"dated":10006,"undated":0,"counts":{"<1h":0,"<6h":10006,"<24h":0,"older":0},
"pinned_at":"2026-12-15T23:34:26.000Z","snapshot":{"units":77,"jobs":239,"meters":76,
"machines":5,"quests":100}}
```

The bench plants 10,000 fires (RED/AMBER meters across the ten regions) on top of the real
snapshot (which adds 4 stopped units and 2 not-ok machines, so `open` is 10,006), pins the read
time 4 h after birth (all fires in the `<6h` bucket), and times 50 ladder calls. It prints one
JSON line: `{"piece":"fire-ladder","planted":10000,"ladder_calls":50,"ms_per_ladder":...,
"open":...,"dated":...,"undated":0,"counts":{"<1h":0,"<6h":...,"<24h":0,"older":0},
"pinned_at":...,"snapshot":{...}}`. `ms_per_ladder` is the ms to ladder the planted set (~2.5 ms
for 10,000 fires here). A guard refuses to print a rate unless the full planted set ladders.

## Tests

Every rule of the brief has a test in `world_lab/test/fire-ladder.test.mjs` (node --test, the
repo's convention): the floor rule (never fewer than `firesFrom`), per-bucket counts summing to
dated open fires, the bucket boundaries on both sides (exactly 1h/6h/24h and one ms below),
oldest-first per bucket with the id tie-break, undated counted separately and in no bucket,
cleared fires never appear, rebirth resets first-seen, advancing the pinned read time moves fires
exactly at crossings, each entry's id/region/level/age at the pinned read time, the real snapshot
at its size (24 fires), and determinism across reads.

## CONTRACT ASK

None: the piece reads through the contract's shapes (`firesFrom`, `REGIONS`) and imports the
landed fire-card size classes; it edits neither `src/feed/` nor `data/`. No contract change is
needed. If the feed ever carries a structured per-fire birth time, the ladder can age from it
instead of first-seen; until then first-seen is the source and a fire without a pinned read time
is undated, never guessed.

## History

- 2026-12-17 (review fix t_261217002154002cd5): a pinned read time outside the Date range (±8.64e15 ms, e.g. 1e300 or 9e15, via `at`/`readAt`/`now`) now reads as no pinned time (`pinned_at: null`, every open fire undated) instead of throwing RangeError "Invalid time value"; `timeMs` bounds the pin to the Date range. Tests 13 -> 16, all green.
