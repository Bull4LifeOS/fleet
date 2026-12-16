# Gates: SL-X W-world-g13 (t_26121604464348e473) — sound-free notification layer for world events

Row: t_26121604464348e473 · Piece: world_lab/pieces/notifications · Tests: world_lab/test/notifications.test.mjs
Scope: a stacking notice model with severity and source + age on every notice, dedupe of repeats,
expiry by age on events/clock reads only, and a hard cap of 5 visible notices (overflow counted).
No sound, no scheduling of its own. Adapters derive fire opened/cleared, quest landed and region
changed events from the landed fires/HUD/contract shapes.

Each name-pinning CHECK awk-filters the node TAP lines of that one test together with the file's
failure total, so a gate cannot pass because the named test never ran.

- [x] G1: DONE-WHEN 1 — each known kind produces exactly one notice with source + age; unknown kinds counted, never crashed
  CHECK: cd world_lab && T=$(mktemp) && node --test test/notifications.test.mjs >"$T" 2>&1; printf "kinds ok=%d unknown ok=%d filefail=%d\n" $(grep -c "^ok .*each known event kind produces exactly one notice" "$T") $(grep -c "^ok .*unknown event kinds are counted" "$T") $(grep -c "^not ok" "$T"); rm -f "$T"
  EXPECT: kinds ok=1 unknown ok=1 filefail=0
  EVIDENCE: kinds ok=1 unknown ok=1 filefail=0

- [x] G2: DONE-WHEN 2 — a repeat while visible dedupes (one notice, refreshed age), never stacks duplicates
  CHECK: cd world_lab && T=$(mktemp) && node --test test/notifications.test.mjs >"$T" 2>&1; printf "dedupe ok=%d filefail=%d\n" $(grep -c "^ok .*a repeat of the same event while visible dedupes" "$T") $(grep -c "^not ok" "$T"); rm -f "$T"
  EXPECT: dedupe ok=1 filefail=0
  EVIDENCE: dedupe ok=1 filefail=0

- [x] G3: DONE-WHEN 3 — visible never exceeds the cap of 5; overflow drops lowest severity oldest first and is counted
  CHECK: cd world_lab && T=$(mktemp) && node --test test/notifications.test.mjs >"$T" 2>&1; printf "cap ok=%d filefail=%d\n" $(grep -c "^ok .*visible notices never exceed the cap" "$T") $(grep -c "^not ok" "$T"); rm -f "$T"
  EXPECT: cap ok=1 filefail=0
  EVIDENCE: cap ok=1 filefail=0

- [x] G4: DONE-WHEN 4 — expired notices leave on the next event/clock read with fake time; no timers, no sound API in the source
  CHECK: cd world_lab && T=$(mktemp) && node --test test/notifications.test.mjs >"$T" 2>&1; printf "expiry ok=%d notimer ok=%d filefail=%d\n" $(grep -c "^ok .*expired notices leave on the next clock read" "$T") $(grep -c "^ok .*the piece uses no timers and no audio API" "$T") $(grep -c "^not ok" "$T"); rm -f "$T"
  EXPECT: expiry ok=1 notimer ok=1 filefail=0
  EVIDENCE: expiry ok=1 notimer ok=1 filefail=0

