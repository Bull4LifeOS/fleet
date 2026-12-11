# SL-GOAL study: round-3 outcome lessons update (git21 replacement, cycle 43)

Study date: 2026-12-10
Seat: git21 · Row: t_261210211917e8f7f8 · Slug: `git21-round3-lessons-update-1210b`
Board goal quoted from this row's own brief (C13): a dated-source study to a ranked
recipe on a NEW file; prior work stays untouched; the file goes in `studies/` (root);
`docs/` is not edited.

FILES: studies/git21-round3-lessons-update-1210b.md (new, this file only)

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: (a) the question — a round-3 outcome lessons update: what do the round-3
  lessons measured by git21's original study (`studies/builder-landing-lessons-1210.md`,
  commit bf36bc2, 2026-12-10) look like re-measured at this clone's HEAD
  (2804a73, 2026-12-10T20:27:30-05:00), after the cycle-41 (git49) and cycle-43
  C12-wave (git20) extensions — which lesson still holds, which ground now leads,
  and what the re-ranked builder-executable recipe is; (b) dated sources, >=3
  in-threshold; (c) a ranked recipe with a measurable check; (d) a check line.
  Done-when: file exists on the branch, >=3 dated in-threshold sources, ranked
  recipe with a named winner, brief CHECK passing, full suite green.
- BEST: reuse-after-measurement. Read the three predecessor studies in this
  checkout, re-run their instruments live (lander census, FIX-marker tally,
  `files_of`/`brief_lint` probes, pin-coverage grep), and research only the
  gap: no study has re-run the census after git49 or checked whether git49's
  "studies-family send-backs go to 0 on new-template rows" prediction is
  testable in a clone whose ref set has almost no studies branches. External
  anchors are fetched and verified this run (web search itself was cancelled;
  direct arXiv fetches succeeded), not re-cited from memory.
