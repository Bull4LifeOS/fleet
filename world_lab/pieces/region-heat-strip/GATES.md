# Gates: W-world-g41 (t_26121610011591dc20) — REGION-HEAT-STRIP: per-region heat strip from journal and machines

Row: t_26121610011591dc20 · Piece: world_lab/pieces/region-heat-strip · Tests: world_lab/test/region-heat-strip.test.mjs
Scope: pure per-region heat strips — load/heat samples over time from the weather piece's machineWeather
shape plus the replay journal's machine deltas; one strip per contract region in time order; a cap with
oldest-trimmed-named downsample; an empty strip counted `no reader yet` never zeros; addSample updates
only its region with the rest byte-identical; bench prints one JSON line with regions, samples total,
no-reader count and ms for a 10,000-sample journal.

Each name-pinning CHECK awk-filters the node TAP lines of that one test (ok <n> - <name> / not ok <n> - <name>)
together with the file's failure total, so a gate cannot pass because the named test never ran.

- [ ] G1: cap and downsample — a strip past DEFAULT_MAX_SAMPLES keeps the newest, drops the oldest,
  names the oldest trimmed sample and counts the drops; under the cap it trims nothing
  CHECK: cd world_lab && T=$(node --test test/region-heat-strip.test.mjs 2>&1) && printf "cap ok=%d filefail=%d\n" $(grep -cE "^ok .*(a strip past the cap keeps|a strip under the cap trims nothing|an invalid maxSamples is refused)" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: cap ok=3 filefail=0

- [ ] G2: each region's strip lists exactly its samples in time order (planted journal fixture),
  out-of-order input sorted, other regions' samples never leak in
  CHECK: cd world_lab && T=$(node --test test/region-heat-strip.test.mjs 2>&1) && printf "order ok=%d filefail=%d\n" $(grep -cE "^ok .*(each region lists exactly its samples|samples from journal deltas|readings in regions outside the contract)" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: order ok=3 filefail=0

- [ ] G3: a region/machine with no samples yields an empty strip counted no-reader (count 0,
  trimmed null, dropped 0), never zeros; the bench prints the no-reader count
  CHECK: cd world_lab && T=$(node --test test/region-heat-strip.test.mjs 2>&1) && printf "empty ok=%d filefail=%d\n" $(grep -cE "^ok .*(a region with no samples yields|the real snapshot: only R7 holds machines)" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: empty ok=2 filefail=0
  AND: cd world_lab && node pieces/region-heat-strip/bench.mjs | grep -cE '^\{"piece":"region-heat-strip".*"no_reader_count"'

- [ ] G4: applying one new sample updates only that region's strip; every other strip stays the same
  object reference (byte-identical); re-sorts into time order and re-trims past the cap
  CHECK: cd world_lab && T=$(node --test test/region-heat-strip.test.mjs 2>&1) && printf "add ok=%d filefail=%d\n" $(grep -cE "^ok .*(addSample applies one new sample|addSample keeps time order|addSample applies the cap and re-trims)" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: add ok=3 filefail=0

- [ ] G5: bench prints one JSON line {"piece":"region-heat-strip",...} with regions, samples total,
  no-reader count and ms for a 10,000-sample journal, independently recounted and deterministic
  CHECK: cd world_lab && node pieces/region-heat-strip/bench.mjs | grep -cE '^\{"piece":"region-heat-strip".*"regions":10.*"no_reader_count".*"ms"'
  EXPECT: 1

- [ ] G6: the full region-heat-strip test file passes (every rule of the brief has its test)
  CHECK: cd world_lab && node --test test/region-heat-strip.test.mjs 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0

- [ ] G7: DONE-WHEN — the whole world_lab suite passes (all test/*.test.mjs green)
  CHECK: cd world_lab && node --test "test/*.test.mjs" 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0

- [ ] G8: the row CHECK runs end to end (npm ci, node tests, bench)
  CHECK: cd world_lab && npm ci --ignore-scripts >/dev/null 2>&1 && node --test "test/*.test.mjs" >/dev/null 2>&1 && node pieces/region-heat-strip/bench.mjs | grep -cE '^\{"piece":"region-heat-strip"'
  EXPECT: 1

- [ ] G9: python3 -m pytest -q passes with zero failures
  CHECK: python3 -m pytest -q 2>&1 | tail -1
  EXPECT: ... passed

- [ ] G10: no committed file outside the row's FILES (world_lab/pieces/region-heat-strip/,
  world_lab/test/region-heat-strip.test.mjs)
  CHECK: test -z "$(git show --name-only --format= HEAD | grep -vE '^world_lab/(pieces/region-heat-strip/|test/region-heat-strip\.test\.mjs$)')" && echo clean
  EXPECT: clean

- [ ] G11: STUDY note (FIRST-GO) ships inside the piece README with all five parts (ASKS, BEST,
  DATA, PLAN, DONE-10/10)
  CHECK: grep -cE "ASKS:|BEST:|DATA:|PLAN:|DONE-10/10" world_lab/pieces/region-heat-strip/README.md
  EXPECT: 5

- [ ] G12: work is committed on the row branch
  CHECK: git log --oneline -1
  EXPECT: t_26121610011591dc20

<!--
Demonstration note: every CHECK/EXPECT here ran red first (before region-heat-strip.mjs existed the
whole test file failed to load with ERR_MODULE_NOT_FOUND), then green after the module. EXPECTs are
literal substrings of each CHECK's output, per the gate format.
-->
