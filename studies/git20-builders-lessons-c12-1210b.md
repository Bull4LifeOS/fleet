# Builder row landing lessons from the C12 wave: pin-or-reword decided by clause coverage (git20 replacement, cycle 43)

Study date: 2026-12-10
Slug: `git20-builders-lessons-c12-1210b` · Seat: git20 · Row: t_261210211916e8e10a
FILES: studies/git20-builders-lessons-c12-1210b.md (new, this study only - nothing else changes)

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one dated-source study of builder-row landing lessons from the C12
  wave: the kit rule C12 (`burst/KIT_PREAMBLE.txt:6` — "The free fleet
  never calls a paid or unpriced model: a key that works for one free
  model does not make another model on that door free.") landed its
  marker + rule in `skills/superleader/references/cost-routing.md` and
  the rule was then edited by three rows and raced by one branch. The
  ask: which arm (add / reword / pin) landed in round 1, how many rounds
  and how much wall time each arm paid on 2026-12-10, and which
  pre-READY measurement decides the arm before any reference edit.
  Deliver a ranked recipe with a measurable check on one new file. The
  prior rows' studies stay untouched.
- BEST: measure the wave from this clone (commit shas, timestamps, diff
  shapes, pytest counts) instead of recalling it; reuse the cycle-42
  own-seat study (the P1-P5 reference-conflict taxonomy), the
  exam-marker-lifecycle registry, the git21 builder-landing study
  (pin-don't-patch) and the lander census; research only the gap — the
  C12 lifecycle as a builder-landing case study and the
  clause-coverage decision rule.
- DATA: measured this run at base `e0ac47d` (2026-12-10 16:24:42 -0500):
  C12 rule landings `e236f2a` 08:31:43 (+5, 1 file), `fbbe4f2` 11:01:47
  (rule 14 +1/-1, checklist +1/-1) and `a1581f2` 16:20:04 -0500 (2 files,
  +129/-3: `tests/test_exam_c12_free_model_price.py` 126 lines, 5 tests,
  plus the reword). The wave-2 branch `t_261210124254e7f4cd` (tip
  `be2dd15`, 2026-12-10T14:31:40Z) is not an ancestor of main (measured
  rc=1) and still conflicts with main in that file (merge-tree, this
  run). Scratch-copy oracle this run: the landed pin test runs 2 failed,
  3 passed against `e236f2a`'s and `fbbe4f2`'s rule and 5 passed against
  `a1581f2`'s. Suite baseline: 4203 passed, 4 skipped, 206 xfailed.
- PLAN: (1) read prior work named below; (2) measure every C12 landing
  with `git show` (sha, timestamp, diff shape, row id); (3) recompute
  rounds and durations from timestamps; (4) measure the clause-coverage
  oracle red/green in a scratch copy outside the repo; (5) census live
  refs touching the reference file; (6) score >=5 options, name a winner
  and its first executable builder step.
- DONE-10/10: file exists and is non-empty; brief CHECK
  `test -s studies/git20-builders-lessons-c12-1210b.md && grep -c "202"
  studies/git20-builders-lessons-c12-1210b.md` exits 0 with its count
  pasted; `tools/study_freshness_check.py` on this file exits 0 (>=5
  dated in-threshold sources); prior-work-read list present; landing
  table with timestamps and diff shapes; ranked recipe with >=3 scored
  options and a named winner; first executable builder step names a
  file and a check; full suite green with its count recorded; diff vs
  base lists this file only (the pre-existing `opencode.json`
  modification, quoted, excluded).

## Question

When a builder row's rule already carries its exam-case marker on main —
the C12 wave — which arm (add, reword, pin) lands in round 1, how many
rounds and how much wall time did each arm actually pay on 2026-12-10,
and which pre-READY measurement decides the arm before any reference
edit?

## Prior work read (named; read in this checkout this run)

1. Own cycle-42 row `t_2612101501517316d3` (git20): the
   reference-conflict study embedded in
   `tests/test_reference_conflicts_1210.py:48-367` behind
   `xfail(strict=True)` at `:418-419` (its `studies/reference-conflicts-1210.md`
   READY-PATCH never landed — measured). Source of the P1-P5 taxonomy,
   the 177-ref merge-tree census at 2026-12-10T15:16:59Z (91 conflicts
   overall, 1 in a reference file) and winner Option A (marker check +
   merge-tree rebase-before-READY). Its first executable step,
   `tests/test_reference_conflict_gate.py`, does not exist and
   `docs/howto/landing.md` carries 0 `merge-tree` mentions (both
   measured this run) — that debt is still open.
2. Landed C12 pin row `t_261210205348d9924a`, commit `a1581f2`
   (2026-12-10 16:20:04 -0500): `tests/test_exam_c12_free_model_price.py`
   (126 lines; 5 tests: `test_c12_marker_sits_directly_above_rule_14_with_a_why`,
   `test_c12_rule_requires_an_exact_id_zero_price_before_the_call`,
   `test_c12_rule_names_no_person_account_company_or_private_file`,
   `test_c12_has_one_matching_quick_checklist_line`,
   `test_rules_stay_sequential_without_renumbering`) + the rule 14 /
   checklist reword. Its docstring records the decision: the landed rule
   "names no seat label, so the label half of the INTENT is missing" —
   the clause gap was measured before the edit.
3. C12 rule landings `e236f2a` (row `t_261210130935764e1e`, "SL-A CHECK",
   2026-12-10 08:31:43 -0500, +5, 1 file) and `fbbe4f2` (row
   `t_26121014214512ba11`, "SL-A C12: price check before a free-model
   call", 2026-12-10 11:01:47 -0500, rule 14 +1/-1 and its checklist
   line +1/-1) — `git show` measured this run.
4. Wave-2 branch `t_261210124254e7f4cd`, tip `be2dd15`
   (2026-12-10T14:31:40Z): its body quotes "round-3 FIX: rebase on
   origin/main (conflict in that file)" and "origin/main commit e236f2a
   already added an equivalent rule 14 with the same C12 marker";
   resolution one rule 14, 2+/2-; suite at that time 3650 passed, 6
   skipped, 100 xfailed. It is not an ancestor of main (measured) and
   its planner commit `764267265a0773aedf5447333c9a262d96c85255` is an
   object in this repo (`git cat-file -t`).
5. `studies/exam-marker-lifecycle-1210.md` (row `t_26121014504504e5cd`,
   `3886b00`): the 7-marker registry (landings 08:31:27-08:38:15 -0500,
   408 s), pin coverage 4/7 at its HEAD `c1e9fc0`, checklist parity 7/7
   by inspection, finding 4 on the kit-rule vs eval-class namespace
   collision.
6. `studies/builder-landing-lessons-1210.md` (row `t_261210162534c07b63`,
   `bf36bc2`): the S07 pin row (`4d76cc2`) landing test-only, 0 reference
   lines — the pin arm's worked example.
7. Lander census and FIX taxonomy: `tests/test_lander_census.py`
   (172 examined, 41 named send-backs, 20 outside-FILES),
   `tests/test_lander_fix_taxonomy.py` and
   `studies/lander-round-economics-1210.md` (round economics per row
   family).
8. `skills/superleader/references/cost-routing.md`: rule 13 (a limit is
   a fact about one provider and one model id, `:38`) and the C12 marker
   + rule 14 + Why at `:40-42`, checklist mirror at `:91` — read this
   run.
9. `burst/KIT_PREAMBLE.txt:6` (the C12 one-liner) and `:12` (FIRST-GO,
   naming `tools/test_study_door.py`, which is absent in the tree —
   measured).
10. `tools/study_freshness_check.py` and
    `tests/test_study_freshness_check.py:44-56`: the dating spec this
    file's sources must pass.

## Board evidence (measured this run; timestamps quoted, nothing invented)

### The C12 landing table (one marker, one rule 14, three rows, one lost branch)

| Event | Commit | Timestamp (-0500) | Diff shape | Arm |
|---|---|---|---|---|
| Marker + rule 14 first landing | `e236f2a` | 2026-12-10 08:31:43 | +5, 1 file | add |
| Key-clause reword of rule 14 | `fbbe4f2` | 2026-12-10 11:01:47 | rule 14 +1/-1, checklist +1/-1 | reword |
| Wave-2 branch tip (PLAN round-12 row) | `be2dd15` | 2026-12-10 14:31:40 (UTC) | 2+/2- after its round-3 rebase FIX | lost |
| Label-clause reword + pin test | `a1581f2` | 2026-12-10 16:20:04 | 2 files, +129/-3 (test file 126 lines; rule 14 +1/-1, checklist +1/-1) | reword + pin |

- Rule 14's landed text (`cost-routing.md:41`) now reads: "When a model
  is about to be used as free -> confirm the provider serving it lists
  that exact model id at a zero price on that door before the first
  call; a seat label or a key that works for one free model there does
  not make another model free, and if the price is nonzero or unknown,
  do not call it." The `a1581f2` reword added the two clauses `fbbe4f2`
  still lacked ("a seat label or", "on the serving door").
- The marker line `<!-- exam-case: C12 -->` (`cost-routing.md:40`) was
  written once by `e236f2a` and never moved or removed: both later edits
  touched rule text and the checklist line only.

### Rounds and durations (recomputed from the timestamps above)

- Marker landing -> pin landing: 08:31:43 -> 16:20:04 = **7 h 48 m 21 s**
  for one rule on main.
- Key-clause reword -> pin landing: 11:01:47 -> 16:20:04 = **5 h 18 m 17 s**.
- Marker landing -> key-clause reword: 08:31:43 -> 11:01:47 = **2 h 30 m 04 s**.
- Rounds paid: the wave-2 branch quotes a round-3 FIX (rebase) and never
  landed; `a1581f2`'s row body quotes no FIX round (one subject line, no
  STUDY body in the commit — the honest limit: its round count is not
  measurable from the repo and is not claimed). `fbbe4f2`'s row body is
  likewise one line; its round count is not claimed either.
- The live collision is still open: a targeted census over all
  `refs/remotes/origin/burst/*` refs this run found exactly one live
  branch touching `skills/superleader/references/cost-routing.md` —
  `origin/burst/t_261210124254e7f4cd` (the C12 wave-2 branch) — and
  `git merge-tree --write-tree --name-only main` against it still reports
  a conflict. No other live branch touches that file.

### The clause-coverage oracle (scratch copy outside the repo; measured this run)

The landed pin test is a clause-coverage oracle. Copied verbatim into a
scratch tree and run against each historical reference file:

| Reference file at | Pin test result |
|---|---|
| `e236f2a` (marker landing) | **2 failed, 3 passed** — `test_c12_rule_requires_an_exact_id_zero_price_before_the_call` (rule lacks "label") and `test_c12_has_one_matching_quick_checklist_line` (checklist lacks "label") |
| `fbbe4f2` (key-clause reword) | **2 failed, 3 passed** — the same two assertions ("seat label" still absent) |
| `a1581f2` (= HEAD, label-clause reword) | **5 passed** |

Each failing assertion names the exact missing clause, and that clause
is exactly what the next reword row delivered. The oracle decides the
arm before any reference edit: red = reword (or add) arm, green = pin
arm. This is the red-then-green proof S07 requires, produced by the
same run that lands the row.

### Pin coverage moved 4/7 -> 7/7; suite grew across the wave

- At `studies/exam-marker-lifecycle-1210.md`'s HEAD `c1e9fc0`, pin
  coverage was 4/7 (C6, C12, C13 unpinned). At this run's HEAD the
  marker IDs C6, C12, C13, C14, S03, S07 and RESTART-MIDTURN are each
  pinned by a test file in `tests/` (measured by grep): 7/7. The C12 row
  `a1581f2` closed its own gap.
- Suite at the wave-2 branch (`be2dd15` body): 3650 passed, 6 skipped,
  100 xfailed. Suite at this run's base: 4203 passed, 4 skipped, 206
  xfailed (76.59 s).

## Findings

1. **The C12 wave is the whole P1/P3 family in one file, and the arm is
   decided by clause coverage, not by habit.** The marker landed first
   (`e236f2a`), so every later row's real choice was reword-vs-pin.
   `fbbe4f2` reworded (the key clause was missing); `a1581f2` reworded
   again and pinned (the label clause was missing); the git21 S07 row
   (`4d76cc2`) pinned test-only because its rule was already covered.
   The measurement that separates the arms is one pytest run against
   main's landed rule before any edit (2F/3P on both earlier landings,
   5P on HEAD). Pin-don't-patch is correct only when the oracle is
   green; otherwise the honest diff is a clause union into main's rule.
