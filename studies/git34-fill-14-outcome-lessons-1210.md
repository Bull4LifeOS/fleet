# SL-GOAL study: fill-14 outcome lessons (git34 replacement, cycle 41) — what the wave outcomes measure

Study date: 2026-12-11
Seat: git34 · Row: t_26121020474489ff46 · Slug: `git34-fill-14-outcome-lessons-1210`
Board goal title and rules quoted from the row's own brief (C13): the goal is a dated-source
study to a ranked recipe on a NEW file; prior work stays untouched; the file goes in
`studies/` (root); `docs/` is not edited.

FILES: studies/git34-fill-14-outcome-lessons-1210.md (new, this file only)

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one dated-source study answering (a) which lessons the fill-14 wave outcomes teach —
  what landed, in what shape, under which residual grounds — measured on the fleet's own
  landed corpus, (b) dated sources (>=3 in-threshold), (c) a ranked recipe with a measurable
  check, and (d) a check line. Done-when: file exists on the branch with
  `READY <branch> <sha>`, >=3 dated in-threshold sources, a ranked recipe with a named
  winner, and the brief CHECK passing.
- BEST: reuse-after-measurement. The fleet already holds the lander census
  (`tests/test_lander_census.py`), the study freshness checker
  (`tools/study_freshness_check.py`), the files-disjoint parser
  (`superleader/files_disjoint.py`), the fill-9 recovery case and the cycle-41 landing
  studies. No landed study has measured one whole fill wave's outcomes (landing shape,
  freshness, proof shape, seat/topic repetition) against the labelled waves before it.
  Only that gap is researched; no module is built on this row.
- DATA: measured this run at this worktree's HEAD (`2804a73`) on 2026-12-11. Wave
  identification: the literal label `fill-14` has zero hits in the landed corpus (grep over
  `studies/`, `tests/`, `docs/`), so the wave is identified by this row's own creation
  minute (row `t_2612102047...`, plus the 2048 spillover minute): 22 landed SL-GOAL study
  commits, 22 of 22 single-file `studies/` landings, 21 of 22 freshness-clean at the study
  date, 4 of 22 with a row-specific `CHECK exit=0`, 17 of 22 carrying only a generic
  `NNNN passed` line, 16 of 22 seats landing an earlier study in a prior wave. Live lander
  census this run over 147 burst refs: files-outside-FILES 5, leak-email 14, leak-home/user
  1, empty-diff 0, other-send-back 0, no-send-back-evidence 127 (86.4% ceiling). Baseline
  suite before this file: 4204 passed, 4 skipped, 206 xfailed in 173.70s.
- PLAN: (1) read prior landed work (named below); (2) re-run the census live and record
  output; (3) measure the 2047/2048 wave and the labelled fill-9 (1438) and fill-12 (1450)
  waves from `git log` at HEAD — files per landing, freshness per file, proof shape, seat
  and slug repetition; (4) score >=5 options on measured residual grounds; name the winner
  with a first executable step; (5) checker re-runs the brief CHECK, the freshness check
  and the full suite; hold each done-when line against the file.
- DONE-10/10: file exists and is non-empty; brief CHECK
  `test -s studies/git34-fill-14-outcome-lessons-1210.md && grep -c "202"
  studies/git34-fill-14-outcome-lessons-1210.md` exits 0; >=3 dated sources, all inside
  their age threshold (`python3 tools/study_freshness_check.py
  studies/git34-fill-14-outcome-lessons-1210.md` exits 0); ranked recipe with >=3 scored
  options, a named winner, a measurable check and a first executable step; prior-work-read
  list present with file:line evidence; every derived number recomputed this run; only this
  file changed; full suite green.

## Question

What do the fill-14 wave outcomes teach, measured on the fleet's own landed corpus — how
did the wave land (file shape, freshness, proof shape, seat and topic repetition), which
residual grounds still fire after the FILES-shape fix, and which single builder-executable
change removes the most remaining lander rounds and stale-source failures per seat-hour,
without weakening any lander check?

## Prior work read (fleet first; named, read or re-run this run)

