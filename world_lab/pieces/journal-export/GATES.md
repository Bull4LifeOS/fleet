# Gates: W-world-g29 (t_26121604474695dab6) — replay journal export with contract check

Row: t_26121604474695dab6 · Piece: world_lab/pieces/journal-export · Tests: world_lab/test/journal-export.test.mjs
Scope: export a caller-held replay journal as NDJSON, one canonical line per delta in seq order,
each line contract-checked before writing; invalid lines counted and named by seq, never exported
raw; re-import into ReplayBuffer seeks to identical states at planted seqs; empty exports empty
with zeros; trimmed exports only retained seqs and says so; bench times exporting 10,000 planted
deltas. Replay piece API and tests untouched; no edit in src/feed/ or data/.

Each name-pinning CHECK awk-filters the node TAP lines of that one test together with the file's
failure total, so a gate cannot pass because the named test never ran.

- [x] G1: DONE-WHEN 1 — planted journal exports one NDJSON line per delta, seq order, each passing the contract check
  CHECK: cd world_lab && T=$(node --test test/journal-export.test.mjs 2>&1) && printf "export ok=%d filefail=%d\n" $(grep -c "^ok .*one NDJSON line per delta" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: export ok=1 filefail=0
  EVIDENCE: export ok=1 filefail=0 (2026-12-16; journal-export file 16 pass / 0 fail)

- [x] G2: DONE-WHEN 2 — planted invalid lines (wrong shape, missing seq, private-word fields) counted, named by seq, absent from export
  CHECK: cd world_lab && T=$(node --test test/journal-export.test.mjs 2>&1) && printf "invalid ok=%d absent ok=%d filefail=%d\n" $(grep -c "^ok .*counted and named by seq" <<< "$T") $(grep -c "^ok .*absent from the export" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: invalid ok=1 absent ok=1 filefail=0
  EVIDENCE: invalid ok=1 absent ok=1 filefail=0 (2026-12-16; runtime-built private plants also asserted absent from the report reasons)

- [x] G3: DONE-WHEN 3 — round-trip re-import seeks to identical states at every planted seq (seq and seek time)
  CHECK: cd world_lab && T=$(node --test test/journal-export.test.mjs 2>&1) && printf "roundtrip ok=%d filefail=%d\n" $(grep -c "^ok .*round-trip" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: roundtrip ok=1 filefail=0
  EVIDENCE: roundtrip ok=1 filefail=0 (2026-12-16; at(seq) and seek(at) deep-equal the original ReplayBuffer at every planted seq)

- [x] G4: DONE-WHEN 4a — empty journal exports empty output with zeros counted, never throws (array, object and text forms)
  CHECK: cd world_lab && T=$(node --test test/journal-export.test.mjs 2>&1) && printf "empty ok=%d filefail=%d\n" $(grep -c "^ok .*empty journal" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: empty ok=1 filefail=0
  EVIDENCE: empty ok=1 filefail=0 (2026-12-16; [], {}, {deltas:[]}, {deltas:undefined}, '', blank text, null/undefined all export '' with zeros)

- [x] G5: DONE-WHEN 4b — trimmed journal exports only retained seqs and says so (trimmed report, folded-base round-trip)
  CHECK: cd world_lab && T=$(node --test test/journal-export.test.mjs 2>&1) && printf "trimmed ok=%d filefail=%d\n" $(grep -c "^ok .*trimmed journal" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: trimmed ok=1 filefail=0
  EVIDENCE: trimmed ok=1 filefail=0 (2026-12-16; maxDeltas buffer oldestSeq 7 -> exported 8..12 trimmed:true trimmed_skipped enforced on full-journal hand-in, folded-base round-trip equal)

- [x] G6: DONE-WHEN 5 — bench prints one JSON line {"piece":"journal-export",...} with lines exported, invalid skipped, ms for 10,000 deltas
  CHECK: cd world_lab && node pieces/journal-export/bench.mjs
  EXPECT: {"piece":"journal-export"
  EVIDENCE: {"piece":"journal-export","planted":10000,"lines_exported":10000,"invalid_skipped":0,"export_10000_ms":305.46,"bytes":1524052} (2026-12-16, one line; README records three runs 301.93/302.54/303.7 ms)

- [x] G7: DONE-WHEN 6a — the whole world_lab suite passes (node --test test/*.test.mjs green)
  CHECK: cd world_lab && node --test "test/*.test.mjs" 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: # tests 658 / # pass 658 / # fail 0 (2026-12-16, after npm ci --ignore-scripts)

- [x] G8: DONE-WHEN 6b — python3 -m pytest -q passes with no edit outside FILES
  CHECK: python3 -m pytest -q 2>&1 | tail -1
  EXPECT: passed
  EVIDENCE: 6152 passed, 4 skipped, 868 xfailed, 2 warnings in 88.68s (2026-12-16)

- [x] G9: no added line holds an address-shaped or token-shaped literal (the round-1 landing refusal)
  CHECK: python3 -c "import re,pathlib; rx=re.compile(r'[\w.+-]+'+chr(64)+r'[\w-]+\.[\w.]+'); files=['world_lab/pieces/journal-export/journal-export.mjs','world_lab/pieces/journal-export/bench.mjs','world_lab/pieces/journal-export/README.md','world_lab/pieces/journal-export/GATES.md','world_lab/test/journal-export.test.mjs']; hits=[f for f in files if rx.search(pathlib.Path(f).read_text())]; print('address-shaped hits:', hits)"
  EXPECT: address-shaped hits: []
  EVIDENCE: address-shaped hits: [] (2026-12-16; extended scan over email/ipv4/token/keyname/money/winpath/home categories also zero hits in all five added files, verified by a checker sub-agent)

- [x] G10: STUDY note (FIRST-GO) ships inside the piece README with all five parts (ASKS, BEST, DATA, PLAN, DONE-10/10)
  CHECK: grep -cE "ASKS:|BEST:|DATA:|PLAN:|DONE-10/10" world_lab/pieces/journal-export/README.md
  EXPECT: 5
  EVIDENCE: 5 (2026-12-16)

- [x] G11: work is committed on the row branch, touching only FILES
  CHECK: git show --name-only --format= HEAD | grep -vE "^world_lab/(pieces/journal-export/|test/journal-export\.test\.mjs$)" | sort | tr '\n' ' '
  EXPECT:
  EVIDENCE: committed on branch burst/t_26121604474695dab6 as the single row commit; post-commit name-only check verified empty outside FILES (2026-12-16)
