# seat-card: seat detail card per unit

STUDY-QUALITY 12-10 (stale info is poison). Sources dated; anything outside its window sits under History.

A pure view-model for one seat (unit) detail card, built only from what the landed feed shapes
carry: the unit's own record (alive, model, rating, full_power and the rest of its 18 fields)
plus the quests assigned to it, every field tailed with its own collection's source and age.
The two fields the shape has no reader for yet — `sessions` and `child_sessions` — read
'no reader yet' on every card and are counted. Nothing is invented: a null the feed recorded
stays null, and a field no feed shape carries is never filled from prose, a sibling field
(`subagents` is a capability flag, not a child session) or another unit's record.

## Fix (row t_26121608122874fcab, PHONE-REVIEW)

Fixed: a collection source whose name is missing, empty or non-string no longer discards its timestamp — the name reads 'unknown' while a valid string `at` is carried with its computed age (sourceWithAge, seat-card.mjs).

## STUDY note (FIRST-GO, five parts, written before the first code line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured in this checkout on
2026-12-16: the file is absent (`ls tools/test_study_door.py` -> No such file or directory), the same
absence the replay and fires pieces record. Per that precedent the note ships inside the deliverable
(this file) and the operative checks are the row CHECK, the full `node --test` suite and
`python3 -m pytest -q`; no claim is made that the named door test passes.

- **ASKS:** Build `world_lab/pieces/seat-card/` + `world_lab/test/seat-card.test.mjs`: given a unit
  id from the landed units/feed shapes, a frozen card view-model showing exactly what the
  snapshot/live-shaped input carries — alive state, model + public rating, full_power, current
  quest/row, sessions/child sessions where the shape has them — with each carried field naming
  its source and age, and every field the shape does not carry marked 'no reader yet' (counted).
  Bench `node pieces/seat-card/bench.mjs` (from `world_lab/`) prints one JSON line with units
  carded, fields per card, the no-reader-yet total and ms to build all cards from the snapshot.
  No edit in `src/feed/` or `data/`; a contract need goes under CONTRACT ASK.
- **BEST:** Build on the landed patterns, measured 2026-12-16 against the alternatives. (a) Flat
  card without per-field provenance — rejected: the row requires source + age on each field, and
  the house rule is that each number carries its own collection's source (hud tails,
  `pieces/hud/format.js`; inventory readings, `pieces/inventory-r1/panel.js`). Chosen: one frozen
  entry per field `{value, source, at, age}`, the g09/g10 frozen-model form (drilldown detail,
  movepanel panel). (b) Importing hud's `ageLabel`/`sourceOf` across pieces — rejected as
  precedent-setting and unnecessary for a Suite copy-port; the ~20-line local equivalents keep
  this module import-free. (c) A singular "current quest" picked from the join — rejected as an
  invention: there is no `quest_id` on the unit, and the measured join is many-to-one the other
  way (see the stored counts in the next bullet), so `quest` is the honest frozen list of the
  quests whose assignee is this unit, in snapshot order, empty when none assign.
  DECIDED: quest is a joined list, never a picked single row - no shape field defines "current",
  and picking one would invent an ordering the feed does not carry.
  DECIDED: the no-reader-yet set is exactly `sessions` + `child_sessions` - they are the two
  named card fields absent from every landed shape (measured below); per-unit timestamps and a
  canonical publisher for the rating are future fields filed under CONTRACT ASK, not card fields
  today.
- **DATA:** Real snapshot (`world_lab/data/snapshot/world.json`, cut 2026-12-15T19:34:26Z,
  measured 2026-12-16): 77 units, every one carrying the same 18 keys (the Unit typedef,
  `src/feed/contract.js:33-35`); alive working 17 / waiting 56 / stopped 4; rating present on 27,
  null on 50; full_power true 4 / false 10 / null 63; `row_now` empty on 7. Quests: 100 rows,
  57 with a non-empty assignee spread over 16 units, the busiest unit carrying 18 — so a
  singular current quest cannot be read honestly. No session-shaped key exists in any unit or
  quest record (key union measured 2026-12-16; the only near neighbour is the `subagents`
  boolean capability flag). Provenance is per collection only: units = 'agent table' @
  2026-12-15T19:31:27Z, quests = 'board (open rows)' @ 2026-12-15T19:34:26Z (snapshot
  `sources`); there is no per-unit timestamp in the shape.
