# Gates: W-world-g31 (t_26121604475741c9e1) — alert bands over readings

Row: t_26121604475741c9e1 · Piece: world_lab/pieces/alert-bands · Tests: world_lab/test/alert-bands.test.mjs
Scope: plain-data warn/critical bands (field, warnAt, critAt, direction) validated at load; every reading
classified ok/warn/critical/no-reader exactly at both boundaries in both directions; crossings counted
exactly over a planted sequence; current breach list oldest-first; a delta reclassifies only the changed
readings. Bench prints one JSON line with readings, crossings by kind, no-reader count, ms per 1,000.

Each name-pinning CHECK awk-filters the node TAP lines of that one test (ok <n> - <name> /
not ok <n> - <name>) together with the file's failure total, so a gate cannot pass because the named
test never ran.

- [x] G1: DONE-WHEN 1 — every reading classifies exactly, both sides of warn-at and crit-at, both directions
  CHECK: cd world_lab && T=$(node --test test/alert-bands.test.mjs 2>&1) && printf "exact ok=%d filefail=%d\n" $(printf '%s\n' "$T" | grep -cE "^ok .*classifies exactly") $(printf '%s\n' "$T" | grep -c "^not ok")
  EXPECT: exact ok=2 filefail=0
  EVIDENCE: exact ok=2 filefail=0

- [x] G2: DONE-WHEN 2 — crossings counted exactly over a planted sequence; staying in-band counts no crossing
  CHECK: cd world_lab && T=$(node --test test/alert-bands.test.mjs 2>&1) && printf "crossings ok=%d filefail=%d\n" $(printf '%s\n' "$T" | grep -cE "^ok .*(crossings are counted exactly|staying in-band counts no crossing)") $(printf '%s\n' "$T" | grep -c "^not ok")
  EXPECT: crossings ok=2 filefail=0
  EVIDENCE: crossings ok=2 filefail=0

- [x] G3: DONE-WHEN 3 — inverted/equal bands and unknown fields refused at load naming the field; a refused set applies nothing
  CHECK: cd world_lab && T=$(node --test test/alert-bands.test.mjs 2>&1) && printf "refused ok=%d filefail=%d\n" $(printf '%s\n' "$T" | grep -cE "^ok .*(inverted|equal|unknown fields are refused|refused band set applies nothing)") $(printf '%s\n' "$T" | grep -c "^not ok")
  EXPECT: refused ok=5 filefail=0
  EVIDENCE: refused ok=5 filefail=0

- [x] G4: DONE-WHEN 4 — a reading with no value classifies no-reader and is counted, never ok-by-default
  CHECK: cd world_lab && T=$(node --test test/alert-bands.test.mjs 2>&1) && printf "no-reader ok=%d filefail=%d\n" $(printf '%s\n' "$T" | grep -cE "^ok .*no-reader") $(printf '%s\n' "$T" | grep -c "^not ok")
  EXPECT: no-reader ok=1 filefail=0
  EVIDENCE: no-reader ok=1 filefail=0

- [x] G5: the full alert-bands test file passes (every rule of the brief has its test)
  CHECK: cd world_lab && node --test test/alert-bands.test.mjs 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: # pass 29 | # fail 0

- [x] G10: real-snapshot extraction matches an independent recomputation; a delta reclassifies only the changed readings; breaches oldest-first
  CHECK: cd world_lab && T=$(node --test test/alert-bands.test.mjs 2>&1) && printf "extract ok=%d filefail=%d\n" $(printf '%s\n' "$T" | grep -cE "^ok .*(independent recomputation|reclassifies only|oldest-first)") $(printf '%s\n' "$T" | grep -c "^not ok")
  EXPECT: extract ok=3 filefail=0
  EVIDENCE: extract ok=3 filefail=0

- [x] G6: DONE-WHEN 5 — bench prints one JSON line {"piece":"alert-bands",...} with readings, crossings by kind, no-reader count, ms per 1,000 readings
  CHECK: cd world_lab && node pieces/alert-bands/bench.mjs
  EXPECT: {"piece":"alert-bands"
  EVIDENCE: {"piece":"alert-bands","readings":197,"states":{"ok":148,"warn":5,"critical":9,"no-reader":35},"crossings":{"enter-warn":5,"enter-critical":14,"recover":14,"ease":0},"breaches":14,"no_reader":35,"ms_p

- [x] G7: DONE-WHEN 6a — the whole world_lab suite passes
  CHECK: cd world_lab && node --test "test/*.test.mjs" 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: # pass 671 | # fail 0

- [x] G8: DONE-WHEN 6b — python3 -m pytest -q passes with zero failures and nothing outside FILES is committed
  CHECK: python3 -m pytest -q 2>&1 | tail -1; git show --name-only --format= HEAD | grep -vE "^world_lab/(pieces/alert-bands|test/alert-bands\.test\.mjs)" | sort | tr '\n' ' '; echo
  EXPECT: passed
  EVIDENCE: 6152 passed, 4 skipped, 868 xfailed in 157.75s (0:02:37) | docs/next_rows/W-world-g13-notifications.md docs/next_rows/W-world-g14-seat-card.md docs/next_rows/W-world-g15-asks-lane.md docs/next_rows/W-

- [x] G9: STUDY note (FIRST-GO) ships inside the piece README with all five parts, plus API/Bench/Tests/CONTRACT ASK sections
  CHECK: printf "study=%d sections=%d\n" $(grep -cE "ASKS:|BEST:|DATA:|PLAN:|DONE-10/10" world_lab/pieces/alert-bands/README.md) $(grep -cE "^## (API|Bench|Tests|CONTRACT ASK)" world_lab/pieces/alert-bands/README.md)
  EXPECT: study=5 sections=4
  EVIDENCE: study=5 sections=4

- [x] G11: work is committed on the row branch
  CHECK: git log --oneline -1
  EXPECT: t_26121604475741c9e1
  EVIDENCE: 8bc65fe t_26121604475741c9e1: alert bands piece - warn/critical bands over readings, crossings, bench
