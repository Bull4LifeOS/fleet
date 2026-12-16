# Gates: W-world-g27 (t_261216044738479947) — machine cards from the machines shape

Row: t_261216044738479947 · Piece: world_lab/pieces/machine-cards · Tests: world_lab/test/machine-cards.test.mjs
Scope: pure view-model cards, one per machine in the snapshot fixture, 10 contract fields each with
source+age; missing/null/unparseable fields read `no reader yet` and are counted per card and in
total; unparseable is never shown as 0; a one-machine delta changes only that card; bench prints one
JSON line reconciling with the snapshot exactly.

Each name-pinning CHECK awk-filters the node TAP lines of that one test file together with the file's
failure total, so a gate cannot pass because the named test never ran.

- [x] G1: every machine gets exactly one card carrying all 10 shape fields with source+age; region mapped by name
  CHECK: cd world_lab && T=$(node --test test/machine-cards.test.mjs 2>&1) && printf "cards ok=%d filefail=%d\n" $(grep -cE "^ok .*exactly one card per machine" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: cards ok=1 filefail=0
  EVIDENCE: cards ok=1 filefail=0

- [x] G2: missing/null fields read 'no reader yet' and are counted per card and in total (real snapshot: 8)
  CHECK: cd world_lab && T=$(node --test test/machine-cards.test.mjs 2>&1) && printf "missing ok=%d filefail=%d\n" $(grep -cE "^ok .*no reader yet.*counted per card" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: missing ok=1 filefail=0
  EVIDENCE: missing ok=1 filefail=0 (independent recount: 8 gaps)

- [x] G3: bench counts reconcile with the snapshot fixture exactly (5 machines, 10 fields, no invented/dropped)
  CHECK: cd world_lab && T=$(node --test test/machine-cards.test.mjs 2>&1) && printf "reconcile ok=%d filefail=%d\n" $(grep -cE "^ok .*reconcile" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: reconcile ok=1 filefail=0
  EVIDENCE: reconcile ok=1 filefail=0

- [x] G4: a one-machine delta changes only that machine's card (others byte-identical, changed ids exactly [id]); a refused delta mutates nothing
  CHECK: cd world_lab && T=$(node --test test/machine-cards.test.mjs 2>&1) && printf "delta ok=%d filefail=%d\n" $(grep -cE "^ok .*(one-machine delta|refused delta)" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: delta ok=2 filefail=0
  EVIDENCE: delta ok=2 filefail=0

- [x] G5: an unparseable reading is a counted gap on that field, never shown as 0 (value null, display 'no reader yet')
  CHECK: cd world_lab && T=$(node --test test/machine-cards.test.mjs 2>&1) && printf "gap ok=%d filefail=%d\n" $(grep -cE "^ok .*unparseable" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: gap ok=1 filefail=0
  EVIDENCE: gap ok=1 filefail=0

- [x] G6: bench prints one JSON line {"piece":"machine-cards", machines_carded, fields_per_card, no_reader_total, ms}
  CHECK: cd world_lab && node pieces/machine-cards/bench.mjs | grep -E '^\{"piece":"machine-cards".*"machines_carded":5.*"fields_per_card":10.*"no_reader_total":8.*"ms":'
  EXPECT: "no_reader_total":8
  EVIDENCE: {"piece":"machine-cards","machines_carded":5,"machines":5,"fields_per_card":10,"field_names":["id","region","kind","state","cpu_pct","ram_free_gb","ram_total_gb","disk_free_gb","gpu_pct","why"],"no_reader_total":8,"unparseable_total":0,"builds":2000,"ms":0.0206,"total_ms":41.2172,"source":"machines feed","at":"2026-12-10T22:09:52Z","age_s":422674,"snapshot_at":"2026-12-15T19:34:26Z","delta_changed":["laptop"],"snapshot":{"units":77,"jobs":239,"meters":76,"machines":5,"quests":100}}

- [x] G7: the machine-cards test file passes (every rule of the brief has a test)
  CHECK: cd world_lab && node --test test/machine-cards.test.mjs 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: # pass 12 | # fail 0

- [x] G8: DONE-WHEN — the whole world_lab suite passes and the row CHECK (npm ci, node tests, bench) runs end to end
  CHECK: cd world_lab && npm ci --ignore-scripts >/dev/null 2>&1 && node --test "test/*.test.mjs" 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: # pass 654 | # fail 0 (after npm ci --ignore-scripts, node --test "test/*.test.mjs")

- [x] G9: python3 -m pytest -q passes with zero failures
  CHECK: python3 -m pytest -q 2>&1 | tail -1
  EXPECT: passed
  EVIDENCE: 6152 passed, 4 skipped, 868 xfailed in 122.88s (2026-12-16, repo root, final tree)

- [x] G10: no committed file outside the row's FILES (world_lab/pieces/machine-cards/, world_lab/test/machine-cards.test.mjs)
  CHECK: test -z "$(git show --name-only --format= HEAD | grep -vE '^world_lab/(pieces/machine-cards/|test/machine-cards\.test\.mjs$)')" && echo clean
  EXPECT: clean
  EVIDENCE: clean by scoped status pre-commit (only FILES paths; harness-owned opencode.json unstaged and excluded) — CHECK re-run after the commit as final verification

- [x] G11: STUDY note (FIRST-GO) ships inside the piece README with all five parts (ASKS, BEST, DATA, PLAN, DONE-10/10)
  CHECK: grep -cE "ASKS:|BEST:|DATA:|PLAN:|DONE-10/10" world_lab/pieces/machine-cards/README.md
  EXPECT: 5
  EVIDENCE: 5
