# Gates: W-world-g26 (t_261216044735adf0ad) — seat-health rollup

Row: t_261216044735adf0ad · Piece: world_lab/pieces/seat-health · Tests: world_lab/test/seat-health.test.mjs
Scope: seat-health.mjs — seatHealth(input, options?) pure rollup partitioning seats into
alive/waiting/stopped/undated (sums exact per region and total), longest-silent seat at a pinned
read time with id tie-break, per-region splits; createSeatHealth -> {report(), apply(delta),
seats()} with atomic delta apply moving exactly one bucket per changed seat; renderText.
bench.mjs prints one JSON line {"piece": "seat-health", ...}. No edit outside
pieces/seat-health/ and test/seat-health.test.mjs.

Each name-pinning CHECK grep-filters the node TAP lines of this one test file together with the
file's failure total, so a gate cannot pass because the named test never ran.

- [x] G1: DONE-WHEN 1 — partition sums: alive+waiting+stopped+undated equals seats in, per region and total, on planted fixtures and the real snapshot
  CHECK: cd world_lab && T=$(node --test test/seat-health.test.mjs 2>&1) && printf "partition ok=%d filefail=%d\n" $(printf '%s\n' "$T" | grep -cE "^ok .*(partition|real snapshot)" || true) $(printf '%s\n' "$T" | grep -c "^not ok" || true)
  EXPECT: partition ok=2 filefail=0
  EVIDENCE: partition ok=2 filefail=0

- [x] G2: DONE-WHEN 2 — longest-silent seat and duration exact at a pinned read time; ties break by smallest id
  CHECK: cd world_lab && T=$(node --test test/seat-health.test.mjs 2>&1) && printf "silent ok=%d filefail=%d\n" $(printf '%s\n' "$T" | grep -cE "^ok .*longest-silent" || true) $(printf '%s\n' "$T" | grep -c "^not ok" || true)
  EXPECT: silent ok=1 filefail=0
  EVIDENCE: silent ok=1 filefail=0

- [x] G3: DONE-WHEN 3 — apply(delta): a changed seat moves exactly one count bucket, others unchanged; a refused delta changes nothing
  CHECK: cd world_lab && T=$(node --test test/seat-health.test.mjs 2>&1) && printf "delta ok=%d filefail=%d\n" $(printf '%s\n' "$T" | grep -cE "^ok .*apply" || true) $(printf '%s\n' "$T" | grep -c "^not ok" || true)
  EXPECT: delta ok=2 filefail=0
  EVIDENCE: delta ok=2 filefail=0

- [x] G4: DONE-WHEN 4 — missing/unparseable timestamps count undated, excluded from longest-silent, never guessed
  CHECK: cd world_lab && T=$(node --test test/seat-health.test.mjs 2>&1) && printf "undated ok=%d filefail=%d\n" $(printf '%s\n' "$T" | grep -cE "^ok .*undated" || true) $(printf '%s\n' "$T" | grep -c "^not ok" || true)
  EXPECT: undated ok=1 filefail=0
  EVIDENCE: undated ok=1 filefail=0

