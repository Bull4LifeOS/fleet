# piece: fire-card — one fire expanded, with its journal history

STUDY-QUALITY 12-10 (stale info is poison). Sources dated; anything outside its window sits under History.

Fixed (row t_261216080225481089, 2026-12-16): `cardFrom`'s snapshot record lookup no longer crashes on a null entry of a snapshot collection sitting before the matching record — the find predicate now guards the entry (`r && r.id === ref`), the same guard this piece's by-id index build already applies.

## STUDY note (fix row t_261216080225481089, before first code edit, 2026-12-16)

- **ASKS**: A phone seat reviewed this piece's landed diff and named one defect, checked by code:
  `cardFrom` crashes on a null snapshot collection entry sitting before the matching record, because
  the record lookup's `find` dereferences `r.id` on every entry
  (`fire-card.mjs:439`: `(collection && Array.isArray(snapshot?.[collection]) ? snapshot[collection] : []).find((r) => r.id === ref) ?? null`).
  (1) Reproduce it with a RED node test in `../../test/fire-card.test.mjs`; (2) fix only that defect —
  the piece stays what the world already builds on, so every other piece, `src/feed/`, `data/` and
  every existing test stays exactly as it is; (3) the piece README says in one line what was fixed.
  Nothing outside `pieces/fire-card/` and `../../test/fire-card.test.mjs` changes.
- **BEST**: The piece already guards this exact lookup on its other door: `buildFireCards` indexes each
  collection by id once with `filter((r) => r && r.id)` (`fire-card.mjs:625`) and the batch path reads
  records through that Map, so the defect lives only on the linear path `buildFireCard` takes
  (`recordsByCollection` is null there). The fix mirrors the piece's own guard instead of inventing a
  rule — `.find((r) => r && r.id === ref)` — the settled repo convention for a collection lookup that
  must survive a null hole (`../inventory-r3/panel.mjs:47`, `../seat-card/seat-card.mjs:165`;
  `../drilldown/drilldown.mjs:87`). No cap, limit or new rule is added: a null entry is skipped, a miss
  still reads `?? null`.
- **DATA**: Measured 2026-12-16 in this checkout: the crash reproduces through the public door —
  `buildFireCard({id:'meter:alpha_beta',...}, {snapshot})` with `meters: [null, {id:'alpha_beta'}]`
  throws `TypeError: Cannot read properties of null (reading 'id')`; a null entry after the matching
  record throws nothing (find stops at the match), and the `buildFireCards` path throws nothing (its
  Map build filters holes). The snapshot cutter never writes a null entry
  (`world_lab/tools/snapshot.py:103,131,151` build records in guarded loops;
  `../../src/feed/apply.js:23-28` splices removals out), so the hole comes from a caller's own
  snapshot — and the house stance is that a collection reader survives it anyway
  (`test/drilldown.test.mjs:464` "detailForRegion skips null records instead of crashing",
  `test/seat-card.test.mjs:342`, `test/quest-card.test.mjs:267`).
- **PLAN**: TDD, the defect first. (1) Add one test to `../../test/fire-card.test.mjs`: a synthetic
  snapshot whose collection carries a null entry before the matching record (meters, plus units since
  the collection is chosen per fire kind, plus a no-match case), carded through `buildFireCard`; watch
  it RED on the old line with the TypeError quoted. (2) Change only the find predicate on
  `fire-card.mjs:439` to `(r) => r && r.id === ref`. (3) Watch the new test GREEN and the whole piece
  file green. (4) Run the row CHECK (`npm ci --ignore-scripts && node --test "test/*.test.mjs"`) and
  `python3 -m pytest -q`. (5) README: this note, the one-line fix statement, Tests count 25 -> 26 and a
  History entry. (6) Commit on the row branch.
- **DONE-10/10**: (1) the new test is RED on the old line (TypeError quoted) and GREEN on the fixed
  line, the old-line revert re-checked RED; (2) only the named find predicate changed in the piece — no
  other line, no other file; (3) every other test in `world_lab/test/` stays green under the row's own
  CHECK command; (4) `python3 -m pytest -q` passes; (5) this five-part note ships in the README before
  the first code edit; (6) the README says in one line what was fixed; (7) the Tests section names the
  new test; (8) a dated History entry records the fix; (9) the commit touches only `pieces/fire-card/`
  files and `test/fire-card.test.mjs`; (10) no edit to `src/feed/`, `data/` or any other piece.

