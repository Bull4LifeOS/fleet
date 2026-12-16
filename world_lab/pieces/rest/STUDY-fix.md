# STUDY note — row t_261216154035c7a537 (SL-X, W-world-fix, rest phone-review fix)

Written before the first code edit of this fix row (FIRST-GO), in the landed sibling fix rows' shape
(`pieces/camera-tour/STUDY-fix.md`, `pieces/label-resolver/STUDY-fix.md`). The kit's named door check
`tools/test_study_door.py` is absent in this checkout (measured `ls tools/`: only
`study_freshness_check.py` — the same absence the piece README's own STUDY note records,
`pieces/rest/README.md:14-18`), so per that house precedent the note ships inside the deliverable,
here in the piece folder, and no claim is made that the named door test passes. The operative checks
are this row's CHECK (`cd world_lab && npm ci --ignore-scripts && node --test "test/*.test.mjs"`),
the whole suite, and `python3 -m pytest -q`.

This row's ledger lives in this file; the build-row `GATES.md` (row t_261215234745fe3648) is left
byte-identical, per the unit-trails and camera-tour fix-row precedent.

- **ASKS:** Adjudicate the defect a phone seat named in the landed rest piece (fleet main
  `7570540ccab9392db618123a6e98c18f8b43e150`, row t_261216075235cdb0cf) and fix it if it is real —
  nothing else, so the piece stays what the world already builds on. The defect, verbatim:
  "Explicitly stopping a return-true-only animation does nothing when the animating setter is called
  with false while `animating` is already false: the unchanged-value early return skips the new
  `continuing = false`, so after hidden/off-screen cancels the pending frame, show schedules a fresh
  frame and resumes the tween the caller stopped."

  QUOTE: // An explicit stop ends the animation whichever spelling it used: a recorded

  The quote is a real line of that diff: it is the added comment at `pieces/rest/rest.js:198-199`,
  and this checkout's `rest.js` is byte-identical to `7570540ccab9`'s post-image (git archaeology:
  `rest.js` has exactly two commits in its whole history — `4e27b3d2` created it and `7570540ccab9`
  fixed it — and the worktree file matches the later one line for line).

  DONE WHEN: a node test in `world_lab/test/rest.test.mjs` that fails on the old line and passes on
  the fix; every other test green; the piece README says in one line what was fixed. FILES:
  `world_lab/pieces/rest/` and `world_lab/test/rest.test.mjs`.

- **BEST:** The report names one mechanism: an unchanged-value early return inside `setAnimating`
  that skips the cleanup line the quote annotates. Measured against every version that exists: no
  such return is in any version of the file. The only `return` inside `setAnimating` is the
  destroyed guard (`rest.js:192`); `animating = !!next` (`rest.js:193`) writes the same `false`
  again when `next` is false — a no-op value, not a skipped write — and control falls through to the
  stop arm at `rest.js:197`, where `continuing = false` (`rest.js:200`) runs unconditionally for
  every falsy `next`, including the already-false spelling the report names. The unchanged-value
  early returns that do exist in this file are on the visibility funnel (`applyHidden`
  `rest.js:101`, `applyOnScreen` `rest.js:110`); they skip `lastTime = null; maybeSchedule()`, not
  any cleanup the report names, and they are a different setter.

  Walk of the reported ordering on the shipped code: the block cancels the pending frame and keeps
  `continuing` (`rest.js:103`/`:112`, the behaviour `7570540ccab9` added); the already-false stop
  then clears `continuing` (`rest.js:200`) and finds nothing pending to cancel (`rest.js:201`
  false); the show calls `maybeSchedule()` (`rest.js:104`/`:113`) whose gate `!dirty && !animating
  && !continuing` (`rest.js:83`) is all-true, so nothing is scheduled. Show does not schedule a
  fresh frame and the tween the caller stopped does not resume: the reported symptom cannot occur
  on the shipped code, and the fix the report implies (removing an early return that is not there)
  would be a no-op — `rest.js` ships unchanged.

  Real gap the walk did find, kept because it costs nothing and the row is finished with it: the
  already-false spelling of the stop with `continuing === true` has no executable test. Every
  existing `setAnimating(false)` in `rest.test.mjs` runs either after destroy (`:227`), through the
  true→false transition (`:78`, `:196`, `:386`, `:109`), or with a render that returns undefined so
  `continuing` is never true (the rig default `:18`); the closest coverage is `camera.test.mjs`'s
  cancelActivePlan test, which also goes through the true→false branch. A future refactor that adds
  the reported early return would break the piece silently today. The new tests close that gap and
  are RED on exactly that injected line.

  Rejected alternatives: (a) add an unchanged-value early return to `setAnimating` as a
  micro-optimisation — that is the reported defect, it must never land; (b) make `setAnimating(false)`
  outrank a later invalidate — it would contradict the documented contract that a pending dirty
  frame still draws once (`README.md:103-104`) and the scene/camera behaviour built on it
  (`camera.mjs:714-734`); (c) touch the visibility funnel's unchanged-value guards — out of scope,
  and their skip is what makes a redundant same-value show a no-op.

