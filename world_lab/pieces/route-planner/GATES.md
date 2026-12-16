# Gates: W-world-g22 (t_2612160447186cb833) — route planner over the road graph

Row: t_2612160447186cb833 · Piece: world_lab/pieces/route-planner · Tests: world_lab/test/route-planner.test.mjs
Scope: pure graph logic (no renderer, no DOM, no clock): shortest/cheapest route between any two
regions over the landed terrain road graph, per-leg costs from road-flow/weather multiplier
inputs where they exist, a closed leg excluded and named, and the no-route case as an explicit
result, never a throw. Builds on pieces/terrain (roads), pieces/roadflow (pulse-count curve)
and pieces/weather (region load); edits nothing outside this piece and its test file.

Each name-pinning CHECK awk-filters the node TAP lines of that one test (ok <n> - <name>) together
with the file's failure total, so a gate cannot pass because the named test never ran.

- [x] G1: DONE-WHEN 1 — all 90 ordered region pairs routed on the full graph, optimal vs brute force
  CHECK: cd world_lab && T=$(node --test test/route-planner.test.mjs 2>&1) && printf "pairs ok=%d oracle=%d filefail=%d\n" $(printf "%s" "$T" | grep -c "^ok .*all 90 ordered pairs") $(printf "%s" "$T" | grep -c "^ok .*brute-force oracle") $(printf "%s" "$T" | grep -c "^not ok")
  EXPECT: pairs ok=1 oracle=2 filefail=0
  EVIDENCE: pairs ok=1 oracle=2 filefail=0

- [x] G2: DONE-WHEN 2 — closing a leg excludes and names it and re-routes optimally; a cut-set yields explicit no-route
  CHECK: cd world_lab && T=$(node --test test/route-planner.test.mjs 2>&1) && printf "close ok=%d cutset=%d filefail=%d\n" $(printf "%s" "$T" | grep -c "^ok .*closing a leg excludes") $(printf "%s" "$T" | grep -c "^ok .*closing a cut-set") $(printf "%s" "$T" | grep -c "^not ok")
  EXPECT: close ok=1 cutset=1 filefail=0
  EVIDENCE: close ok=1 cutset=1 filefail=0

- [x] G3: DONE-WHEN 3 — flow/weather leg costs flip the route exactly at the cheaper-through-detour threshold, both directions
  CHECK: cd world_lab && T=$(node --test test/route-planner.test.mjs 2>&1) && printf "threshold ok=%d both_orders=%d filefail=%d\n" $(printf "%s" "$T" | grep -c "^ok .*exactly when the cheaper") $(printf "%s" "$T" | grep -c "^ok .*both orders") $(printf "%s" "$T" | grep -c "^not ok")
  EXPECT: threshold ok=1 both_orders=1 filefail=0
  EVIDENCE: threshold ok=1 both_orders=1 filefail=0

- [x] G4: DONE-WHEN 4 — route(a,a) is the empty route with cost 0; reversed routes are mirror images with equal cost
  CHECK: cd world_lab && T=$(node --test test/route-planner.test.mjs 2>&1) && printf "self ok=%d mirror=%d filefail=%d\n" $(printf "%s" "$T" | grep -c "^ok .*empty route with cost 0") $(printf "%s" "$T" | grep -c "^ok .*mirror images") $(printf "%s" "$T" | grep -c "^not ok")
  EXPECT: self ok=1 mirror=1 filefail=0
  EVIDENCE: self ok=1 mirror=1 filefail=0

- [x] G5: the full route-planner test file passes (every rule of the brief has its test)
  CHECK: cd world_lab && node --test test/route-planner.test.mjs 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: # tests 22 | # pass 22 | # fail 0

- [x] G6: DONE-WHEN 5 — bench prints one JSON line with pairs routed, ms for all 90 pairs, excluded legs in the planted case
  CHECK: cd world_lab && node pieces/route-planner/bench.mjs
  EXPECT: "piece":"route-planner"
  EVIDENCE: {"piece":"route-planner","nodes":10,"legs":18,"pairs_total":90,"pairs_routed":90,"ms_90_pairs":20.3,"longest_hops":3,"planted_excluded_legs":["A-B"],"planted_route":["A","C","B"],"planted_total_cost":12}

- [x] G7: DONE-WHEN 6a — the whole world_lab suite passes (all test/*.test.mjs green)
  CHECK: cd world_lab && node --test "test/*.test.mjs" 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: # tests 664 | # pass 664 | # fail 0

- [x] G8: DONE-WHEN 6b — python3 -m pytest -q passes with zero failures
  CHECK: OUT=$(python3 -m pytest -q 2>&1); printf "pytest_exit=%d %s\n" $? "$(printf %s "$OUT" | tail -1)"
  EXPECT: pytest_exit=0
  EVIDENCE: pytest_exit=0 6152 passed, 4 skipped, 868 xfailed in 282.30s

- [x] G9: no edit outside FILES (world_lab/pieces/route-planner/ and world_lab/test/route-planner.test.mjs)
  CHECK: git show --name-only --format= HEAD | grep -vE "^world_lab/pieces/route-planner/|^world_lab/test/route-planner\.test\.mjs$" | sort | tr '\n' ' '
  EXPECT:
  EVIDENCE: (no output)

- [x] G10: STUDY note (FIRST-GO) ships inside the piece README with all five parts (ASKS, BEST, DATA, PLAN, DONE-10/10)
  CHECK: grep -cE "ASKS:|BEST:|DATA:|PLAN:|DONE-10/10" world_lab/pieces/route-planner/README.md
  EXPECT: 5
  EVIDENCE: 5

- [x] G11: README carries the sibling-piece sections (API, Bench measured, Tests, CONTRACT ASK)
  CHECK: grep -cE "^## (API|Bench|Tests|CONTRACT ASK)" world_lab/pieces/route-planner/README.md
  EXPECT: 4
  EVIDENCE: 4

- [x] G12: work is committed on the row branch
  CHECK: git log --oneline -1
  EXPECT: t_2612160447186cb833
  EVIDENCE: 3dae2e9 t_2612160447186cb833: route planner over the road graph (W-world-g22)
