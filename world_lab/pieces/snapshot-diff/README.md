# piece: snapshot-diff — what changed between two reads

STUDY-QUALITY 12-10 (stale info is poison). Sources dated; anything outside its window sits under History.

## STUDY note (FIRST-GO, five parts, written before the first code line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured in this checkout on
2026-12-16: `ls tools/` holds only `study_freshness_check.py` (no hit for `test_study_door.py`), the same
absence sibling pieces record (`pieces/fires/README.md:7-11`, `pieces/coverage/README.md`). Per that
precedent the note ships inside the deliverable (this file) and the operative checks are the row CHECK
(`npm ci --ignore-scripts && node --test "test/*.test.mjs" && node pieces/snapshot-diff/bench.mjs`), the
full `node --test` suite and `python3 -m pytest -q`; no claim is made that the named door test passes.

- **ASKS:** Build the snapshot diff (G-24) as its own pure piece in `world_lab/pieces/snapshot-diff/`:
  given two snapshot-shaped reads (before/after), produce the change summary the world needs — units
  added/removed/state-changed, quests by stage movement, fires opened/cleared/aged, machines changed —
  every line a count or an id list, reconcilable (`before + delta = after` per counted kind). Pure
  function over the two inputs; identity inputs yield an all-zero diff. Tests for every DONE-WHEN rule
  in `world_lab/test/snapshot-diff.test.mjs`, a bench printing one JSON line, and this README. No edit
  outside the row's FILES; a contract change becomes a CONTRACT ASK below.
- **BEST:** Reuse, never rebuild (K12, searched 2026-12-16 by `diff`/`compare`/`reconcile`):
  `pieces/feed/server.mjs:38` `diffSnapshots(prev,next)` already diffs snapshots by id into apply-delta
  ops, with a key-order-insensitive `canon` at `:30-35`; `src/feed/contract.js:30` owns `COLLECTIONS`
  and `:102-119` owns `firesFrom`. This piece reuses those three (collections list, fire ids, canon
  semantics) but is a *report*, not ops: feed's diff throws on a missing collection, silently dedupes
  duplicate ids by `Map`, re-emits whole collections on reorder, and returns no counts — none of which
  satisfies DONE-WHEN 1-4. Conventions (one JSON bench line, guard before timing, real snapshot at test
  top, purity assertion) copied from `pieces/fires/{bench.mjs,README.md}` and `pieces/coverage/GATES.md`
  read 2026-12-16. No new package: `world_lab/package.json` (type module, node >=22) suffices.
- **DATA:** Contract (2026-12-15, `src/feed/contract.js`): collections `units,jobs,meters,machines,quests`
  (`:30`); unit headline state `alive` in `working|waiting|stopped` (`:27`), quest `status` in
  `todo|claimed|blocked|done|void` (`:29`), machine `state` free string (`:61`), meter `level` in
  `RED|AMBER|GREEN` (`:28`); fires are derived ids `` `${source}:${ref}` `` (`:105,108,112,116`), never
  stored, with no opened-at/age field. Real snapshot (`data/snapshot/world.json`, cut 2026-12-15T19:34:26Z,
  read 2026-12-16): 77 units (working 17, waiting 56, stopped 4), 239 jobs, 76 meters (RED 3, AMBER 15,
  GREEN 58), 5 machines (GREEN 3, RED 2), 100 quests (todo 67, claimed 33, blocked/done/void 0 — the cut
  takes open rows only), 24 derived fires. Environment measured 2026-12-16: node v22.23.5, npm 10.9.9.
  Load-bearing absence: `READY`/`landed` are board move names, not quest statuses
  (`pieces/moves/moves.mjs:138-140`; labels piece maps `todo` to a "ready" tier), and no code defines a
  progress rank or regression — the stage semantics below are DECIDED by this piece, documented, tested.
