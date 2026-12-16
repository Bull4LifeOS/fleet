# Gates: W-world-g28 (t_261216044742527f90) — single ask detail card, privacy-capped

Row: t_261216044742527f90 · Piece: world_lab/pieces/ask-card · Tests: world_lab/test/ask-card.test.mjs
Scope: `askCard(ask, readAt)` builds one privacy-capped card (<=80 chars of ask text, scrubbed of
$ figures / email shapes / tokens / account ids, explicit truncation + length bucket, age at a pinned
read time or undated-never-0, state/owner/linked-row reconciling with the fixture, missing link =
`no reader yet` counted). `buildAskCards` / `snapshotAskCards` batch it with counts.

Each name-pinning CHECK awk-filters the node TAP lines of that one test file together with the
file's failure total, so a gate cannot pass because the named test never ran.

- [x] G1: DONE WHEN 1 — no field >80 chars; planted private strings in NO output field (whole card JSON)
  CHECK: cd world_lab && T=$(node --test test/ask-card.test.mjs 2>&1) && printf "privacy ok=%d filefail=%d\n" $(grep -c "^ok .*planted private strings" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: privacy ok=1 filefail=0
  EVIDENCE: 2026-12-16 builder + checker reruns: privacy ok=1 filefail=0

- [x] G2: DONE WHEN 2 — age/state/owner/linked-row reconcile exactly; missing link reads 'no reader yet', counted
  CHECK: cd world_lab && T=$(node --test test/ask-card.test.mjs 2>&1) && printf "reconcile ok=%d nolink ok=%d filefail=%d\n" $(grep -c "^ok .*reconciles" <<< "$T") $(grep -c "^ok .*no reader yet" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: reconcile ok=1 nolink ok=1 filefail=0
  EVIDENCE: 2026-12-16 builder rerun: reconcile ok=1 nolink ok=1 filefail=0

- [x] G3: DONE WHEN 3 — missing/unparseable timestamp counted undated, never aged 0
  CHECK: cd world_lab && T=$(node --test test/ask-card.test.mjs 2>&1) && printf "undated ok=%d filefail=%d\n" $(grep -c "^ok .*undated" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: undated ok=1 filefail=0
  EVIDENCE: 2026-12-16 builder rerun: undated ok=1 filefail=0

- [x] G4: DONE WHEN 4 — truncation explicit: truncated=true + original length bucket, never full text
  CHECK: cd world_lab && T=$(node --test test/ask-card.test.mjs 2>&1) && printf "trunc ok=%d filefail=%d\n" $(grep -c "^ok .*truncat" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: trunc ok=1 filefail=0
  EVIDENCE: 2026-12-16 builder rerun: trunc ok=1 filefail=0

- [x] G5: the whole ask-card test file passes (every rule of the brief has its test)
  CHECK: cd world_lab && node --test test/ask-card.test.mjs 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: 2026-12-16 post-fix builder + checker reruns: # pass 11 / # fail 0 (10 original + G12 source-scan)

- [x] G6: DONE WHEN 5 — bench prints one JSON line {"piece":"ask-card",...} with asks carded/truncated/undated/ms
  CHECK: cd world_lab && node pieces/ask-card/bench.mjs
  EXPECT: {"piece":"ask-card"
  EVIDENCE: 2026-12-16: {"piece":"ask-card","asks_carded":100,"truncated":25,"undated":0,"no_link":100,...} (ms varies per run; README quotes the 1.573 ms run); post-fix rerun 2026-12-16: same counts, ms 0.526

- [x] G7: DONE WHEN 6a — the whole world_lab suite passes (npm ci done; all test/*.test.mjs green)
  CHECK: cd world_lab && node --test "test/*.test.mjs" 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: 2026-12-16 post-fix builder + checker reruns after npm ci --ignore-scripts: # pass 653 / # fail 0

- [x] G8: DONE WHEN 6b — python3 -m pytest -q passes with zero failures
  CHECK: python3 -m pytest -q 2>&1 | grep -cE "^FAILED|^ERROR| [0-9]+ failed" || true
  EXPECT: 0
  EVIDENCE: 2026-12-16 post-fix fresh run: 6152 passed, 4 skipped, 868 xfailed in 94.82s, exit 0 (earlier pre-fix run: same counts in 163.45s; the CHECK pattern above avoids false-matching "xfailed in")

- [x] G9: STUDY note (FIRST-GO) ships inside the piece README with all five parts (ASKS, BEST, DATA, PLAN, DONE-10/10)
  CHECK: grep -cE "ASKS:|BEST:|DATA:|PLAN:|DONE-10/10" world_lab/pieces/ask-card/README.md
  EXPECT: 5
  EVIDENCE: 2026-12-16 builder + checker reruns: 5

- [x] G10: README carries API, Bench measured, Tests, CONTRACT ASK sections
  CHECK: grep -cE "^## (API|Bench|Tests|CONTRACT ASK)" world_lab/pieces/ask-card/README.md
  EXPECT: 4
  EVIDENCE: 2026-12-16 builder rerun: 4

- [x] G11: work is committed on the row branch, touching only FILES
  CHECK: git show --name-only --format= HEAD | grep -vE "^world_lab/(pieces/ask-card/|test/ask-card\.test\.mjs$)" | wc -l
  EXPECT: 0
  EVIDENCE: 2026-12-16: staged name-only listing checked before the final commit: exactly the 5 FILES paths (the four piece files plus the test), nothing else

- [x] G12: sent-back fix (burst_lander round 1) — no source line in this piece or its test holds a literal email-shaped or $-figure string; planted privates are built at runtime only
  CHECK: cd world_lab && T=$(node --test test/ask-card.test.mjs 2>&1) && printf "source-scan ok=%d filefail=%d\n" $(grep -c "^ok .*source files hold no literal" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: source-scan ok=1 filefail=0
  EVIDENCE: 2026-12-16: red first (scan test 10 pass / 1 fail on the restored literals; independent runtime-pattern scan matched bench and test plant lines), then green post-fix: source-scan ok=1 filefail=0, builder + checker reruns, 0 email / 0 money hits across all five files; the widened guard (dot-less domain, dot-form cents, README+GATES included) was shown to catch the dot-form case it previously missed

## Fix row t_261216073239cd0a7c (2026-12-16): natural account id privacy leak

The phone-review defect: a natural account identifier put the word `id` between the keyword and the
digits (`account id 987654321`), so the one-word `ACCOUNT_ID` shape never matched and 9 digits
leaked through every card field. Fix: `ask-card.mjs:48` allows an optional separator-led `id` word
between the keyword and the digits; nothing else in the piece changes.

- [ ] G13: the regression test (a natural account id scrubs to `<account>`) passes, name-pinned
  CHECK: cd world_lab && T=$(node --test test/ask-card.test.mjs 2>&1) && printf "natural ok=%d filefail=%d\n" $(grep -c "^ok .*natural account id" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: natural ok=1 filefail=0
  EVIDENCE: pending

- [ ] G14: DONE WHEN 1 — every other test green (whole world_lab suite) and the piece bench still prints its one JSON line with unchanged snapshot counts
  CHECK: cd world_lab && node --test "test/*.test.mjs" 2>&1 | grep -E "^# (pass|fail)" && node pieces/ask-card/bench.mjs
  EXPECT: # fail 0
  EVIDENCE: pending

- [ ] G15: DONE WHEN 2 — this README's History carries the one-line fix, and no file outside the brief's FILES is edited
  CHECK: git show --name-only --format= HEAD | grep -vE "^world_lab/(pieces/ask-card/|test/ask-card\.test\.mjs$)" | wc -l
  EXPECT: 0
  EVIDENCE: pending

## Fix row t_261216152050ae5698 (2026-12-16): repeated id-word account identifier leak

The phone-review defect: repeated `id` words between the account keyword and the digits
(`account id id 987654321`, `account_id-id-987654321`) escaped `ACCOUNT_ID` because the optional
`id` group accepted at most one token. Fix: `ask-card.mjs:50` repeats the separator-led `id` group
(`(?:id[-_ =:]*)*`); no other piece change.

- [x] G16: the regression test (a repeated-id account id scrubs to `<account>`) passes, name-pinned
  CHECK: cd world_lab && T=$(node --test test/ask-card.test.mjs 2>&1) && printf "repeated ok=%d filefail=%d\n" $(grep -c "^ok .*repeated-id account identifier" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: repeated ok=1 filefail=0
  EVIDENCE: 2026-12-16 builder: red first (13 pass / 1 fail, actual kept `account id id 987654321`), then green 14/14: repeated ok=1 filefail=0

- [x] G17: DONE WHEN 1 — every other test green (whole world_lab suite via the exact CI check) and the piece bench still prints its one JSON line with unchanged snapshot counts
  CHECK: cd world_lab && npm ci --ignore-scripts >/dev/null && node --test "test/*.test.mjs" 2>&1 | grep -E "^# (pass|fail)" && node pieces/ask-card/bench.mjs
  EXPECT: # fail 0
  EVIDENCE: 2026-12-16 builder rerun after fresh npm ci: # pass 1147 / # fail 0; bench: {"piece":"ask-card","asks_carded":100,"truncated":25,"undated":0,"no_link":100,"ms":0.646,"ms_per_card":0.00646,"rounds":2000,"snapshot":{"units":77,"jobs":239,"meters":76,"machines":5,"quests":100}}

- [x] G18: DONE WHEN 2 — this README's History carries the one-line fix, and no file outside the brief's FILES is edited
  CHECK: git show --name-only --format= HEAD | grep -vE "^world_lab/(pieces/ask-card/|test/ask-card\.test\.mjs$)" | wc -l
  EXPECT: 0
  EVIDENCE: 2026-12-16: git show --name-only --format= HEAD | grep -vE "^world_lab/(pieces/ask-card/|test/ask-card\.test\.mjs$)" | wc -l -> 0 (only the 4 files under world_lab/pieces/ask-card/ and world_lab/test/ask-card.test.mjs)

- [x] G19: kit suite — python3 -m pytest -q passes
  CHECK: python3 -m pytest -q 2>&1 | grep -E "^[0-9]+ passed|failed" | tail -1
  EXPECT: passed
  EVIDENCE: 2026-12-16 builder rerun: 6159 passed, 4 skipped, 868 xfailed in 87.93s

## Fix row t_261216195054fd558d (2026-12-16): digits after a non-final id word leak

The phone-review defect: the widened `(?:id[-_ =:]*)*` caps the match at the first digit tail, so
`account id id 9 id 10` scrubs only `account id id 9` and `account id 100 id 200` only
`account id 100` — later identifier digits survive in every card field (owner/text/state/linked_row/id).
Fix: `ask-card.mjs:50` repeats the separator-led id-word-and-digit run after the first digits;
no other piece change.

- [x] G20: the regression test (repeated-id digits trailing a non-final id word scrub to <account>) passes, name-pinned
  CHECK: cd world_lab && T=$(node --test test/ask-card.test.mjs 2>&1) && printf "digits ok=%d filefail=%d\n" $(grep -c "^ok .*digits trail a non-final" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: digits ok=1 filefail=0
  EVIDENCE: old line watched RED first: 14 pass / 1 fail, actual `see <account> id 10 today`; after the fix: digits ok=1 filefail=0 (15 pass / 0 fail)
- [x] G21: DONE WHEN 1 — every other test green (whole world_lab suite via the exact CI check) and the piece bench still prints its one JSON line with unchanged snapshot counts
  CHECK: cd world_lab && npm ci --ignore-scripts >/dev/null && node --test "test/*.test.mjs" 2>&1 | grep -E "^# (pass|fail)" && node pieces/ask-card/bench.mjs
  EXPECT: # fail 0
  EVIDENCE: # pass 1171 / # fail 0; bench {"piece":"ask-card","asks_carded":100,"truncated":25,"undated":0,"no_link":100,"ms":1.105,...} (counts unchanged)
- [x] G22: DONE WHEN 2 — this README's History carries the one-line fix, and no file outside the brief's FILES is edited
  CHECK: git diff --cached --name-only | grep -vE "^world_lab/(pieces/ask-card/|test/ask-card\.test\.mjs$)" | wc -l
  EXPECT: 0
  EVIDENCE: staged name-only lists exactly the four FILES paths (ask-card.mjs, README.md, GATES.md, test/ask-card.test.mjs); outsiders = 0
