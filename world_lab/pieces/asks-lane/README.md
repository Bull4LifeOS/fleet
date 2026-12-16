# piece: asks-lane — the admin's open asks lane for HQ, by age

STUDY-QUALITY 12-10 (stale info is poison). Sources dated; anything outside its window sits under History.

## STUDY note (FIRST-GO, five parts, written before the first code line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured in this checkout on
2026-12-16: `ls tools/test_study_door.py` -> absent, the same absence every landed piece records
(`world_lab/pieces/fires/README.md:7-11`). Per that precedent the note ships inside the deliverable
(this file) and the operative checks are the row CHECK, the full `node --test` suite and
`python3 -m pytest -q`; no claim is made that the named door test passes.

- **ASKS:** Build the asks lane for HQ (G-15) in `world_lab/pieces/asks-lane/`: the admin's open
  asks as one lane feeding HQ — each open ask exactly once, oldest first, age computed from its
  timestamp at a pinned read time, state as the input shape carries it, owner where the shape has
  one; a count + oldest-age summary (`open count`, `oldest age`, `answered-today count` where the
  shape carries it) that reconciles with the input counts exactly; an ask with a missing or
  unparseable timestamp counted undated, never aged 0, never thrown on. Privacy (wave-2 brief,
  quoted in the row brief): no ask text beyond 80 chars in any output, no ask text ever emitted in
  full, account ids/names/fund figures never appear. Bench `node pieces/asks-lane/bench.mjs`
  (run in `world_lab/`) prints one JSON line `{"piece":"asks-lane", ...}` with asks in, open count,
  undated count and ms to build the lane. Tests in `world_lab/test/asks-lane.test.mjs`. No edit
  outside the row's FILES; `world_lab/src/feed/` and `world_lab/data/` untouched — a contract
  change needed goes under CONTRACT ASK below.
