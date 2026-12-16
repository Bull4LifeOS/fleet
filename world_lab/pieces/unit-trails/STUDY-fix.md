# STUDY note — row t_2612160732347b4bc7 (SL-X, W-world-fix, unit-trails bench phone-review fix)

Written before the first code edit of this row (FIRST-GO), in the landed sibling fix rows' shape
(`pieces/labels/STUDY-fix.md`, row t_261216083229646de8). The kit's named door check
`tools/test_study_door.py` is absent in this checkout (measured `find` over the repo excluding
`.git` and `node_modules`: no match — the same absence that note records), so per that house
precedent the note ships inside the deliverable, here in the piece folder. The operative checks
are the row CHECK, the full `node --test` suite and `python3 -m pytest -q`; no claim is made that
the named door test passes.

- **ASKS:** Fix exactly the defect a phone seat named in the landed unit-trails piece (fleet main
  47282c728398, row t_26121604471310138a) and nothing else, so the piece stays what the world
  already builds on. The defect: the bench assumes the snapshot it loads has seq 0 — it starts
  its journal counter at 0 and emits seq 1 first instead of `(snap.seq ?? 0) + 1` — so a snapshot
  with nonzero seq breaks the seq chain on the first delta and no JSON line is printed.
  QUOTE: `at: new Date(baseMs + seq * 60_000).toISOString(),` (`bench.mjs:25`). DONE WHEN: a node
  test in `world_lab/test/unit-trails.test.mjs` that fails on the old line and passes on the fix;
  every other test green; the piece README says in one line what was fixed. FILES:
  `world_lab/pieces/unit-trails/` and `world_lab/test/unit-trails.test.mjs` only. The lead sent
  round 1 back for one reason — "changed files outside the brief's FILES: GATES.md" — so this
  row leaves `GATES.md` byte-identical (it has tracked the piece since 47282c72 and is on main).

- **BEST:** The root cause is the journal's seq chain, not its times. `applyReferenceDelta`
  gates every delta the piece applies (`unit-trails.mjs:179`) with the engine's contract rule
  (`src/feed/apply.js:14-15`): `const seq = snap.seq ?? 0; if (delta.seq !== seq + 1) throw new
  DeltaError(...)`. The bench seeds its counter at 0 (`bench.mjs:18`) and pre-increments
  (`:22`), so its first scripted delta is seq 1 — correct only while the loaded snapshot's seq
  is 0. The on-disk snapshot carries no `seq` key (measured top-level keys: `at, jobs, machines,
  meters, quests, regions, schema, sources, units`), so `?? 0` makes it 0 and the bench works
  today; a snapshot cut with seq N > 0 gets its first delta refused, `buildTrails` throws and
  no line prints — exactly what the phone seat named. The piece module itself already anchors
  correctly (`unit-trails.mjs:141,160`: `seedSeq = snapshot.seq ?? 0`, `let seq = seedSeq`), so
  the wrong assumption lives in the bench's scripting alone. Two coupled spots must move
  together: (a) the counter seeds at `snap.seq ?? 0` so the first delta is the contract's
  `seq + 1`; (b) the guard (`bench.mjs:42-44`) compares the applied-delta count to the final
  counter (`st.deltas !== seq`) — an equality that holds only at seed 0 — so after anchoring it
  must compare the count to `journal.length` and the ending seq to `st.seq`, or the guard lies.
  The QUOTE's `at` line keeps the one-minute spacing counted from `snap.at` by a separate step
  counter: the header documents the journal as one minute apart, and the seq chain is
  independent of time, so a snapshot at seq 41 journals from seq 42 with its first delta still
  one minute after `snap.at` rather than 42. This adds no rule of its own: the chain rule is
  engine's (`src/feed/` is never edited), and no caller anywhere wants the old behaviour — the
  printed counts for the on-disk snapshot are identical before and after (measured below), and
  the sibling benches that hardcode seq-1 journals (`replay/bench.mjs:38`, `journal-export:30`,
  `scrubbar:37`, `scene:41`, `daylight:19`) or copy the snapshot with an explicit `seq: 0`
  (`roadflow:37`, `feed-client:17`) build their own world inside the script, so their assumption
  is visible; this bench loads the real data file, so its assumption was invisible and only a
  diff review could catch it.

