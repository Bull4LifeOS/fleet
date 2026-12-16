# piece: world-summary — one deterministic line for the whole world

From a snapshot/feed-shaped read, ONE status line: how many seats are working,
how the open quests split by stage, how many fires are open and how bad the
worst is, how long the oldest silent seat / open quest / fire has been that
way, and how loaded the machines are. Behind the line sits a structured
breakdown whose numbers reconcile with it exactly. Pure data, no DOM, no
loop, no clock of its own — at rest this piece draws nothing and a Suite port
is a copy.

## The template (fixed; the only text the line can ever contain)

```
seats working=<W> alive=<A> total=<T> | quests todo=<N> claimed=<N> blocked=<N> | fires open=<F> RED=<R> AMBER=<A2> worst=<LEVEL> | silent=<AGE> | qold=<AGE> | fold=<AGE> | machines loaded=<LOAD> | gaps=<G>
```

Every `<...>` slot is either a number, a fixed word (`RED`, `AMBER`, `none`,
or an age label such as `12d`), or the gap marker `?`. No record id, title,
name, `why` text or any other free text ever enters the line, so its length
is bounded by this template plus the width of its numbers — never unbounded.

Slot meanings (all pinned at the read time, see DECIDED):

- `seats working/alive/total` — seats (DECIDED kinds below): `working` =
  `alive === 'working'`, `alive` = working + waiting (not stopped),
  `total` = every seat.
