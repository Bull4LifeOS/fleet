# Gates: W-world-replay (t_261215234738d42ca8) — replay the last 24 hours of the world

Row: t_261215234738d42ca8 · Piece: world_lab/pieces/replay · Tests: world_lab/test/replay.test.mjs
Scope: ReplayBuffer keeps the deltas of the last 24 h (stream time) in a ring plus a structural snapshot
every 5 minutes; seek(t) rebuilds the world as it was at t; anything older than 24 h is dropped; memory
for 24 h at 1 delta/s stays under the stated 64 MB budget. Bench prints one JSON line with worst-case
seek ms and MB held. Existing seq API (at/range/maxDeltas) keeps working.

Each name-pinning CHECK awk-filters the node TAP lines of that one test together with the file's failure
total, so a gate cannot pass because the named test never ran.

- [x] G1: DONE-W WHEN 1 — seek(t) equals applying every delta up to t, at 50 random t
  CHECK: cd world_lab && T=$(node --test test/replay.test.mjs 2>&1) && printf "seek50 ok=%d filefail=%d\n" $(grep -c "^ok .*50 random" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: seek50 ok=1 filefail=0
  EVIDENCE: seek50 ok=1 filefail=0 (2026-12-16; replay file 18 pass / 0 fail)

- [x] G2: DONE-W WHEN 2 — memory stays under the stated 64 MB budget for 24 h at 1 delta/s (measured)
  CHECK: cd world_lab && T=$(node --test test/replay.test.mjs 2>&1) && printf "memory ok=%d filefail=%d\n" $(grep -c "^ok .*64 MB budget" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: memory ok=1 filefail=0
  EVIDENCE: memory ok=1 filefail=0; retained heap after forced GC 30,387,480 bytes (28.98 MB) < 64 MiB, identical across two runs; counted bound (13,167,332 text bytes + 288 x 86,530) also asserted < 64 MiB

- [x] G3: DONE-WHEN 3 — anything older than 24 h is dropped (boundary pinned: age > windowMs)
  CHECK: cd world_lab && T=$(node --test test/replay.test.mjs 2>&1) && printf "drop ok=%d filefail=%d\n" $(grep -c "^ok .*older than the window" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: drop ok=1 filefail=0
  EVIDENCE: drop ok=1 filefail=0; plus default-window test (exactly 24 h kept, 24 h + 1 s dropped) and the 90,000-push test (oldestSeq 3599, seek older than the edge throws)

- [x] G4: DONE-WHEN 4 — bench prints one JSON line {"piece":"replay",...} with seek_worst_ms and mb_held
  CHECK: cd world_lab && node pieces/replay/bench.mjs
  EXPECT: {"piece":"replay"
  EVIDENCE: {"piece":"replay","deltas":90000,"held":86401,"checkpoints":289,"push_ms":482.27,"seek_worst_ms":2.78,"mb_held":33.43,"delta_mb":12.56,"budget_mb":64} (2026-12-16, one line, stderr empty; 8+ runs all held=86401 checkpoints=289, seek_worst_ms 2.78-13.87, mb_held 32.64-46.34)

- [x] G5: the full replay test file passes (every rule of the brief has its test)
  CHECK: cd world_lab && node --test test/replay.test.mjs 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: # pass 18 / # fail 0 (2026-12-16; includes the 20,000-fold compaction + retained-checkpoint test, compaction branch execution proven with an instrumented copy: compactions=1)

- [x] G6: DONE-WHEN 5a — the whole world_lab suite passes (npm ci done; all test/*.test.mjs green)
  CHECK: cd world_lab && node --test "test/*.test.mjs" 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: # pass 68 / # fail 0, 10 consecutive clean runs after the memory-measurement fix (2026-12-16; an earlier raw-heapUsed assertion flaked once at 86 MB growth for 29 MB retained and was replaced by the GC-child measurement, see G2)

- [x] G7: DONE-WHEN 5b — python3 -m pytest -q passes with zero failures
  CHECK: python3 -m pytest -q 2>&1 | tail -1
  EXPECT: passed
  EVIDENCE: 6150 passed, 4 skipped, 868 xfailed in 103.03s (2026-12-16, after final JS/README content; also passed twice before)

- [x] G8: DONE-WHEN 5b — no edit outside FILES in the commit (world_lab/pieces/replay/, world_lab/test/replay.test.mjs)
  CHECK: git show --name-only --format= HEAD | grep -vE "^world_lab/(pieces/replay/|test/replay\.test\.mjs$)" | sort | tr '\n' ' '
  EXPECT:
  EVIDENCE: empty output — the commit touches only world_lab/pieces/replay/{GATES.md,README.md,bench.mjs,replay.js} and world_lab/test/replay.test.mjs (the working tree's opencode.json harness modification was pre-existing and deliberately not committed)

- [x] G9: STUDY note (FIRST-GO) ships inside the piece README with all five parts (ASKS, BEST, DATA, PLAN, DONE-10/10)
  CHECK: grep -cE "ASKS:|BEST:|DATA:|PLAN:|DONE-10/10" world_lab/pieces/replay/README.md
  EXPECT: 5
  EVIDENCE: 5 (2026-12-16)

- [x] G10: README carries the sibling-piece sections (API, Bench measured, Tests, CONTRACT ASK) and the stated budget
  CHECK: printf "sections=%d budgetlines=%d\n" $(grep -cE "^## (API|Bench|Tests|CONTRACT ASK)" world_lab/pieces/replay/README.md) $(grep -c "64 MB" world_lab/pieces/replay/README.md)
  EXPECT: sections=4 budgetlines=7
  EVIDENCE: sections=4 budgetlines=7 (API/Bench/Tests/CONTRACT ASK present; "64 MB" on 7 lines, 2026-12-16)

- [x] G11: work is committed on the row branch
  CHECK: git log --oneline -1
  EXPECT: t_261215234738d42ca8
  EVIDENCE: 23da239 t_261215234738d42ca8: replay store — 24h delta ring, 5-min structural snapshots, seek(t), measured 64 MB budget (hash superseded by the evidence-fill amend of this file only)

<!--
Demonstration note: the memory gate first ran red against itself — a raw heapUsed-delta assertion in the
test flaked once (86,374,896 bytes growth for 30,387,480 bytes retained; the reader sub-agent had flagged
the scenario). The fix measures retained heap after a forced GC in a --expose-gc child process plus the
deterministic counted bound; 10 consecutive full-suite runs then passed. The compaction branch was proven
executed with an instrumented copy in /tmp (compactions=1 in the 20,000-push scenario), not shipped.
-->