- **PLAN:** TDD, tests red first. (1) `seatCard(snapshot, unitId, nowIso?)` — frozen card: the
  18 unit fields as recorded, `quest` joined by assignee (frozen copied summaries, quests
  source), `sessions`/`child_sessions` as 'no reader yet', each reader-backed entry tailed with
  its collection source + age; unknown id -> explicit empty card (`found:false`), never another
  unit's data; non-string id / malformed snapshot -> TypeError. (2) `seatCards(snapshot, nowIso?)`
  batch in snapshot order. (3) `renderSeatCardText(card)` pure text form (hud tail style).
  (4) Bench over the real snapshot with guards, one JSON line. (5) This README's measured
  numbers, the full suites, then the commit.
- **DONE-10/10:** (1) every snapshot unit's card carries each field the shape has (alive, model,
  rating, full_power, quest among them) with source + age, tested against an independent oracle
  over all 77 units — gate G1; (2) the no-reader-yet count per card equals the fields the shape
  lacks, bench total agrees — gate G2; (3) unknown id yields an explicit empty card — gate G3;
  (4) pure function: same input twice, same card; later input mutation changes nothing — gate G4;
  (5) bench prints the one JSON line with units carded, fields per card, no-reader-yet total and
  ms for all cards — gate G2; (6) `cd world_lab && npm ci --ignore-scripts &&
  node --test "test/*.test.mjs"` and `python3 -m pytest -q` pass, no edit outside FILES —
  gates G5-G8.

## API

```js
import {
  CARD_FIELDS,            // the 21 field names of a card, in render order (frozen)
  NO_READER_YET,          // 'no reader yet': the marker for a field no shape carries
  NO_READER_YET_FIELDS,   // ['sessions', 'child_sessions'] (frozen): the fields the shape lacks
  seatCard,               // (snapshot, unitId, nowIso?) -> frozen card (empty card when unknown)
  seatCards,              // (snapshot, nowIso?) -> frozen array of cards, snapshot order
  renderSeatCardText,     // card -> deterministic plain-text card (display only)
} from './seat-card.mjs';

const card = seatCard(snap, 'altair');            // id must be a string
card.found;                                       // false only for the explicit empty card
card.fields.alive;                                // { value, source, at, age } — the canonical entry
card.fields.quest.value;                          // frozen joined quest summaries ([] when none assign)
card.fields.sessions.value;                       // 'no reader yet'
card.noReaderYetCount;                            // 2 on every card, empty ones included
card.alive;                                       // flat mirror of fields.alive.value (convenience)
card.sources.units;                               // { name, at, age } of the units collection
renderSeatCardText(card);                         // '<id>  ...' lines, hud-style source tails
```

- **Fields.** `CARD_FIELDS` is the fixed 21-name universe: the 18 Unit fields (`id`, `region`,
  `kind`, `harness`, `machine`, `alive`, `model`, `rating`, `score`, `full_power`, `row_now`,
  `why`, `held`, `fail_rate`, `done_7d`, `subagents`, `stealth`, `free`), the joined `quest`,
  and the two unread fields `sessions`, `child_sessions`. Every card carries all 21 entries in
  this order; none is omitted.
- **Reader-backed entries** are `{value, source, at, age}` frozen objects. `value` is the
  recorded scalar exactly as recorded — a missing key or a non-scalar recorded value (the
  contract carries scalars only) reads `null`, so no caller-held reference is ever retained; a
  recorded `null` (rating on 50 snapshot units, full_power on 63) stays `null` and
  is *not* 'no reader yet': the reader exists, the feed recorded no value. A record missing a
  key entirely also reads `null` (absent in this record, still reader-backed). `source`/`at`
  come from `snapshot.sources[<collection>]` — units fields from `units`, `quest` from
  `quests` — never lent across collections; a source with no valid name (missing, empty or
  non-string) reads `unknown` for the name while still carrying a string `at` with its computed
  age, and a missing source or non-string `at` reads `unknown` / `null` with age `unknown`,
  never an invented name or time. `age` is the hud-style label against `nowIso`
  (default: `snapshot.at`): `now`, `Ns`, `Nm`, `Nh`, `Nd` or `unknown` for a bad/missing clock
  or timestamp.
- **`quest`** is the frozen list, in snapshot order, of every quest whose `assignee` is this
  unit, each a frozen copy of `{id, title, status, region, lane, difficulty, age_h}` (the Quest
  fields the contract carries; `assignee` is the join key, already the card's id). Empty list
  means the join ran and found none — reader-backed, not 'no reader yet'. `row_now` keeps the
  unit's own free-text current-row wording as recorded, separate from the structured join.
- **`rating`** is the unit's recorded public-rating field (the one the units piece sizes by,
  falling back to `score`); `score` is carried beside it as recorded and the two are never
  conflated into one number.