- `quests todo/claimed/blocked` — open quests by stage (statuses other than
  `done`/`void`, the quests piece's counted set).
- `fires open/RED/AMBER/worst` — fires derived by the contract's
  `firesFrom` (never fewer): the open count, the count per level, and the
  worst size class present (DECIDED below; `none` when no fire is open).
- `silent` — age label of the oldest silent seat (a seat not `working`).
- `qold` — age label of the oldest open quest.
- `fold` — age label of the oldest open fire.
- `machines loaded` — mean machine load percent (the weather piece's
  per-machine load, averaged over the machines that report one), one decimal.
- `gaps` — count of missing input sections (DECIDED below); always a number.

## STUDY note (FIRST-GO, five parts, written before the first code line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check;
measured in this checkout on 2026-12-16: that path does not exist (`tools/`
holds only `study_freshness_check.py`), the same absence the fires and
coverage pieces record (`pieces/fires/README.md:7-11`,
`pieces/coverage/README.md:12-18`). Per that precedent the note ships inside
the deliverable (this file) and the operative checks are the row CHECK, the
full `node --test` suite and `python3 -m pytest -q`; no claim is made that
the named door test passes.

- **ASKS:** Build `world_lab/pieces/world-summary/` and
  `world_lab/test/world-summary.test.mjs` (nothing else): from a
  snapshot/feed-shaped read, ONE deterministic status line in the fixed
  template above — seats alive/working, open quests by stage top counts,
  fires open by worst size class, oldest silent seat age, machines loaded —
  plus the structured breakdown behind it. Missing input sections render as
  `?` slots and counted gaps, never guessed numbers; the same input at the
  same pinned read time gives the identical string; the line's numbers
  reconcile with the breakdown exactly. Ages (oldest silent seat, oldest
  open quest, oldest fire) compute from timestamps at the pinned read time;
  undated items are counted, never aged 0. A bench prints one JSON line
  with the summary line, the gap count and ms to build from the snapshot.
- **BEST:** Reuse the landed pieces and the contract, never redo them:
  `firesFrom` and `QUEST_STATUS` from `src/feed/contract.js:29,102-119`
  (fires derived, never fewer; open stages = statuses minus `done`/`void`);
  `ageLabel` from `pieces/hud/format.js:15-34` (floor to the largest unit,
  `now` under a second — the world's one age formatter); `machineWeather`
  and `loadBand` from `pieces/weather/weather.mjs:73,115-162` (a machine's
  load is the mean of its present cpu/gpu/ram-used components, missing
  components named, never averaged as zero); `sizeOf` from
  `pieces/fires/fires.mjs:29-34` (base size RED 4 / AMBER 1 growing with
  age — the size classes the `worst` slot reports). Gap-once counting
  follows `pieces/coverage/coverage.mjs:139-146`. Searched first (K12,
  2026-12-16): no summary/status-line module exists to reuse — hits were
  only per-record line formatters (`hud/format.js` meter/machine/quest
  lines) and the coverage `TOTAL` line, neither of which is an aggregate
  world summary, so this piece is new and built on the pieces above.
- **DATA:** Measured 2026-12-16 from the real snapshot
  (`data/snapshot/world.json`, cut 2026-12-15T19:34:26Z): 77 units
  (50 runner, 12 paid_seat, 9 free_seat, 3 phone_seat, 3 lead), 100 quests
  (67 todo, 33 claimed, 0 blocked; every quest carries a numeric `age_h`,
  max 297.9 h), 76 meters (3 RED, 15 AMBER, 58 GREEN), 5 machines
  (4 reporting a load, 1 with every load component null). Fires derived by
  `firesFrom`: 24 open (3 RED meter, 21 AMBER: 15 meter, 4 stopped unit,
  2 machine). Seats by the DECIDED kinds: 24 total, 15 working, 5 waiting,
  4 stopped (9 silent). No unit, meter or machine record carries any
  per-record timestamp field today (only the collection `sources.*.at`
  read times exist), and the contract fire shape carries no time either —
  so on the cut snapshot the 9 silent seats and all 24 fires are *undated*
  and their age slots read `?` (counted in the breakdown, never aged 0);
  the oldest open quest age is computable because each quest's `age_h` is
  its age at the cut (`tools/snapshot.py:172-180` derives it from
  `created_at`), giving a born time of `snapshot.at - age_h`. A feed that
  carries per-record timestamps (`created_at`/`seen_at`/`last_seen_at`/
  `updated_at`/`at`) is honoured wherever present — CONTRACT ASK 1.
- **PLAN:** TDD, tests first, each watched red. (1)
  `pieces/world-summary/world-summary.mjs`: `summaryData(snapshot, opts?)`
  returns `{at, line, seats, quests, fires, machines, units, sections,
  gaps, gapCount}` — the structured breakdown plus the rendered line;
  `renderSummary(snapshot, opts?)` returns the line alone. Sections are read
  through one normalising pass (a missing/non-array section is a gap, its
  slots `?`); fires are derived once over the normalised view with
  `firesFrom` and are complete only when all four collections are present;
  ages resolve per record from its timestamp fields (quests also from
  `age_h` + `snapshot.at`), oldest = maximum dated age at the pinned read
  time, undated counted beside it. (2) `bench.mjs`: guard the line against
  independent counts, time repeated builds from the snapshot, print one
  JSON line. (3) This README's measured numbers, GATES.md in this folder,
  full suites, commit scoped to FILES.
- **DONE-10/10:** (1) the snapshot line contains exactly the template slots
  and every number reconciles with the breakdown — gate G1. (2) removing
  any one input section flips exactly its slots to `?` and increments the
  gap count, tested per section — gate G2. (3) deterministic at a pinned
  read time and length-bounded (no free text ever) — gate G3. (4) ages
  compute from timestamps at the pinned read time; undated items counted,
  never aged 0 — gate G4. (5) bench prints one JSON line
  `{"piece":"world-summary",...}` with line, gaps and ms — gate G5.
  (6) `cd world_lab && npm ci --ignore-scripts && node --test
  "test/*.test.mjs"` and `python3 -m pytest -q` pass with no edit outside
  FILES — gates G6/G7. (7) STUDY note shipped before the first code line
  and README API/Bench/Tests/CONTRACT ASK present — gates G8/G9.
  (8) independent checker + reviewer re-read of the diff against the brief
  before done — gate G10. Plus: purity (input never mutated) and the
  missing-snapshot refusal.

DECIDED (seats): a seat is a unit whose `kind` is `paid_seat`, `free_seat`
or `phone_seat` (the contract's seat kinds, `contract.js:26`); `lead`,
`runner` and `server` units are not seats. The breakdown also carries all
units (`units` block) so the lead/runner counts stay checkable.

DECIDED (silent): a silent seat is a seat whose `alive` is not `working`
(`waiting` or `stopped`). Its age is the time since the seat's own
timestamp (below); a seat with no timestamp is undated — counted, excluded
from the oldest, never read as age 0.

DECIDED (ages): a record's timestamp is the first parseable of
`created_at`, `born_at`, `last_seen_at`, `seen_at`, `updated_at`, `at`,
`timestamp` on the record itself. A quest with no timestamp field but a
finite `age_h >= 0` was born at `snapshot.at - age_h` (its `age_h` is its
age at the cut), so its age at the pinned read time is
`age_h + (pinned - snapshot.at)`. A fire's timestamp is its source
record's (meter/unit/machine/quest alike, by the same rule). Ages clamp
at 0 for a timestamp in the pinned future (the weather/hud convention);
an unparseable or absent pinned read time makes every age slot `?`.
The collection `sources.*.at` times are deliberately NOT used as record
timestamps: they are when a table was read, not when a seat fell silent
or a fire was born — using them would be a guessed number.

DECIDED (worst size class): a fire's size class is its level by the fires
piece's base sizes (`sizeOf`: RED 4, AMBER 1 — `pieces/fires/fires.mjs:17-34`).
`worst` is the largest base present among open fires (`RED` beats
`AMBER`); the breakdown also carries `worstSize`, the largest `sizeOf`
over dated fires at a resolvable pin (null when no fire is dated, or the
pin is unresolvable). The two can point at different fires: a long-burning
AMBER out-sizes a fresh RED, and both facts are reported as defined here.

FIX note (phone review, row t_261216080224503413): the `worst` slot is unchanged and confirmed correct — it renders the worst fire size class present (`RED`/`AMBER`, `none` when none), while `fires.worstSize` stays the breakdown-only field it is by DECIDED, because a long-burning AMBER out-sizes a fresh RED (dated size 101 vs 8) and that number must never masquerade as the world's worst.

DECIDED (sections and gaps): the input sections are `units`, `quests`,
`meters`, `machines` and the pinned read time (`opts.at`, else
`snapshot.at`). A section is present when it is an array (collections;
empty is present, with zeros) or a resolvable time (`at`). Each absent
section is exactly one gap entry `{section}` and `gapCount` is the number
of entries. Slot ownership: `units` owns the seats slots and `silent`;
`quests` owns the quest stage slots and `qold`; `machines` owns `loaded`;
the fires slots (`open/RED/AMBER/worst`) and `fold` are owned jointly by
all four collections — fires are derived from all of them, so removing
any one makes the fire set incomplete and those slots read `?` rather
than presenting a partial count as the total; the pinned read time owns
every age slot (an unresolvable pinned time flips all three age slots to
`?` and adds one gap). The `gaps` slot itself always prints the count.
Undated items and no-reading machines are counted in the breakdown, not
as section gaps: their sections are present, their ages/loads are not.

## API

`world_lab/pieces/world-summary/world-summary.mjs` (pure ESM, no I/O):

- `TEMPLATE` — the fixed line template above, verbatim.
- `SEAT_KINDS` — `['paid_seat', 'free_seat', 'phone_seat']`, frozen.
- `summaryData(snapshot, opts?)` -> the breakdown:
  - `at`: the pinned read time as a normalized ISO string, or `null` when
    unresolvable. `opts.at` (ISO string, epoch ms or Date) pins it; an
    explicit pin that does not parse does not fall back to `snapshot.at`.
  - `line`: the one-line summary in `TEMPLATE` (see slots above).
  - `seats`: `{kinds, total, working, waiting, stopped, alive, silent,
    silentDated, silentUndated, oldestSilentAgeS, oldestSilentAge}` —
    `alive` = working + waiting, `silent` = waiting + stopped,
    `oldestSilentAgeS` seconds or null, `oldestSilentAge` the slot word
    (`?`/`none`/age label). Counts are null when the units section is absent.
  - `quests`: `{total, open, byStage: {todo, claimed, blocked}, dated,
    undated, oldestAgeS, oldestAge}` over open stages only (`done`/`void`
    excluded from every field but `total`); nulls when absent.
  - `fires`: `{complete, open, byLevel: {RED, AMBER}, worstLevel,
    worstSize, dated, undated, oldestAgeS, oldestAge}` derived by
    `firesFrom`; `complete` false (counts null) unless all four collections
    are present. `worstSize` is the largest `sizeOf` over dated fires, or
    null when none is dated at a resolvable pin.
  - `machines`: `{total, reporting, loadPct, loadBand}` — `loadPct` the mean
    of the weather piece's per-machine loads over reporting machines (null,
    band `no-reading`, when none reports; all null when absent).
  - `units`: `{total, working, waiting, stopped}` over every unit, seats or
    not (nulls when absent).
  - `sections`: `{units, quests, meters, machines, at}` presence booleans;
    `gaps`: one `{section}` per absent section, in that order;
    `gapCount` = `gaps.length`.
  A missing/non-object snapshot throws `TypeError`. The snapshot is never
  mutated; missing sections never throw.
- `renderSummary(snapshot, opts?)` -> `summaryData(snapshot, opts).line`.

## Bench (measured 2026-12-16, run in world_lab/ with `node pieces/world-summary/bench.mjs`, node v22.23.5)

```
{"piece":"world-summary","line":"seats working=15 alive=20 total=24 | quests todo=67 claimed=33 blocked=0 | fires open=24 RED=3 AMBER=21 worst=RED | silent=? | qold=12d | fold=? | machines loaded=54.5% | gaps=0","gaps":0,"gap_count":0,"ms":0.207,"ms_per_build":0.207,"reps":1000}
```

At the snapshot size (77 units, 239 jobs, 76 meters, 5 machines, 100 quests):
building the summary takes roughly 0.2–0.7 ms per build across measured runs
(0.207 ms on the run above; 0.344 ms, 0.524 ms and 0.665 ms on earlier runs
on this machine). The two `?` age slots on the real cut
are the undated silent seats (9) and undated fires (24) counted in the
breakdown — the feed carries no per-seat or per-fire timestamp yet
(CONTRACT ASK 1) — while `qold=12d` ages the oldest open quest (297.9 h at
the cut) and `gaps=0` because every input section is present. The bench
guard recounts seats working and fires independently and refuses to print
unless they match, checked before timing.

## Tests

`world_lab/test/world-summary.test.mjs` (node --test): the snapshot line's
exact template shape and every number reconciled against independent
recounts (seats, quest stages, `firesFrom`, weather loads); the synthetic
base line exact; per-section removal (units, quests, meters, machines, at)
flipping exactly the owned slots to `?` with exactly one gap each; non-array
section = gap vs empty array = present zeros; determinism at a pinned read
time across ISO/ms/Date pin forms; bounded length with hostile free-text
records (no record text, no newline, template-shaped, ≤ 200 chars); ages
from per-record timestamps and from quest `age_h` at a later pin, future
timestamps clamping to `now`; undated seats/quests/fires counted and never
aged 0 (null age, `?` slot); `done`/`void` quests excluded; worst size
class by the fires base sizes, and on a complete snapshot with dated fires
the slot keeps the class (a present RED) while the dated size (the older
AMBER's 101) stays in the breakdown and never enters the line; refusal of a
missing/non-object snapshot; unparseable pin as the `at` gap; purity over
synthetic and real inputs.

## CONTRACT ASK

1. **Per-record timestamps in the feed.** The contract records carry no
   time field (`src/feed/contract.js:32-44`): no per-seat last-seen, no
   per-meter/machine seen-or-born time, and the derived fire shape
   (`contract.js:49`) carries none either. On the 12-15 cut this piece
   therefore reports 9 silent seats and 24 fires as undated (`?` age
   slots) and can only age quests (via `age_h`). Engine: cut a
   `seen_at`/`last_seen_at` per unit and meter/machine (the feeds already
   read these tables; `tools/snapshot.py:100-115` allowlists the fields) —
   this piece honours such fields the moment they appear, with no change.
2. **Quest `created_at` itself.** `age_h` is derived from `created_at` at
   cut time and then the timestamp is dropped (`tools/snapshot.py:172-180`);
   carrying `created_at` through would let quest ages compute at any
   pinned read time without the `snapshot.at` derivation above.