## STUDY note (FIRST-GO, five parts, written before the first code line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured in this checkout on 2026-12-16:
`test -f tools/test_study_door.py` -> absent, the same absence the sibling pieces record
(`world_lab/pieces/fires/README.md:7-11`). Per that precedent the note ships inside the deliverable (this file) and
the operative checks are the row CHECK, the full `node --test` suite and `python3 -m pytest -q`; no claim is made
that the named door test passes.

- **ASKS:** Build the fire detail card (G-19) as its own piece in `world_lab/pieces/fire-card/`: for one fire show
  its source (the contract fire's `source`/`ref`/`why`, joined back to the snapshot record it names), its age at a
  pinned read time, its size class by age (`<1h`, `<6h`, `<24h`, `older` — boundaries at exactly 1h/6h/24h tested),
  and who is on it (a claimed board row naming the fire's ref, else none) — each field carrying the provenance
  source name and its age at the read time. Its history lists exactly the journal events for that fire id
  (`opened`/`resized`/`cleared`) in seq order; a fire absent from the journal shows history `no reader yet`,
  counted, never an invented timeline; a `cleared` event ends the card as cleared with its final age and a later
  reopen starts a new card generation. Tests for every rule in `world_lab/test/fire-card.test.mjs`, a bench printing
  one JSON line `{"piece":"fire-card",...}` with fires carded / history events read / no-reader count / ms to build
  all cards, and this README. No edit outside the row's FILES (`world_lab/pieces/fire-card/`,
  `world_lab/test/fire-card.test.mjs`); a contract change becomes a CONTRACT ASK below, never an edit to
  `world_lab/src/feed/` or `world_lab/data/`.
- **BEST:** Reuse, never rebuild — measured 2026-12-16 against the landed pieces. The fire set is the engine's own
  `firesFrom` (`world_lab/src/feed/contract.js:102-119`, cut 12-15; "a piece may show fires better, never find
  fewer", `contract.js:97-98`); the enriched age/size/owner wording is the landed fires piece
  (`world_lab/pieces/fires/fires.mjs:143-167` returns `{id, region, level, age_s, size, owner}`, `.seen()` at `:181`
  gives first-seen epoch ms) — this piece imports `fireState` for `buildFireCards` and joins the contract fire back
  by id, because the fires piece drops `source`/`ref`/`why` (`fires.mjs:153-160`). Provenance (`{name, at}` per
  collection) is `snapshot.sources` (`contract.js:42-44`, snapshot values at `world.json:4-25`). The journal is
  read in the replay piece's delta language (`{seq, at, ops}` — `contract.js:46-47`,
  `world_lab/pieces/replay/replay.js:122-145`): a journal entry may be a direct fire event
  `{seq, at, type, fireId}` or a replay delta whose `fires`-collection op carries `{type}` in its value; both
  normalize to the same event list. No landed fire journal exists to import (measured 2026-12-16: no `*journal*`
  file under `world_lab/`, no `journal` hit in its `.mjs`/`.js`; the replay store is in-memory only,
  `replay.js:8`) — so the journal shape is defined here, in the replay delta dialect, and recorded as a
  CONTRACT ASK. The region drilldown (`world_lab/pieces/drilldown/drilldown.mjs:56-77`, keyed by region, no
  age/history) and the HUD fire line are the neighbouring pieces this card differs from: one fire, enriched,
  with history.
- **DATA:** Measured from the real snapshot (`world_lab/data/snapshot/world.json`, cut 2026-12-15T19:34:26Z) on
  2026-12-16 with a stdlib python count: 77 units, 239 jobs, 76 meters, 5 machines, 100 quests (33 claimed,
  67 todo, 0 blocked). `firesFrom` derives 24 fires: 18 meter (3 RED, 15 AMBER), 4 stopped units, 2 machines not
  ok, 0 blocked-quest fires. Every fire's first-seen age on a
  one-shot snapshot is 0 by the fires rule (`fires.mjs:151`: primed at first sight), so the snapshot alone
  cannot date a fire's birth — only a journal
  `opened` event can, which is why the card's age basis is named (`journal` / `fire-state` / `seen` / `unknown`)
  and an absent journal yields age from `fireState` with size class from that age, never a fabricated birth.
  Owner on the real snapshot: quest titles token-name a fire ref only twice (`broadcast`, `laptop_load`), both
  todo rows, so all 24 real cards read owner-or-none = none (the fires piece's region fallback is not a person
  on the fire; the naming todo row is still shown as the row). Sources at the cut: meters `vitals`
  2026-12-15T18:43:52Z, units `agent table` 19:31:27Z, quests `board (open rows)` 19:34:26Z, machines
  `machines feed` 2026-12-10T22:09:52Z (stale, ~4.9 days at the cut), jobs `job table` with no read time.
  Environment measured 2026-12-16: node v22.23.5, python 3.14.4. DECIDED: history events are read only from a
  journal the caller hands in — the bench passes no journal because none exists on disk, so its real counts are
  history events read 0 and no-reader 24; the history rules are proved on a fake journal fixture in the tests
  (the row's DONE-WHEN 2 wording), not on an invented bench timeline.
- **PLAN:** TDD, one rule at a time, each test watched red first. (1) `sizeClassForAge(ageMs)` — `<1h` below
  3600000 ms, `<6h` below 21600000, `<24h` below 86400000, else `older`; unknown/non-finite age -> `null` (never
  an invented class); negative clamps to 0 like `sizeOf`. (2) `normalizeJournal(journal)` — direct entries and
  replay-delta-wrapped `fires` ops both become `{seq, at, atMs, type, fireId, ...}` sorted by seq (stable on
  the input order for ties); a malformed entry (no seq/time/type/fire id) throws instead of being guessed at;
  non-fire delta ops are not fire events and are skipped. (3) `buildFireCard(fire, options)` — join contract
  fire (or enriched fire / bare id) + snapshot record + journal events for that id + pinned read time into one
  frozen card: `source` (kind/ref/collection/record-summary/why + provenance name/at/age), `age` (age_ms/age_s/
  basis/opened_at/read_at), `size_class`, `owner` (claimed naming row or null, with provenance) + `row` (the
  naming row even when unclaimed), `history` (`ok` with exactly that fire's events in seq order, or
  `no reader yet`), `status`/`generation`/`generations` from the event walk (cleared ends a generation at its
  final age; a later opened starts the next). (4) `buildFireCards(snapshot, options)` — every `firesFrom` fire
  carded in firesFrom order, aged through one `fireState` update at the pinned read time (never fewer fires).
  (5) bench: repeated all-card builds on the real snapshot, one JSON line, guarded on the real fire count
  (24) like the sibling benches. (6) This README with the measured bench line, then the commit.
- **DONE-10/10:** (1) card shows source/age/size class/owner-or-none, each with provenance source + age, size
  boundaries tested at the 1h/6h/24h edges — tests + gates G1/G2. (2) history lists exactly the journal events
  for that fire id in seq order from a fake journal fixture, no other fire's events leak — test + gate G3.
  (3) a fire absent from the journal shows `no reader yet`, counted (bench field + card field), never an
  invented timeline — tests + gate G4. (4) a cleared journal event ends the card cleared with final age; a
  later reopen starts a new generation — test + gate G5. (5) `node pieces/fire-card/bench.mjs` prints one JSON
  line `{"piece":"fire-card",...}` with fires carded, history events read, no-reader count, ms to build all
  cards — gate G6. (6) `cd world_lab && npm ci --ignore-scripts && node --test "test/*.test.mjs"` passes and
  `python3 -m pytest -q` passes with no edit outside FILES — gates G7/G8. Remaining: G9 the whole piece test
  file, G10/G11 this README (STUDY five parts + API/Bench/Tests/CONTRACT ASK sections), G12 the commit.

## API

`world_lab/pieces/fire-card/fire-card.mjs` (stdlib + the landed contract and fires piece only; no new package):

- `sizeClassForAge(ageMs)` -> `<1h` | `<6h` | `<24h` | `older` | `null`. Edges at 3600000 / 21600000 / 86400000 ms
  belong to the older class (exactly 1h is `<6h`); a negative age clamps to 0; an unknown age (null/undefined/
  NaN) is `null`, never an invented class.
- `normalizeJournal(journal)` -> frozen events `{seq, at, atMs, type, fireId, level?, size?}` in seq order
  (ties keep input order; the input is never mutated). Accepts direct entries
  `{seq, at, type|event, fireId|fire_id|fire|id}` (`type` in `opened|resized|cleared|reopened`; `level` kept
  only as a string, `size` only as a finite number) and replay deltas `{seq, at, ops}` whose
  `fires`-collection op carries `{type, level?, size?}` in its value — other collections' ops are skipped,
  but the delta's own seq/time must still read. `null`/`undefined` reads as no events; a malformed entry
  (no non-negative integer seq, no time, no known type, no fire id) throws `TypeError` instead of being
  guessed into a timeline.
- `eventsForFire(journal, fireId)` -> exactly that fire's normalized events in seq order, nothing else's.
- `buildFireCard(fire, options?)` -> one frozen card (shape below). `fire` is a contract fire
  (`{id, region, source, ref, level, why}`), an enriched fires-piece fire (`{id, region, level, age_s, size,
  owner}` — kind/ref recovered from the id prefix, the firefx precedent), or a bare id (`meter:<ref>`).
  `options`: `snapshot` (joins the source record, provenance and quests; without it those read null/unknown),
  `journal` (as above; absent or no events for this fire -> `history.status` is `no reader yet`),
  `at`/`readAt`/`now` (the pinned read time, ISO/epoch/Date; default `snapshot.at`; an unparseable explicit
  time throws), `seen` (a fireState's seen Map) / `seenAtMs` (age fallback only).
- `buildFireCards(snapshot, options?)` -> one frozen card per `firesFrom(snapshot)` fire, in firesFrom order,
  never fewer: one `fireState` update at the pinned read time joined by id, the journal grouped once by fire
  id, collections indexed by id once. `options.enriched` (a fires update list) / `options.seen` (a fireState
  or its Map) may be supplied instead of deriving them.

Card shape: `{id, region, level, status, generation, generations, source, age, size_class, owner, row,
provenance, history, cleared_at, read_at}` where

- `status` is `active` or `cleared` (the last generation's end state); `generation` is 1-based and
  `generations` summarizes each (`{generation, opened_at, cleared_at, status, events}` — a generation closed
  by a reopen without a cleared event reads `superseded`; with no journal events `generations` is empty and
  `generation` reads 1, no recorded life);
- `source` is `{kind, ref, collection, why, record, name, at, age_ms}`: kind/ref from the contract fire or
  the id prefix, `record` the joined snapshot record summarized (`{value, level, target}` for a meter,
  `{alive, unit_kind}` for a unit, `{state}` for a machine, `{title, status}` for a quest, else null), and
  `name`/`at`/`age_ms` the collection provenance from `snapshot.sources` aged at the read time (a source
  with no read time ages to null);
- `age` is `{age_ms, age_s, basis, opened_at, read_at}` with basis `journal` (final age = cleared - opened
  when cleared), `seen` (fireState first-seen), `fire-state` (an enriched `age_s`), or `unknown` (all null —
  no invented birth, no invented size class). A cleared generation with no recorded opening (the journal
  window starts mid-life) reads `unknown`: its final age is not derivable and no fallback age is dressed
  up as final;
- `owner` is the claimed naming row `{quest_id, assignee, title, status, name, at, age_ms}` (quests
  provenance aged at the read time) or `null`. Claimed means `status === 'claimed'` — the fires piece's
  flag — not merely carrying an assignee string (measured on the real snapshot 2026-12-16: 24 todo rows
  carry one). A quest fire is its own row, so there the row's assignee is the owner whatever its status.
  `row` is the naming row even when unclaimed, or null when no row names the fire;
- `provenance` is `{source, age, size_class, owner}`, each `{name, at, age_ms}`: the source name the field
  was read from, the reading's time, and its age at the pinned read time (size_class derives from age, so
  its provenance is the age's; owner's is the naming row's quests reading, or the quests source's when no
  row names the fire — the freshness of the none verdict);
- `history` is `{status: 'ok'|'no reader yet', events, count}` — every generation's events for this fire id,
  in seq order. DECIDED: history lists the journal's full record for the fire even for events timestamped
  after the pinned read time (DONE-WHEN 2's "exactly the journal events"); the pin governs the age math
  (clamped at 0 for a birth after it), not the listing.

The piece never edits the engine's contract, snapshot, or the fires/replay pieces; it adds nothing outside
`pieces/fire-card/` and its test file.

## Bench (measured 2026-12-16, run in world_lab/ with `node pieces/fire-card/bench.mjs`)

```
{"piece":"fire-card","fires_carded":24,"history_events_read":0,"no_reader_count":24,"ms_to_build_all_cards":1.214,"builds":500,"read_at":"2026-12-15T19:34:26Z","snapshot":{"units":77,"jobs":239,"meters":76,"machines":5,"quests":100}}
```

At the snapshot size (77 units, 239 jobs, 76 meters, 5 machines, 100 quests, cut 2026-12-15T19:34:26Z): all
24 `firesFrom` fires carded (the bench guard refuses a shrunken count), mean 1.21 ms to build all cards over
500 builds at the pinned read time `snapshot.at` (repeated runs on this shared runner measured 1.2–4.7 ms —
the field varies with runner load; the counts do not). History events read is 0 and no-reader is 24 because
no real fire journal exists on disk (measured 2026-12-16, see DATA): the bench hands in no journal rather
than inventing one, so every real card honestly reports `no reader yet` until a feed journal exists. The
first version re-ran the fires title search per fire and measured ~9.6 ms/build in-profile; joining the
enriched owner link `buildFireCards` already derives (and indexing collections by id once) brought the same
bench to the numbers above.

## Tests

Every rule of the brief has a test in `world_lab/test/fire-card.test.mjs` (25 tests, node --test): the card
fields with provenance per field (inline and in the `provenance` block), owner-or-none, claimed-outranks-todo,
the claimed-status rule (a todo row's assignee string does not claim it; a claimed row without one still
owns its quest), the size-class edges at exactly 1h/6h/24h (plus clamp and unknown), history exactness on a
shuffled fake journal fixture (no leak from the other fire), `no reader yet` with no invented timeline
(other-fire journal, empty journal, no journal), both journal dialects, malformed-entry refusals (bad seq
forms, bad delta seq/time, wrong-typed extras dropped un-frozen), cleared final age, cleared-without-opening
unknown final age, reopen (via `opened` and via `reopened`) as a new generation, resized-only implicit
generation, age fallbacks (`seen` Map and fireState object honoured by `buildFireCards`, enriched `age_s`),
pinned read time forms and its refusal, negative-age clamp, the real snapshot end to end (24 cards =
`firesFrom`, order, provenance ages, first-sight basis, owner none with the two todo naming rows), per-fire
journal attachment in `buildFireCards`, bare-id and quest-fire cards, dateless-source and unknown-kind
honesty, and input purity with a frozen card.

## CONTRACT ASK

1. There is no landed fire journal: no file under `world_lab/` and no fire-event shape in
   `world_lab/src/feed/contract.js` carries `opened`/`resized`/`cleared` per fire id. This piece defines the
   journal in the replay delta dialect (`{seq, at, ops}` with a `fires` collection, or direct
   `{seq, at, type, fireId}` entries) and reads only what the caller hands it; engine decides whether the feed
   should carry a real fire journal (and then `no reader yet` retires).
2. The fires piece drops `source`/`ref`/`why` (`world_lab/pieces/fires/fires.mjs:153-160`), so a card must join
   the contract fire back by id to name its source record. Carrying `source`+`ref` on the enriched fire would
   make the join exact instead of an id-prefix fallback for bare ids. Engine decides.
3. A fire's birth time exists nowhere in the snapshot: `fireState` primes first-seen at the update that first
   saw it burning (`fires.mjs:151`), which on a one-shot snapshot is age 0 for every fire. A feed-carried
   `since`/`first_seen_at` per fire (or per source record) would date cards without a journal. Engine decides.
4. "Who is on it" is still a title-token match (the fires piece's rule): a claimed row naming a meter in other
   words needs the token variants this piece reuses; a structured link (row -> fire id) on the board would make
   the owner exact. Engine decides whether the feed carries it.

## History

- 2026-12-16 (review pass): an independent reader re-read the first build against DONE-WHEN 1–6 and its
  edge findings were fixed before landing — per-field `provenance` block added, owner rule corrected to
  `status === 'claimed'` (24 todo rows carry an assignee string on the real snapshot), cleared-without-opening
  final age reads unknown, `buildFireCards` honours a caller-supplied seen Map/fireState instead of
  re-priming, journal seq must be a non-negative integer and wrong-typed extras are dropped un-frozen,
  `reopened` covered by a test. Tests grew 20 -> 25, all green (see Tests).
- 2026-12-16: page/probe sources are the landed contract, fires and replay pieces and the real snapshot above,
  all dated 12-15/12-16 and inside their windows; the wave-2 brief file named in the row
  (`engine/current/plan/world-wave2-brief.md`) is absent in this checkout (measured: no `engine/` directory), so
  the piece rules come from `world_lab/README.md:15-33` and the sibling pieces.
