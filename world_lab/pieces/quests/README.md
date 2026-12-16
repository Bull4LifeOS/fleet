# piece: quests — quests per region: stage, age heat and the sitting detector

STUDY-QUALITY 12-10 (stale info is poison). Sources dated; anything outside its window sits under History.

## STUDY note (FIRST-GO, five parts, written before the first code line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured in this checkout on
2026-12-16: `ls tools/test_study_door.py` -> absent, the same absence the fires piece records
(`pieces/fires/README.md`, STUDY note). Per that precedent the note ships inside the deliverable (this
file) and the operative checks are the row CHECK, the full `node --test` suite and `python3 -m pytest -q`;
no claim is made that the named door test passes.

- **ASKS:** Build the quest model as its own piece in `world_lab/pieces/quests/`: from the contract
  `Quest` open rows (`src/feed/contract.js:40-41`), produce per region the stage counts
  (`todo`/`claimed`/`blocked` are `status` values, `contract.js:29`), a sitting list and `oldest_h`.
  Export `questBoard(snapshot)` -> per region `{todo, claimed, blocked, sitting: [ids], oldest_h}`.
  A claimed quest whose age passes the normal time for its difficulty is sitting — state the rule and
  its source here. Tests for every rule in `world_lab/test/quests.test.mjs`, a bench that prints one
  JSON line with ms per board, and this README. No edit outside the row's FILES; never edit
  `world_lab/src/feed/` or `world_lab/data/` — a contract need becomes a CONTRACT ASK below.
- **BEST:** Reuse, never rebuild. Regions and statuses come from the engine contract
  (`REGION_IDS`/`QUEST_STATUS`, `contract.js:13-29`), not a copy in this piece — one goal, one source.
  Conventions from the sibling pieces on this checkout (probed 2026-12-16): role-named module, bench
  prints exactly one JSON line with `piece` first and reads the snapshot with `new URL(...)`
  (`pieces/fires/bench.mjs`), per-region totals include every region with zeros (`pieces/fires/fires.mjs`
  totals), unknown/no-usable-time is never flagged (`superleader/fleet_aging.py:419-431`, `overdue`,
  rows with no usable time are never overdue, strict `>`). Two candidate sitting rules were weighed
  against the real snapshot and the data rejected both percentile rules (see DATA): the piece ships a
  fixed difficulty ladder instead.
- **DATA:** Measured from the real snapshot (`world_lab/data/snapshot/world.json`, cut
  2026-12-15T19:34:26Z) on 2026-12-16: 100 open quests, status claimed 33 / todo 67 / blocked 0,
  difficulty {2: 44, 3: 50, 5: 5, 6: 1}, `age_h` on all 100 (filing age: hours at cut, computed as
  `now - created_at` by `tools/snapshot.py:163-180`; there is no `claimed_at` in the feed, so claim
  duration is not derivable — see CONTRACT ASK). Age distribution: min 0.1h, median 3.0h, p90 12.4h,
  max 297.9h; 94 of 100 quests are <= 18.9h and the other 6 are >= 262.9h — a 244h empty gap. The 6
  are all claimed, difficulty 3, region R8, ages 262.9-297.9h. Percentile rules fail on this data:
  a per-difficulty median flags 22 of 33 claimed by construction, and a per-difficulty p90 sets the
  D3 threshold at 262.9h (the suspects set their own threshold) and D5 at 0.5h (its filing batch).
  Any fixed threshold in (18.9, 262.9] separates today's pool cleanly; the shipped ladder
  (24h / 48h / 72h) sits inside that gap (see the sitting rule under API).
- **PLAN:** TDD, one rule at a time, each test watched red first. (1) `budgetH(difficulty)`:
  24h for difficulty <= 2, 48h for difficulty > 2 and <= 4, 72h above 4, `null` for unknown difficulty (null,
  non-finite or <= 0). (2) `ageHeat(quest)` = clamped `age_h` / budget (negative age clamps to 0,
  unknown age/difficulty -> `null`). (3) `isSitting(quest)`: only `claimed`, finite age strictly
  greater than the budget. (4) `questBoard(snapshot)`: one bucket per contract region (zeros when
  empty) plus any region actually present on a quest, counting `todo`/`claimed`/`blocked` only,
  `sitting` ids sorted (canonical stability regardless of snapshot order), `oldest_h` the max usable
  (finite, clamped >= 0) `age_h` among the counted stages in the region, else 0. Pure function: no
  clock, no state, input never mutated. (5) bench: repeated boards on the real snapshot, ms per
  board, with a guard that refuses to print a rate for a board whose per-region counts disagree
  with a plain count over the snapshot. (6) This README with measured numbers, then the commit.
- **DONE-10/10:** (1) per-region counts equal a plain count over the snapshot — test + gate G1;
  (2) sitting is stable for the same input and changes only with age or status — tests + gate G3,
  and the sitting rule itself (exactly the 6 stale claimed D3 rows, strict boundary, claimed-only)
  — tests + gate G2; (3) an empty region gives zeros, never a crash — tests + gate G4;
  (4) `node pieces/quests/bench.mjs` prints one JSON line `{"piece": "quests", ...}` with ms per
  board at the snapshot size — gate G6; (5) `node --test "test/*.test.mjs"` and `python3 -m pytest -q`
  pass with no edit outside FILES — gates G5/G7/G8. Remaining: G9 this STUDY note, G10 this README,
  G11 the commit.

## Sitting rule and age heat (source stated, as the brief requires)

