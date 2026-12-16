# STUDY-fix note — W-world-fix journal-bookmarks (PHONE-REVIEW row t_2612161042346c78a8)

Written before the first code edit of this fix row. The kit preamble names `tools/test_study_door.py`
as this note's check; measured in this checkout that file is absent (the same measurement every
prior fix row in this repo reports), so the note ships inside the piece folder and the operative
checks are the row CHECK below, the full `node --test "test/*.test.mjs"` suite, `python3 -m pytest -q`,
and the fix gates appended to `GATES.md`.

- **ASKS:** one defect, quoted from the phone review: `goto()` silently answers FOUND and hands the
  admin the journal's state instead of the documented `mismatch` whenever the time cross-check has a
  null on either side — a kept mark that recorded a time string but whose state at that seq no
  longer carries one (`at(seq)` returns `{seq:n}`, `{at:null}` or `null`), and a kept mark whose
  recorded `time` is null while the state does carry a time. The guard's first test is
  `stateTime !== null`, so the case its own docstring names ("When the journal's state at a kept seq
  no longer carries the time recorded with the mark ... showing that state anyway would be a silent
  wrong seek") is skipped on exactly the rows that trigger it. QUOTE:
  `if (stateTime !== null && bookmark.time !== null && stateTime !== bookmark.time) {` (a real line
  of the piece, `journal-bookmarks.mjs:280`). Fix that line and nothing else: every other piece,
  `src/feed/`, `data/` and every existing test stay byte-identical and green; the piece README says
  in one line what was fixed.
- **BEST:** compare the two times for equality and nothing else — they agree exactly when they are
  equal, so a null on either side is the same disagreement the docstring already names, and the
  guard becomes `if (stateTime !== bookmark.time)`. Best because it adds no new rule (goto's
  docstring `journal-bookmarks.mjs:256-258` and parse's "the per-mark time is the provenance,
  checked by goto()" `:321-324` already state the rule; the guard simply failed to implement its own
  first test), keeps the agreement case green (a journal dialect whose states carry no `at` records
  `time: null` at add, and both sides then agree — no over-refusal), and follows the house null
  idiom (null is a first-class value that is checked, never skipped: `fire-card.mjs:223`,
  `minimap.mjs:87`, `journal-bookmarks.mjs:51`). Rejected: moving the check into `#stateTime`
  (it is only the add-side helper; goto must read the state's own `at`, and duplicating the
  extraction would replace one silent path with another) and any new report status (STATUS already
  carries MISMATCH with `recorded_time`/`state_time` fields that name a null side fine).
- **DATA:** measured in this checkout. HEAD of the row branch: the piece's test file is
  `# tests 19 # pass 19 # fail 0`; the piece directory carries only `GATES.md` and
  `journal-bookmarks.mjs` (the build row `90595f80a966` landed exactly 3 files: GATES, the piece,
  the test — no README, no bench, so the README this DONE-WHEN names is created by this row with the
  one-line fix note and no invented numbers). The test file's `fakeJournal` answers every kept seq
  with a state carrying `at`, and the production reader `ReplayBuffer.at(seq)`
  (`pieces/replay/replay.js:208-213`) applies contract deltas, so its states always carry `at` —
  the defect is unreachable through the production reader but reachable through (a) any duck-typed
  reader of the piece's documented journal API whose states carry no time, and (b)
  `JournalBookmarks.parse`, which deliberately accepts `time: null` (`journal-bookmarks.mjs:358-360`)
  and is documented as keeping marks for a re-based journal. The guard's two failing sides are
  exactly the two the review named; the both-null side must keep answering FOUND.
- **PLAN:** TDD, red first, one rule at a time. (1) This note. (2) In
  `world_lab/test/journal-bookmarks.test.mjs`: a `dialectJournal` helper plus three tests — the
  state-side shapes `{seq:n}` / `{at:null}` / `null` with a mark that recorded a time all report
  MISMATCH with no state shown; the mark-side shape (`time: null` parsed, state carries a time)
  reports MISMATCH with no state shown; the agreement shape (a dialect with no times at all, mark
  added on it) still reports FOUND, so the fix refuses no honest seek. Run RED and quote it.
  (3) The one-line guard fix in `journal-bookmarks.mjs` (plus the docstring sentence that names the
  null-side rule), nothing else. (4) Run GREEN, then the row CHECK (`npm ci --ignore-scripts &&
  node --test "test/*.test.mjs"`), `python3 -m pytest -q`, and the privacy/contract suites.
  (5) The piece README one-liner, a fix-gates section appended to `GATES.md` with the quoted RED and
  GREEN evidence, and one commit scoped to `world_lab/pieces/journal-bookmarks/` and
  `world_lab/test/journal-bookmarks.test.mjs` (the harness's uncommitted `opencode.json` stays out,
  per the repo's fix-row convention).
- **DONE-10/10:** (1) the two null-side cross-check cases report MISMATCH with no state shown —
  tests + G-red/G-green; (2) the agreement case (both sides carry no time) still answers FOUND, no
  over-refusal — test; (3) every previously passing test stays green unmodified — full-suite gate;
  (4) the piece README says in one line what was fixed — README gate; (5) the row CHECK and
  `python3 -m pytest -q` both pass with no edit outside FILES — gates; (6) the work is committed on
  the row branch — gate; (7) the fix is one line plus one docstring sentence, adding no status, no
  cap and no new rule — read-back of the diff; (8) the docstring now states the null-side rule its
  guard implements; (9) the RED evidence is quoted from an actual run before the fix, the GREEN from
  the same command after it; (10) no private text, no dependency, no edit to `src/feed/` or `data/`
  (also pinned by the repo's privacy and contract tests).