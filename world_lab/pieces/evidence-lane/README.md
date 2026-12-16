# piece: evidence-lane — READY and FIX events over time, per row, region and piece

STUDY-QUALITY 12-10 (stale info is poison). Sources dated; anything outside its window sits under History.

## Phone-review fix (row t_261216073238e6009e — the defect a phone seat named)

**Fixed in one line:** `kindOf` no longer strips a trailing colon from an explicit `kind`/`type`
field, so an event with kind `READY:` reads unknown-kind (never a ready event that can produce a
first-try land), while the note-text `READY:`/`READY::` prefix rule — the `ready_note.py:96-103`
rule — is untouched.

STUDY note (FIRST-GO), written before the first code edit of this row. The kit preamble names
`tools/test_study_door.py` as this note's check; measured in this checkout on 2026-12-16:
`ls tools/test_study_door.py` -> absent, the same absence the build row recorded below. Per that
precedent the note ships inside the deliverable (this file) and the operative checks are this row's
CHECK, the full `node --test` suite and `python3 -m pytest -q`.

- **ASKS:** A phone seat reviewed this piece's whole landed diff and named one defect; a code judge
  checked that its QUOTE is a real line of that diff and a second seat did not refute it.
  `kindOf` accepted an explicit kind `READY:` as READY, so such an event counted as a ready event
  that could produce a first-try land instead of reading unknown-kind. QUOTE:
  `if (k.endsWith(':')) k = k.slice(0, -1);` — one line in `kindOf`'s explicit-kind branch,
  `evidence-lane.mjs:46`. Fix exactly that and nothing else, so the piece stays what the world
  already builds on: reproduce it with a node test in `world_lab/test/evidence-lane.test.mjs` that
  is RED on the landed line, make it green, and say in one line here what was fixed.
- **BEST:** Nothing to build — the rule is already stated twice in this repo and the code disagreed
  with both. `kindOf`'s own docstring (`evidence-lane.mjs:31-33`): an explicit kind "must be an
  exact EVENT_KINDS member after trimming — an unknown explicit kind reads null rather than falling
  through to the note text". This README's API section said exactly that before "(one trailing `:`
  tolerated)" was appended. The siblings classify by exact membership after a normalise, with no
  punctuation strip: `pieces/notifications/notifications.mjs:92-96` (trim, lowercase, separators,
  then `KIND_SET.has`), `pieces/firefx/firefx.mjs:77-89` and `pieces/fire-card/fire-card.mjs:370-371`
  (`Object.hasOwn` -> unknown/null), `pieces/alert-bands/alert-bands.mjs:191-197` (a non-member
  transition reads null). The colon-as-prefix rule belongs to note text and only there:
  `superleader/ready_note.py:96-103` is `text.startswith('READY:')`, which the piece's note-text
  branch already implements at `evidence-lane.mjs:53-54` plus the first-token strip at `:57` — a
  different branch this fix does not touch. So the fix is a deletion, not an invention, and the
  note-text path keeps its own colon handling byte-for-byte.
- **DATA:** Measured in this checkout on 2026-12-16, on the landed piece, before any edit:
  `kindOf({kind:'READY:'})` -> `'READY'` (wrong), `kindOf({type:'READY:'})` -> `'READY'` (wrong),
  `kindOf({kind:'READY::'})` -> `null`, `kindOf({kind:'READY '})` -> `null`; and end to end
  `evidenceData([{row:'k1',kind:'READY:',at:t1},{row:'k1',kind:'LANDED',at:t2}]).totals` ->
  `{unknownKindEvents: 0, firstTryLands: 1}`, row lane `'first-try-land'` — the defect: a
  colon-attached label booked the row a first-try land. The note-text path is a different mechanism
  and is pinned green: `{note:'READY:: double'}` -> READY (`startswith`), `{note:'FIXED it'}` -> null.
  The bench plants clean kinds only and its guard already demands zero unknown-kind events, so the
  bench moves by nothing.
