# piece: quest-card — one board row expanded: region, stage, pinned age, owner, stage history

STUDY-QUALITY 12-10 (stale info is poison). Sources dated; anything outside its window sits under History.

## STUDY note (FIRST-GO, five parts, written before the first code line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured in this checkout on
2026-12-16: `ls tools/test_study_door.py` -> absent, the same absence the quests and replay pieces record
(`pieces/quests/README.md`, STUDY note). Per that precedent the note ships inside the deliverable (this
file) and the operative checks are the row CHECK, the full `node --test` suite and `python3 -m pytest -q`;
no claim is made that the named door test passes.

- **ASKS:** Build the quest detail card (G-20) as its own piece in `world_lab/pieces/quest-card/`:
  one contract Quest row expanded — region (the producer's regionOf rules; unmapped falls to R8 with the
  reason counted), stage now, age at a pinned read time (never the wall clock), owner-or-none, and stage
  history (todo->claimed->...->landed times) read from the landed replay journal's deltas for that row id
  only. Extend the landed quests + replay shapes; never edit their folders. Tests for every rule in
  `world_lab/test/quest-card.test.mjs`, a bench printing one JSON line, and this README. No edit outside
  the row's FILES; never edit `world_lab/src/feed/` or `world_lab/data/` — a contract need becomes a
  CONTRACT ASK below.
- **BEST:** Reuse, never rebuild (probed on this checkout 2026-12-16 by four reader sub-agents).
  Regions/statuses come from the engine contract (`REGION_IDS`/`REGIONS`/`QUEST_STATUS`,
  `src/feed/contract.js:13-29`), never a copy — one goal, one source. Sitting/heat extend the landed
  quests piece by import (`isSitting`/`ageHeat`, `pieces/quests/quests.mjs:36-52`); the card's stage
  is validated against the contract's `QUEST_STATUS` by import, while the re-opened rule names the
  contract values `todo`/`done`/`void` in code. History reads the landed replay's own units: deltas
  `{schema, at, seq, ops}` (`contract.js:46-47`; the replay route's snapshots are the ones the
  reference `applyDelta` built, `src/feed/apply.js:12-35`), and — because `ReplayBuffer` exports no
  delta enumeration (its texts are private, `pieces/replay/replay.js:50-52`) — a diff over its public
  `at(seq)` snapshots, offered as a second route to the same events (equivalence scope under API).
  Two brief words needed a decision
  (DECIDED, below): the contract has no `READY`/`landed` status, and there is no `regionOf` in the
  quests piece — region assignment lives in the snapshot producer.