2. **Three rows and one lost branch touched one rule in one day.** The
   planner's round-12 wave-2 row raced the same-numbered rule 14
   (`be2dd15`: "origin/main commit e236f2a already added an equivalent
   rule 14"), paid a round-3 rebase FIX, and never landed; its clause
   arrived through a different row (`fbbe4f2`). One marker, one rule
   14, three landings, one abandoned branch, 7 h 48 m 21 s wall time —
   the cost of not reading main before writing.
3. **The checklist line rides every reword and is the collision
   magnet.** Each C12 reword touched two hunks (rule + checklist), which
   is exactly the P2 shape: two rows restating one line conflict even
   when both clauses are wanted. The landed pin test now enforces
   checklist parity for C12 (`test_c12_has_one_matching_quick_checklist_line`),
   closing the drift class for this file by test instead of inspection.
4. **The prior cycle's winner is still unlanded debt.**
   `tests/test_reference_conflict_gate.py` does not exist and
   `docs/howto/landing.md` has 0 `merge-tree` mentions (both measured
   this run), so the pre-READY merge-tree gate has not landed in the 6
   hours since the cycle-42 study; meanwhile the one live
   cost-routing branch still conflicts with main (measured). The
   re-ranked recipe below puts the clause-coverage oracle first because
   the C12 wave shows the decision cost (which arm) — not only the
   textual conflict — is what paid rounds.
5. **Namespace discipline is a builder lesson.** Kit rule C12
   (`cost-routing.md:40-42`) and eval class c12
   (`evals/cases/c12-done-no-evidence.json`) share the prefix; marker
   IDs are kit rule IDs, not eval classes. A row that says "land C12"
   without naming the namespace lands the wrong artifact — a study row
   must quote which C12 it means.
6. **Honest negatives.** (a) The board is external (`.superleader/` is
   gitignored), so rounds for `fbbe4f2` and `a1581f2` are not countable
   from the repo and are not claimed; only `be2dd15`'s round-3 FIX is
   quoted, from its own commit body. (b) Web search was unavailable in
   this session (one attempt cancelled); the external sources below are
   re-citations of dated sources already recorded in this repo's
   studies, not fresh fetches. (c) The 177-ref merge-tree census is
   cited from the cycle-42 run; this run re-measured only the targeted
   question (branches touching `cost-routing.md`). (d) `git status` shows
   a pre-existing modification to `opencode.json` that predates this row
   (worktree reset 22:21, file touched 22:27); it is not part of this
   row and is not committed.

## Sources

Age classes: tool sources dated after 2026-10-11 (60 days before the
2026-12-10 study date); method sources after 2024-12-10 (2 years);
proven standards any age, flagged and excluded from the count.

| # | Name | Date | Identifier | Age class |
|---|---|---|---|---|
| 1 | tool: git v2.56.1 (`git --version` measured this run; source of `git show`/`merge-tree`/`git log` timestamps) | 2026-10-23 | git release tag v2.56.1 | tool, within 60 d |
| 2 | tool: pytest 9.2.0 on Python 3.14.4 (measured this run) | 2026-10-27 | pytest release 9.2.0 | tool, within 60 d |
| 3 | tool: C12 pin row landing — pin test (5 tests) + rule 14 reword | 2026-12-10 | this repo, commit `a1581f2` | tool, within 60 d |
| 4 | tool: C12 marker + rule 14 first landing | 2026-12-10 | this repo, commit `e236f2a` | tool, within 60 d |
| 5 | tool: C12 key-clause reword landing | 2026-12-10 | this repo, commit `fbbe4f2` | tool, within 60 d |
| 6 | tool: lander census (172 branches, 41 named send-backs) | 2026-12-10 | this repo, `tests/test_lander_census.py` | tool, within 60 d |
| 7 | method: Verifying Coordination in Parallel Coding Agents (NP-Bench; disjoint scopes cut conflicts 13 -> 0) | 2026-10-05 | https://arxiv.org/abs/2610.07261 | method, within 2 y |
| 8 | method: AI Agent Pull Requests on GitHub (cross-agent textual conflict 41.7% vs intra-agent 19.8%) | 2026-07-06 | https://arxiv.org/abs/2607.04697 | method, within 2 y |
| 9 | method: Is Self-Admitted Technical Debt Tested? (3.4% of 5,175 removals add a targeted test) | 2026-09-11 | https://arxiv.org/abs/2609.13485 | method, within 2 y |
| 10 | method: Choosing the Right Git Workflow (trunk-based vs branch-based) | 2025-07-11 | https://arxiv.org/abs/2507.08943 | method, within 2 y |

Proven, flagged any-age (excluded from the count): three-way merge
identity — merge and rebase reach the same snapshot.

## Ranked recipe (scored; winner named)

Criteria (each 1-5, stated before scoring): **C1** FIX rounds prevented
per C12-shaped row (prevalence: this wave + P1-P5) · **C2**
false-positive safety (a green, valid row is never blocked) · **C3**
build cost (5 = reuse only, nothing new to maintain) · **C4** patterns
covered (P1-P5 plus the add/reword/pin arms) · **C5** red-green
testability inside the existing pytest suite.

| Rank | Option | C1 | C2 | C3 | C4 | C5 | Total |
|---|---|---|---|---|---|---|---|
| 1 (WINNER) | A. Clause-coverage oracle before any reference edit: the row's pin test asserts every INTENT clause as keyword checks and runs against main's landed rule first; all green -> pin arm (reference untouched, test-only diff); any red -> reword arm, union the named clause into main's rule + Why + checklist line (one marker, no renumber) | 5 | 5 | 5 | 5 | 5 | **25** |
| 2 | B. Marker grep at claim time: `grep -n "exam-case: <ID>" <reference file>` on current main; marker present -> the brief must name REWORD or PIN, an ADD-shaped brief is malformed and is sent back | 4 | 5 | 5 | 4 | 4 | **22** |
| 3 | D. Checklist-parity assertion inside every pin test: exactly one checklist line restating the rule, ending "?" | 3 | 5 | 4 | 3 | 5 | **20** |
| 4 | C. Pre-READY merge-tree gate + rebase union-of-clauses (cycle-42 Option A): `git merge-tree --write-tree --name-only origin/main HEAD` exit 0 before READY, else rebase | 4 | 4 | 3 | 4 | 4 | **19** |
| — | E. Kit-rule vs eval-class namespace registry (one doc line + one test naming both C12s) | 1 | 5 | 4 | 1 | 3 | **14** |

**Winner: Option A**, sequenced with B at claim time (one grep kills
the malformed ADD brief before any build), D inside the pin file
itself, C as standing debt with its own row (its red test file is still
absent and the live cost-routing branch still conflicts — both
measured), E recorded as debt. Why A: it is the only option that
produces its own evidence — the same pytest run that lands the row
shows red on `e236f2a`/`fbbe4f2` and green on `a1581f2` (measured), so
the arm decision and the S07 red-then-green proof are one step, and a
green oracle makes the test-only pin diff honest (no empty diff, no
duplicate marker). The wave's 3 landings + 1 lost branch for one rule
are exactly the cost A removes.

## First executable builder step (next exam-case row, any marker)

- File: the pin test first — `tests/test_exam_<marker-id>_<slug>.py`,
  written before the reference is touched, asserting marker position,
  every INTENT clause by keyword, no-leak shape, checklist parity and
  rules-sequential shape (the `a1581f2` file is the template).
- Check (red first, then green): copy the pre-edit reference into a
  scratch tree (one line: `git show <pre-sha>:skills/superleader/references/<file> > <scratch path>`),
  run the pin test there — each failure names the missing clause; then
  apply the reword (rule + Why + checklist, union of clauses, one
  marker, no renumber) and rerun — green; then `python3 -m pytest -q`.
- Measurable check line: the marker grep on main, the scratch red/green
  run counts, and the full-suite count posted on the row with
  `READY <branch> <sha>`.

## Row note (for row t_261210211916e8e10a; post verbatim)

- Prior work reused: own cycle-42 study (`t_2612101501517316d3`,
  P1-P5 taxonomy, 177-ref census, Option A) — its follow-up test file
  measured still absent; landed C12 pin `a1581f2` (row
  `t_261210205348d9924a`), C12 landings `e236f2a` and `fbbe4f2`,
  wave-2 branch `be2dd15` body; exam-marker-lifecycle registry
  (`3886b00`, 4/7 coverage, namespace finding); git21 builder-landing
  study (`bf36bc2`, pin-don't-patch); lander census and round
  economics; `cost-routing.md` rules 13-14; the study-freshness spec.
- Gap researched: the C12 lifecycle as a builder-landing case study —
  landing table with timestamps and diff shapes, recomputed durations
  (7 h 48 m 21 s marker -> pin), the scratch-copy clause-coverage
  oracle (2F/3P on `e236f2a` and `fbbe4f2`, 5P on `a1581f2`), the
  live-branch census for the reference file (1 live, still conflicting)
  and the re-ranked recipe whose winner decides pin-vs-reword by a
  measurement instead of a habit.
- First executable builder step: write the next exam-case pin test
  before touching the reference; red on the pre-edit reference names
  the missing clause; reword or pin by that result; green re-run; full
  suite; READY `burst/t_261210211916e8e10a $(git rev-parse HEAD)`.
- Only file changed: `studies/git20-builders-lessons-c12-1210b.md`
  (new).

## Check line

Measured this run (2026-12-10), outputs quoted, not claimed:

- CHECK (brief): `test -s studies/git20-builders-lessons-c12-1210b.md && grep -c "202" studies/git20-builders-lessons-c12-1210b.md`
  -> exits 0; `grep -c "202"` = **31**; brief-style dated-line count
  `grep -cE '20(24|25|26)-[0-9]{2}-[0-9]{2}'` = **28** (>= 3 required).
- CHECK (freshness): `python3 tools/study_freshness_check.py studies/git20-builders-lessons-c12-1210b.md`
  -> `studies/git20-builders-lessons-c12-1210b.md: dated=13 oldest=2024-12-10 reference=2026-12-10`, exit **0** (every dated source in threshold; the 10-row Sources table plus the threshold statement).
- CHECK (oracle, measured this run, scratch copy outside the repo):
  `e236f2a` rule -> 2 failed, 3 passed; `fbbe4f2` rule -> 2 failed,
  3 passed; `a1581f2` rule -> 5 passed.
- CHECK (suite, this run's base): `python3 -m pytest -q` -> 4203 passed,
  4 skipped, 206 xfailed in 76.59s.
- CHECK (diff): `git status --porcelain` lists only the new study file
  (the pre-existing `opencode.json` modification, quoted in Finding 6d,
  is not this row's).