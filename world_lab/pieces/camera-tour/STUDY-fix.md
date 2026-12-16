# STUDY note — row t_261216100226197fbb (SL-X, W-world-fix, camera-tour phone-review fix)

Written before the first code edit of this fix row (FIRST-GO), in the landed sibling fix rows'
shape (`pieces/unit-trails/STUDY-fix.md`, row t_2612160732347b4bc7). The kit's named door check
`tools/test_study_door.py` is absent in this checkout (measured `ls tools`: only
`study_freshness_check.py` — the same absence the landed README's own STUDY note records,
`pieces/camera-tour/README.md:5-9`), so per that house precedent the note ships inside the
deliverable, here in the piece folder, and no claim is made that the named door test passes.
The operative checks are this row's CHECK (`cd world_lab && npm ci --ignore-scripts &&
node --test "test/*.test.mjs"`), the full suite, and `python3 -m pytest -q`. No web research:
this is a one-line internal fix over the piece's own landed code, read 2026-12-16.

Round-1 carry-over (lead's FIX, answered first): the round-1 attempt of this row (branch tip
before this worktree's reset) spelled the pinned `three` package version as a name joined to its
version by an at-sign, which the privacy deny-list's email shape matches (`test/privacy.test.mjs:12`)
— a false positive the lander scrub gate reads as an email address.
This note and every added line here name package versions without that spelling, and the
whole added diff was re-scanned against every DENY shape (ipv4, email, winpath, home, keyname,
token, money) before committing: no hits.

- **ASKS:** Fix exactly the defect a phone seat named in the landed camera-tour piece (fleet main
  `a1ddb412e407`, build row `t_261216071627bcaa09`) and nothing else, so the piece stays what
  the world already builds on. The defect: construction reports `empty` and records surviving
  earlier stops as skipped whenever `startName` names a deleted stop at the end of the playlist,
  because the initial placement scan only searches forward from `startIndex` and then calls
  `enterEmpty()`.

  QUOTE: for (let i = startIndex; i < entries.length; i++) {

  The quote is a real line of that diff: the commit created the file, so every line landed as an
  addition, and the line sits at `pieces/camera-tour/camera-tour.mjs:365` in both `a1ddb412e407`
  and this checkout's base (`git diff a1ddb412e407 HEAD -- world_lab/pieces/camera-tour/` is
  empty, so the piece is byte-identical to what the phone seat reviewed).

  DONE WHEN: a node test in `world_lab/test/camera-tour.test.mjs` that fails on the old line and
  passes on the fix; every other test green; the piece README says in one line what was fixed.
  FILES: `world_lab/pieces/camera-tour/` and `world_lab/test/camera-tour.test.mjs` only —
  `GATES.md` is left byte-identical, per the unit-trails fix row's precedent
  (`pieces/unit-trails/STUDY-fix.md:20-21`).

- **BEST:** Root cause: the initial placement scan is a forward-only loop from `startIndex`, so a
  `startName` whose own preset is deleted can only ever land on a later surviving stop. When every
  stop at or after `startIndex` is deleted — the stated case is `startName` naming the playlist's
  last stop — the loop finds nothing, `placed` stays false and `enterEmpty()` runs: the tour
  reports `empty` (current null, camera on the default pose) and records the surviving earlier
  stops as skipped, even though the playlist is not exhausted. The walk machinery right below it
  already handles exactly this shape: `candidateOrder(origin, dir)` with `origin < 0` enumerates
  the whole playlist in direction (`camera-tour.mjs:235-238`), and `attemptWalk` lands on the
  first surviving entry while naming each deleted one — placement just fails to wrap.

  The one-place fix: the placement scan wraps round the playlist — check `startIndex`, then
  forward, then from the top back to `startIndex - 1` (an index `(startIndex + k) % n` loop for
  `k` in `0..n-1`), landing on the first surviving stop. Only a playlist with no surviving stop
  at all calls `enterEmpty()`. Rejected alternatives: (a) throw on a deleted `startName` — wrong,
  the piece's stated rule is that a deleted preset is skipped-and-named, never an error
  (`README.md:66-67,186-187`); (b) fall back to index 0 only — repairs the end-of-playlist case
  but not `startName` naming a mid-playlist stop whose successors are all deleted, and it hides
  the wrap the piece already documents for walks; (c) start the walk machinery from
  `origin = -1` — that would begin at index 0, not at `startName`, so the caller's requested start
  is dropped whenever it is deleted.

- **DATA:** Node v22.23.5, npm 10.9.9 (measured 2026-12-16); the pinned `three` 0.186.1 in
  `world_lab/package.json` is needed by the full suite, so the row CHECK runs `npm ci
  --ignore-scripts` first: exit 0. Measured on the unfixed piece (2026-12-16): a tour over
  `['alpha','bravo','charlie']` with `startName:'charlie'` and `charlie` deleted from the store
  reports `status 'empty'`, `name null`, `skipped ['charlie','alpha','bravo']` — the defect.
  No existing test constructs a tour with a valid `startName` at all (the only `startName`
  mention in the test file is the refusal plant, `test/camera-tour.test.mjs:417` in the base, now
  line 479 after the new tests), and none
  deletes only a leading stop while later stops survive, so the fix breaks no existing
  assertion. New test names avoid the gate-pinned substrings (`next/prev walk`, `goto lands
  exactly`, `frame budget`, `deleted mid-tour`, `pause freezes` — `GATES.md:13,18,23,28,33`), so
  the build-row gate counts stay at 1 each.

- **PLAN:** (1) This note, then RED node tests in `test/camera-tour.test.mjs`: `startName`
  naming a deleted last stop still lands on a surviving earlier stop (status `dwell`, index 0,
  the skipped list names only the deleted stops). Run them on the unfixed piece and keep the RED
  output. (2) Fix the placement scan in `camera-tour.mjs:362-375` to wrap. (3) Add the fix's
  companion cases as green tests: a mid-playlist `startName` whose successors are deleted lands
  on the earlier survivor; an all-deleted playlist with a valid `startName` still reports `empty`
  with every name skipped; a live `startName` lands on it (the positive placement gap). (4) One
  `Fixed:` line in the piece README (label-resolver convention,
  `pieces/label-resolver/README.md:16`). (5) Run the row CHECK, the whole suite, the bench and
  `python3 -m pytest -q`; evidence recorded here; commit only this row's files.

- **DONE-10/10:**
  1. The new tests are RED on the old line — evidence kept below.
  2. The placement scan wraps round the playlist; `enterEmpty()` runs only when no stop survives.
  3. The stated case passes: deleted `startName` at the playlist end lands on a surviving earlier
     stop, `empty` never reported, surviving stops never named skipped.
  4. The mid-playlist variant lands on the earlier survivor; deleted stops are still named, in
     scan order.
  5. An all-deleted playlist (with a valid `startName`) still reports `empty`, every playlist
     name skipped, never throws — the piece's stated rule unchanged.
  6. A live `startName` still lands exactly on the named stop (no regression, positive case).
  7. Every other test green: `node --test test/camera-tour.test.mjs` `# fail 0`.
  8. The row CHECK green: `cd world_lab && npm ci --ignore-scripts && node --test
     "test/*.test.mjs"` `# fail 0`.
  9. `node pieces/camera-tour/bench.mjs` still prints its one JSON line with stops 20,
     transitions 19, skipped 0; `python3 -m pytest -q` exit 0.
  10. The README carries exactly one `Fixed:` line naming the fix; no edit outside FILES — the
     commit lists only `pieces/camera-tour/{camera-tour.mjs,README.md,STUDY-fix.md}` and
     `world_lab/test/camera-tour.test.mjs`.