- **PLAN:** TDD, tests first, watched red. (1) `snapshotDiff(before, after)` pure and total: per
  collection over `COLLECTIONS`, index valid records by id (first wins), compute
  `{before, after, delta, added[], removed[], changed[{id, fields}], stateChanged[{id, from, to}], unchanged}`;
  `changed` compares every top-level field except free texts (`title, why, row_now, held, target` —
  DECIDED per the brief's "texts (titles) are never diffed or quoted beyond ids"), key-order-insensitively.
  (2) Quest stages: buckets over whatever `status` strings appear, transitions incl. `(added)`/`(removed)`
  pseudo-edges, per-stage `{before, after, entries, exits, stayed}` with `before + entries - exits = after`;
  progress rank DECIDED `todo(0) < claimed(1) < READY(2) < landed(3)`, `done` aliased to landed rank,
  `blocked`/`void`/unknown lateral — regressions are rank-decreasing transitions within the ranked set.
  (3) Fires via `firesFrom` on sanitized valid records: `opened`, `cleared`, `aged` (persisting ids),
  `levelChanged`, `ageDeltaS` from the two top-level `at` stamps (null when unparsable). (4) Gaps, never
  throws: missing/non-array collection, malformed record (non-object or bad `id`), duplicate id — counted
  in `gaps[]` with side/collection/kind; a missing side reads `null` counts/sets, never a silent zero.
  (5) Bench: planted mutations on a clone of the real snapshot, guard asserts identities + exact mutation
  counts before timing, then ms per diff. (6) This README with measured numbers, GATES.md, commit.
- **DONE-10/10:** (1) identity diff all-zero on the fixture + reconciliation in planted fixtures — gates
  G1/G2. (2) stage movements per transition with per-stage entries/exits sums — gate G3. (3) added/removed
  exact sorted sets; changed-but-same-count reported as changed — gates G4/G5. (4) malformed/missing
  counted as gaps, never thrown, never silent zero — gate G6. (5) bench one JSON line with units delta,
  quest transitions, fires opened/cleared, gaps, ms — gate G7. (6) full node suite + pytest green, no
  edit outside FILES — gates G8/G9. Remaining: G10 STUDY/README sections, G11 purity, G12 commit scope.
  DECIDED: stage rank and text-field exclusion above (no owner message names them; the brief's words are
  the nearest rule), first-wins duplicates, `null` for an absent side — all written here, never asked.

## Fix STUDY note (row t_2612160752329b4a38, phone-review fix; written before the first code edit of this row)

Check status of the named door, measured in this checkout on 2026-12-16: `tools/test_study_door.py` does not
exist (`ls tools/` holds only `study_freshness_check.py`), the same absence the original row recorded above
(`:7-12`). Per that precedent this note ships inside the deliverable (this file) and the operative checks are
the row CHECK (below), the piece gates in GATES.md and the full suites; no claim is made that the named door
test passes.

- **ASKS:** A phone seat reviewed the piece's whole landed diff (fleet main 421b1192b9b9, row
  t_2612160447265e75ba) and named one defect: `snapshotDiff` crashes with a RangeError instead of returning a
  total diff when a non-text field value is deeply nested (QUOTE `collections[coll] = diffCollection(coll,
  sides.before[coll], sides.after[coll]);`; a code judge checked the QUOTE is a real line of that diff and a
  second seat did not refute it). Fix that defect and nothing else, so the piece stays what the world already
  builds on: a RED node test in the piece's test file, the fix, green, and this README's one-line fixed note.
- **BEST:** Reuse, never rebuild (K12, searched 2026-12-16 by `diff`/`canon`/`compare`): the defect is not in
  the piece's accounting (which reads only counts/ids) but in its equality helper `canon`
  (`snapshot-diff.mjs:40-57`), which recurses per nesting level, mirroring `pieces/feed/server.mjs:30-35`.
  Reachability read at the QUOTE line: `diffCollection` -> `changedFields` (`:105-113`) / the headline compare
  (`:145`) -> `differs` (`:63`) -> `canon`; a ~5k-deep value overflows the JS stack (measured below) and the
  throw escapes `snapshotDiff`, breaking its "never throws" contract. `canon` is module-private — the only
  exports are `snapshotDiff` and `HEADLINE_FIELDS` (imported only by the piece test and bench) — so the fix is
  internal and observable only through the diff's output. No new package; node >=22 (package.json) suffices.
