# Gates: W-world-g19 (t_2612160447059bd371) — the fire detail card

Row: t_2612160447059bd371 · Piece: world_lab/pieces/fire-card · Tests: world_lab/test/fire-card.test.mjs
Scope: one card per fire — source (contract source/ref joined to its snapshot record), age at a pinned read
time, size class by age (<1h/<6h/<24h/older), owner-or-none (a claimed row naming the fire) — each with
provenance source + age; history lists exactly the journal events for that fire id in seq order, or
`no reader yet` when absent; a cleared event ends the card cleared with final age and a reopen starts a new
generation. Bench prints one JSON line with fires carded / history events read / no-reader count / ms.

Each name-pinning CHECK awk-filters the node TAP lines of that one test (ok <n> - <name> / not ok <n> - <name>)
together with the file's failure total, so a gate cannot pass because the named test never ran.
Note: the first CHECK of each pair runs before the module exists (red demonstration is recorded in the commit
body / final report); checkboxes below are only ticked with fresh evidence.

- [x] G1: DONE-WHEN 1a — card shows source, age at pinned read time, size class, owner-or-none, each with provenance source + age
  CHECK: cd world_lab && T=$(node --test test/fire-card.test.mjs 2>&1); printf "card-fields ok=%s filefail=%s\n" "$(printf '%s\n' "$T" | grep -c "^ok .*card shows source" || true)" "$(printf '%s\n' "$T" | grep -c "^not ok" || true)"
  EXPECT: card-fields ok=1 filefail=0
  EVIDENCE: card-fields ok=1 filefail=0

- [x] G2: DONE-WHEN 1b — size class boundaries at the 1h/6h/24h edges
  CHECK: cd world_lab && T=$(node --test test/fire-card.test.mjs 2>&1); printf "size-edges ok=%s filefail=%s\n" "$(printf '%s\n' "$T" | grep -cE "^ok .*size class boundaries" || true)" "$(printf '%s\n' "$T" | grep -c "^not ok" || true)"
  EXPECT: size-edges ok=1 filefail=0
  EVIDENCE: size-edges ok=1 filefail=0

- [x] G3: DONE-WHEN 2 — history lists exactly the journal events for that fire id in seq order, no leak from other fires
  CHECK: cd world_lab && T=$(node --test test/fire-card.test.mjs 2>&1); printf "history-exact ok=%s filefail=%s\n" "$(printf '%s\n' "$T" | grep -c "^ok .*history lists exactly" || true)" "$(printf '%s\n' "$T" | grep -c "^not ok" || true)"
  EXPECT: history-exact ok=1 filefail=0
  EVIDENCE: history-exact ok=1 filefail=0

- [x] G4: DONE-WHEN 3 — a fire absent from the journal shows history 'no reader yet', counted, never an invented timeline
  CHECK: cd world_lab && T=$(node --test test/fire-card.test.mjs 2>&1); printf "no-reader ok=%s filefail=%s\n" "$(printf '%s\n' "$T" | grep -c "^ok .*absent from the journal" || true)" "$(printf '%s\n' "$T" | grep -c "^not ok" || true)"
  EXPECT: no-reader ok=1 filefail=0
  EVIDENCE: no-reader ok=1 filefail=0

- [x] G5: DONE-WHEN 4 — clearing ends the card as cleared with final age; a later reopen starts a new generation
  CHECK: cd world_lab && T=$(node --test test/fire-card.test.mjs 2>&1); printf "cleared-reopen ok=%s filefail=%s\n" "$(printf '%s\n' "$T" | grep -cE "^ok .*(cleared ends the card|reopen after a clear starts a new card generation)" || true)" "$(printf '%s\n' "$T" | grep -c "^not ok" || true)"
  EXPECT: cleared-reopen ok=2 filefail=0
  EVIDENCE: cleared-reopen ok=2 filefail=0

- [x] G6: DONE-WHEN 5 — bench prints one JSON line {"piece":"fire-card",...} with fires carded, history events read, no-reader count, ms to build all cards
  CHECK: cd world_lab && node pieces/fire-card/bench.mjs
  EXPECT: {"piece":"fire-card"
  EVIDENCE: {"piece":"fire-card","fires_carded":24,"history_events_read":0,"no_reader_count":24,"ms_to_build_all_cards":1.22,"builds":500,"read_at":"2026-12-15T19:34:26Z","snapshot":{"units":77,"jobs":239,"meters

- [x] G7: DONE-WHEN 6a — the whole world_lab suite passes (npm ci done; all test/*.test.mjs green)
  CHECK: cd world_lab && node --test "test/*.test.mjs" 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: # pass 667 | # fail 0

- [x] G8: DONE-WHEN 6b — python3 -m pytest -q passes; no edit outside FILES in the commit
  CHECK: python3 -m pytest -q 2>&1 | tail -1; git show --name-only --format= HEAD | grep -vE "^world_lab/(pieces/fire-card/|test/fire-card\.test\.mjs$)" | sort | tr '\n' ' '
  EXPECT: passed
  EVIDENCE: 6152 passed, 4 skipped, 868 xfailed in 94.50s (gate-check run 2026-12-16); scope post-commit: git show HEAD outside FILES = (empty, fc1e108: only world_lab/pieces/fire-card/* + world_lab/test/fire-card.test.mjs)

- [x] G9: the full fire-card test file passes (every rule of the brief has its test)
  CHECK: cd world_lab && node --test test/fire-card.test.mjs 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: # pass 25 | # fail 0

- [x] G10: STUDY note (FIRST-GO) ships inside the piece README with all five parts (ASKS, BEST, DATA, PLAN, DONE-10/10)
  CHECK: grep -cE "ASKS:|BEST:|DATA:|PLAN:|DONE-10/10" world_lab/pieces/fire-card/README.md
  EXPECT: 5
  EVIDENCE: 5

- [x] G11: README carries the sibling-piece sections (API, Bench measured, Tests, CONTRACT ASK)
  CHECK: grep -cE "^## (API|Bench|Tests|CONTRACT ASK)" world_lab/pieces/fire-card/README.md
  EXPECT: 4
  EVIDENCE: 4

- [x] G12: work is committed on the row branch
  CHECK: git log --oneline -1
  EXPECT: t_2612160447059bd371
  EVIDENCE: fc1e108 t_2612160447059bd371: fire detail card with journal history (W-world-g19)
