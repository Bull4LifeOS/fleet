# Gates: W-world-g09 MOVE PANEL (t_26121603162627020d) — preview panel for pieces/moves

Row: t_26121603162627020d · Piece: world_lab/pieces/movepanel · Tests: world_lab/test/movepanel.test.mjs
Scope: the panel every move shows before it runs: the move, its preview text (the tool's own
dry-run output as given), the four hard-line refusals from pieces/moves, a confirm step only for
the destructive subset, and the audit line after. Pure model plus injected-document DOM view;
no command is ever run, and at rest the view schedules no frame.

Each name-pinning CHECK awk-filters the node TAP lines of that one test together with the
file's failure total, so a gate cannot pass because the named test never ran.

- [x] G1: DONE-WHEN — refusals for the four hard lines (money, key value, live bot, public post), before any preview, no planted value echoed
  CHECK: cd world_lab && T=$(node --test test/movepanel.test.mjs 2>&1) && printf "hardlines ok=%d filefail=%d\n" $(printf "%s" "$T" | grep -c "^ok .*the four hard lines are refused before any preview") $(printf "%s" "$T" | grep -c "^not ok")
  EXPECT: hardlines ok=1 filefail=0
  EVIDENCE: hardlines ok=1 filefail=0

- [x] G2: DONE-WHEN — confirm only when destructive (cancel/land/restart), confirmPanel no-ops otherwise
  CHECK: cd world_lab && T=$(node --test test/movepanel.test.mjs 2>&1) && printf "confirm ok=%d filefail=%d\n" $(printf "%s" "$T" | grep -c "^ok .*confirm only when destructive") $(printf "%s" "$T" | grep -c "^not ok")
  EXPECT: confirm ok=1 filefail=0
  EVIDENCE: confirm ok=1 filefail=0

- [x] G2b: confirmPanel changes nothing unless the panel awaits confirm (same reference back)
  CHECK: cd world_lab && T=$(node --test test/movepanel.test.mjs 2>&1) && printf "confirmnoop ok=%d filefail=%d\n" $(printf "%s" "$T" | grep -c "^ok .*confirmPanel changes nothing unless") $(printf "%s" "$T" | grep -c "^not ok")
  EXPECT: confirmnoop ok=1 filefail=0
  EVIDENCE: confirmnoop ok=1 filefail=0

- [x] G3: DONE-WHEN — audit line format pinned exactly (preview, confirm-required, refused, confirmed)
  CHECK: cd world_lab && T=$(node --test test/movepanel.test.mjs 2>&1) && printf "audit ok=%d filefail=%d\n" $(printf "%s" "$T" | grep -c "^ok .*audit line format is pinned") $(printf "%s" "$T" | grep -c "^not ok")
  EXPECT: audit ok=1 filefail=0
  EVIDENCE: audit ok=1 filefail=0

- [x] G4: caller dry-run text shown as given, but never for a refused move; unknown/bad args refuse
  CHECK: cd world_lab && T=$(node --test test/movepanel.test.mjs 2>&1) && printf "dryrun ok=%d filefail=%d\n" $(printf "%s" "$T" | grep -c "^ok .*caller dry-run text is shown as given") $(printf "%s" "$T" | grep -c "^not ok")
  EXPECT: dryrun ok=1 filefail=0
  EVIDENCE: dryrun ok=1 filefail=0

- [x] G5: DOM view — confirm button only for a destructive preview, no preview element when refused, click reports to host only
  CHECK: cd world_lab && T=$(node --test test/movepanel.test.mjs 2>&1) && printf "viewbtn ok=%d filefail=%d\n" $(printf "%s" "$T" | grep -c "^ok .*the DOM view shows the confirm button only") $(printf "%s" "$T" | grep -c "^not ok")
  EXPECT: viewbtn ok=1 filefail=0
  EVIDENCE: viewbtn ok=1 filefail=0

- [x] G5b: DOM view — a confirm click only reports the panel to the host; the view runs nothing itself
  CHECK: cd world_lab && T=$(node --test test/movepanel.test.mjs 2>&1) && printf "click ok=%d filefail=%d\n" $(printf "%s" "$T" | grep -c "^ok .*a confirm click only reports to the host") $(printf "%s" "$T" | grep -c "^not ok")
  EXPECT: click ok=1 filefail=0
  EVIDENCE: click ok=1 filefail=0

- [x] G6: at rest the view schedules no frame and draws nothing (update coalesces, destroy cancels)
  CHECK: cd world_lab && T=$(node --test test/movepanel.test.mjs 2>&1) && printf "rest ok=%d filefail=%d\n" $(printf "%s" "$T" | grep -c "^ok .*at rest the view schedules no frame") $(printf "%s" "$T" | grep -c "^not ok")
  EXPECT: rest ok=1 filefail=0
  EVIDENCE: rest ok=1 filefail=0

- [x] G7: DONE-WHEN — bench renders 50 previews and prints one JSON line {"piece":"movepanel",...}
  CHECK: cd world_lab && node pieces/movepanel/bench.mjs
  EXPECT: {"piece":"movepanel","previews":50
  EVIDENCE: {"piece":"movepanel","previews":50,"renders":50,"frames_scheduled":50,"frames_at_rest":0,"refusals":6,"moves":17,"ms":9,"ms_per_preview":0.1801}

- [x] G8: the full movepanel test file passes
  CHECK: cd world_lab && node --test test/movepanel.test.mjs 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: # pass 15 | # fail 0

- [x] G9: DONE-WHEN — the whole world_lab suite passes (every test green, ours and all others)
  CHECK: cd world_lab && node --test "test/*.test.mjs" 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: # pass 380 | # fail 0

- [x] G10: python3 -m pytest -q passes with zero failures
  CHECK: OUT=$(python3 -m pytest -q 2>&1); printf "pytest_exit=%d %s\n" $? "$(printf %s "$OUT" | tail -1)"
  EXPECT: pytest_exit=0
  EVIDENCE: pytest_exit=0 6150 passed, 4 skipped, 868 xfailed in 117.01s

- [x] G11: no edit outside FILES (world_lab/pieces/movepanel/ and world_lab/test/movepanel.test.mjs)
  CHECK: git show --name-only --format= HEAD | grep -vE "^world_lab/pieces/movepanel/|^world_lab/test/movepanel\.test\.mjs$" | sort | tr '\n' ' '
  EXPECT: 
  EVIDENCE: (no output)

- [x] G12: STUDY note (FIRST-GO) ships in the piece README with all five parts
  CHECK: grep -cE "ASKS:|BEST:|DATA:|PLAN:|DONE-10/10" world_lab/pieces/movepanel/README.md
  EXPECT: 5
  EVIDENCE: 5

- [x] G13: README carries API, Bench with measured numbers, Tests and CONTRACT ASK
  CHECK: grep -cE "^## (API|Bench|Tests|CONTRACT ASK)" world_lab/pieces/movepanel/README.md
  EXPECT: 4
  EVIDENCE: 4

- [x] G14: work is committed on the row branch
  CHECK: git log --oneline -1
  EXPECT: t_26121603162627020d
  EVIDENCE: bd510e2 t_26121603162627020d: movepanel preview panel for moves (evidence line amended in; HEAD names the row)
