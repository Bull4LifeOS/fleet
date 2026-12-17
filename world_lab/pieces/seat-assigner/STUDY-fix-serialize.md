# STUDY note (FIRST-GO) — fix row t_2612162351118658a0, before the first code edit, 2026-12-17

Defect this row fixes (single, named): the module's own `fail()` diagnostics throw an
**unprefixed** `TypeError` ("Do not know how to serialize a BigInt") instead of the promised
prefixed `seat-assigner: …` error, for a value that `JSON.stringify` cannot serialize — the
seat and key are never named. This row fixes that defect and nothing else, so the piece stays
what the world already builds on.

Door-check note: the FIRST-GO door test named by the kit (`tools/test_study_door.py`) does
not exist in this checkout. Run live on 2026-12-17:
`python3 tools/test_study_door.py` → `[Errno 2] No such file or directory`; `ls tools/` holds
only `study_freshness_check.py`. This is the same absence the piece README (lines 13-18),
`STUDY-fix.md`, and the sibling pieces already record. Per that precedent this first-go note
ships inside the deliverable (this file) and the operative checks are the row CHECK, the full
`node --test` suite, the bench and `python3 -m pytest -q`; **no claim is made that the named
door test passes.**

- **ASKS:** Fix exactly the phone-review defect above in `world_lab/pieces/seat-assigner/`
  and `world_lab/test/seat-assigner.test.mjs`, nothing else. Write a node test that is RED on
  the current piece for a count that `JSON.stringify` cannot serialize, fix the cause, make it
  green. Keep every other piece, all of `src/feed/`, `data/` and every existing test exactly
  as they are and green. Add one README line saying what was fixed. Done when: the named test
  fails on the old line and passes on the fix; the whole suite is green; the README fix line
  exists; row CHECK green (`cd world_lab && npm ci --ignore-scripts && node --test
  "test/*.test.mjs"`); no edit outside FILES.