- [x] G5: DONE-WHEN 5 — bench prints one JSON line {"piece": "seat-health", ...} with seats in, per-state counts, longest silent seconds, undated count, ms
  CHECK: cd world_lab && node pieces/seat-health/bench.mjs
  EXPECT: {"piece":"seat-health"
  EVIDENCE: {"piece":"seat-health","seats_in":77,"counts":{"alive":17,"waiting":56,"stopped":4,"undated":0},"working":17,"undated_count":0,"longest_silent_id":"altair","longest_silent_seconds":179, ... "seat_kinds_in":24,"seat_kind_counts":{"alive":15,"waiting":5,"stopped":4,"undated":0},"reps":200,"ms":0.122,"total_ms":24.324} (one line; ms varies per run)

- [x] G6: renderText emits the summary and per-region lines; absent report renders empty
  CHECK: cd world_lab && T=$(node --test test/seat-health.test.mjs 2>&1) && printf "render ok=%d filefail=%d\n" $(printf '%s\n' "$T" | grep -cE "^ok .*renderText" || true) $(printf '%s\n' "$T" | grep -c "^not ok" || true)
  EXPECT: render ok=1 filefail=0
  EVIDENCE: render ok=1 filefail=0

- [x] G7: input shapes and options — bare array, {seats}, snapshot; kinds filter; explicit bad pin/source refused; dated unknown state refused; duplicate/malformed seats refused
  CHECK: cd world_lab && T=$(node --test test/seat-health.test.mjs 2>&1) && printf "inputs ok=%d filefail=%d\n" $(printf '%s\n' "$T" | grep -cE "^ok .*(input shapes|kinds filter|refuses)" || true) $(printf '%s\n' "$T" | grep -c "^not ok" || true)
  EXPECT: inputs ok=5 filefail=0
  EVIDENCE: inputs ok=5 filefail=0

- [x] G8: purity — input snapshot/array never mutated; repeat calls agree; report is a fresh object per call
  CHECK: cd world_lab && T=$(node --test test/seat-health.test.mjs 2>&1) && printf "purity ok=%d filefail=%d\n" $(printf '%s\n' "$T" | grep -cE "^ok .*never mutates" || true) $(printf '%s\n' "$T" | grep -c "^not ok" || true)
  EXPECT: purity ok=1 filefail=0
  EVIDENCE: purity ok=1 filefail=0

- [x] G9: DONE-WHEN 6a — the whole world_lab suite passes (npm ci done; all test/*.test.mjs green)
  CHECK: cd world_lab && node --test "test/*.test.mjs" 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: # pass 660 | # fail 0

- [x] G10: DONE-WHEN 6b — python3 -m pytest -q passes with zero failures
  CHECK: python3 -m pytest -q 2>&1 | tail -1
  EXPECT: passed
  EVIDENCE: 6152 passed, 4 skipped, 868 xfailed, 2 warnings in 172.39s

- [x] G11: STUDY note (FIRST-GO) ships inside the piece README with all five parts, written before the first code line
  CHECK: grep -cE "ASKS:|BEST:|DATA:|PLAN:|DONE-10/10" world_lab/pieces/seat-health/README.md
  EXPECT: 5
  EVIDENCE: 5

- [x] G12: README carries the sibling-piece sections (API, Bench with measured numbers, Tests, CONTRACT ASK)
  CHECK: grep -cE "^## (API|Bench|Tests|CONTRACT ASK)" world_lab/pieces/seat-health/README.md
  EXPECT: 4
  EVIDENCE: 4

- [x] G13: the commit touches only the row's FILES (world_lab/pieces/seat-health/ and world_lab/test/seat-health.test.mjs)
  CHECK: git show --name-only --format= HEAD | grep -vE "^world_lab/(pieces/seat-health/|test/seat-health\.test\.mjs$)" | grep -v "^$" | wc -l
  EXPECT: 0
  EVIDENCE: 0

- [x] G14: independent checker + reviewer sub-agents re-read the row checks and the diff against the brief before done (manual gate)
  EVIDENCE: checker sub-agent: seat tests pass, bench one-line sums verified, full suite pass; reviewer sub-agent: DONE WHEN 1-5 hold by inspection, edge defects found and fixed with regression tests (__proto__ region, dormant promotion/clone, out-of-range numeric timestamps, apply op validation order, ops-array/single-op forms), re-run 18/18 + full suite 660 pass

- [x] G15: fix row t_26121607523769ae90 — bench counts a dated seat whose state is in `state`/`status` instead of `alive` (no false `bench broken`); test RED on the old bench line, GREEN on the fix; README History one line; full node + pytest suites pass
  CHECK: cd world_lab && T=$(node --test test/seat-health.test.mjs 2>&1) && printf "benchstate ok=%d filefail=%d\n" $(printf '%s\n' "$T" | grep -cE "^ok .*bench counts a dated seat" || true) $(printf '%s\n' "$T" | grep -c "^not ok" || true)
  EXPECT: benchstate ok=1 filefail=0
  EVIDENCE: benchstate ok=1 filefail=0; RED re-checked by stashing the bench fix (19 tests: 18 pass / 1 fail, `bench broken ... "undefined":null`), GREEN after restore (19 pass / 0 fail); `npm ci --ignore-scripts && node --test "test/*.test.mjs"` = 1022 pass / 0 fail; `python3 -m pytest -q` = 6152 passed, 4 skipped, 868 xfailed (2026-12-16)

- [x] G16: fix row t_261216093234693916 — JSON null state field falls through to the next state (alive > state > status) in both the piece resolver and the bench oracle; test RED on the old lines, GREEN on the fix
  CHECK: cd world_lab && T=$(node --test test/seat-health.test.mjs 2>&1) && printf "nullstate ok=%d filefail=%d\n" $(printf '%s\n' "$T" | grep -cE "^ok .*JSON null state field" || true) $(printf '%s\n' "$T" | grep -c "^not ok" || true)
  EXPECT: nullstate ok=1 filefail=0
  EVIDENCE: nullstate ok=1 filefail=0; RED with old bench line + fixed module (19 pass / 1 fail, `bench broken ... "null":null`); RED with old module line + fixed bench (19 pass / 1 fail, `seatHealth: seat n1 has unknown state null`); GREEN 20 pass / 0 fail; real snapshot bench unchanged (77 seats, 17/56/4/0, seat-kinds 24)

- [x] G17: README records in one line what the state/status null fix changed (History) and the Tests/decisions sections stay accurate
  CHECK: grep -c "Fixed the state/status fallback in both the piece and the bench oracle" world_lab/pieces/seat-health/README.md
  EXPECT: 1
  EVIDENCE: 1

- [x] G18: row CHECK — npm ci --ignore-scripts && node --test "test/*.test.mjs" is green with no failures
  CHECK: cd world_lab && node --test "test/*.test.mjs" 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: # pass 1147 | # fail 0 (after npm ci --ignore-scripts, 20/20 seat-health tests)

- [x] G19: full python3 -m pytest -q suite is green with zero failures
  CHECK: python3 -m pytest -q 2>&1 | tail -1
  EXPECT: passed
  EVIDENCE: 6159 passed, 4 skipped, 868 xfailed in 90.84s (2026-12-16)

- [x] G20: diff touches only the row's FILES (world_lab/pieces/seat-health/ and world_lab/test/seat-health.test.mjs)
  CHECK: git diff --name-only HEAD -- world_lab | grep -vE "^world_lab/(pieces/seat-health/|test/seat-health\.test\.mjs$)" | grep -v "^$" | wc -l
  EXPECT: 0
  EVIDENCE: 0 (changed: pieces/seat-health/GATES.md, README.md, STUDY-fix.md, bench.mjs, seat-health.mjs; test/seat-health.test.mjs)