- **PLAN:** TDD, one rule. (1) Add the reproducing test to the piece's own test file: an explicit
  `kind`/`type` carrying a trailing colon reads null (unknown-kind), and through `evidenceData` such
  an event counts in `totals.unknownKindEvents`, never in `readyCount`, and lands nothing (a LANDED
  after it is `landed-no-ready`, never a first-try land); plus the control that a clean explicit kind
  still reads and that the note-text colon rule still counts. Flip the two case-table pins that
  asserted the strip on the explicit branch. (2) Watch it RED on the landed line. (3) Delete the
  strip so the explicit branch trims and then tests exact membership — one line of behaviour, one
  line of code. (4) Update `kindOf`'s docstring, the API line and the Tests section here, GATES.md,
  then commit.
- **DONE-10/10:** (1) the new test fails on the landed line and passes on the fix; (2) the explicit
  branch strips no colon and the note-text path is unchanged; (3) an event with kind `READY:` is
  unknown-kind in `totals` and produces no first-try land; (4) every sibling spellings pin stays
  green (`READY::` note, `RED:hot`, `FIXED`, lowercase, `WAT`); (5) the case-table pins for the
  explicit branch read null with the membership reason; (6) full `node --test` suite and
  `python3 -m pytest -q` green with no edit outside FILES; (7) the bench still prints its one
  guarded JSON line with the same counts; (8) this README's fix line, API line and Tests section are
  truthful; (9) GATES.md carries this row's gate with real output; (10) the commit on the row branch.

## STUDY note (FIRST-GO, five parts, written before the first code line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured in this checkout on
2026-12-16: `ls tools/test_study_door.py` -> absent, the same absence the sibling pieces record
(`pieces/quests/README.md`, STUDY note). Per that precedent the note ships inside the deliverable (this
file) and the operative checks are the row CHECK, the full `node --test` suite and
`python3 -m pytest -q`; no claim is made that the named door test passes.

- **ASKS:** Build the evidence lane (G-25) as its own piece in `world_lab/pieces/evidence-lane/`:
  pure aggregation over an events input shaped like board notes — the burst's evidence events
  (`SEEN`/`READY`/`LANDED`/`FIX`/`RED` per row, as the board notes carry them) as one timeline per
  row, rolled up per region and per piece: first-try lands, fix rounds (READY->FIX->READY per K05),
  still-open FIXes, and time-to-land per row where timestamps exist. Events without a timestamp are
  counted undated, never ordered by guessing. Tests for every rule in
  `world_lab/test/evidence-lane.test.mjs`, a bench printing one JSON line with ms for 10,000 planted
  events, and this README. No edit outside the row's FILES; never edit `world_lab/src/feed/` or
  `world_lab/data/` — a contract need becomes a CONTRACT ASK below.
- **BEST:** Reuse, never rebuild — and invent no note spellings. Kind detection copies the board's
  own parser (`superleader/ready_note.py:84-104`: first whitespace token, exact uppercase, colon
  forms `READY:`/`FIX:`/`LANDED:`/`SEEN:` count, `FIXED` is not FIX; writers at
  `ready_note.py:48-81`), the board entry shape copies `superleader/sqlite_board.py:363-365`
  (`{by, note, text, at}` with `at` = `time.time()` epoch seconds), and the K05/newest-READY rule
  copies `superleader/land_gate.py:110-137` (a FIX after the newest READY voids it; FIXes before
  the first READY are ignored by the gate). House conventions from sibling pieces measured
  2026-12-16: role-named ESM module with named exports only, pure function (no clock, no I/O,
  input never mutated), contract regions imported never copied (`pieces/quests/quests.mjs:6`),
  every contract region seeded with zeros plus carried unknowns kept in their own bucket
  (`quests.mjs:64-72`), missing time is a separate bucket counted once, never a gap and never a
  default (`pieces/coverage/coverage.mjs:90-95,201`), bench prints exactly one JSON line with
  `piece` first and refuses to print when a guard disagrees (`pieces/coverage/bench.mjs:20-35`).
  No sibling piece groups events into per-row timelines or counts READY->FIX rounds (grepped
  2026-12-16: no `first-try`/`fix round`/`time-to-land` in `world_lab/`), so the state machine is
  this piece's own, stated under "The rules" below.
