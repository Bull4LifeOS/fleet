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
