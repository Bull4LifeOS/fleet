# Gates: W-world-g14 seat-card (t_261216044646960841) — seat detail card per unit

Row: t_261216044646960841 · Piece: world_lab/pieces/seat-card · Tests: world_lab/test/seat-card.test.mjs
Scope: a pure per-unit seat detail card view-model over the landed feed shapes. Every field the
shape carries (alive, model, rating, full_power, quest join, and the rest of the Unit record) is
shown with its collection source + age; the two fields the shape does not carry (sessions,
child_sessions) read 'no reader yet' and are counted. Unknown id yields an explicit empty card.
Bench prints one JSON line from the real snapshot.

Each name-pinning CHECK awk-filters the node TAP lines of that one test together with the file's
failure total, so a gate cannot pass because the named test never ran.

- [x] G1: DONE-WHEN 1 — every snapshot unit carded with each carried field + source + age; missing fields read 'no reader yet'
  CHECK: cd world_lab && T=$(node --test test/seat-card.test.mjs 2>&1) && printf "snapshot77 ok=%d missing2 ok=%d filefail=%d\n" $(grep -c "^ok .*snapshot unit" <<< "$T") $(grep -c "^ok .*no reader yet exactly sessions" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: snapshot77 ok=1 missing2 ok=1 filefail=0
  EVIDENCE: snapshot77 ok=1 missing2 ok=1 filefail=0 (2026-12-16; oracle over all 77 units + quest join, 17 tests)

- [x] G2: DONE-WHEN 2 — no-reader-yet count equals the fields the shape lacks (oracle over the snapshot keys, bench total agrees)
  CHECK: cd world_lab && node pieces/seat-card/bench.mjs
  EXPECT: "no_reader_yet_total":154
  EVIDENCE: {"piece":"seat-card","units_carded":77,"fields_per_card":21,"no_reader_yet_per_card":2,"no_reader_yet_total":154,"reps":200,"ms_to_build_all_cards":1.3811,"ms_per_card":0.0179} (2026-12-16; 154 = sessions+child_sessions x 77, shape key union measured to lack both)

- [x] G3: DONE-WHEN 3 — unknown unit id yields an explicit empty card, never another unit's data
  CHECK: cd world_lab && T=$(node --test test/seat-card.test.mjs 2>&1) && printf "unknown ok=%d filefail=%d\n" $(grep -c "^ok .*unknown unit id yields" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: unknown ok=1 filefail=0
  EVIDENCE: unknown ok=1 filefail=0 (2026-12-16; empty card compared against every real unit's card)

- [x] G4: DONE-WHEN 4 — pure function: same input twice gives the same card; mutating the input after the fact changes nothing
  CHECK: cd world_lab && T=$(node --test test/seat-card.test.mjs 2>&1) && printf "pure ok=%d filefail=%d\n" $(grep -c "^ok .*pure function" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: pure ok=1 filefail=0
  EVIDENCE: pure ok=1 filefail=0 (2026-12-16; same-input-twice, post-build mutation of unit/quest/source, deep-frozen card; renderer edge test watched red on the pre-fix code then green)

- [x] G5: DONE-WHEN 5 — the seat-card test file passes whole (every rule of the brief has its test)
  CHECK: cd world_lab && node --test test/seat-card.test.mjs 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: # pass 17 / # fail 0 (2026-12-16)

- [x] G6: DONE-WHEN 6a — the whole world_lab suite passes (npm ci done; all test/*.test.mjs green)
  CHECK: cd world_lab && node --test "test/*.test.mjs" 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: # pass 659 / # fail 0 (2026-12-16, fresh run after final fixes; checker sub-agent independently measured 658/0 before the added edge test)

- [x] G7: DONE-WHEN 6b — python3 -m pytest -q passes with zero failures
  CHECK: python3 -m pytest -q 2>&1 | tail -1
  EXPECT: passed
  EVIDENCE: 6152 passed, 4 skipped, 868 xfailed in 228.68s (2026-12-16, fresh post-fix run; checker sub-agent measured the same counts independently)

- [x] G8: DONE-WHEN 6c — no edit outside FILES in the commit (world_lab/pieces/seat-card/, world_lab/test/seat-card.test.mjs)
  CHECK: git show --name-only --format= HEAD | grep -vE "^world_lab/(pieces/seat-card/|test/seat-card\.test\.mjs$)" | sort | tr '\n' ' '
  EXPECT: 
  EVIDENCE: empty output — the commit touches only world_lab/pieces/seat-card/{GATES.md,README.md,bench.mjs,seat-card.mjs} and world_lab/test/seat-card.test.mjs (the working tree's opencode.json harness modification was pre-existing and deliberately not committed)

- [x] G9: STUDY note (FIRST-GO) ships inside the piece README with all five parts (ASKS, BEST, DATA, PLAN, DONE-10/10)
  CHECK: grep -cE "ASKS:|BEST:|DATA:|PLAN:|DONE-10/10" world_lab/pieces/seat-card/README.md
  EXPECT: 5
  EVIDENCE: 5 (2026-12-16; written before the first code line — the named door test is absent in this checkout, recorded in the note itself)

- [x] G10: README carries the sibling-piece sections (API, Bench measured, Tests, CONTRACT ASK)
  CHECK: grep -cE "^## (API|Bench|Tests|CONTRACT ASK)" world_lab/pieces/seat-card/README.md
  EXPECT: 4
  EVIDENCE: 4 (2026-12-16)

- [x] G11: work is committed on the row branch
  CHECK: git log --oneline -1
  EXPECT: t_261216044646960841
  EVIDENCE: 28d6722 t_261216044646960841: seat-card — per-unit seat detail card, 21 fields with source+age, sessions/child_sessions no reader yet (154 over 77 units) (hash superseded by the evidence-fill amend of this file only)

# Gates: W-world-fix seat-card phone-review (t_26121608122874fcab) — a valid source timestamp survives an unnamed source

Row: t_26121608122874fcab · Piece: world_lab/pieces/seat-card · Tests: world_lab/test/seat-card.test.mjs
Scope: fix the one named PHONE-REVIEW defect and nothing else, so the piece stays what the world already builds
on. `sourceWithAge` discards a valid string source timestamp whenever the source name is missing, empty or
non-string, so every field of that collection reads at:null and age:'unknown' instead of carrying the string
with name 'unknown' and its computed age. Every other piece, src/feed/, data/ and every existing test stays
byte-identical; all suites stay green.

## STUDY note (FIRST-GO, written before this row's first code edit; the door test tools/test_study_door.py is
absent in this checkout, as the replay and fires rows recorded, so this note ships in the deliverable)

- **ASKS:** Fix the quoted line `? { name: entry.name, at: typeof entry.at === 'string' ? entry.at : null }`
  inside `sourceWithAge` (seat-card.mjs:80-86): the name and the timestamp must be read independently, so a
  missing/empty/non-string name reads 'unknown' while a valid string `at` is carried with its computed age.
  Reproduce with a node test in the piece's test file, red on the current piece, then green on the fix; keep
  every other piece, src/feed/, data/ and every existing test exactly as they are; one line in the piece
  README; the row check green (`cd world_lab && npm ci --ignore-scripts && node --test "test/*.test.mjs"`).
- **BEST:** Measured against the sibling resolutions (2026-12-16). (a) hud `sourceOf`
  (pieces/hud/format.js:96-103) resolves `at` only inside the named branch — the same defect shape one level
  up; not the precedent. (b) inventory-r5 `provenance` (pieces/inventory-r5/panel.mjs:54-64) resolves name and
  time independently but deliberately drops the time with a missing name (flags `missing-source`); not the
  precedent either. (c) notifications `sourceOfEvent` (pieces/notifications/notifications.mjs:138-147)
  resolves them independently — `str(s.name) ?? 'unknown'` and `isoOf(s.at)` — the house precedent that a name
  fallback must never take the timestamp with it. Chosen: (c) inside seat-card's own helper, keeping its
  string-only carry (no retained caller reference) and its 'unknown' name marker.
- **DATA:** The cut snapshot (data/snapshot/world.json) carries no source with a missing, empty or non-string
  name (all 15 name occurrences are non-empty strings), so the defect is real for live/edge inputs and absent
  from the cut: the fix moves no bench number (77 units carded, 154 no-reader-yet total) and no existing
  test's expected value. The nearest real shape — the jobs source with at:'' — reads age 'unknown' before and
  after, unchanged, because the empty string is a string and carries no time.
- **PLAN:** TDD, red first. (1) One new node test in test/seat-card.test.mjs: a source entry with a
  missing, empty and non-string name still carries a valid string `at` with its computed age — on units and
  quests, per field, in the text form, and at snapshot level; a non-string `at` still reads null; an
  empty-string `at` is still a string (carried, age 'unknown'). (2) Watch it fail on the quoted line
  (actual null, expected the timestamp). (3) Fix `sourceWithAge` to resolve name and `at` independently.
  (4) File green, whole world_lab suite green, python3 -m pytest -q green, README one-line fix note plus the
  behavior-sentence delta, these gates, then the commit.
- **DONE-10/10:** (1) the new test failed first on the pre-fix line for the defect's own reason — gate F1;
  (2) it passes on the fix — F2; (3) the whole seat-card test file green — F3; (4) the row check's whole
  world_lab suite green — F4/F8; (5) python3 -m pytest -q green — F5; (6) the README carries the one-line
  fix note — F6; (7) the commit touches only world_lab/pieces/seat-card/ and
  world_lab/test/seat-card.test.mjs — F7.

- [x] F1: RED first — the new defect test fails on the pre-fix line for the defect's own reason (at reads null where the string timestamp is due)
  CHECK: cd world_lab && rm -rf /tmp/opencode/seatcard-red && mkdir -p /tmp/opencode/seatcard-red/pieces/seat-card && cp -r test data /tmp/opencode/seatcard-red/ && cp pieces/seat-card/*.mjs /tmp/opencode/seatcard-red/pieces/seat-card/ && git -C .. show 96b740a3:world_lab/pieces/seat-card/seat-card.mjs > /tmp/opencode/seatcard-red/pieces/seat-card/seat-card.mjs && node --test --test-name-pattern='no valid name still carries' /tmp/opencode/seatcard-red/test/seat-card.test.mjs 2>&1 | grep -E '^not ok|^# fail|actual:|expected:' | tail -4
  EXPECT: # fail 1
  EVIDENCE: actual: ~ | # fail 1

- [x] F2: GREEN — the same named test passes on the fixed piece (name 'unknown', string at carried, age computed)
  CHECK: cd world_lab && node --test --test-name-pattern='no valid name still carries' test/seat-card.test.mjs 2>&1 | grep -E '^# (tests|pass|fail|skipped)'
  EXPECT: # fail 0
  EVIDENCE: # fail 0 | # skipped 0

- [x] F3: the whole seat-card test file stays green (every other test in it unchanged by the fix)
  CHECK: cd world_lab && node --test test/seat-card.test.mjs 2>&1 | grep -E '^# (tests|pass|fail)'
  EXPECT: # fail 0
  EVIDENCE: # pass 18 | # fail 0

- [x] F4: the row check's whole world_lab suite passes (node --test "test/*.test.mjs")
  CHECK: cd world_lab && node --test "test/*.test.mjs" 2>&1 | grep -E '^# (tests|pass|fail)'
  EXPECT: # fail 0
  EVIDENCE: # pass 1101 | # fail 0

- [x] F5: python3 -m pytest -q passes at the repo root
  CHECK: python3 -m pytest -q 2>&1 | tail -1
  EXPECT: passed
  EVIDENCE: 6152 passed, 4 skipped, 868 xfailed in 74.04s (0:01:14)

- [x] F6: the piece README carries the one-line fix note
  CHECK: awk '/^Fixed:/{n++} END{print "fixed_lines=" n+0}' world_lab/pieces/seat-card/README.md
  EXPECT: fixed_lines=1
  EVIDENCE: fixed_lines=1

- [x] F7: the commit touches only world_lab/pieces/seat-card/ and world_lab/test/seat-card.test.mjs
  CHECK: git show --name-only --format= HEAD | sed '/^$/d' | awk '/^world_lab\/(pieces\/seat-card\/|test\/seat-card\.test\.mjs$)/{ok++} !/^world_lab\/(pieces\/seat-card\/|test\/seat-card\.test\.mjs$)/{bad++} END{printf "inside=%d outside=%d\n", ok+0, bad+0}'
  EXPECT: outside=0
  EVIDENCE: inside=4 outside=0

- [x] F8: the row check's first step, npm ci --ignore-scripts, exits clean
  CHECK: cd world_lab && npm ci --ignore-scripts >/tmp/opencode/npm-ci-seatcard-fix.log 2>&1; echo rc=$?
  EXPECT: rc=0
  EVIDENCE: rc=0