- **DATA:** The snapshot carries no notes or events to aggregate (measured 2026-12-16 on
  `world_lab/data/snapshot/world.json`, cut 2026-12-15T19:34:26Z): top-level keys are only
  `schema, at, sources, regions, units, jobs, meters, machines, quests` — 77 units, 239 jobs,
  76 meters, 5 machines, 100 quests (33 claimed / 67 todo; regions R1 38, R8 51, R4/R7 3, R9 2,
  R6 2, R3 1, R2/R5/R10 0). Quest records carry `{id, region, title, status, lane, assignee,
  difficulty, age_h}` only (`contract.js:40-41`): no notes, no timestamps, no `piece` field — so
  the lane is built and proven on planted board-note-shaped events plus planted READY/LANDED over
  the real 100 snapshot quest ids/regions, and the missing feed fields become CONTRACT ASKs.
  Timestamps in the wild: board notes `at` = epoch-seconds float (`sqlite_board.py:364`),
  contract/snapshot `at` = ISO string (`contract.js:82`), JS pieces epoch-ms numbers/dates
  (`pieces/replay/replay.js:25-32`). DECIDED (below): a finite numeric time with magnitude
  >= 1e11 is epoch-ms, below is epoch-seconds — the two real spellings, never a silent order guess.
- **PLAN:** TDD, one rule at a time, each test watched red first. (1) `kindOf(event)`: explicit
  `kind`/`type` field wins (exact uppercase member of `EVENT_KINDS`), else the board note text
  (`note`, then `text`) parsed by first token per `ready_note.py:84-104`, extended with `RED`
  (the brief's fifth kind; `RED` is a meter/fire level in the contract, `contract.js:28`, not a
  board-note kind — carried here as a counted timeline kind that opens no round, see DECIDED).
  (2) `parseEventTime(event)`: first present time field (`at`, `timestamp`, `ts`, `t`, `time`,
  `createdAt`, `created_at`, `date`) read as ISO/numeric-string/Date/epoch number; `''`,
  `'missing-source'`, null, NaN and unparseable all read `null` (undated), never epoch 0.
  (3) `evidenceData(events)`: flatten flat events and board-shaped row wrappers (`notes`/`events`
  arrays inheriting row/region/piece); classify every input event exactly once
  (malformed -> unknown-kind -> undated -> dated); per row, run the segment state machine over
  dated events sorted by (time, input index); roll up per region (contract-seeded) and per piece
  (carried only); prove reconciliation in tests. (4) bench: 10,000 planted events over 1,000 rows
  with counts derived from the planting pattern, guarded before timing, ms for one run printed.
  (5) this README with measured numbers, GATES.md, then the commit.
- **DONE-10/10:** (1) planted events group per row in timestamp order and first-try lands count
  exactly, with time-to-land — tests + gate G1; (2) READY->FIX->READY is one fix round and a FIX
  with no following READY is still-open — tests + gate G2; (3) undated events counted separately
  and excluded from ordering/time-to-land — tests + gate G3; (4) region/piece rollups reconcile
  with per-row counts (sum of lanes = total classified) — tests + gate G4; (5) bench one JSON
  line for 10,000 planted events — gate G6; (6) full `node --test` suite and `pytest -q` pass
  with no edit outside FILES — gates G7/G8/G11. Remaining: G5 the whole evidence-lane test file,
  G9 this STUDY note, G10 this README, G12 the commit.