- [x] G5: DONE-WHEN 5 — bench prints one JSON line {"piece":"notifications",...} with events in, shown, deduped, dropped-overflow, ms per 1,000 events
  CHECK: cd world_lab && node pieces/notifications/bench.mjs
  EXPECT: {"piece":"notifications"
  EVIDENCE: {"piece":"notifications","events_in":10000,"notices_shown":796,"deduped":3,"dropped_overflow":9963,"expired":20,"unknown":9,"visible":5,"max_notices":5,"ttl_ms":30000,"ms_per_1000_events":19.888,"snap

- [x] G6: the full notifications test file passes (every rule of the brief has its test)
  CHECK: cd world_lab && node --test test/notifications.test.mjs 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: # pass 30 | # fail 0

- [x] G7: DONE-WHEN 6a — the whole world_lab suite passes (all test/*.test.mjs green)
  CHECK: cd world_lab && node --test "test/*.test.mjs" 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: # pass 672 | # fail 0

- [x] G8: DONE-WHEN 6b — python3 -m pytest -q passes with zero failures
  CHECK: OUT=$(python3 -m pytest -q 2>&1); printf "pytest_exit=%d %s\n" $? "$(printf %s "$OUT" | tail -1)"
  EXPECT: pytest_exit=0
  EVIDENCE: pytest_exit=0 6152 passed, 4 skipped, 868 xfailed in 232.77s (0:03:52)

- [x] G9: no edit outside FILES (world_lab/pieces/notifications/ and world_lab/test/notifications.test.mjs)
  CHECK: git show --name-only --format= HEAD | grep -vE "^world_lab/pieces/notifications/|^world_lab/test/notifications\.test\.mjs$" | sort | tr '\n' ' '
  EXPECT:
  EVIDENCE: (no output)

- [x] G10: STUDY note (FIRST-GO) ships inside the piece README with all five parts (ASKS, BEST, DATA, PLAN, DONE-10/10)
  CHECK: grep -cE "ASKS:|BEST:|DATA:|PLAN:|DONE-10/10" world_lab/pieces/notifications/README.md
  EXPECT: 5
  EVIDENCE: 5

- [x] G11: README carries the sibling-piece sections (API, Bench, Tests, CONTRACT ASK)
  CHECK: grep -cE "^## (API|Bench|Tests|CONTRACT ASK)" world_lab/pieces/notifications/README.md
  EXPECT: 4
  EVIDENCE: 4

- [x] G12: work is committed on the row branch
  CHECK: git log --oneline -1
  EXPECT: t_26121604464348e473
  EVIDENCE: 4033d2c t_26121604464348e473: sound-free notification layer for world events (cap 5, dedupe, event-driven expiry)

## Fix row t_261216064320a78df9 — isoOf() RangeError for a finite source time beyond the JS Date range

STUDY note (FIRST-GO, before the first code edit of this fix row):

- ASKS: fix only the phone-review defect — `isoOf()` throws RangeError for a finite source
  time beyond the JS Date range instead of returning null; reproduce RED in
  `world_lab/test/notifications.test.mjs`, fix, keep every other test green, one README line.
- BEST: sibling pieces already pin the shape: finite plus `|ms| <= 8.64e15`, else no time
  (`asks-lane.mjs:79-93`, `world-summary.mjs:45-66`, `seat-health.mjs:59`); `timeMs` here is
  documented to return null for a value that names no time (`notifications.mjs:60-65`), so the
  range check belongs there and `isoOf` must also never throw on an invalid Date.
- DATA: `timeMs` number branch is finite-only (`notifications.mjs:65`); `isoOf` is the quoted
  `new Date(t).toISOString()` (`:80`); both callers are `sourceOfEvent` (`:137,141`); no
  out-of-range test exists (`notifications.test.mjs:76-83` covers only a missing source).
- PLAN: (1) public-API test via `sourceAt` for beyond-range positive/negative finite times,
  the valid-sourceAt fallback, and the inclusive ±8.64e15 boundary — watch it go RED;
  (2) range-guard `timeMs` and invalid-Date-guard `isoOf`; (3) one-line README fix note.
- DONE-10/10: (1) RED on the old line for the right reason (RangeError); (2) GREEN after the
  fix with `sourceAt: null` and the notice still shown; (3) fallback and boundary pinned;
  (4) notifications file, full world_lab suite and pytest all green; (5) README one line;
  (6) no edit outside this piece dir and its test file.

- [x] F1: a test that fails on the old line and passes on the fix (sourceAt null, no throw)
  CHECK: cd world_lab && T=$(mktemp) && node --test test/notifications.test.mjs >"$T" 2>&1; printf "range ok=%d filefail=%d\n" $(grep -c "^ok .*finite source time outside the JS Date range" "$T") $(grep -c "^not ok" "$T"); rm -f "$T"
  EXPECT: range ok=1 filefail=0
  EVIDENCE: range ok=1 filefail=0 (RED first: RangeError Invalid time value at notifications.mjs:80; GREEN: pass 31 fail 0)

- [x] F2: the whole world_lab suite passes (the brief's Check command)
  CHECK: cd world_lab && node --test "test/*.test.mjs" 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: # pass 1017 | # fail 0 (npm ci --ignore-scripts ok, node v22.23.5)

- [x] F3: python3 -m pytest -q passes with zero failures
  CHECK: OUT=$(python3 -m pytest -q 2>&1); printf "pytest_exit=%d %s\n" $? "$(printf %s "$OUT" | tail -1)"
  EXPECT: pytest_exit=0
  EVIDENCE: pytest_exit=0 6152 passed, 4 skipped, 868 xfailed in 79.66s

- [x] F4: piece README says in one line what was fixed, and no file outside FILES changed
  CHECK: grep -c "8.64e15" world_lab/pieces/notifications/README.md; git status --porcelain -- world_lab/
  EXPECT: /1/
  EVIDENCE: 1 (sole 8.64e15 line, README.md:193); git status under world_lab/ shows only the 4 FILES paths
