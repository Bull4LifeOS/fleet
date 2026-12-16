# Gates: W-world-g32 (t_261216044802037444) — one-line world summary

Row: t_261216044802037444 · Piece: world_lab/pieces/world-summary · Tests: world_lab/test/world-summary.test.mjs
Scope: summaryData(snapshot, opts) builds one deterministic status line in the fixed template stated in the
piece README (seats working/alive/total, open quests by stage, fires open by level and worst size class,
oldest silent seat / open quest / fire ages, machines loaded, gaps) plus the structured breakdown behind it.
Missing input sections (units, quests, meters, machines, pinned read time) flip exactly their slots to '?'
and count one gap each; ages compute from per-record timestamps (quests also from age_h at the cut) at the
pinned read time, undated items counted never aged 0. Bench prints one JSON line with line, gaps, ms.

Each name-pinning CHECK greps the node TAP lines of that one test (ok <n> - <name> / not ok <n> - <name>)
together with the file's failure total, so a gate cannot pass because the named test never ran.

- [x] G1: DONE-WHEN 1 — the snapshot line holds exactly the template slots and every number reconciles with the breakdown
  CHECK: cd world_lab && T=$(node --test test/world-summary.test.mjs 2>&1) && printf "snapshot-line ok=%d filefail=%d\n" $(grep -c "^ok .*snapshot line holds exactly" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: snapshot-line ok=1 filefail=0
  EVIDENCE: snapshot-line ok=1 filefail=0 (20/20 piece tests pass; independent checker reran same)

- [x] G2: DONE-WHEN 2 — removing any one input section flips exactly its slots to '?' and increments the gap count (per section)
  CHECK: cd world_lab && T=$(node --test test/world-summary.test.mjs 2>&1) && printf "section-removal ok=%d filefail=%d\n" $(grep -c "^ok .*removing the .* section" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: section-removal ok=5 filefail=0
  EVIDENCE: section-removal ok=5 filefail=0 (units/quests/meters/machines/at each exact line + 1 gap)

- [x] G3: DONE-WHEN 3 — deterministic at a pinned read time (same input twice, identical string) and length bounded by the template
  CHECK: cd world_lab && T=$(node --test test/world-summary.test.mjs 2>&1) && printf "deterministic ok=%d bounded ok=%d filefail=%d\n" $(grep -c "^ok .*deterministic at a pinned" <<< "$T") $(grep -c "^ok .*bounded by the template" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: deterministic ok=1 bounded ok=1 filefail=0
  EVIDENCE: deterministic ok=1 bounded ok=1 filefail=0

- [x] G4: DONE-WHEN 4 — ages compute from timestamps at the pinned read time; undated items counted, never aged 0
  CHECK: cd world_lab && T=$(node --test test/world-summary.test.mjs 2>&1) && printf "ages ok=%d undated ok=%d filefail=%d\n" $(grep -c "^ok .*ages compute from timestamps" <<< "$T") $(grep -c "^ok .*undated items are counted" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: ages ok=1 undated ok=1 filefail=0
  EVIDENCE: ages ok=1 undated ok=1 filefail=0

- [x] G5: DONE-WHEN 5 — bench prints one JSON line {"piece":"world-summary",...} with summary line, gaps counted, ms to build
  CHECK: cd world_lab && node pieces/world-summary/bench.mjs
  EXPECT: {"piece":"world-summary"
  EVIDENCE: {"piece":"world-summary","line":"seats working=15 alive=20 total=24 | quests todo=67 claimed=33 blocked=0 | fires open=24 RED=3 AMBER=21 worst=RED | silent=? | qold=12d | fold=? | machines loaded=54.5% | gaps=0","gaps":0,...,"ms":0.248,...} (1 line)

- [x] G6: DONE-WHEN 6a — the whole world_lab suite passes
  CHECK: cd world_lab && node --test "test/*.test.mjs" 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: # fail 0 (662 pass, 0 fail)

- [x] G7: DONE-WHEN 6b — python3 -m pytest -q passes with zero failures
  CHECK: python3 -m pytest -q 2>&1 | grep -cE "^FAILED|^ERROR|[0-9]+ failed|failed in" || true
  EXPECT: 0
  EVIDENCE: 0 (6152 passed, 4 skipped, 868 xfailed)

- [x] G8: STUDY note (FIRST-GO) ships inside the piece README with all five parts, written before the first code line
  CHECK: grep -cE "ASKS:|BEST:|DATA:|PLAN:|DONE-10/10" world_lab/pieces/world-summary/README.md
  EXPECT: 5
  EVIDENCE: 5

- [x] G9: README carries the template, API, Bench measured, Tests and CONTRACT ASK sections
  CHECK: grep -cE "^## (API|Bench|Tests|CONTRACT ASK)" world_lab/pieces/world-summary/README.md
  EXPECT: 4
  EVIDENCE: 4

- [x] G10: no edit outside FILES in the commit (piece folder + its test file only)
  CHECK: git show --name-only --format= HEAD | grep -vE "^world_lab/pieces/world-summary/|^world_lab/test/world-summary\.test\.mjs$" | sort | tr '\n' ' '; echo END
  EXPECT: END
  EVIDENCE: END (git show of the row commit lists only world_lab/pieces/world-summary/{GATES,README,bench,world-summary}.mjs/md + world_lab/test/world-summary.test.mjs)