## The rules (each stated once, each tested)

DECIDED — `RED` counts but never blocks: the brief lists `RED` among the evidence events, but the
board has no RED note kind (`ready_note.py:84-104` knows SEEN/READY/LANDED/FIX only; `RED` is a
meter/fire level, `contract.js:28`). The lane therefore carries `RED` as a dated timeline kind
with its own count and lets it, like `SEEN`, change no READY/FIX state. Inventing a blocking rule
for it was rejected: no source states one.

DECIDED — numeric times: a finite number with magnitude >= 1e11 is epoch milliseconds, below that
epoch seconds (converted to ms). Rationale, dated 2026-12-16: the two real spellings in this repo
are board `time.time()` seconds (~1.7e9, `sqlite_board.py:364`) and JS epoch-ms (~1.7e12,
`replay.js:25-32`); the 1e11 bound (1973 in ms, year 5138 in seconds) separates every realistic
stamp of either spelling. Strings that are purely numeric follow the same rule; other strings go
through `Date.parse` (the contract's own check, `contract.js:82`); `Date` objects read as ms.

DECIDED — classification precedence, every input event counted exactly once in `totals`:
`eventsIn = malformedEvents + unknownKindEvents + undatedEvents + datedEvents`. Malformed = not an
object, or no usable row id (a non-empty string from `row`/`rowId`/`row_id`/`quest`/`questId`/
`quest_id`/`id`, first present wins, trimmed). Unknown-kind = usable row but `kindOf` finds no
kind (free text, `FIXED`, lowercase `ready`, an explicit `kind` outside `EVENT_KINDS`). Undated =
known kind but no readable time. Malformed and unknown-kind events create no row; undated events
are attributed to their row's `undatedCount` and kind counts but never enter the timeline, the
state machine, or time-to-land — they are counted, never ordered or aged (the `fires.mjs`
fallback-to-snapshot-time anti-pattern is explicitly not copied).

DECIDED — row region/piece: the first classified event (input order) carrying a non-empty string
`region`/`piece` for that row sets it; missing region reads `'unmapped'`, missing piece reads
`'unknown'`, a carried unknown region (`R99`) keeps its own bucket (quests precedent) and is
never coerced to a contract region. A row is counted once, in exactly one region bucket and one
piece bucket, so rollups reconcile by construction and are still asserted in tests.

State machine per row (dated known-kind events only, ordered by `(atMs, inputIndex)`; a segment
ends at a qualifying LANDED):

- `READY`: closes an open FIX as one fix round (`fixRounds += 1`); sets ready-seen; the qualifying
  READY for a later land is the newest READY (land_gate precedent). Duplicate READY with no FIX
  between is the same attempt.
- `FIX`: after a READY in the segment, opens a fix interval — repeated FIXs in one interval are
  still one round when the next READY arrives (`fixCount` counts notes, `fixRounds` counts
  intervals closed by a READY). Before any READY in the segment it is an orphan FIX: counted,
  reported, and ignored by later lands (land_gate ignores pre-READY FIXes, `land_gate.py:134-137`).
- `LANDED` with ready-seen and no open FIX: a land — first-try when the segment had zero fix
  rounds (READY never followed by FIX), fixed otherwise; `timeToLandMs` = landed time minus the
  newest READY before it (0 is valid). The first qualifying land sets the row's `landedAtMs`/
  `timeToLandMs`. The segment then resets, so post-land events never revoke a land.
- `LANDED` with an open FIX: counted as `landedWithOpenFix`, no land, no reset — a FIX after the
  newest READY voids that READY (K05), so a following READY closes the round and a later LANDED
  can still land as fixed.
- `LANDED` with no READY in the segment: counted `landedNoReady`, time-to-land `null`, segment
  resets; never a first-try land.
- `SEEN` / `RED`: timeline and counts only.

Final row `lane` (disjoint partition of rows, current-segment state first): `still-open` (an open
FIX ends the row) > `ready-no-land` > `fix-no-ready` (orphan FIX only) > `first-try-land` >
`fixed-land` > `landed-no-ready` > `undated-only` > `no-ready` (dated SEEN/RED only). Historical
counts (`firstTryLands`, `fixRounds`, …) are cumulative over all segments and are not revoked by
a later segment; the lane names where the row ended.

## API

`world_lab/pieces/evidence-lane/evidence-lane.mjs` (pure: no clock, no I/O, input never mutated):

- `EVENT_KINDS` — frozen `['SEEN', 'READY', 'LANDED', 'FIX', 'RED']`.
- `kindOf(event)` -> the kind string or `null`. An explicit `kind` (else `type`) field wins and
  must be an exact member of `EVENT_KINDS` after trimming, colon included (`READY:` reads unknown:
  the `KIND:` prefix rule below is a note-text rule, never a spelling for the field); else the
  note text (`note`, else `text`) is parsed exactly as `ready_note.py:84-104` + `RED`: any `KIND:`
  prefix counts (`startswith`, so `FIX:tests failed` and `READY::` count), else the first
  whitespace token must be the kind, BOM ignored, exact uppercase only: `READY branch sha`,
  `FIX fell`, a bare `FIX` count; `FIXED`, `ready`, free text and non-objects read `null`.
- `parseEventTime(event)` -> epoch ms or `null`. Accepts an event object (first present of
  `at`, `timestamp`, `ts`, `t`, `time`, `createdAt`, `created_at`, `date`) or a raw time value.
  Numbers/Date/ISO/numeric-string per the DECIDED numeric rule above; `''`, `'missing-source'`,
  `null`, `undefined`, NaN/Infinity and unparseable strings read `null` (undated).
- `evidenceData(events)` -> `{rows, regions, pieces, totals}`:
  - Input: a flat array of board-note-shaped events `{row|rowId|...: string, region?, piece?,
    kind|type|note|text, at|timestamp|...}`; or board-shaped row wrappers
    `{id|row, region?, piece?, notes|events: [...]}` whose notes inherit the wrapper's row/
    region/piece when they carry none (a bare string note is an undated note). A record carrying
    a `notes` or `events` array is a wrapper — `notes` wins when both are present, and the
    record's own kind/time fields are then ignored (the record itself is not an event). A single
    wrapper object is accepted as a one-item input. Non-array junk reads as empty, never a throw.
  - `rows`: one entry per row with at least one known-kind event, sorted by row id:
    `{row, region, piece, lane, firstTryLand, firstTryLands, fixedLands, fixRounds, stillOpen,
    orphanFixes, landedNoReady, landedWithOpenFix, seenCount, readyCount, fixCount, landedCount,
    redCount, events, datedCount, undatedCount, firstReadyAtMs, landedAtMs, timeToLandMs,
    timeline: [{kind, atMs, index}]}` where `index` is the event's position in the flattened
    input (wrappers expanded in place, in note order). Kind counts include undated notes of that
    kind; the timeline and all timing fields are dated-only, `null` when no qualifying stamps exist.
  - `regions`: one entry per contract region (zeros when empty) plus any carried unknown region,
    contract order first then unknowns sorted: `{id, rows, events, datedEvents, undatedEvents,
    firstTryLands, fixedLands, fixRounds, stillOpenRows, orphanFixes}`.
  - `pieces`: one entry per carried piece string (plus `'unknown'` when any row lacks one),
    sorted: same fields as regions.
  - `totals`: `{eventsIn, malformedEvents, unknownKindEvents, undatedEvents, datedEvents, rows,
    firstTryLands, fixedLands, fixRounds, stillOpenRows, orphanFixes, landedNoReady}` with
    `eventsIn = malformed + unknownKind + undated + dated` and every rollup field equal to the
    sum of its per-row (resp. per-region) parts.

## Bench (measured 2026-12-16, run in world_lab/ with `node pieces/evidence-lane/bench.mjs`, node v22.23.5)

```
{"piece":"evidence-lane","events_in":10000,"rows":1000,"first_try_lands":500,"fixed_lands":250,"fix_rounds":250,"still_open":250,"undated":500,"dated":9500,"ms":15.502}
```

One run over 10,000 planted events (1,000 rows x 10, residues mod 4 as in README PLAN and the
bench header: 500 first-try lands, 250 fixed lands on one round each, 250 still-open, 500
undated) measures 15.502 ms in this run; three further runs the same day measured 16.643–26.516 ms
(the JSON shape and the guard are the contract, not the last digit). The guard derives every
expected total from the planting pattern, independently of the module, and refuses to print when
the module disagrees (warm-up and timed runs alike).

## Tests

Every rule above has a test in `world_lab/test/evidence-lane.test.mjs` (node --test, the repo's
convention): planted events group per row in timestamp order with exact first-try lands,
time-to-land and sorted rows, plus planted READY/LANDED over the real snapshot's 100 quests
landing first-try per region against a plain count (DONE WHEN 1); READY->FIX->READY as one fix
round with multiple FIX notes in one interval still one round, and an unclosed FIX still-open
(DONE WHEN 2); undated events in every spelling (`at` absent, `''`, `'missing-source'`,
unparseable) counted separately and excluded from the timeline, the state machine and
time-to-land — an undated FIX neither blocks a land nor ages a duration (DONE WHEN 3); region
and piece rollups reconciling with the per-row sums, lanes partitioning the rows, seeded
contract regions, carried-unknown and regionless buckets (DONE WHEN 4); and the edges the rules
pin: `kindOf` board-note spellings (`FIXED`, lowercase, colon/tab/BOM forms, explicit-kind
precedence), `parseEventTime` ISO/epoch-seconds/epoch-ms/Date/numeric-string and undated-holes
declare-first-field, duplicate READY as one attempt, LANDED-no-READY and LANDED-under-open-FIX,
equal timestamps ordered by input index (same-ms READY->LANDED = 0 ms), orphan FIXes, grouped
board wrappers inheriting row/region/piece, malformed and unknown-kind events counted once with
no lane row (`ghost` rows never appear), frozen-input non-mutation with shuffle-stable
classification, empty/malformed inputs giving zeroed totals, SEEN/RED timeline kinds that open
no round, and post-land segments that never revoke a first-try land. Reviewer pins added after
the first green run: colon-attached kinds (`READY:br`, `FIX:tests`, `READY::`) read exactly like
the source parser's `startswith` rule, while an explicit `kind: 'READY:'` reads unknown-kind and
lands nothing (the phone-review fix, row t_261216073238e6009e),
conflicting region/piece labels keep the first carried value, an undated LANDED lands nothing,
and a record carrying both `notes` and `events` arrays reads `notes` only.

## CONTRACT ASK

1. **The feed carries no board notes or events.** The snapshot cut drops notes entirely
   (`tools/snapshot.py` copies only `id/region/title/status/lane/assignee/difficulty/age_h` per
   quest) and the contract has no event collection (`contract.js:30`). A Suite port of this lane
   needs the row notes (`{by, note, text, at}`, `sqlite_board.py:363-365`) in the feed — as a
   new collection or nested on quests — before it can show a real timeline instead of planted
   ones. Engine decides the shape.
2. **Quests carry no `piece` field**, so per-piece rollups from the live feed are impossible
   today: this piece reads `piece` only when an event carries one and otherwise buckets
   `'unknown'`. If the feed gained the owning piece per row, the `'unknown'` bucket would empty.
   Engine decides.
3. **Board note times are epoch-seconds floats; contract times are ISO strings.** Both are read
   (DECIDED numeric rule), but one spelling in the feed would remove the magnitude heuristic.
   Engine decides.