- **No-reader-yet entries** (`sessions`, `child_sessions`) are `{value: 'no reader yet',
  source: null, at: null, age: null}` on every card: no landed shape carries session ids,
  session lists/counts, child-session links or spawn records, and the `subagents` capability
  flag is carried under its own name rather than dressed up as child sessions.
  `noReaderYet` lists the two names and `noReaderYetCount` is 2 — on the empty card too,
  because reader absence is a property of the shape, not of the unit.
- **Empty card.** An unknown unit id (including on a snapshot with no `units`) returns a frozen
  card with `found: false`, the requested id echoed as `card.id`/`fields.id.value`, every
  reader-backed scalar `null`, `quest` the empty list, its collection sources still named from
  the snapshot, and the same two 'no reader yet' fields. It never carries another unit's data.
  A non-string id, a non-object snapshot, or a present-but-non-array `units`/`quests`
  collection refuses with `TypeError`; a missing collection reads as empty (drilldown form).
  Duplicate unit ids: the first record wins, as in a plain find.
- **Purity.** No I/O, no clock reads (`nowIso` is a parameter), no imports. Values are copied
  out of the input (quest summaries are fresh objects), the card and everything inside it are
  frozen, and later mutation of the input changes nothing already built. Flat mirrors
  (`card.alive`, `card.quest`, …) are projections of the same entries built in the same call.
- **Text form.** `renderSeatCardText(card)` prints the id header then one line per field in
  `CARD_FIELDS` order: reader-backed fields end with the hud tail `[src <name>, <age> old]`,
  unread fields print `<name>: no reader yet`, and a displayed `null`/empty reads `-` (display
  only; the model keeps the recorded `null`). The empty card's header says so explicitly.

## Bench (measured 2026-12-16)

`bench.mjs` cards every unit of the real snapshot (77 units, cut 2026-12-15) repeatedly,
guarding before it prints: units carded equals the snapshot count, every card has 21 fields and
exactly 2 no-reader-yet fields, the no-reader-yet total re-counted entry by entry equals
2 x 77, an unknown-id probe returns the empty card, and the snapshot is byte-identical after.
Run in `world_lab/` with `node pieces/seat-card/bench.mjs`:

```
{"piece":"seat-card","units_carded":77,"fields_per_card":21,"no_reader_yet_per_card":2,"no_reader_yet_total":154,"reps":200,"ms_to_build_all_cards":1.3811,"ms_per_card":0.0179}
```

Three consecutive runs measured 1.3811 / 1.4233 / 1.5844 ms to build all 77 cards (200 reps
each); the counts are identical on every run — 77 units carded, 21 fields per card, exactly 2
'no reader yet' fields per card, 154 in total, which is precisely the two fields the shape
lacks (`sessions`, `child_sessions`) times the 77 units. No hidden inventions: every other
field on every card is a value read from the snapshot records named above.

## Tests

`world_lab/test/seat-card.test.mjs` (node:test, real snapshot at module top): every snapshot
unit's card matched against an independent oracle (values, per-collection source/at/age, quest
join by assignee); the no-reader-yet set proven against the snapshot key union (no session key
exists to read); recorded nulls distinguished from unread fields; unknown-id empty card (no
leaked data); purity (same input twice, post-build input mutation, frozen card, snapshot
unmutated); batch order; refusals; missing collections/sources; missing-record-key nulls;
age labels; the text form; exported constants.

## CONTRACT ASK

- **Sessions.** No landed shape carries a seat's session: add to the Unit record (or a sessions
  collection keyed by unit id) at least the current session id and started-at, so `sessions` on
  this card can stop reading 'no reader yet'. Until then the card counts it, never guesses it.
- **Child sessions.** Likewise add child-session links (parent session/unit, child session id,
  spawn time) or a collection keyed by parent unit; the existing `subagents` boolean says only
  whether sub-agents are allowed, not which child sessions exist.
- **Per-unit provenance.** Provenance is per collection (`snapshot.sources.units.at`); a
  per-unit `updated_at` would let each field age from its own reading instead of the
  collection cut. Filed as a future field, not read by this card today.
- **Canonical public rating.** `rating` and `score` coexist with no named publisher; engine
  deciding which one is the public rating (and naming its source) would let the card label it
  as such instead of carrying both as recorded.
- No other contract change is needed: every other card field reads shapes that already exist.