- DATA: measured this run, 2026-12-10, at HEAD 2804a73. Census re-run twice,
  byte-identical: 148 examined, files-outside-FILES 5, empty-diff 0,
  leak-home/user 1, leak-email 14, other 0, no-send-back-evidence 128 (named
  20/148 = 13.5%; ceiling 86.5%). FIX-marker population: 41 test files citing
  `burst_lander`, max-round (exact phrase) 22/7/11 plus 1 file citing round 4;
  generic `NNNN passed` in 29/41 (70.7%), row-specific `CHECK exit=0` in 2/41
  (4.9%) — identical proof shape to git49. Parser at HEAD: plain-path FILES ->
  `['studies/git21-round3-lessons-update-1210b.md']`; seat-prefixed FILES ->
  `['git21']` (still live); no FILES heading -> `[]` and `brief_lint` reports
  `missing: FILES`. Pin coverage: all 7 exam-case markers (C6, C12, C13, C14,
  S03, S07, RESTART-MIDTURN) have a pinning test file in `tests/`. S07 + C12 pin
  tests re-run this run: 10 passed. Follow-up debt still open: neither
  `tests/test_brief_files_shape.py` (git49's first step) nor
  `tests/test_reference_conflict_gate.py` (git20's) exists, and
  `docs/howto/landing.md` has 0 `merge-tree` mentions (all measured this run).
- PLAN: (1) read predecessors named below; (2) re-run every instrument live and
  record output; (3) cross-tab census by family; (4) verify >=3 external dated
  sources by direct fetch; (5) score >=4 options on stated criteria, name the
  winner and its first executable step; (6) checker re-runs the brief CHECK,
  the freshness check and the full suite; hold each done-when line against
  this file.
- DONE-10/10: file exists and is non-empty; brief CHECK
  `test -s studies/git21-round3-lessons-update-1210b.md && grep -c "202"
  studies/git21-round3-lessons-update-1210b.md` exits 0 with its count pasted
  in the check section; freshness check exits 0 with >=3 (target >=10) dated
  in-threshold sources; ranked recipe with >=3 scored options, a named winner
  and a measurable check; STUDY note present (this section); every derived
  number recomputed this run; only this file changed on the branch (the
  pre-existing `opencode.json` modification predates this row and is not
  committed); full suite green with its count recorded.

## Question

Round-3 lessons, updated: git21's original round-3 study landed two lessons —
"pin, don't patch" when the rule is already on main, and "the top send-back
ground is a parser false positive (seat-prefixed FILES), not a builder defect".
Git49 (cycle 41) re-measured the census and made the pre-READY bundle its
winner; git20 (cycle 43) added the clause-coverage oracle for the pin/reword
arm. As of this run: which of those lessons still hold on live measurement,
which ground now leads the census, is git49's new-template prediction
confirmable from this clone, and how does the recipe re-rank?

## Prior work read (named; read in this checkout this run)

1. Own round-3 study (seat git21, row t_261210162534c07b63): commit bf36bc2,
   2026-12-10, `studies/builder-landing-lessons-1210.md`. 2 rounds to land, one
   false-positive ground (seat-prefixed FILES parsed to `['git21']`), census
   172 examined / 41 named / outside-FILES 20 (48.8% of named), winner
   "pin, don't patch". The study this file updates.
2. Cycle-41 update (seat git49, row t_2612102048073cefad): commit 5f8bda6,
   2026-12-10, `studies/git49-builders-landing-lessons-1210.md`. Live census
   166 examined / 35 named (21.1%), G1 16 (45.7%), leak-email 14 (40.0%);
   studies family 9 of 11 branches sent back, all G1; winner = pre-READY
   bundle (Option B), sequenced with the routing-time FILES-shape gate (A);
   prediction: studies-family send-backs go to 0 on new-template rows.
3. Cycle-43 C12 update (seat git20, row t_261210211916e8e10a): commit 71cf47f,
   2026-12-10, `studies/git20-builders-lessons-c12-1210b.md`. Clause-coverage
   oracle decides pin-vs-reword (2F/3P on both earlier C12 landings, 5P on
   HEAD); pin coverage moved 4/7 -> 7/7; its merge-tree gate follow-up still
   absent (re-measured this run, below).
4. Lander census tool: `tests/test_lander_census.py` (commit 61e5190,
   2026-12-10), classifiers at :241-281, exact-once rule at :241-265. Re-run
   live this run (twice, byte-identical).
5. Files-disjoint parser: `superleader/files_disjoint.py` (commit 34de7b2,
   2026-12-08), `files_of` and `_clean_entry`. Probed live this run.
6. Brief lint: `superleader/brief_lint.py` (commit 298aad1, 2026-12-08).
   Probed live this run: catches the no-heading shape, not the seat prefix.
7. Added-lines secret scanner: `tests/test_added_lines_secret_scanning.py`
   (commit 20a1ef4, 2026-12-10) — the landed pre-READY leak catch.
8. Land gate: `superleader/land_gate.py` (commit 2bc5454, 2026-12-09) —
   newest READY decides; a FIX after READY holds (K05).
9. Study freshness spec: `tools/study_freshness_check.py` (commit 1a4a4c6,
   2026-12-10) — tool/model/API within 60 days stale beyond; method within
   2 years; `Study date:` is the reference, not a source.
10. Exam-case failure classes: `evals/cases/README.md` (12 classes) — the
    classification this update's findings map to (class 2 reuse, class 4/12
    evidence-of-done, class 11 invented rule).

## Board evidence (measured this run, 2026-12-10; git-derived proxies, nothing invented)

This clone carries no board database (`.superleader/` is gitignored). Every
tally is recomputed this run from git refs and the tree at HEAD 2804a73.

### Live census over this clone's 148 burst rows (re-run of `tests/test_lander_census.py`)

| Ground | This run | git49 live run (166 examined) | Embedded census (172 examined) |
|---|---:|---:|---:|
| files-outside-FILES (G1) | 5 (25.0% of named) | 16 (45.7%) | 20 (48.8%) |
| leak-email (G2) | 14 (70.0%) | 14 (40.0%) | 14 (34.1%) |
| leak-home/user (G4) | 1 (5.0%) | 1 (2.9%) | 1 (2.4%) |
| empty-diff (G3) | 0 | 4 | 4 |
| other (G5) | 0 | 0 | 2 |
| no-send-back-evidence | 128 | 131 | 131 |
| **examined / named rate** | **148 / 13.5%** | **166 / 21.1%** | **172 / 23.8%** |

- Two consecutive census runs are byte-identical (diff empty, measured).
- The leak-email count is **14 in all three runs** — the same persistent set of
  branches. The G1 count is the one that moves (20 -> 16 -> 5), and it moves
  with which studies-family refs the clone carries: git49's clone held 11
  studies branches (9 sent back, all G1); this clone holds exactly **1**
  studies-touching burst ref (measured: refs whose merge-base diff touches
  `studies/`), and it carries no named send-back. Rankings are comparable
  across ref sets; levels are not (git49's own caveat, Finding 7 there).
- Family cross-tab this run (top-level diff paths): superleader+tests 81
  branches carrying leak-email 12; docs 20 branches carrying G1 2 + leak-email
  1; examples+tests 9 carrying leak-email 1; tests-only 4 carrying G1 1;
  no-path branches 14 carrying G1 2; one GATES.md+superleader+tests branch
  carrying leak-home/user 1. Named total 20 = 12+2+1+1+1+2+1 (recomputed).

### FIX-marker population over tests/ (method stated; re-measured)

41 test files cite `burst_lander` at HEAD — the same count git49 measured.
Max round by the exact phrase `burst_lander ... round N`: round 1 in 22 files,
round 2 in 7, round 3 in 11, round 4 in 1 (the taxonomy file itself; git49
reported 23/7/11, consistent with capping or an earlier extraction — the
one-file difference is stated, not smoothed over). Proof shape is unchanged
from git49: generic `NNNN passed` line in 29/41 (70.7%), row-specific
`CHECK exit=0` in 2/41 (4.9%).

### Parser root causes, probed live at HEAD

| Brief shape | `files_of` | `brief_lint.lint` |
|---|---|---|
| `## FILES` + plain path (this row) | `['studies/git21-round3-lessons-update-1210b.md']` | no FILES complaint |
| `## FILES` + `- git21: studies/x.md` (seat-prefixed) | `['git21']` | no FILES complaint (not caught) |
| no FILES heading, CHANGE ONLY only | `[]` | `missing: FILES` (caught at routing) |

Sub-cause (i) of G1 (no-heading briefs) is caught by the landed lint and the
current template carries an operative FILES entry. Sub-cause (ii)
(seat-prefix) is **still live in the parser at HEAD** and still not caught by
the lint — git21's round-3 false positive can still be produced today.

### Pin coverage and follow-up debt

- All 7 exam-case markers are pinned by a test file at HEAD: C6
  (`tests/audit/test_verification_landing_c06.py`), C12
  (`tests/test_exam_c12_free_model_price.py`), C13
  (`tests/audit/test_memory_playbook_c13.py`), C14
  (`tests/test_exam_c14_held_breakthroughs.py`), S03
  (`tests/audit/test_delegation_briefs_s03.py`), S07
  (`tests/audit/test_self_improvement_retro_s07.py`), RESTART-MIDTURN
  (`tests/test_exam_restart_midturn_loop.py`) — measured by grep this run.
  The S07 and C12 pin files re-run green this run (10 passed).
- Still absent (measured): `tests/test_brief_files_shape.py`,
  `tests/test_reference_conflict_gate.py`; `docs/howto/landing.md` contains
  0 `merge-tree` mentions. Both predecessors' first executable steps remain
  open debt.
- Landed studies corpus at HEAD: 75 files in `studies/`, 75 add-commits —
  the studies family lands on main; its send-back history is simply not
  visible in this clone's ref set (above).

## Findings

1. **Lesson 1 (pin, don't patch) is confirmed and complete.** Pin coverage
   moved from the original study's era (marker lifecycle measured 4/7) to
   7/7 at HEAD, with git20's clause-coverage oracle now deciding the arm by
   measurement instead of habit. The round-3 winner stands; it is no longer
   a preference, it is the landed state.
2. **Lesson 2 (G1 false positive) is half-fixed.** The no-heading sub-cause
   is caught at routing by the landed brief lint; the seat-prefix sub-cause
   is still live in `files_of` at HEAD (probed: `['git21']`) and the lint
   does not flag it. One parser behaviour separates a clean round-1 landing
   from a paid FIX round, exactly as in the original round-3 row.
3. **The census ranking flipped in this clone, and the flip is honestly
   ambiguous.** Leak-email leads named send-backs (14/20, 70.0%) with G1 at
   5/20 (25.0%), reversing git49's order. But the leak-email count is 14 in
   all three census generations while G1 tracks ref-set composition (this
   clone carries 1 studies-touching ref vs git49's 11 studies branches), so
   the flip is at least partly a sample-composition artefact. What is NOT
   ambiguous: 12 of the 14 leak-email branches are superleader+tests, and the
   landed added-lines scanner catches exactly that shape pre-READY.
4. **Git49's prediction is not testable from this clone.** "Studies-family
   send-backs go to 0 on new-template rows" cannot be confirmed or refuted
   here: the clone holds 1 studies-touching burst ref, not a population.
   The measurable surrogate available is the parser probe (this row's brief
   shape parses to the one path the branch changes) plus the landed corpus
   (75 studies files on main). The prediction stays open until a census runs
   over a ref set that actually contains the new-template studies branches.
5. **Proof shape did not move.** 29/41 FIX-citing files still carry only the
   generic suite line and 2/41 a row-specific `CHECK exit=0` — identical to
   git49. This is eval class 4/12 territory (done claimed on weak evidence):
   the land gate still does not read SEEN content, so the weak line remains
   well-formed and nothing forces the stronger one.
6. **Both follow-up debts are still open.** Git49's FILES-shape test and
   git20's merge-tree gate test do not exist; the landing doc has no
   merge-tree mention. Each cycle's study re-recommends steps that no row
   has built — the loop-with-no-metric failure (H08) at study level: the
   metric exists (census named rate), the building does not.
7. **Honest negatives.** (a) Ref sets differ across all three census runs
   (172/166/148 examined); compare rankings, not levels. (b) The
   no-evidence bucket (128/148 = 86.5%) is a ceiling on the first-try rate,
   never a measurement of it. (c) Web search was cancelled in this session;
   the external sources below were fetched and verified directly by URL this
   run. (d) Round counts for rows whose bodies quote no round are not
   claimed.

## Sources

Age classes: tool sources must be dated within 60 days of the study date;
method sources within 2 years. In-repo tool rows are commit-dated artifacts
read or re-executed live this run; external method rows were fetched by URL
and verified this run (title, submission date and headline numbers checked
against the abstract). No author names are reproduced.

| # | Source | Date | Identifier | Age class |
|---|---|---|---|---|
| 1 | tool: lander census, re-run live twice this run (148 examined) | 2026-12-10 | this repo, `tests/test_lander_census.py` (commit 61e5190) | tool, within 60 d |
| 2 | tool: files-disjoint parser, probed live this run | 2026-12-08 | this repo, `superleader/files_disjoint.py` (commit 34de7b2) | tool, within 60 d |
| 3 | tool: brief lint (four-part gate), probed live this run | 2026-12-08 | this repo, `superleader/brief_lint.py` (commit 298aad1) | tool, within 60 d |
| 4 | tool: added-lines secret scanner | 2026-12-10 | this repo, `tests/test_added_lines_secret_scanning.py` (commit 20a1ef4) | tool, within 60 d |
| 5 | tool: land gate (newest READY decides, FIX holds) | 2026-12-09 | this repo, `superleader/land_gate.py` (commit 2bc5454) | tool, within 60 d |
| 6 | tool: study freshness checker + dating spec | 2026-12-10 | this repo, `tools/study_freshness_check.py` (commit 1a4a4c6) | tool, within 60 d |
| 7 | method: Verifying Coordination in Parallel Coding Agents (NP-Bench; disjoint declared scopes cut merge conflicts 13 -> 0, clean integration 1/9 -> 9/9; cross-session memory drops repeated-mistake rate 1.00 -> 0.00) | 2026-10-05 | https://arxiv.org/abs/2610.07261 | method, within 2 y |
| 8 | method: AI Agent Pull Requests on GitHub (33,596 PRs; cross-agent textual conflict 41.7% vs intra-agent 19.8%) | 2026-07-06 | https://arxiv.org/abs/2607.04697 | method, within 2 y |
| 9 | method: AI-to-AI Code Reviews of GitHub Pull Requests (248,641 PRs; median review latency 1.2 min cross-product, 4.7 min same-product) | 2026-08-21 | https://arxiv.org/abs/2608.21311 | method, within 2 y |
| 10 | method: Is Self-Admitted Technical Debt Tested? (only 3.4% of 5,175 debt-removal commits add a targeted test) | 2026-09-11 | https://arxiv.org/abs/2609.13485 | method, within 2 y |

Proven, flagged any-age (excluded from the count): exact-once classification
— a census counts each branch in exactly one ground, and its no-evidence
bucket is an upper bound on any rate, never a measurement (the landed
census's own definition).

## Ranked recipe (scored; winner named)

Criteria (each 1-5, stated before scoring): **C1** named rounds prevented at
this run's prevalence (leak-email 14 + G1 5 + leak-home 1 of 20 named) ·
**C2** false-positive safety (a valid push is never blocked) · **C3** build
cost (5 = reuse only) · **C4** coverage of the live sub-causes (leak shape,
no-heading shape, seat-prefix shape, proof shape) · **C5** red-green
testability in the existing suite.

| Rank | Option | C1 | C2 | C3 | C4 | C5 | Total |
|---|---|---|---|---|---|---|---|
| 1 (WINNER) | A. Pre-READY bundle, legs **reordered by current prevalence**: (1) added-lines leak scan (landed scanner), (2) `files_of(brief)` vs `git diff --name-only origin/main...HEAD`, (3) non-empty diffstat — pasted on the row before SEEN/READY | 5 | 5 | 5 | 5 | 5 | **25** |
| 2 | B. Routing-time FILES-shape gate: extend `brief_lint` so a FILES entry must be a concrete path and a leading `seat:` token fails before assignment (git49 Option A, still unbuilt) | 4 | 4 | 4 | 3 | 5 | **20** |
| 3 | C. Parser root cause: `_clean_entry` keeps the full path after a seat prefix, so `- git21: studies/x.md` claims `studies/x.md` | 3 | 4 | 3 | 2 | 5 | **17** |
| 4 | D. Row-specific `CHECK exit=0 <command>` beside SEEN as the default proof (ready-proof winner; attacks Finding 5, not the lander grounds) | 1 | 4 | 4 | 2 | 4 | **15** |
| — | E. REJECTED: re-apply an already-landed rule patch, or narrate lessons without re-running the census | 1 | 2 | 5 | 1 | 1 | **10** |

**Winner: Option A**, with the leg order changed from git49: the leak scan
first, because leak-email is now 70.0% of named send-backs in this clone and
12 of its 14 branches are the superleader+tests shape the landed scanner
catches (Finding 3). B follows immediately (it is the only option that kills
the seat-prefix false positive before a seat-hour is spent, Finding 2); C is
the same fix at the parser root, ranked below B because G1's measured share
fell and B also covers the no-heading shape. D is real but separate: it fixes
evidence shape (Finding 5), not send-back rounds. E is rejected: it violates
pin-don't-patch (Finding 1) and repeats the study-without-measurement loop
(Finding 6). External support: NP-Bench (source 7) cuts conflicts 13 -> 0 by
declaring disjoint scopes up front — the bundle's FILES leg is that check;
source 8's 41.7% cross-agent conflict rate is why the check runs before
READY, not after merge.

### Measurable check

```
leak_scan_clean && files_of(brief) == changed_paths && diffstat_non_empty
```

- Red demos (measured this run): seat-prefixed brief -> `files_of` =
  `['git21']`, which cannot equal a one-file diff; no-heading brief -> `[]`,
  same failure; an added-lines email literal fails the landed scanner.
- Green on this row: `files_of` = `['studies/git21-round3-lessons-update-1210b.md']`,
  the branch changes exactly that path, diffstat non-empty, scan clean
  (check section).
- Outcome measure, next census over a stated ref set: named rate <= 10%
  (from 13.5% here, 21.1% in git49's clone) **and** leak-email + G1 named
  count 0 on new-template rows; rankings compared across ref sets, levels
  flagged with the ref-set caveat (Finding 7a).

### First executable step (follow-up builder row, Option B)

- File: `tests/test_brief_files_shape.py` (new) — red first: a seat-prefixed
  FILES brief and a CHANGE-ONLY-only brief fail the new lint rule while a
  plain-path brief passes; then extend `superleader/brief_lint.py` until
  green. (This is git49's step, measured still absent this run — Finding 6.)
- Check: `python3 -m pytest -q tests/test_brief_files_shape.py` fails before
  the rule and passes after; then `python3 -m pytest -q`. Option A needs no
  code: it is the three-leg bundle wired into the landing checklist.

## Row note (handoff)

- Branch: `burst/t_261210211917e8f7f8`. At push, post `SEEN:` with this row's
  CHECK outputs, then `READY burst/t_261210211917e8f7f8 <pushed tip sha>`
  (land-gate order and sha match).
- Prior work reused: git21 round-3 study (bf36bc2), git49 cycle-41 update
  (5f8bda6), git20 C12 update (71cf47f), census classifiers (61e5190),
  files-disjoint parser (34de7b2), brief lint (298aad1), added-lines scanner
  (20a1ef4), land gate (2bc5454), freshness checker (1a4a4c6). Gap measured:
  the first census re-run after git49 with the ranking flip decomposed
  (stable leak-email 14 vs ref-set-driven G1), the seat-prefix root cause
  re-probed still live at HEAD, pin coverage confirmed 7/7, proof shape
  confirmed unchanged, and both predecessors' follow-up test files confirmed
  still absent. Nothing was built; no module was edited.
- First executable step for the follow-up row: `tests/test_brief_files_shape.py`
  red, then the FILES-shape rule in `brief_lint.py`, then the leak-first
  pre-READY bundle in the landing checklist; re-run the census to measure
  the outcome.
- Only file changed on this branch: `studies/git21-round3-lessons-update-1210b.md`.

## FILES

studies/git21-round3-lessons-update-1210b.md (new, this file only)

## Check line

Measured this run (2026-12-10), outputs quoted in the sections above:

- CHECK (brief): `test -s studies/git21-round3-lessons-update-1210b.md && grep -c "202" studies/git21-round3-lessons-update-1210b.md`
- CHECK (freshness): `python3 tools/study_freshness_check.py studies/git21-round3-lessons-update-1210b.md` (must exit 0; every dated source inside its age threshold)
- CHECK (recipe, this row's own run): `files_of(brief)` =
  `['studies/git21-round3-lessons-update-1210b.md']`; changed paths list
  exactly that file; diffstat non-empty; added-lines scan clean.
- CHECK (suite): `python3 -m pytest -q` -> 4204 passed, 4 skipped, 206
  xfailed (checker's fresh run on this branch; this row changes no code).