- **DATA:** Measured on this checkout 2026-12-16 by reading the piece and its tests and by
  running them. Real snapshot `data/snapshot/world.json`: no `seq` key, `at`
  2026-12-15T19:34:26Z, 77 units → seed seq 0. Bench on the current (unfixed) code prints its
  documented line: `{"piece":"unit-trails","units":77,"deltas":59,"units_trailed":30,
  "total_points":83,"no_history":47,"dropped":6,"ms":2.64}`. The piece test file passes 20/20
  (`node --test test/unit-trails.test.mjs`), so the fix must not disturb any existing assertion.
  No existing test feeds the bench a seq-carrying snapshot, which is why the defect shipped.
  Test-shape precedent measured in this same test family: `test/seat-health.test.mjs:430-460`
  mirrors the piece + feed tree into a tmpdir, plants a `world.json` with the properties under
  test, spawns the bench with `node`, asserts exactly one JSON line and cleans up in
  `finally`. The privacy scan (`test/privacy.test.mjs:9-18`) reads only `world_lab/data`, so a
  tmpdir copy is invisible to it; `data/` is never written. Environment: node v22.23.5,
  npm 10.9.9, `npm ci --ignore-scripts` exit 0 (the row CHECK), `node_modules` present.

- **PLAN:** (1) TDD: add the reproducing test first — mirror `pieces/unit-trails/` plus
  `src/feed/` into a tmpdir, plant `{...real, seq: 41}`, spawn `node bench.mjs` and assert
  exactly one JSON line with the scripted counts — then run the piece file and watch it RED on
  the current seeding (a refused first delta: non-zero exit, the `src/feed/apply.js` DeltaError
  on stderr, no line on stdout). (2) Fix `bench.mjs` only: seed the counter at
  `snap.seq ?? 0`, count the one-minute `at` spacing on a separate `step`, and make the guard
  compare `st.deltas !== journal.length || st.seq !== seq`. (3) Rerun the piece file green, then
  the row CHECK (`npm ci --ignore-scripts && node --test "test/*.test.mjs"`), then
  `python3 -m pytest -q`. (4) README: one line naming the fix, Tests section 20 → 21. (5) Commit
  only this row's files — `bench.mjs`, `README.md`, `STUDY-fix.md`, the test file — with
  `GATES.md` untouched and the unrelated pre-existing `opencode.json` modification left
  uncommitted, as every sibling row does.

- **DONE-10/10:** (1) the defect reproduces RED on the old line: the planted seq-41 snapshot
  makes the bench exit non-zero with the apply.js DeltaError and print no JSON line — measured,
  see the test's run below. (2) the new test passes on the fix: one JSON line with
  units 77, deltas 59, units_trailed 30, total_points 83, no_history 47, dropped 6, ms finite.
  (3) the on-disk (seq-less) bench still prints its documented line with identical counts after
  the fix. (4) the whole piece test file green (20 old + 1 new = 21). (5) the row CHECK green:
  `npm ci --ignore-scripts` exit 0 and the full `node --test "test/*.test.mjs"` suite all green.
  (6) `python3 -m pytest -q` green. (7) the piece README carries the one-line fix note and a
  true Tests count. (8) no edit outside FILES: `git show --name-only` lists only the four files
  and `git diff` on `GATES.md` is empty. (9) `src/feed/` and `data/` byte-identical
  (`git diff --quiet` on both paths). (10) committed on the row branch
  (`t_2612160732347b4bc7: ...`). Evidence lines are appended below as each gate is measured.