# Gates: W-world-feed-client (t_261215234651cb342a) — the live feed client

Row: t_261215234651cb342a · Piece: world_lab/pieces/feed-client · Tests: world_lab/test/feed-client.test.mjs
Scope: SSE-over-fetch client — snapshot on connect, then contract deltas applied with src/feed/apply.js; on a seq
gap or a refused delta exactly one resync (fresh snapshot, then reconnect ?since=); reconnect after a dead server
with growing, capped backoff; never a state before the first snapshot and never an invented delta. Bench prints
one JSON line with deltas applied per second on one core.

Each name-pinning CHECK awk-filters the node TAP lines of that one test together with the file's failure total,
so a gate cannot pass because the named test never ran.

- [x] G1: DONE WHEN 1 — a stream of 100 deltas ends in the same state as applying them by hand
  CHECK: cd world_lab && T=$(node --test test/feed-client.test.mjs 2>&1) && printf "hundred-deltas ok=%d filefail=%d\n" $(grep -c "^ok .*100 deltas" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: hundred-deltas ok=1 filefail=0
  EVIDENCE: hundred-deltas ok=1 filefail=0 (2026-12-16 gates run)

- [x] G2: DONE WHEN 2 — a dropped delta triggers exactly one resync and ends correct
  CHECK: cd world_lab && T=$(node --test test/feed-client.test.mjs 2>&1) && printf "gap-resync ok=%d filefail=%d\n" $(grep -c "^ok .*dropped delta triggers exactly one resync" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: gap-resync ok=1 filefail=0
  EVIDENCE: gap-resync ok=1 filefail=0 (2026-12-16 gates run)

- [x] G3: DONE WHEN 3 — a server that dies is reconnected with growing backoff, capped
  CHECK: cd world_lab && T=$(node --test test/feed-client.test.mjs 2>&1) && printf "backoff ok=%d filefail=%d\n" $(grep -c "^ok .*growing backoff" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: backoff ok=1 filefail=0
  EVIDENCE: backoff ok=1 filefail=0 (2026-12-16 gates run; recorded delays [20,40,50,50] at base 20 / cap 50)

- [x] G4: the refused-delta path resyncs once (correct seq, apply.js refuses the record)
  CHECK: cd world_lab && T=$(node --test test/feed-client.test.mjs 2>&1) && printf "refused ok=%d filefail=%d\n" $(grep -c "^ok .*refused delta" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: refused ok=1 filefail=0
  EVIDENCE: refused ok=1 filefail=0 (2026-12-16 gates run)

- [x] G5: the full feed-client test file passes (every rule of the brief has its test)
  CHECK: cd world_lab && node --test test/feed-client.test.mjs 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: # pass 27 / # fail 0 (2026-12-16)

- [x] G6: DONE WHEN 4 — bench prints one JSON line {"piece":"feed-client",...} with deltas per second
  CHECK: cd world_lab && node pieces/feed-client/bench.mjs
  EXPECT: {"piece":"feed-client"
  EVIDENCE: {"piece":"feed-client","deltas":30000,"deltas_per_second":69430.81,"elapsed_s":0.432,"snapshot":{"units":77,"jobs":239,"meters":76,"machines":5,"quests":100}} (2026-12-16; reruns vary 25k-108k/s with machine load)

- [x] G7: DONE WHEN 5a — the whole world_lab suite passes (npm ci done; all test/*.test.mjs green)
  CHECK: cd world_lab && node --test "test/*.test.mjs" 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: # tests 349 / # pass 349 / # fail 0 (2026-12-16, after the reader-fix pass)

- [x] G8: DONE WHEN 5b — python3 -m pytest -q passes with zero failures
  CHECK: python3 -m pytest -q 2>&1 | tail -1
  EXPECT: passed
  EVIDENCE: 6150 passed, 4 skipped, 868 xfailed in 362.12s (full run 2026-12-16; no python file changed after it)

- [x] G9: DONE WHEN 5b — no commit file sits outside the row's FILES
  CHECK: git show --name-only --format= HEAD | grep -vE "^world_lab/(pieces/feed-client/|test/feed-client\.test\.mjs$)" | sort | tr '\n' ' '; echo END
  EXPECT: END
  EVIDENCE: END (HEAD lists only world_lab/pieces/feed-client/* and world_lab/test/feed-client.test.mjs; the harness-modified opencode.json was never staged)

- [x] G10: STUDY note (FIRST-GO) ships inside the piece README with all five parts
  CHECK: grep -cE "ASKS:|BEST:|DATA:|PLAN:|DONE-10/10" world_lab/pieces/feed-client/README.md
  EXPECT: 5
  EVIDENCE: 5 (2026-12-16 gates run)

- [x] G11: README carries the sibling-piece sections (API, Bench, Tests, CONTRACT ASK)
  CHECK: grep -cE "^## (API|Bench|Tests|CONTRACT ASK)" world_lab/pieces/feed-client/README.md
  EXPECT: 4
  EVIDENCE: 4 (2026-12-16 gates run)

- [x] G12: work is committed on the row branch
  CHECK: git log --oneline -1
  EXPECT: t_261215234651cb342a
  EVIDENCE: t_261215234651cb342a: W-world-feed-client: the live feed client (HEAD commit message; amended only to record these gate evidences, file list unchanged)

<!--
Demonstration note: every CHECK/EXPECT ran red first (before feed-client.mjs existed the whole test file
failed to load, ERR_MODULE_NOT_FOUND) and green after the module; EXPECTs are literal substrings of each
CHECK's output. If a final commit splits the work, G9/G12 read the HEAD commit as landed by the supervisor.
-->
