# Gates: W-world-inventory-r4 (t_26121520144961c7cc) — the R4 inventory panel

Row: t_26121520144961c7cc · Piece: world_lab/pieces/inventory-r4 · Tests: world_lab/test/inventory-r4.test.mjs
Scope: panelData(snapshot, regionId) lists every entity of the region with source/at from
snapshot.sources (missing-source flagged, never invented), fires = firesFrom filtered to the
region, moves strings-only; renderText emits "<name> = <value> [<source> @ <at>]" per reading.
Bench prints one JSON line with R4 readings and ms to build all ten regions' panels.

Each name-pinning CHECK greps the node TAP output of that one test (ok <n> - <name> / not ok
<n> - <name>) together with the file's failure total, so a gate cannot pass because the
named test never ran. Run the checker as:
  node .agents/skills/unlazy/scripts/gate-check.mjs --timeout 600 world_lab/pieces/inventory-r4/GATES.md
(the 600s timeout covers G9's full pytest run, ~4 min on this runner; CHECKs are POSIX so
they run under the checker's default /bin/sh as well as bash).

- [x] G1: DONE-WHEN 1 — every R4 entity listed, none from other regions, counts cross-checked
  CHECK: cd world_lab && node --test test/inventory-r4.test.mjs > /tmp/opencode/inv-r4-tap.txt 2>&1; printf "r4-entities ok=%d filefail=%d\n" $(grep -c "^ok .*every R4 entity" /tmp/opencode/inv-r4-tap.txt) $(grep -c "^not ok" /tmp/opencode/inv-r4-tap.txt)
  EXPECT: r4-entities ok=1 filefail=0
  EVIDENCE: r4-entities ok=1 filefail=0

- [x] G2: DONE-WHEN 2a — every reading carries source/at verbatim from snapshot.sources, four-field shape
  CHECK: cd world_lab && node --test test/inventory-r4.test.mjs > /tmp/opencode/inv-r4-tap.txt 2>&1; printf "sources ok=%d filefail=%d\n" $(grep -c "^ok .*source and at verbatim" /tmp/opencode/inv-r4-tap.txt) $(grep -c "^not ok" /tmp/opencode/inv-r4-tap.txt)
  EXPECT: sources ok=1 filefail=0
  EVIDENCE: sources ok=1 filefail=0

- [x] G3: DONE-WHEN 2b — a collection with no source yields missing-source readings, never invented
  CHECK: cd world_lab && node --test test/inventory-r4.test.mjs > /tmp/opencode/inv-r4-tap.txt 2>&1; printf "missing ok=%d filefail=%d\n" $(grep -c "^ok .*missing-source" /tmp/opencode/inv-r4-tap.txt) $(grep -c "^not ok" /tmp/opencode/inv-r4-tap.txt)
  EXPECT: missing ok=1 filefail=0
  EVIDENCE: missing ok=1 filefail=0

- [x] G4: DONE-WHEN 3a — fires contains exactly the region fires from firesFrom(snapshot)
  CHECK: cd world_lab && node --test test/inventory-r4.test.mjs > /tmp/opencode/inv-r4-tap.txt 2>&1; printf "fires ok=%d filefail=%d\n" $(grep -c "^ok .*fires are exactly" /tmp/opencode/inv-r4-tap.txt) $(grep -c "^not ok" /tmp/opencode/inv-r4-tap.txt)
  EXPECT: fires ok=1 filefail=0
  EVIDENCE: fires ok=1 filefail=0

- [x] G5: DONE-WHEN 3b — moves are strings only, nothing executed, copied per call
  CHECK: cd world_lab && node --test test/inventory-r4.test.mjs > /tmp/opencode/inv-r4-tap.txt 2>&1; printf "moves ok=%d filefail=%d\n" $(grep -c "^ok .*moves are strings only" /tmp/opencode/inv-r4-tap.txt) $(grep -c "^not ok" /tmp/opencode/inv-r4-tap.txt)
  EXPECT: moves ok=1 filefail=0
  EVIDENCE: moves ok=1 filefail=0

- [x] G6: DONE-WHEN 4 — renderText emits one "<name> = <value> [<source> @ <at>]" line per reading
  CHECK: cd world_lab && node --test test/inventory-r4.test.mjs > /tmp/opencode/inv-r4-tap.txt 2>&1; printf "render ok=%d filefail=%d\n" $(grep -c "^ok .*renderText emits" /tmp/opencode/inv-r4-tap.txt) $(grep -c "^not ok" /tmp/opencode/inv-r4-tap.txt)
  EXPECT: render ok=1 filefail=0
  EVIDENCE: render ok=1 filefail=0

- [x] G7: DONE-WHEN 5 — bench prints one JSON line {"piece":"inventory-r4",...} with R4 readings and all-ten ms
  CHECK: cd world_lab && node pieces/inventory-r4/bench.mjs
  EXPECT: {"piece":"inventory-r4"
  EVIDENCE: {"piece":"inventory-r4","region":"R4","readings":47,"regions":10,"reps":200,"ms":120,"ms_per_ten_panels":0.6}

- [x] G8: DONE-WHEN 6a — the whole world_lab suite passes
  CHECK: cd world_lab && node --test "test/*.test.mjs" 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: # pass 71 | # fail 0

- [x] G9: DONE-WHEN 6b — python3 -m pytest -q passes with no failures
  CHECK: python3 -m pytest -q 2>&1 | tail -1
  EXPECT: passed
  EVIDENCE: 6150 passed, 4 skipped, 868 xfailed in 117.92s (0:01:57)

- [x] G10: STUDY note (FIRST-GO) ships inside the piece README with all five parts
  CHECK: grep -cE "ASKS:|BEST:|DATA:|PLAN:|DONE-10/10" world_lab/pieces/inventory-r4/README.md
  EXPECT: 10
  EVIDENCE: 10

- [x] G11: README carries the sibling-piece sections (API, Bench, Tests, CONTRACT ASK)
  CHECK: grep -cE "^## (API|Bench|Tests|CONTRACT ASK)" world_lab/pieces/inventory-r4/README.md
  EXPECT: 4
  EVIDENCE: 4

- [x] G12: work is committed on the row branch, only FILES paths
  CHECK: git log --oneline -1 --format=%s | cut -d' ' -f1
  EXPECT: t_26121520144961c7cc:
  EVIDENCE: t_26121520144961c7cc:

- [x] G13: panelData never mutates the snapshot it reads
  CHECK: cd world_lab && node --test test/inventory-r4.test.mjs > /tmp/opencode/inv-r4-tap.txt 2>&1; printf "purity ok=%d filefail=%d\n" $(grep -c "^ok .*never mutates" /tmp/opencode/inv-r4-tap.txt) $(grep -c "^not ok" /tmp/opencode/inv-r4-tap.txt)
  EXPECT: purity ok=1 filefail=0
  EVIDENCE: purity ok=1 filefail=0

- [x] G14: fix row t_2612160713043ce4b6 — a present false or 0 model prints verbatim, not as -
  CHECK: cd world_lab && node --test test/inventory-r4.test.mjs > /tmp/opencode/inv-r4-tap.txt 2>&1; printf "model-falsy ok=%d filefail=%d\n" $(grep -c "^ok .*present false or 0 model" /tmp/opencode/inv-r4-tap.txt) $(grep -c "^not ok" /tmp/opencode/inv-r4-tap.txt)
  EXPECT: model-falsy ok=1 filefail=0
  EVIDENCE: model-falsy ok=1 filefail=0 (RED 13 pass/1 fail on the old line, re-checked by revert; piece 14/14; full node suite 1022 pass/0 fail; pytest 6152 passed, 4 skipped, 868 xfailed, 2026-12-16)