- **BEST:** Root cause, read live: `fail()` prefixes only inside its own body
  (`seat-assigner.mjs:28-30`), but each diagnostic builds its message by interpolating
  `JSON.stringify(x)` **into the argument**, so for a value JSON cannot serialize (a `BigInt`,
  a circular object, a throwing `toJSON`) the engine's own `TypeError` is thrown during
  argument evaluation — before `fail()` runs — dropping the prefix and the field names. The
  same unguarded-`JSON.stringify` idiom is the house pattern across sibling refusals
  (`seat-health.mjs:124`, `drilldown.mjs` ×5, `seat-card.mjs:164`), all unguarded; no
  reusable never-throwing renderer exists anywhere in the repo (searched), so this row builds
  one local to the piece — the minimal fix that keeps the README's own promise
  (`seat-assigner.mjs` README API line 109: "malformed fields throw a `seat-assigner:`
  `TypeError`"; DONE-10 #10) true. Fix the cause (never-throw serialization), never the
  assertion, never a throwaway catch that hides the value.
- **DATA:** Measured 2026-12-17 in this worktree (node v22.23.5). Baseline
  `node --test test/seat-assigner.test.mjs` → 13 tests, **13 pass, 0 fail**. Repro of the
  defect, live (each throws the unprefixed engine error, proving the count and its sibling
  diagnostics all lose the prefix/seats): `count-claimed-bigint`, `count-READY-bigint`,
  `seatid-bigint`, `alive-bigint`, `age-bigint` → `TypeError: Do not know how to serialize a
  BigInt`. `JSON.stringify` ground truth on a top-level arg: BigInt/circular/throwing-toJSON
  **throw**; `undefined`/function/symbol return `undefined` (no throw). All 7 diagnostic
  interpolations are at `seat-assigner.mjs` lines **41, 61, 69, 172, 176, 181, 185**; the
  quoted/named one is **41** (`readCount`). `npm ci --ignore-scripts` → exit 0 (node_modules
  now present). `tools/test_study_door.py` → absent (see door-check note).
- **PLAN:** (1) RED test in `world_lab/test/seat-assigner.test.mjs`, appended as a new
  standalone `test(...)` (existing 13 tests left byte-identical): a BigInt count is refused
  with the prefixed `seat-assigner:` `TypeError` that names the seat and key, and never the
  serialize error; plus a sweep proving every diagnostic survives a non-serializable value.
  (2) Watch it RED (unprefixed serialize error). (3) Add a local never-throwing `show(value)`
  to `seat-assigner.mjs` and use it in place of the raw `JSON.stringify(x)` at all 7
  diagnostic sites (one-cause fix; the named one is line 41). `show` returns the identical
  string `JSON.stringify` would for every currently-serializable value (so no existing test
  or bench output changes) and a stable type-tag fallback for a value JSON cannot serialize.
  (4) Watch the new tests GREEN; run the full suite, bench, `python3 -m pytest -q`. (5) Add
  the one README fix line (before `## STUDY note`, line 10, sibling house style) without
  touching the G10 (5) or G11 (4) gate counts. (6) Fill GATES EVIDENCE from fresh output,
  commit on the row branch.
- **DONE-10/10:** (1) the named count test is RED on the unfixed line and GREEN on the fix
  (evidence recorded); (2) the same protection holds for READY, seat id, alive, stage,
  region, age and quest id (no diagnostic throws the serialize error); (3) the earlier 13
  tests and the bench/oracle stay green with identical output; (4) the whole `world_lab`
  `node --test` suite is `# fail 0`; (5) `npm ci --ignore-scripts` and `node --test` exit 0;
  (6) `python3 -m pytest -q` exit 0; (7) the bench prints exactly one JSON line
  `{"piece":"seat-assigner", …}`; (8) README carries the one-line fix note, G10=5, G11=4
  unaffected; (9) no edit outside `world_lab/pieces/seat-assigner/` and
  `world_lab/test/seat-assigner.test.mjs` (new files only inside the piece dir); (10) work
  committed on `burst/t_2612162351118658a0`, fresh checks quoted.

DECIDED: apply the never-throwing `show()` to all seven diagnostic interpolations, not only
the quoted count line — the phone-review defect is "the module's own fail() diagnostics throw
an unprefixed TypeError" and all seven share the one cause; fixing only the count would leave
the README's own promise (`seat-assigner:` `TypeError` for every malformed field) false and
invite the identical re-flag at a sibling site. All are inside FILES, break no existing test
(the only inputs that change behavior are the ones that currently throw unprefixed), and add
no cap/limit/rule (class 11 clear).

---

# Gates: t_2612162351118658a0 — seat-assigner fail() diagnostic never throws unprefixed (this row)

Row: t_2612162351118658a0 · Piece: world_lab/pieces/seat-assigner · Tests: world_lab/test/seat-assigner.test.mjs
Scope: one cause — a diagnostic interpolating JSON.stringify(value) throws an unprefixed TypeError before fail() runs.
Each name-pinning CHECK counts the named TAP ok line and the file failure total, so a gate cannot pass because a test never ran.

- [ ] GS1: named count-defect test is green (prefixed refusal names seat and key)
  CHECK: cd world_lab && T=$(node --test test/seat-assigner.test.mjs 2>&1) && printf "count ok=%d sweep ok=%d filefail=%d\n" $(printf %s "$T" | grep -c "^ok .*count that JSON.stringify cannot serialize") $(printf %s "$T" | grep -c "^ok .*every fail() diagnostic survives") $(printf %s "$T" | grep -c "^not ok")
  EXPECT: count ok=1 sweep ok=1 filefail=0
  EVIDENCE: pending

- [ ] GS2: the full seat-assigner test file passes
  CHECK: cd world_lab && node --test test/seat-assigner.test.mjs 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: pending

- [ ] GS3: whole world_lab suite passes
  CHECK: cd world_lab && node --test "test/*.test.mjs" 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: pending

- [ ] GS4: bench prints one JSON line with piece seat-assigner
  CHECK: cd world_lab && node pieces/seat-assigner/bench.mjs
  EXPECT: "piece":"seat-assigner"
  EVIDENCE: pending

- [ ] GS5: python3 -m pytest -q passes
  CHECK: OUT=$(python3 -m pytest -q 2>&1); printf "pytest_exit=%d %s\n" $? "$(printf %s "$OUT" | tail -1)"
  EXPECT: pytest_exit=0
  EVIDENCE: pending

- [ ] GS6: no edit outside FILES (world_lab/pieces/seat-assigner/ and world_lab/test/seat-assigner.test.mjs)
  CHECK: git diff --name-only HEAD -- . | grep -vE "^world_lab/pieces/seat-assigner/|^world_lab/test/seat-assigner\.test\.mjs$" | sort | tr '\n' ' '
  EXPECT:
  EVIDENCE: pending

- [ ] GS7: README carries the one-line fix note and stays G10=5 / G11=4
  CHECK: printf "fix=%d asks=%d heads=%d\n" $(grep -c "^\*\*Fixed (row t_2612162351118658a0):\*\*" world_lab/pieces/seat-assigner/README.md) $(grep -cE "ASKS:|BEST:|DATA:|PLAN:|DONE-10/10" world_lab/pieces/seat-assigner/README.md) $(grep -cE "^## (API|Bench|Tests|CONTRACT ASK)" world_lab/pieces/seat-assigner/README.md)
  EXPECT: fix=1 asks=5 heads=4
  EVIDENCE: pending

- [ ] GS8: work is committed on the row branch
  CHECK: git log --oneline -1
  EXPECT: t_2612162351118658a0
  EVIDENCE: pending