EVIDENCE (2026-12-16): RED on the old line — `node --test test/camera-tour.test.mjs` against the
unfixed `camera-tour.mjs` (git base version, final test file) gave "not ok 17 - startName naming a
deleted stop at the playlist end lands on a surviving earlier stop" with "'empty' !== 'dwell'"
(expected dwell, actual empty) and "not ok 18 - startName naming a deleted mid-playlist stop wraps
to the first surviving stop", "# tests 25 # pass 23 # fail 2" — the defect, and nothing else.
GREEN on the fix — `node --test test/camera-tour.test.mjs`: "# tests 25 # pass 25 # fail 0". Row
CHECK — `cd world_lab && npm ci --ignore-scripts` exit 0, then `node --test "test/*.test.mjs"`:
"# tests 1137 # pass 1137 # fail 0" (the base suite measures 1133; the four new tests bring it to
1137). Bench — `node pieces/camera-tour/bench.mjs` still prints its one JSON line with stops 20,
transitions 19, frames_total 228, skipped 0. Repo suite — `python3 -m pytest -q`:
"6152 passed, 4 skipped, 868 xfailed", exit 0. Build-row gates G1-G5 name pins still ok=1
filefail=0; G6 "camera-tour 20 19"; G7/G8 `# fail 0`; G11 = 5, G12 = 4; README `Fixed:` lines = 1;
`GATES.md` byte-identical (untouched). Privacy re-scan of the added diff against every DENY shape:
no hits.