1. Builders landing lessons (seat git49, row t_2612102048073cefad): commit 5f8bda6,
   2026-12-10, `studies/git49-builders-landing-lessons-1210.md`. Live census over 166 refs
   (G1 files-outside-FILES 16, leak-email 14), studies-family 9 of 11 sent back for
   files-outside-FILES, winner = pre-READY bundle. This file re-runs that census and
   measures the wave that study's own row landed in.
2. Landing recovery recipe (seat git41, row t_261210204756612198): commit 1f6d05e,
   2026-12-10, `studies/git41-landing-recovery-recipe-1210.md` — the FIX-round recovery
   pattern this wave's outcomes are compared against.
3. Fill-9 FIX-to-land recovery case (seat git41, row t_26121014385933fe31): commit b44a490,
   2026-12-10, `tests/test_fill9_landing_recovery_1210.py:1-59` — the labelled fill-9 wave
   (1438 minute) where the study landed as a `tests/` file, not a `studies/` file.
4. Fill-12 studies (seats git27/git13, row minute 1450): `studies/xfailed-signal-1210.md:4`
   and `studies/landing-merge-conflicts-1210.md:4` both carry the "SL-GOAL fill-12" label —
   the labelled-wave precedent for naming a wave by its allocation minute.
5. Lander census tool: `tests/test_lander_census.py` (commit 61e5190, 2026-12-10),
   `classify` at :241-265, `census` at :268-281, `render` at :296-310 — re-executed live
   this run, not quoted.
