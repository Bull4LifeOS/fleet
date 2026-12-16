# GATES — W-world-moves (t_26121523471779db67)

Each gate is checked with fresh evidence. CHECK lines run from the repo root; EXPECT is a
literal substring of the CHECK output (unlazy gate-check semantics).

- [x] G1: every seeded move previews its exact command line (17 moves; cc.publish refused by design, the other 16 exact-tested)
  CHECK: cd world_lab && node --test test/moves.test.mjs 2>&1 | tail -8
  EXPECT: fail 0
  EVIDENCE: gate-check PASS 2026-12-16; moves tests "# pass 19 / # fail 0" — EXPECTED exact-string map covers 16 renderable moves plus cc.publish hard-refusal test
- [x] G2: every hard-line plant is refused with its reason (payment, key value in args, order / bot restart, public post or new account, incl. word families)
  CHECK: cd world_lab && node --test test/moves.test.mjs 2>&1 | tail -8
  EXPECT: fail 0
  EVIDENCE: gate-check PASS; plant tests assert code hard_line + line money/key_value/live_bot/public_post with fixed reasons, incl. plurals/gerunds/fused forms, extra-key plants, nested values; independent checker spot-checks returned null for bot restart and payment plants
- [x] G3: no move executes anything (child_process stubbed with a counter; zero calls; piece sources carry no child_process import)
  CHECK: cd world_lab && node --test test/moves.test.mjs 2>&1 | tail -8
  EXPECT: fail 0
  EVIDENCE: gate-check PASS; stub test patches exec/execFile/execSync/execFileSync/spawn/spawnSync/fork on the child_process default export, exercises every move, asserts calls==0; source scan of both .mjs files finds no specifier/launcher/dynamic-import names
- [x] G4: bench prints exactly one JSON line {"piece":"moves",...} carrying the move count and the refusal count
  CHECK: cd world_lab && node pieces/moves/bench.mjs
  EXPECT: "piece":"moves"
  EVIDENCE: gate-check PASS; measured line {"piece":"moves","moves":17,"refusals":6,"previews":3200,"reps":200,...} (timing fields vary per run); wc -l = 1 by independent checker
- [x] G5: full checks pass: node --test "test/*.test.mjs" in world_lab and python3 -m pytest -q at repo root
  CHECK: (cd world_lab && node --test "test/*.test.mjs" 2>&1 | grep -E "^. (pass|fail) "); python3 -m pytest -q 2>&1 | tail -1
  EXPECT: 6150 passed
  EVIDENCE: gate-check PASS (re-ran both suites live); node "# pass 77 / # fail 0"; pytest final line "6150 passed, 4 skipped, 868 xfailed" (independent checker reproduced 6150 passed)
- [x] G6: STUDY note (FIRST-GO) ships in the piece README with all five parts
  CHECK: grep -cE "ASKS:|BEST:|DATA:|PLAN:|DONE-10/10" world_lab/pieces/moves/README.md
  EXPECT: 6
  EVIDENCE: grep count 6 (original row's five parts + fix row's DONE-10/10 line, 2026-12-16)
- [x] G7: no edit outside FILES (world_lab/pieces/moves/ and world_lab/test/moves.test.mjs)
  EVIDENCE: git status --porcelain 2026-12-16 shows only "?? world_lab/pieces/moves/" and "?? world_lab/test/moves.test.mjs"; the harness-written opencode.json change was restored and is not committed
- [x] G8: README states API, measured bench numbers and CONTRACT ASKs; refusal-before-preview and publish exception documented
  EVIDENCE: README ## API + 17-row move table + ## Bench measured line + ## Tests + ## CONTRACT ASK (4 asks); entry.preview gated identically to exported preview (tested); cc.publish exception stated in STUDY, API table and bench

## Fix row t_26121607323567694d — fused key labels in cc.say text

- [x] F1: `apikey abc123` and `keyvalue abc123` as cc.say text are refused as key_value (preview null, reason never echoes the value), RED on the old line
  CHECK: cd world_lab && node --test test/moves.test.mjs 2>&1 | tail -8
  EXPECT: fail 0
  EVIDENCE: RED before fix 19 pass / 1 fail (actual preview "cc say altair 'apikey abc123'"); GREEN after fix "# pass 20 / # fail 0"
- [x] F2: full node suite and pytest stay green, token_split near-miss still previews
  CHECK: (cd world_lab && node --test "test/*.test.mjs" 2>&1 | grep -E "^. (pass|fail) "); python3 -m pytest -q 2>&1 | tail -1
  EXPECT: fail 0
  EVIDENCE: node "# pass 1022 / # fail 0"; pytest "6152 passed, 4 skipped, 868 xfailed"; bench unchanged {"piece":"moves","moves":17,"refusals":6,...}
- [x] F3: README History says in one line what was fixed; no edit outside FILES (world_lab/pieces/moves/ and world_lab/test/moves.test.mjs)
  EVIDENCE: README ## History one bullet for this fix; git status shows only world_lab/pieces/moves/ and world_lab/test/moves.test.mjs