- **BEST:** Reuse the landed shapes, never rebuild them. The real asks-shaped input in this repo is
  `snapshot.quests` (`world_lab/src/feed/contract.js:40-41,62`): `{id, region, title, status, lane,
  assignee, difficulty, age_h}` — the coverage piece already defines open asks that way ("Snapshot
  quests are the open rows by construction of the cut", `world_lab/pieces/coverage/inventory-r10.mjs:133-136,152`).
  Age/source formatting comes from the hud piece: `ageLabel(iso, nowIso)` (whole units, floored,
  bad clock -> `'unknown'`, future -> `'now'`) and `sourceOf(snapshot, collection)` /
  `srcTail` `[src <name>, <age> old]` (`world_lab/pieces/hud/format.js:15-34,96-116`); the quest
  age reading `age_h` with null -> unknown follows `questLine` (`format.js:187-195`) and
  `usableAgeH` (`world_lab/pieces/quests/quests.mjs:24-28`). Bulk builders here skip malformed
  entries and never throw (`quests.mjs:63-82`), unlike hud's single-line `RangeError` — a lane is
  a bulk builder. Redact-before-cut follows the snapshot cutter (`world_lab/tools/snapshot.py:41-50`)
  and the deny shapes in `world_lab/test/privacy.test.mjs:10-18`. Absent-means-null (never an
  invented 0) follows coverage's `correctionsByKind: null` (`inventory-r10.mjs:137-139,153`).
  Piece conventions (flat role-named module + bench + README, one JSON bench line, real snapshot
  via `new URL('../../data/snapshot/world.json', import.meta.url)`) follow `pieces/fires/` and
  `pieces/hud/` (checked 2026-12-16). No `asks` collection exists in the contract
  (`contract.js:30` lists only units/jobs/meters/machines/quests), so the lane reads quests and
  any standalone asks array the feed may later send; both are one tolerant reader, documented below.
- **DATA:** Measured 2026-12-16 from the real snapshot (`world_lab/data/snapshot/world.json`, cut
  `2026-12-15T19:34:26Z`, `sources.quests.at` the same instant): 100 quests = 67 `todo` + 33
  `claimed`, 0 with `age_h` null, oldest `age_h` 297.9h; snapshot counts 77 units, 239 jobs, 76
  meters, 5 machines, 100 quests. Per-ask timestamps do NOT exist in the cut: upstream
  `created_at` is read and converted to `age_h`, then discarded
  (`world_lab/tools/snapshot.py:172-180`), so a quest's timestamp at pinned `now` can only be
  derived as `now - age_h`. The only ask-named datum is the `dm_ask_age` meter (R8, value 0,
  target "every ask answered within 60 min") — an aggregate, no per-ask rows, no `answered_at`.
  Environment measured 2026-12-16: node v22.23.5; deps exactly as `world_lab/package.json`
  (no runtime dependencies; dev pins three 0.186.1, svelte 5.57.1, vite 7.3.6, playwright-core
  1.61.0) — this piece needs no package at all.
- **PLAN:** TDD, tests watched red first, one rule at a time. (1) `redactAskText` /
  `truncateAskText`: scrub private spans (email, IPv4, windows/home paths, key names, tokens,
  money) before cutting; output never exceeds 80 chars, ellipsis counts inside the cap, a cut
  text never contains the full original. (2) `normalizeAsk`: tolerant field reader over both
  shapes — text `text|title|body|question`, state `state|status` mapped
  `open|todo|claimed|blocked`->open, `answered`->answered, `closed|done|void`->closed (missing
  state reads open; an unrecognized state is its own bucket, never silently open), owner
  `owner|assignee` (empty -> null, scrubbed), timestamp `at|created_at|timestamp|createdAt|date`,
  else derived from finite `age_h` at the pinned `now`; undated when neither exists.
  DECIDED: missing state = open (an ask handed to this lane is open unless it says otherwise);
  unrecognized non-empty state = excluded and counted, because silently calling it open would lie.
  (3) `buildAsksLane(input, {now})`: `-- input` is an asks array, a snapshot (reads `.quests`),
  or `{asks}`/`{quests}`; duplicate ids dedupe to first occurrence per state bucket so each
  open ask appears exactly once per id (a closed first sighting never swallows a later open);
  lane = open asks only, dated oldest-first then undated in input order; entry
  `{id, preview, state, raw_state, owner, at, age_s, age_label, undated}` with age via hud's
  `ageLabel` semantics; summary `{asks_in, open_count, answered_count, closed_count,
  unknown_state_count, duplicates_dropped, undated_count, oldest_age_s, oldest_age_label,
  oldest_id, answered_today_count}` where `answered_today_count` is null when no record carries
  an answered timestamp anywhere (DECIDED: null = shape absent, per the coverage precedent, not 0),
  else the count of answered timestamps on the pinned now's UTC date. Pure: input never mutated,
  no clock read (pinned `now` required for ages; a bad/missing `now` makes ages unknown, never
  invented, and no record is thrown on). (4) bench: real snapshot at its own `at`, repeated
  builds timed, guard refuses to print if open count shrinks below the snapshot's open quests.
  (5) this README's measured numbers, then commit.
- **DONE-10/10:** (1) every open ask in the fixture exactly once, oldest first, ages at pinned
  `now` — test + G1. (2) no output text >80 chars, planted long/private strings never in full,
  private spans redacted — test + G2. (3) summary reconciles exactly incl. answered-today where
  carried, null where absent — test + G3. (4) undated asks counted, never age 0, never thrown —
  test + G4. (5) bench one JSON line with asks in / open / undated / ms on the real snapshot —
  test + G5. (6) full `node --test` suite green — G6. (7) `python3 -m pytest -q` green, no edit
  outside FILES — G7. (8) README STUDY/API/measured/CONTRACT ASK — G8. (9) purity + malformed
  inputs never throw — G9. (10) committed — G10.

## API

`world_lab/pieces/asks-lane/asks-lane.mjs`:

- `MAX_TEXT_CHARS` (= 80) — the output cap for any ask text, ellipsis included.
- `redactAskText(text)` -> string with private spans replaced by `[redacted]`
  (email, IPv4, Windows/home paths, key-name and cloud-key shapes, token shapes, phone-shaped
  numbers, money figures); non-string input reads as `''`. The cut counts code points, so a
  surrogate pair is never split.
- `truncateAskText(text)` -> redacted text cut to at most `MAX_TEXT_CHARS` chars; a cut appends
  `…` inside the cap, so a truncated preview never contains the full original.
- `buildAsksLane(input, { now } = {})` -> `{ lane, summary, source, now }`:
  - `input`: an asks array, a snapshot object (reads its `quests`), or `{asks}` / `{quests}`.
  - `now`: pinned read time (ISO string, epoch ms or `Date`); a snapshot input's own `at`
    is the default when `now` is not given.
  - `lane`: one entry per open ask, oldest first (undated last, input order):
    `{id, preview, state, raw_state, owner, at, at_source, age_s, age_label, undated}`.
    `state` is the normalized `'open'`; `raw_state` is the shape's own word; `at_source` is
    `'carried'` when the record carried its timestamp, `'age_h'` when derived from `age_h` at
    the pinned now, else null. Duplicate ids dedupe per state bucket (first wins), so a closed
    record never swallows a later open one; id-less records each appear (no identity to dedupe
    by). Under a bad pinned now, known durations order oldest-first before timestamp-only asks.
  - `summary`: `{asks_in, open_count, answered_count, closed_count, unknown_state_count,
    duplicates_dropped, malformed_skipped, undated_count, oldest_age_s, oldest_age_label,
    oldest_id, answered_today_count}` — `asks_in` counts object records and reconciles as
    `open + answered + closed + unknown_state + duplicates_dropped`; non-object entries count
    as `malformed_skipped` (array input length = `asks_in + malformed_skipped`); `oldest_*` are
    null when no open ask has a usable age; `answered_today_count` counts answered asks whose
    `answered_at` falls on the pinned now's UTC date, and is null when the shape carries no
    answered timestamp on any record. A negative `age_h` is bad data and reads undated here
    (a deliberate tightening of the quests clamp-at-0).
  - `source`: `{name, at}` like hud's `sourceOf` for the `quests` collection of a snapshot
    input, else `{name: 'unknown', at: null}`.

The piece reads no clock of its own, mutates nothing, and never edits the engine's contract or
snapshot; it adds nothing outside `pieces/asks-lane/` and its test file.

## Bench (measured 2026-12-16, run in world_lab/ with `node pieces/asks-lane/bench.mjs`)

```
{"piece":"asks-lane","asks_in":100,"open_count":100,"undated_count":0,"ms":2.592,"ms_per_build":2.592,"iterations":200,"oldest_age_s":1072440,"oldest_age_label":"12d","oldest_id":"t_261203093835ea1ef8","answered_today_count":null,"snapshot":{"units":77,"jobs":239,"meters":76,"machines":5,"quests":100}}
```

At the snapshot size (100 quests as cut 2026-12-15T19:34:26Z): building the lane over all 100
asks takes ~0.5 ms per build on a quiet machine and 2.6–5.1 ms under parallel load (mean of
200 builds per run, measured 2026-12-16 across the row's runs; the counts below were identical
in every run). All 100 are open and dated (`age_h` never null in the cut), the oldest is
297.9h = 1072440 s = `12d`, and `answered_today_count` is null because the cut carries no
answered timestamp anywhere.
The bench guard refuses to print if the lane's open count differs from the snapshot's open
quests or any preview exceeds the 80-char cap.

## Tests

Every rule of the brief has a test in `world_lab/test/asks-lane.test.mjs` (node --test): each
open ask exactly once oldest-first with ages at the pinned now (incl. the `age_h`-derived
timestamp and a future stamp reading `now`), the 80-char cap and planted long/private strings
never in full (each private shape scrubbed before the cut), the summary reconciling exactly
against the hand-counted fixture and against an independent oracle over the real snapshot,
undated asks counted never aged 0, state/owner word tolerance and missing-state DECIDED,
answered-today null-vs-carried (answered asks only), a bad pinned now and its ordering,
huge-numeric stamps that must never throw, cross-state and id-less duplicates, non-string
owners, malformed inputs never throwing, and input purity. The phone-review fix adds the
blank-word cases: a blank state never masks the real status word (state '' + status 'done'
reads closed), a blank state alone still reads open, and a blank timestamp word falls
through to the carried one.

## CONTRACT ASK

1. The contract has no asks collection and no per-ask timestamp: `Quest` carries `age_h` only
   (`world_lab/src/feed/contract.js:40-41`), and the cut discards the upstream `created_at`
   (`world_lab/tools/snapshot.py:172-180`). This piece derives a quest's timestamp as
   `now - age_h` at the pinned read time. A feed-carried per-ask `at` (and an `answered_at`)
   would make ages exact and `answered_today_count` non-null on the live feed; engine decides.
2. The snapshot's only ask-shaped sentry is the aggregate `dm_ask_age` meter (R8). If HQ's lane
   should show the admin's DM asks (asked of engine, not board rows), the feed needs an `asks`
   collection with id/text/state/owner/at/answered_at; the tolerant reader in this piece already
   accepts that vocabulary, so only the contract and the cut would change.
3. `title` is scrubbed to 110 chars upstream (`snapshot.py:178`); this lane re-scrubs before
   cutting to 80 because a ported Suite surface must not trust a single upstream pass. If engine
   wants one scrub owner, the feed could guarantee ask text already private-safe and this piece's
   redaction becomes a no-op belt.

## History

- 2026-12-16 (row t_261216075230646b5c, W-world-fix): phone-review fix — `pick()` now reads a blank string (empty or whitespace-only) as absent, so a blank `state` never masks the real state word and a closed ask (`state:''`, `status:'done'`) no longer leaks into the OPEN lane with closed_count 0; a blank state alone still reads open (the DECIDED rule unchanged).
- 2026-12-16: no `asks` shape, `answered_at`, or open/answered/closed vocabulary exists anywhere
  in `world_lab/` (grep, this row); `engine/current/plan/world-wave2-brief.md` is not in this
  checkout (it lives on the hub). The brief quoted in the row is the source for the 80-char and
  never-in-full rules.