- **DATA:** Measured on this runner 2026-12-16 (node v22.23.5): a recursive canon over a value nested 1k deep
  renders, at 5k/10k/20k/50k it throws `RangeError: Maximum call stack size exceeded`. Contract
  (`src/feed/contract.js`, untouchable per README rule 3): `firesFrom` (`:102-119`) coerces a non-string
  machine `state` only after this piece sanitizes it to `''` (`:239`), and reads `level`/`alive`/`status` by
  strict comparison — a deeply nested object there is inert, so `canon` is the piece's only recursion. The
  pre-existing test `non-JSON field values in a damaged read never throw` pins BigInt/circular behaviour, so
  the fix must keep those canon semantics exactly (bigint distinct token, circular = one fixed token,
  key-order-insensitive) while only changing how the walk is executed.
- **PLAN:** TDD, watch red first. (1) Add one test: a unit record whose non-text field (`meta`) and headline
  field (`alive`) are each ~12k deep; identity reads unchanged, a different leaf reads changed with fields
  `['alive','meta']` and one `stateChanged`, all without a throw. (2) Fix: render `canon` over an explicit
  frame stack (iterative, same output strings, same seen-set circular semantics) so depth costs heap, not
  stack. (3) Keep everything else untouched: no new caps, no contract change, no edit outside FILES. (4) This
  README's one-line fixed note + History bullet with the test-count delta. (5) Run the row CHECK, GATES.md's
  G1-G12 and pytest; commit.