6. Study freshness checker: `tools/study_freshness_check.py` (commit 1a4a4c6, 2026-12-10),
   reference-date rule at :80-103 (the file's `Study date:` line, else the run date),
   staleness rule at :73-77 (tool/model/API >60 days stale; method >2 years stale).
7. Files-disjoint parser: `superleader/files_disjoint.py` (commit 34de7b2, 2026-12-08) —
   `files_of` behaviour re-measured live this run (see Board evidence).
8. Lander first-try rate study (seat git48): commit 29687f4, 2026-12-10,
   `studies/git48-lander-first-try-rate-1210.md` — the no-evidence ceiling discipline this
   file keeps (a ceiling is an upper bound, never a measured first-try rate).
9. Lander round economics (seat git11): commit aeebbb8, 2026-12-10,
   `studies/lander-round-economics-1210.md` — the round-marker measurement lineage.
10. Tallest stale-file example in this wave: `studies/git14-files-restriction-compliance-1210.md`
    (commit 2836db5, 2026-12-10) — the sole freshness failure of the 2047/2048 wave.
11. Memory playbook (EXISTING lookup): `skills/superleader/references/memory-playbook.md:34`
    ("Do not redo refuted work") and `superleader/ledger.py:116` (`do_not_repeat`) — the
    lookup this row ran first; no landed study measures a whole wave's outcomes, so the
    gap is real and only the gap is researched.

## Board evidence (measured this run, 2026-12-11; git-derived proxies, nothing invented)

This clone carries no board database, so wave outcomes are measured from the landed
history at HEAD (`2804a73`): a commit subject naming an SL-GOAL study row is a landed
outcome; unlanded or blocked rows at census time are invisible here and are not counted
as failures (see Finding 7). Row creation minutes are read from the row ids in subjects.

### Waves compared (landed SL-GOAL study commits at HEAD, by row minute)

| Wave (row minute) | Study commits | Landed as `studies/` file | Landed as `tests/` file |
|---|---:|---:|---:|
| 1130 (first allocation minute) | 11 | 11 | 0 |
| 1438 (labelled fill-9) | 8 | 2 | 6 |
| 1450 (labelled fill-12) | 12 | 8 | 4 |
| 2047 + 2048 (this wave, "fill-14") | 22 | 22 | 0 |
| 2119 + 2120 (next allocation chunk) | 13 | 13 | 0 |

- Every landed study commit in every wave changes exactly one file (95 of 95 study commits
  at HEAD are single-file). What changed across waves is *which directory* the single file
  lands in.
- The 2047/2048 wave is the first labelled-by-minute wave with 100% `studies/` landings;
  fill-9 landed 2 of 8 studies as `studies/` files and 6 as `tests/` READY-PATCH files.

### This wave (2047/2048, n=22), measured per landed file this run

| Measure | Count |
|---|---:|
| Single `studies/` file per landing | 22/22 (100%) |
| Carries a `Study date:` line the freshness checker recognises | 17/22 |
| Has a `## Sources` heading, a ranked recipe, a named winner | 22/22 |
| Passes `tools/study_freshness_check.py` at the study date | 21/22 (95.5%) |
| Carries a row-specific `CHECK exit=0` line | 4/22 (18.2%) |
| Carries a generic `NNNN passed` suite line | 17/22 (77.3%) |
| Seat had already landed an SL-GOAL study in an earlier wave | 16/22 (72.7%) |
| Slug stem repeats an earlier wave's stem | 0/22 |

- The sole freshness failure is `studies/git14-files-restriction-compliance-1210.md`:
  an API source dated 61 days before the reference date and a method source dated 1 day
  beyond the two-year boundary (731 days). The next chunk (2119) repeats the same pair of
  misses in `studies/git28-exam-runner-operations-1210b.md` (61 days; 731 days).
- Boundary arithmetic, recomputed: a tool/model/API source is fresh iff its age is <=60
  days (a source 60 days old passes, 61 fails); a method source is fresh iff it is dated
  on or after the date exactly two years before the reference. A source booked at the
  threshold is stale the next day.
- The successor chunk (2119/2120) lands all 13 studies as `studies/` files but every slug
  carries the `-1210b` suffix — the allocation-collision workaround, not a fresh stem.

### Live lander census over this clone's burst refs (re-run this run)

```
burst branches examined: 147
files-outside-FILES: 5
empty-diff: 0
leak-home/user: 1
leak-email: 14
other-send-back: 0
no-send-back-evidence: 127
total classified: 147
```

- Named send-backs: 20/147 = 13.6%. No-evidence ceiling: 127/147 = 86.4%.
- git49's run (166 refs, 2026-12-10) measured named 35/166 = 21.1% with
  files-outside-FILES the top ground at 16. This run's ranking is leak-email (14) >
  files-outside-FILES (5) > leak-home/user (1). Ref sets differ between clones, so the
  ranking comparison is directional; the wave table above is the level-clean evidence.

### Root causes re-measured live at this HEAD

| Input | `files_of` |
|---|---|
| `## FILES` + `- studies/git34-fill-14-outcome-lessons-1210.md (create)` (this row) | `['studies/git34-fill-14-outcome-lessons-1210.md']` |
| `## FILES` + seat-prefixed entry (`- git34: studies/...`) | `['git34']` |
| CHANGE ONLY line only, no FILES heading | `[]` |

## Findings

1. **The brief-shape fix worked, and the wave table proves it at landing level.**
   files-outside-FILES was the top ground in the landed census for five study generations
   (git49, Finding 1). The waves before this one landed their studies partly as `tests/`
   READY-PATCH files (fill-9: 6 of 8; fill-12: 4 of 12) — the workaround shape. This wave
   lands 22 of 22 as the single `studies/` file its brief named, because the current
   template carries an operative plain-path FILES entry, which `files_of` reads correctly
   (measured above). Lesson: landing shape follows brief shape; exhortation did not do
   what the template change did.

2. **Fixing the top ground rotates the ranking; it does not end send-backs.** This run's
   census names leak-email the top ground (14 of 20 named), all of it in added lines of
   code-family branches. The landed added-lines scanner catches exactly this shape before
   READY; what is missing on builder rows is running it in the pre-READY bundle, not a
   new scanner.

3. **The residual wave defect is now the freshness cliff-edge, missed by one day.**
   21 of 22 wave files pass the freshness checker; the one failure misses both thresholds
   by a single day (61 days against a 60-day limit; 731 days against a two-year limit),
   and the next chunk repeats the identical pair. Sources booked at exactly the threshold
   are stale tomorrow. Lesson: treat the threshold as a cliff with a safety margin —
   book tool/model/API sources at most 53 days old and method sources at least 7 days
   inside the two-year boundary at READY time, so a one-day landing delay cannot flip
   the verdict.

4. **Date-line format is part of the deliverable.** Only 17 of 22 wave files carry a
   `Study date:` line in the exact form the checker recognises
   (`tools/study_freshness_check.py:18-20`); the rest fall back to the run date at check
   time (`:103`), so their freshness verdict drifts with the calendar instead of being
   pinned to the study date. The first allocation minute (1130) shows the failure at
   scale: 1 of 11 files carries the recognised line and 0 of 11 pass at this study date.
   Lesson: the exact `Study date: YYYY-MM-DD` line is a landing requirement, not a header
   decoration.

5. **Proof shape lags landing shape.** The wave fixed *where* files land but not *how
   rows prove themselves*: 17 of 22 files carry a generic `NNNN passed` suite line and
   only 4 of 22 carry a row-specific `CHECK exit=0 <command>`. A suite line proves the
   suite was green sometime; it does not prove this row's recipe measurements were run.
   (Recent checker releases separate usage/internal tool errors from test failures by
   exit code — a row-specific check line should name its command and its exit status,
   not a bare pass count.)

6. **Refresh allocation repeats seats; only the slug check prevents collisions.** 16 of
   22 seats in this wave had already landed a study in an earlier wave, with zero slug
   stems repeated — and the next chunk still needed `-1210b` suffixes on all 13 slugs.
   A wave filled by seat-topic refresh works when the (seat, topic) pair is checked
   against `do_not_repeat` before allocation; suffixing after the fact is the symptom
   of skipping that check.

7. **Honest negatives.** (a) The `fill-14` label itself appears nowhere in the landed
   corpus; the wave is identified by this row's creation minute, stated openly rather
   than dressed as a board fact. (b) Denominators are landed commits: rows still open,
   blocked, or lost at census time do not appear in `git log`, so wave "rates" here are
   landing-shape rates, not first-try rates. (c) Census ref sets differ between clones
   (147 here, 166 in git49's run), so census levels are not comparable — rankings are.
   (d) The no-evidence bucket (127/147) is a ceiling on any first-try rate, never a
   measurement of it, per the landed census's own definition.

## Sources

Reference date for age classes: the study date above. Thresholds: tool/model/API sources
within 60 days of the reference date; method sources within two years; a source exactly at
the threshold is fresh. Every in-repo row below was read or re-executed live on the study
date; external rows were fetched live on the study date and are dated by their own release
or publication date.

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | pytest 9.2.0 changelog | 2026-10-27 | docs.pytest.org/en/stable/changelog.html (pytest 9.2.0, 2026-10-27) | tool (60d) | Exit-code taxonomy: plugin/import failures now exit as usage/internal errors, not a raw test-failure traceback — the model for a row-specific CHECK line that names its command and exit status |
| 2 | Predeployment evaluation summary, Claude Mythos 5.2 | 2026-11-09 | metr.org/blog/2026-11-09-claude-mythos-5-2/ | model (60d) | Independent evaluation completed before deployment — the external shape of this fleet's reader/checker split: the verdict comes from a checker that did not write the row |
| 3 | Ruff 0.17.7 release | 2026-12-10 | github.com/astral-sh/ruff releases, tag 0.17.7, published 2026-12-10 | tool (60d) | The fast-static-check class of pre-READY bundle step: cheap, read-only, run before READY (cited as a class only; this repo stays standard-library only) |
| 4 | Lander census, live rerun this run | 2026-12-11 | `tests/test_lander_census.py` (commit 61e5190), `classify` :241-265, `census` :268-281 | tool (60d) | Ground counts over 147 burst refs re-executed this run (Finding 2) |
| 5 | Study freshness checker | 2026-12-10 | `tools/study_freshness_check.py` (commit 1a4a4c6), staleness :73-77, reference :80-103 | tool (60d) | The age thresholds and the `Study date:` recognition rule behind Findings 3-4 |
| 6 | Files-disjoint parser | 2026-12-08 | `superleader/files_disjoint.py` (commit 34de7b2) | tool (60d) | `files_of` behaviour on the three brief shapes, re-measured live (Finding 1) |
| 7 | Builders landing lessons study (git49) | 2026-12-10 | `studies/git49-builders-landing-lessons-1210.md` (commit 5f8bda6) | method (2y) | Prior census over 166 refs and the pre-READY bundle this wave's recipe extends |
| 8 | Fill-9 FIX-to-land recovery case | 2026-12-10 | `tests/test_fill9_landing_recovery_1210.py` (commit b44a490) :1-59 | method (2y) | The labelled fill-9 wave's `tests/` landing shape (Finding 1) |
| 9 | Landing recovery recipe (git41) | 2026-12-10 | `studies/git41-landing-recovery-recipe-1210.md` (commit 1f6d05e) | method (2y) | The recovery pattern the wave comparison is made against |
| 10 | Files restriction compliance study (git14) | 2026-12-10 | `studies/git14-files-restriction-compliance-1210.md` (commit 2836db5) | method (2y) | The wave's sole freshness failure: the 61-day and 731-day cliff-edge (Finding 3) |

## Foundational methods (proven, any age; not counted in the dated tally above)

- Exact-once classification: a census counts each branch in exactly one ground, and its
  no-evidence bucket is an upper bound on any rate, never a measurement — the landed
  census's own definition (`tests/test_lander_census.py:241-265`), kept in Finding 7.
- Threshold arithmetic: an age limit of 60 days admits ages 0..60 inclusive; a two-year
  limit admits dates on or after the same calendar date two years ago. Both are pure
  date subtraction, recomputed in Board evidence; a margin rule (book at most 53 days,
  at least 7 days inside) is the engineering form of the same arithmetic.
- Reuse-before-build: a refuted or already-landed approach is looked up before new code
  (`superleader/ledger.py:116`, `do_not_repeat`). Applied here: the recipe reuses the
  landed census, parser, freshness checker and scanner; it builds nothing on this row.

## Ranked recipe

### Criteria (stated before scoring; weights sum to 1)

| Criterion | Weight | What 5 means |
|---|---|---|
| C1 Residual rounds prevented (measured) | 0.30 | Catches the grounds that still fire: leak-email 14 of 20 named, the freshness cliff, weak proof |
| C2 False-block safety | 0.20 | A valid push is never blocked; read-only checks only |
| C3 Build cost (reuse in tree) | 0.20 | Reuses landed modules and tests; no new subsystem |
| C4 Red-green testability | 0.15 | Fails red today on a measured case, passes green after |
| C5 Wave coverage | 0.15 | Works for every fill wave, not one family's rows |

### Options scored

| Option | C1 (0.30) | C2 (0.20) | C3 (0.20) | C4 (0.15) | C5 (0.15) | Weighted |
|---|---|---|---|---|---|---|
| A. Pre-READY bundle v2 on every row: `files_of(brief) == diff paths` + freshness checker exit 0 with a 7-day margin + landed added-lines scan clean + row-specific `CHECK exit=0 <command>` posted | 5 | 5 | 5 | 5 | 4 | 4.85 |
| B. Routing-time gate: brief lint requires a plain-path FILES entry, the exact `Study date:` line, and sources booked inside the margin, before assignment | 4 | 4 | 3 | 5 | 2 | 3.65 |
| C. Wave-allocation ledger check: `(seat, topic)` looked up in `do_not_repeat` and the slug index before a wave is filled | 3 | 5 | 4 | 3 | 3 | 3.60 |
| D. Generic suite line only (status-quo proof) | 1 | 5 | 5 | 2 | 1 | 2.75 |
| E. REJECTED: land the study as a `tests/` READY-PATCH to dodge the FILES check (the fill-9 workaround) | 1 | 2 | 3 | 2 | 1 | 1.75 |

Score rationale, tied to the findings: A wins C1 because it is the only option covering
all three residual defects together — leak-email (Finding 2), the freshness cliff
(Finding 3) and weak proof (Finding 5) — using only landed pieces. B scores lower on
coverage (it cannot run the leak scan or the proof at routing time) and needs a code
change, but it is the right enforcement point once A is habitual, so the sequence is
A now, B next. C prevents the next wave's allocation collisions (Finding 6) but prevents
no lander round on the current row. D is the measured status quo (17 of 22 rows) and
prevents nothing. E is rejected: it converts a lander round into a lead apply-round and
leaves the named file unlanded — the exact shape the do-not-repeat ledger exists to stop.

### Winner

**Option A — the pre-READY bundle v2 — as the builder-executable change for the next
wave, sequenced with B at routing time and C at allocation time.** Concretely, before any
SEEN or READY note, the builder (or the bot) runs four read-only checks and pastes their
output: (1) `files_of(brief)` equals the paths in `git diff --name-only origin/main...HEAD`;
(2) `python3 tools/study_freshness_check.py <this file>` exits 0 and every tool/model/API
source is at most 53 days old at the study date (7 days inside the cliff); (3) the
landed added-lines scan is clean; (4) the row's own CHECK command is posted as
`CHECK exit=0 <command>`. Red on any one means the row is not READY; the fix is to the
brief, the sources, or the branch — never to the check.

### Measurable check (re-runnable on any row; this row's own output below)

```
files_of(brief) == changed_paths && freshness_exit0_with_margin && leak_scan_clean && row_specific_CHECK_exit0
```

- Red demos on measured cases: the seat-prefixed brief gives `files_of -> ['git34']`
  (cannot equal a one-file diff); `studies/git14-files-restriction-compliance-1210.md`
  fails freshness at ages 61d/731d; 18 of 22 wave files lack a row-specific CHECK line.
- Green on this row: `files_of` returns
  `['studies/git34-fill-14-outcome-lessons-1210.md']`, the branch changes exactly that
  path, the freshness checker exits 0 with the newest-margin sources above, and the
  check line below carries the row-specific commands (check section).
- Outcome measure for the next wave census: named send-back rate below this run's
  13.6% with leak-email no longer the top ground, freshness failures 0 of N at +7 days
  after READY, and row-specific CHECK lines on 22 of 22 files. Compare rankings across
  ref sets, per Finding 7.

### First executable step (follow-up builder row, Option B)

- File: `tests/test_wave_pre_ready_bundle.py` (new) — red first: a seat-prefixed FILES
  brief, a source booked 61 days before the study date, and a missing `Study date:` line
  each fail the bundle, while this row's shape passes; then extend
  `superleader/brief_lint.py` with the margin and date-line rules until the tests go
  green.
- Check: `python3 -m pytest -q tests/test_wave_pre_ready_bundle.py` must fail before
  the rule and pass after; then `python3 -m pytest -q` for the full suite. Option A
  needs no code: it is the four-line bundle above wired into the landing checklist.

## Row note (handoff)

- Branch: `burst/t_26121020474489ff46`. At push, post `SEEN:` with this row's CHECK
  outputs, then `READY burst/t_26121020474489ff46 <pushed tip sha>` (the land gate's
  required order and sha match).
- Prior work reused: git49 census and bundle, git41 recovery recipe, fill-9 recovery
  case, fill-12 label precedent, lander census tool (re-run live), freshness checker,
  files-disjoint parser, `do_not_repeat` lookup. Gap measured: one whole wave's landing
  shape, freshness, proof shape and seat/topic repetition against the labelled waves
  before it. Nothing was built; no module was edited.
- First executable step for the follow-up row: `tests/test_wave_pre_ready_bundle.py`
  red, then the routing-time margin/date-line rules in `brief_lint.py`, then the
  pre-READY bundle in the landing checklist; re-run the census to measure the outcome.
- Only file changed on this branch: `studies/git34-fill-14-outcome-lessons-1210.md`.

## FILES

studies/git34-fill-14-outcome-lessons-1210.md (new, this file only)

## Check line

CHECK (brief): `test -s studies/git34-fill-14-outcome-lessons-1210.md && grep -c "202"
studies/git34-fill-14-outcome-lessons-1210.md`
CHECK (freshness): `python3 tools/study_freshness_check.py
studies/git34-fill-14-outcome-lessons-1210.md` (must exit 0; every dated source inside
its age threshold, with the 7-day margin of Finding 3)
CHECK (recipe, this row's own run): `files_of(brief)` =
`['studies/git34-fill-14-outcome-lessons-1210.md']`; `git diff --name-only
origin/main...HEAD` lists exactly that path; `git diff --stat origin/main...HEAD`
non-empty; freshness checker exit 0. Baseline suite before this file: 4204 passed, 4
skipped, 206 xfailed; this row changes no code, so the full suite must stay green.
READY burst/t_26121020474489ff46 <pushed tip sha>