- **DATA:** Node v22.23.5, npm 10.9.9 (measured 2026-12-16); the pinned devDependencies are needed
  by the full suite, so the row CHECK runs `npm ci --ignore-scripts` first (exit recorded below).
  Measured on the shipped piece (2026-12-16, local run + reader git archaeology): no version of
  `setAnimating` ever had the reported early return (the two commits that exist); the reported
  ordering leaves the loop idle. No existing test pins the already-false stop spelling with
  `continuing` true, so the new tests break no existing assertion. New test names avoid the
  build-row gate-pinned substrings (`GATES.md` G1/G2/G3/G3b), so those gate counts stay at 1.

- **PLAN:** (1) This note, then RED-proof node tests in `world_lab/test/rest.test.mjs` pinning the
  reported ordering through both funnels (hidden, then off-screen): an explicit `setAnimating(false)`
  with `animating` already false, after the block cancelled the pending frame, must leave show
  scheduling nothing and the tween stopped. (2) Demonstrate the tests are real guards: inject the
  exact early return the report names (locally, reverted before the commit), watch the tests go RED
  with the reported symptom, revert and watch them GREEN. (3) One `Reviewed:` line in the piece
  README naming the adjudication (label-resolver convention, `pieces/label-resolver/README.md:18`),
  a History bullet, and the Tests inventory updated. (4) Run the row CHECK, the whole suite, the
  bench (its output must be unchanged — the piece behaviour did not change) and `python3 -m pytest
  -q`; evidence recorded below; commit only this row's files. `rest.js` itself is unchanged: the
  fix the report implies is a no-op because the reported line already runs unconditionally.

- **DONE-10/10:**
  1. The reported mechanism is absent from every version of `setAnimating` (git archaeology
     evidence, the quoted function).
  2. The reported ordering (block cancels the pending frame → already-false stop → show) leaves
     the loop idle: nothing scheduled at show, the tween does not resume.
  3. The same through the off-screen funnel (`setOnScreen`), the report's "hidden/off-screen".
  4. The new tests are RED on the reported mechanism (the injected unchanged-value early return),
     with the reported symptom — evidence kept below.
  5. The new tests are GREEN on the shipped piece.
  6. Every other test green: `node --test test/rest.test.mjs` `# fail 0`.
  7. Row CHECK green: `cd world_lab && npm ci --ignore-scripts && node --test "test/*.test.mjs"`
     `# fail 0`.
  8. `node pieces/rest/bench.mjs` still prints its one JSON line with frames_rendered 27 —
     unchanged, because the piece behaviour did not change.
  9. `python3 -m pytest -q` exit 0.
  10. The README carries exactly one `Reviewed:` line naming the adjudication; `rest.js`
      byte-identical; no edit outside FILES.

EVIDENCE (2026-12-16): filled below with fresh measured output.