- **DECIDED:** (1) Stage vocabulary: the card keeps the contract `status` verbatim
  (`todo`/`claimed`/`blocked`/`done`/`void`, `contract.js:29`). The brief's `READY` reads as `todo`
  (the ready tier — the labels piece's precedent, `pieces/labels/labels.mjs:27-28`) and `landed` reads
  as `done`; a `done`->`todo` delta is therefore the brief's landed->todo regression and renders as a
  `re-opened` history entry (a `void`->`todo` re-offer reads the same way, as does a todo arriving
  after the row ever reached done/void in the read history, e.g. done -> removed -> recreated).
  Inventing a `READY` status on quests would break the contract validator
  (`contract.js:62`). Why: real data only — the feed carries no other stage. (2) Region: a quest's own
  valid `region` is authoritative (the landed quests piece reads it verbatim, `quests.mjs:70`); only a
  missing/invalid region falls back to the producer's keyword rules over title+lane
  (`tools/snapshot.py:60-80`, priority order copied and pinned by test — see CONTRACT ASK), and no
  keyword match falls through to R8 (the board region, `contract.js:21`) with the reason counted.
  Snapshot R8 records are unmapped by construction: no keyword tuple maps to R8
  (`snapshot.py:60-70,80`), so every R8 in the snapshot is a fallthrough. (3) Owner: quests carry
  `assignee`, not `owner` (`contract.js:40`); the card's owner is `assignee` or none when empty.
- **DATA:** Real snapshot (`world_lab/data/snapshot/world.json`, cut 2026-12-15T19:34:26Z, read
  2026-12-16): 100 open quests — status todo 67 / claimed 33 / blocked 0; region R8 51, R1 38, R4 3,
  R7 3, R9 2, R6 2, R3 1 (R2/R5/R10 zero); `age_h` on all 100 (filing age `now - created_at` at cut,
  `tools/snapshot.py:163-180`; no `claimed_at` exists, so time-in-stage before the journal window is
  not derivable); `assignee` empty on 43 of 67 todo rows and 0 claimed rows, while 24 todo rows carry
  an assignee (status is authoritative, not assignee emptiness). The snapshot carries no journal/delta
  section at all (top keys: schema/at/sources/regions/units/jobs/meters/machines/quests), so a card
  built from the snapshot alone honestly reads zero history events and 100 no-reader rows — the bench
  reports exactly that, never an invented timeline. Replay retention is 24 h of stream time
  (`pieces/replay/replay.js:13`); older stage changes fold into its base and are unrecoverable as events.
- **PLAN:** TDD, one rule at a time, each test watched red first. (1) `regionOfQuest(quest)`:
  {id,key,name,mapped,reason,source,given} — valid non-R8 record region verbatim (`record`), R8 record
  region = producer fallthrough (`unmapped`), missing/invalid region derived by the producer keyword
  priority over title+lane, else R8 (`unmapped`, `unmapped-missing-region`,
  `unmapped-unknown-region`; the given string is preserved).
  (2) `stageHistoryFromDeltas(rowId, deltas, {fromStatus, baseAt, at})`: exactly the ops with
  `coll==='quests'` and this id that change status (age-only patches are not stage events), in journal
  order, each {seq,at,from,to,removed,reopened,kind,dwell_h} with dwell = hours in the `from` stage;
  `dwell_h_by_stage` sums completed stints; zero events -> status `no reader yet` with a reason.
  (3) `stageHistoryFromSnapshots`/`stageHistoryFromReplay`: the same event shape by diffing successive
  snapshots (first is the baseline), so a landed ReplayBuffer yields the same history as its deltas
  whenever a row changes stage at most once per delta (two changes inside one delta collapse to the
  net change in a snapshot diff — pinned by test, see API).
  (4) `questCard(quest, opts)`: region/stage/age-at-pinned-read/owner-or-none/sitting+heat (extended
  from quests)/history, every field group carrying its source; frozen; malformed input never throws.
  Age: `age_h` verbatim (finite, clamped >= 0); `age_h_at_read` projects it by (read_at - source_at)
  when both are pinned, equals `age_h` when neither is pinned, and reads null when exactly one is
  pinned (the projection is then unknowable — the field never claims one it cannot compute). (5) `questCards(snapshot, opts)`: cards in snapshot order
  plus a summary (carded, skipped, unmapped-R8 count + reasons, no-reader count, history events read,
  re-opened count, sitting count). (6) Bench: all cards from the real snapshot, guarded against a
  plain oracle, one JSON line. (7) This README with measured numbers, then the commit.
- **DONE-10/10:** (1) card shows region (unmapped->R8 + reason counted), stage, pinned age and
  owner-or-none, each with source — tests + G1/G2; (2) history lists exactly this row's journal stage
  events in order with dwell, other rows never leak — tests + G3; (3) no journal history shows
  `no reader yet`, counted — tests + G4; (4) landed->todo renders as its own re-opened entry —
  tests + G5; (5) bench prints `{"piece":"quest-card",...}` with carded/events/no-reader/ms — G8;
  (6) full node suite + pytest pass, no edit outside FILES — G10/G11. Remaining: G6 replay-route
  equality, G7 snapshot oracle, G9/G12/G13 docs, G14 sub-agents, G15 commit.

## What it does

A detail card for one board row (quest), plus a batch builder for a whole snapshot. Every number names
its source and its pinned read time; the piece reads no clock and holds no state, so the same inputs
always render the same card. Stage words are the contract's (`todo`/`claimed`/`blocked`/`done`/`void`);
the brief's `READY`/`landed` map to `todo`/`done` (DECIDED above) and a `done`->`todo` transition is
flagged `reopened` with kind `re-opened` — rendered as its own entry, never hidden or merged.
An empty history is never dressed up as a timeline: it reads `no reader yet` with the reason
(`no-deltas`, `no-stage-events`, `no-snapshots`, `no-replay-buffer`, `no-row-id`).

## API

`world_lab/pieces/quest-card/quest-card.mjs`:

- `NO_READER_YET` — the exact history status string `'no reader yet'` (DONE WHEN 3).
- `regionOfQuest(quest)` -> frozen `{id, key, name, mapped, reason, source, given}`. `id` is always a
  contract region. Reasons: `record` (valid non-R8 region on the record), `unmapped` (R8 record region —
  the producer fallthrough, `tools/snapshot.py:80`), `keyword:<word>` (missing/invalid region derived
  from title+lane by the producer priority table — the first matching word in tuple order; the
  producer itself returns only the region), and `unmapped-missing-region` /
  `unmapped-unknown-region` fallthroughs to R8. `given` preserves a non-empty record region string.
- `stageHistoryFromDeltas(rowId, deltas, opts?)` -> frozen
  `{row_id, status, reason, events, dwell_h_by_stage, current_dwell_h, event_count, source}`.
  `opts`: `{fromStatus, baseAt, at}` — the baseline status/time before the first delta (from your base
  snapshot), and the pinned read time for `current_dwell_h`. A stage event is an upsert op for this row
  whose `value.status` differs from the tracked status (a first sighting reads `from: null`), or a
  remove of a known row (`to: null`, `removed: true`). Non-status patches never emit. Event
  `dwell_h` is the hours spent in the `from` stage (`null` when `from` or either time is unknown or
  backwards — never invented, never negative).
- `stageHistoryFromSnapshots(rowId, snapshots, opts?)` — the same shape by diffing successive
  snapshots' quest statuses; the first snapshot is the baseline, never an event. Disappearance is a
  `removed` event; reappearance is a fresh `from: null` event.
- `stageHistoryFromReplay(rowId, buffer, opts?)` — walks the landed `ReplayBuffer`'s public
  `at(seq)` from `oldestSeq` to `seq` and diffs; yields the delta journal's events through the replay
  store's own API (the buffer itself exposes no delta list — see CONTRACT ASK). Equivalence scope:
  a snapshot diff sees one state per seq, so two stage changes for a row inside a single delta
  collapse to the net change (the delta route keeps both) — pinned by test; journals with at most
  one stage change per row per delta agree exactly (also pinned). A record present with no readable
  status is skipped as an unusable observation on this route, never a `to: null` stage event.
  `current_dwell_h` is null after a removal (no stage is current) and when the pinned read precedes
  the last event; that null (unknown) is distinct from the age projection's clamp at 0, which
  follows the quests piece's filing-age convention.
- `questCard(quest, opts?)` -> frozen card (see README Tests for the pinned shape):
  `{id, title, region, region_info, stage, stage_source, age, owner, owner_source, lane, difficulty,
  sitting, age_heat, history, sources}`. `opts`: `{at, sourceAt, deltas, snapshots, replay,
  baseSnapshot, fromStatus, baseAt}` — history source priority `replay` > `snapshots` > `deltas`;
  with `deltas`, the baseline defaults to the row's status/`at` in `baseSnapshot` when given.
  `age` is `{age_h, age_h_at_read, read_at, source_at, source}` (projection rule in PLAN);
  `sitting`/`age_heat` extend the landed quests piece (`isSitting`/`ageHeat` imported, never copied)
  evaluated at the pinned read age the card shows, falling back to the record `age_h` when no
  projection exists. A malformed quest cards its unreadable fields to nulls (region R8-unmapped
  unless a valid region is carried; stage null when not a contract status; owner none when the
  assignee is missing/empty/whitespace) + `no reader yet`, never a throw; inputs are never mutated.
- `questCards(snapshot, opts?)` -> frozen `{cards, summary}`: cards in snapshot order (non-object
  entries skipped and counted), `summary` = `{quests_carded, skipped, unmapped_r8_count,
  region_reasons, no_reader_count, history_events_read, reopened_count, sitting_count, read_at}`.
  Defaults pin both `sourceAt` and `at` to `snapshot.at` (the cut time) — a pinned read, not a clock.

## Bench (measured 2026-12-16, run in world_lab/ with `node pieces/quest-card/bench.mjs`)

```
{"piece":"quest-card","builds":1000,"quests_carded":100,"history_events_read":0,"no_reader_count":100,"unmapped_r8_count":51,"reopened_count":0,"sitting_count":6,"ms":0.513,"ms_per_card":0.005,"cards_seen":100000,"snapshot":{"units":77,"jobs":239,"meters":76,"machines":5,"quests":100}}
{"piece":"quest-card","builds":1000,"quests_carded":100,"history_events_read":0,"no_reader_count":100,"unmapped_r8_count":51,"reopened_count":0,"sitting_count":6,"ms":0.299,"ms_per_card":0.003,"cards_seen":100000,"snapshot":{"units":77,"jobs":239,"meters":76,"machines":5,"quests":100}}
{"piece":"quest-card","builds":1000,"quests_carded":100,"history_events_read":0,"no_reader_count":100,"unmapped_r8_count":51,"reopened_count":0,"sitting_count":6,"ms":0.372,"ms_per_card":0.004,"cards_seen":100000,"snapshot":{"units":77,"jobs":239,"meters":76,"machines":5,"quests":100}}
```

Building all 100 cards from the real snapshot takes 0.30-0.51 ms per build in these runs (1000
builds timed; the JSON shape and guard are the contract, not the last digit). The bench measures
only the no-journal snapshot path: the snapshot carries no journal, so history events read 0 and
all 100 cards read `no reader yet`. Its guard refuses to print a rate unless carded, unmapped-R8,
no-reader, events-read, sitting and region-reason totals all equal a plain count over the same
snapshot.

## Tests

`world_lab/test/quest-card.test.mjs` (node --test, 17 tests): the card fields with sources and the
pinned-age projection incl. the one-pin null and clamp (DONE WHEN 1); regionOf verbatim/fallthrough/
keyword-priority/case-insensitivity and the counted reasons (DONE WHEN 1); exactly this row's journal
events in order with dwell, other rows/collections/age-only patches never leaking (DONE WHEN 2);
`no reader yet` with reasons, counted, never a timeline (DONE WHEN 3); done->todo and
done->removed->todo rendering as re-opened entries (DONE WHEN 4); the landed ReplayBuffer route
equalling the delta journal (one change per delta) and the pinned intra-delta collapse; snapshot
baseline/removal/reappearance diffing and malformed-status skipping; the real snapshot against a
plain oracle (100 cards, 51 unmapped R8, 6 sitting, 100 no-reader); finite out-of-Date-range pins
read unreadable, never RangeError; malformed inputs never crashing;
frozen/pure outputs; backwards-time dwell nulling only the backwards step; and the bench's single
JSON line parsed and checked field by field.

## CONTRACT ASK

None required to land. Four asks for engine, in order of value:

1. **The replay store cannot enumerate its journal.** `ReplayBuffer` keeps delta texts private
   (`pieces/replay/replay.js:50-52`) with no iterator/export, so a Suite port must either capture
   deltas before `push()` or diff `at(seq)` snapshots (this piece's replay route — correct but
   O(kept seqs) snapshot clones). A `deltas()`/journal export on the buffer would make the delta
   route direct. Engine decides.
2. **READY/landed are board-note words, not quest statuses.** The contract enum is
   `todo/claimed/blocked/done/void` (`contract.js:29`); board `READY:`/`LANDED:` notes carry
   branch+sha elsewhere. If the feed gained a real ready/landed stage (or `stage` field aliasing
   `status`), the card would show it verbatim instead of mapping todo≈ready, done≈landed. Engine decides.
3. **No `claimed_at`: age is filing age and pre-journal dwell is unknowable.** `age_h` is
   `now - created_at` at cut (`tools/snapshot.py:172-180`); time-in-stage before the 24 h replay
   window folds into the base and reads `dwell_h: null`. A `claimed_at` (or per-stage timestamps)
   in the feed would let the card measure claim duration directly. Engine decides.
4. **Region keyword rules live only in the Python producer.** The priority table this piece copies
   (pinned by test) is `tools/snapshot.py:60-80`; drift between producer and port is possible until
   `regionOf` moves into `contract.js` as the one source both read. Engine decides.

## History

- 2026-12-16 (review fix t_2612160643155eb218): finite numeric pinned times outside the Date range (e.g. 1e20) now read as unreadable — null `read_at`/`source_at`, never a RangeError from `questCard`/`questCards` — because `parseMs` bounds pins to ±8.64e15 ms. Tests 16 -> 17, all green.

- 2026-12-16: built against the 2026-12-15 snapshot. Candidate readings rejected on the data/shape:
  re-deriving region by keywords for every quest (the record region is authoritative; derivation is
  only the missing/invalid fallback), inventing `READY` as a quest status (breaks `contract.js:62`
  validation; todo is the ready tier), and treating any upsert touching the row as a stage event
  (age-only patches in the replay bench would fabricate transitions).