> A quest is **sitting** iff `status == "claimed"`, its `difficulty` is a finite number > 0 with
> budget `budgetH(difficulty)` = **24h** (difficulty <= 2), **48h** (difficulty > 2 and <= 4) or **72h** (above 4), and its
> `age_h` is finite and strictly greater than that budget (`age_h == budget` is not sitting).
> `ageHeat(quest)` = `max(age_h, 0) / budgetH(difficulty)` (uncapped), `null` when age or difficulty
> is unusable. Only `todo`/`claimed`/`blocked` are counted stages; `done`/`void` quests never sit
> and feed neither the counts nor `oldest_h`.

Sources (dated): the ladder sits in the real snapshot's measured gap — 94 of 100 quests <= 18.9h,
the 6 stale claimed D3 quests >= 262.9h (`world_lab/data/snapshot/world.json`, cut 2026-12-15,
measured 2026-12-16) — and is monotonic in difficulty because harder quests legitimately take
longer. The 24h floor aligns with the fleet's existing overdue default (`superleader/fleet_aging.py:42-43,419-431`:
24h, strict `>`, rows with no usable time are never overdue) and the strict-`>` / unknown-never
conventions follow that precedent. Honest limit: `age_h` is filing age, not time-since-claim
(`tools/snapshot.py:163-180`), so this is a stale-claimed-row detector, not a measured
claim-duration detector; if the feed gains `claimed_at` or completed-row durations, the budgets
should be re-derived from claim-to-complete times per difficulty.

## API

`world_lab/pieces/quests/quests.mjs`:

- `questBoard(snapshot)` -> `{ R1: {todo, claimed, blocked, sitting, oldest_h}, ... }`, one entry per
  region: every contract region (`REGION_IDS`, `src/feed/contract.js:25`) is present even when empty
  (zeros, `sitting: []`, `oldest_h: 0`), plus any other region string actually carried by a quest.
  `sitting` holds quest ids (strings, as the contract requires) sorted lexicographically; `oldest_h` is the largest usable
  `age_h` (finite, clamped at >= 0) among the region's `todo`/`claimed`/`blocked` quests, else 0.
  A null/absent/non-object snapshot, a missing/non-array `quests`, and malformed quest entries yield
  the zero board, never a throw. The input is never mutated and no clock is read.
- `budgetH(difficulty)` -> the sitting budget in hours, or `null` when difficulty is unusable.
- `ageHeat(quest)` -> `age_h / budgetH(difficulty)` (age clamped at >= 0, uncapped), or `null`.
- `isSitting(quest)` -> the sitting rule above.

On the real snapshot (cut 2026-12-15) the board is: R1 todo 26 / claimed 12 / oldest 3.3h,
R3 1 / 0 / 3.6h, R4 3 / 0 / 3.5h, R6 2 / 0 / 3.9h, R7 2 / 1 / 6.0h, R8 32 / 19 / 297.9h with the
6 sitting ids, R9 1 / 1 / 10.0h, and R2/R5/R10 all zero; blocked is 0 everywhere (67 todo +
33 claimed = the 100 snapshot quests).

## Bench (measured 2026-12-16, run in world_lab/ with `node pieces/quests/bench.mjs`)

```
{"piece":"quests","boards":2000,"ms_per_board":0.011,"quests":100,"sitting_in_snapshot":6,"claimed_seen":38000,"snapshot":{"units":77,"jobs":239,"meters":76,"machines":5,"quests":100}}
```

At the snapshot size (100 open quests, 10 regions) one board is 0.011 ms in this run (re-runs the
same day measured 0.010-0.018 ms/board; the JSON shape and the guard are the contract, not the last
digit). The bench's guard
recomputes a plain per-region count over the snapshot and refuses to print a rate if the board
disagrees with it, so the measured rate is a rate for a correct board.

## Tests

Every rule of the brief has a test in `world_lab/test/quests.test.mjs` (node --test, the repo's
convention): per-region counts equal a plain count over the real snapshot (DONE WHEN 1), exactly
the six stale claimed D3 rows sitting in the snapshot, the strict budget boundary
(`age == budget` is heat 1, not sitting), claimed-only sitting (old todo/blocked/done/void never
sit), stability under repeat calls and shuffled order plus input non-mutation, change only with
age or status (DONE WHEN 2), empty regions and empty/malformed snapshots giving zeros without a
crash (DONE WHEN 3), the budget ladder and its unknown-difficulty nulls, age heat (uncapped,
negative age clamped, unknown data null), unknown difficulty/age never sitting, `oldest_h` over
counted stages only (done/void feed neither counts nor oldest), and an out-of-contract region
keeping its own bucket (including a `__proto__` region string) instead of being coerced.

## CONTRACT ASK

1. **Time since claim is not in the feed.** A quest carries `age_h` = filing age at cut
   (`tools/snapshot.py:163-180`); there is no `claimed_at`, so `isSitting` measures
   claimed-but-filed-long-ago, conflating queue wait with work time. If the feed carried
   `claimed_at` (or a `claimed_age_h`), this piece would measure the claim directly and the
   budgets should be re-derived from claim-to-complete durations per difficulty. Engine decides.
2. **Difficulty is parsed from the title, and absent means never sitting.** The cut regexes
   `[D<n>]` out of the title (`tools/snapshot.py:171,180`); a quest with no such prefix carries
   `difficulty: null` and this piece never flags it sitting, however old its claim. Carrying the
   board's own difficulty field in the feed would close that hole. Engine decides.

## History

- 2026-12-16: candidate per-difficulty median/p90 sitting rules measured on the 2026-12-15 snapshot
  and rejected (see DATA): the median flags ~half of every pool by construction; the p90 lets the
  stale rows set their own threshold (D3 = 262.9h) and turns D5's filing batch into a 0.5h budget.