- **DONE-10/10:** (1) new test RED on the old canon (RangeError) — gates G1/G7. (2) same test GREEN after the
  fix, asserting a total diff is returned (totals.reconcile kept by the file's `assertReconciles`) — gate G2.
  (3) every other test in the file and the whole node suite green (0 fail), bench guard still passes — gates
  G3-G8. (4) pytest green — gate G9. (5) STUDYn five parts + History line present — gate G10. (6) commit
  scope clean (only `pieces/snapshot-diff/**` + the one test file) — gate G12. DECIDED: fix `canon`
  internally (no export, no contract change); keep the fix minimal and inside the row's FILES.

- **What was fixed (one line):** `canon` — the piece's key-order-insensitive equality helper — now renders
  over an explicit frame stack instead of recursing, so a non-text field value nested deeper than the JS
  stack (~5k levels, measured) reads as one comparable string and `snapshotDiff` returns its total diff,
  where the old recursive form crashed with a RangeError.

## API

`world_lab/pieces/snapshot-diff/snapshot-diff.mjs`:

- `snapshotDiff(before, after)` -> the change summary (pure, total: never throws, never mutates either
  input, repeat calls agree):
  - `collections` — one entry per contract collection (`units, jobs, meters, machines, quests`):
    `{before, after, delta, added, removed, changed, stateChanged, unchanged, headline}`.
    `added`/`removed` are exact sorted id lists (deduped by construction); `changed` is
    `[{id, fields}]` sorted by id for ids present both sides whose non-text fields differ (`fields`
    sorted); `stateChanged` is `[{id, from, to}]` for the headline field (`units.alive`, `jobs.enabled`,
    `meters.level`, `machines.state`, `quests.status`). A side whose collection is missing/non-array
    reads `null` for its counts and sets — absent is never reported as zero. When both sides are present:
    `before + delta = after`, `delta = |added| - |removed|`, `before = unchanged + |changed| + |removed|`.
  - `totals` — `{before, after, delta, added, removed, changed, unchanged}` summed over collections
    (`null` where any collection side is absent).
  - `questStages` — `{stages, transitions, progressions, regressions}` over quest `status` values
    (`null` when either side's `quests` collection is absent): `stages[s] = {before, after, entries,
    exits, stayed}` with `before + entries - exits = after` and each stage's entries/exits equal to the
    sums of its incoming/outgoing transition counts; `transitions` keys are `"from->to"` including the
    pseudo-stages `(added)` and `(removed)`; a quest with no usable `status` sits in `(missing)`.
    Rank (DECIDED): `todo 0 < claimed 1 < READY 2 < landed 3`, `done` = rank 3; regressions/progressions
    are transitions within the ranked set whose rank falls/rises (`blocked`, `void`, `(missing)`, unknown
    stages are counted in `transitions` but classified neither way).
  - `fires` — `{before, after, opened, cleared, aged, levelChanged, ageDeltaS}` from `firesFrom` on the
    valid records of each side: `opened`/`cleared`/`aged` (ids burning in both) sorted id lists,
    `levelChanged` `[{id, from, to}]` for persisting fires whose level flipped, `ageDeltaS` seconds
    between the two `at` stamps (`null` when either is unparsable). `null` overall when a fire-relevant
    collection is absent on either side (the gap is already counted under `collections`).
  - `gaps` — `[{side, collection, kind, id?, index?}]` with `kind` in `missing-collection`,
    `malformed-collection`, `malformed-record`, `duplicate-id`; `gapCount` its length. Malformed records
    and later duplicates are excluded from every count above (first occurrence wins) — `raw` lengths are
    recoverable as count + gaps on that side.
- `HEADLINE_FIELDS` — the per-collection headline field map, exported for tests/benches.

Free-text fields (`title, why, row_now, held, target`) never enter `changed` and none of their values
appears anywhere in the output (DECIDED, tested: a title-only change reads unchanged and a planted
title marker never appears in the serialized diff). The values that do appear are counts, ids, field
names, and the headline categorical tokens (`alive`, `status`, `state`, `level`, `enabled`) in
`stateChanged` from/to and as stage names — never prose from a text field. `(added)`, `(removed)` and
`(missing)` are reserved pseudo-stage names in transition/stage keys.

## Bench (measured 2026-12-16, run in world_lab/ with `node pieces/snapshot-diff/bench.mjs`)

```
{"piece":"snapshot-diff","diffs":2000,"ms_per_diff":1.574,"units":{"before":77,"after":77,"delta":0,"added":["bench_new_unit"],"removed":["git50"],"changed":2,"state_changed":1},"quest_transitions":{"(added)->todo":1,"claimed->(removed)":1,"claimed->todo":1,"todo->claimed":1},"quest_regressions":{"claimed->todo":1},"fires":{"before":24,"after":26,"opened":["machine:laptop","meter:gpu_duty","unit:bot"],"cleared":["meter:card_parity"],"aged":23},"gaps":0,"totals":{"before":497,"after":497,"delta":0,"added":2,"removed":2,"changed":8,"unchanged":487},"snapshot":{"units":77,"jobs":239,"meters":76,"machines":5,"quests":100}}
```

At the snapshot size (the real world cut 2026-12-15: 77 units, 239 jobs, 76 meters, 5 machines, 100
quests): one diff of the snapshot against a planted mutated copy is 1.57 ms (2,000 diffs, node
v22.23.5, this runner). The planted copy removes one unit, adds one, stops one (opening its unit fire),
rescores one, flips one job, turns a GREEN meter RED (fire opens) and a RED meter GREEN (fire clears),
flips one machine (fire opens), claims a todo, releases a claimed (the one regression), removes one
quest and adds one — and the bench guard throws before timing unless the diff reports exactly that and
reconciles per collection (497 records both sides, delta 0, 8 changed, 2 added, 2 removed, 0 gaps).

## Tests

Every DONE-WHEN rule has a test in `world_lab/test/snapshot-diff.test.mjs` (node --test): identity
all-zero on the real snapshot fixture, reconciliation per collection and in totals on planted fixtures,
stage transitions with per-stage entry/exit sums and regressions, exact sorted added/removed sets,
changed-but-same-count, gaps for missing/malformed/duplicate sections and records (never thrown, never
silent zero), fires opened/cleared/aged/level-changed against `firesFrom`, text-never-diffed, and purity.

## CONTRACT ASK

1. The brief's quest lifecycle `todo->claimed->READY->landed` has no status names in the contract
   (`QUEST_STATUS` is `todo|claimed|blocked|done|void`, `contract.js:29`): `READY` is a board move and
   `landed` rows leave the open-row snapshot entirely. This piece counts whatever status strings appear
   and aliases `done` to the landed rank; if the feed ever carries a real `READY` status, the rank table
   here should move into the contract (`contract.js`) so every piece reads one source.
2. Fires carry no birth time (`contract.js:49`), so "aged" between two reads can only be the persisting
   id set plus the gap between the snapshots' `at` stamps. A feed-carried `opened_at` per fire would
   make true age diffable; engine decides.
3. Duplicate ids and non-object records are contract errors (`validateSnapshot`, `contract.js:89`), and
   this piece counts them as gaps instead of throwing so a world can show "the read was damaged" without
   losing the rest of the diff. If the Suite port wants a stricter door, `validateSnapshot` already
   exists upstream of this piece.
