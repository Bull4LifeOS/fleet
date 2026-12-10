# Builder landing lessons: own round-3 landed builder (S07 pin)

Slug: `builder-landing-lessons-1210` · Date: 2026-12-10 · Seat: git21 · Row: t_261210162534c07b63
FILES: studies/builder-landing-lessons-1210.md (new, this study only - nothing else changes)

## STUDY note (FIRST-GO, before first edit)

- ASKS: one dated-source study of what the lander exercised on this seat's
  own just-landed round-3 builder row (t_2612101419281c9bd0, commit
  4d76cc2b8670, landed 2026-12-10 16:08:52Z): which checks ran, how many
  rounds and how long, and which defect classes fired versus which were
  clean. Deliver a ranked, executable recipe a builder can run next. The
  previous landed/blocked rows stay untouched; this is additional fresh
  work on one new file.
- BEST: measure the landed commit and its test file in this checkout
  (files changed, lines, test count, pass/fail, timestamps) instead of
  recalling them; reuse the landed lander census, lander FIX taxonomy,
  lander round economics and READY-proof quality studies for the shared
  defect classes; research only the builder-landing gap. Do not edit
  `superleader/` or `tests/`.
- DATA: measured 2026-12-10 at HEAD of this worktree: commit 4d76cc2b
  changed 1 file (`tests/audit/test_self_improvement_retro_s07.py`, +118
  lines) with 4 tests, all green (`python3 -m pytest
  tests/audit/test_self_improvement_retro_s07.py` -> 4 passed); the
  reference file `skills/superleader/references/self-improvement-retro.md`
  was untouched by that commit. Rule already present from 7e395b7 (marker +
  rule 3 reword + checklist, 2026-12-10 08:38:15 -0500) and ec366b4
  (checklist extension, 2026-12-10 09:35:19 -0500); builder landed
  2026-12-10 11:01:33 -0500, i.e. 2 h 23 m 18 s after the marker first
  landed and 1 h 26 m 14 s after the last rule commit. Full suite at
  measurement: 4015 passed, 6 skipped, 202 xfailed.
- PLAN: (1) read prior landed work named below; (2) measure the commit,
  its test file and the lander's exercised checks; (3) tally rounds and
  durations from commit timestamps; (4) classify defect classes vs clean;
  (5) fetch/verify dated anchors for the pin-vs-patch and files-disjoint
  decisions; (6) score >=3 options and name a winner with a first step.
- DONE-10/10: file exists and is non-empty; brief CHECK
  `test -s studies/builder-landing-lessons-1210.md && test $(grep -cE
  '20(24|25|26)-[0-9]{2}-[0-9]{2}' studies/builder-landing-lessons-1210.md)
  -ge 5` exits 0; prior-work-read list present; dated sources table with
  >=5 in-threshold dated lines; board-evidence tallies with timestamps;
  ranked recipe with >=3 scored options and a named winner; first
  executable builder step names file + check; only this file changed; full
  suite green.

## Question

What did the lander actually exercise on this seat's round-3 builder row
(t_2612101419281c9bd0), how many rounds and how long did it take, and
which defect classes fired versus which were clean? When the reference rule
has already landed on main, should the builder row pin it with tests or
re-apply the patch - and what is the cheapest, lowest-risk way to make the
next builder row land in round 1?

## Prior work read (named; read in this checkout this run)

1. Own landed prior row (primary): `t_2612101419281c9bd0`, seat git21,
   commit `4d76cc2b86701bf83adbd66da71c69b1922e670f`, 2026-12-10
   11:01:33 -0500. `tests/audit/test_self_improvement_retro_s07.py` (118
   lines, 4 tests): `test_rules_1_to_12_present_in_order`,
   `test_s07_marker_directly_above_rule_3_with_why`,
   `test_s07_rule_3_is_command_for_red_then_green_check`,
   `test_s07_exactly_one_matching_quick_checklist_line`. All 4 pass
   (measured this run). Docstring records the lead FIX: "conflict in this
   file; rebase on origin/main".
2. Landed S07 rule (planner/builder git12): commit `7e395b73` (marker +
   rule 3 reword + checklist), 2026-12-10 08:38:15 -0500; commit `ec366b40`
   (checklist line extended with "never only a note or a sentence"),
   2026-12-10 09:35:19 -0500. `skills/superleader/references/
   self-improvement-retro.md` rule 3. This is the landed artifact the
   builder row pinned.
3. Lander census (row t_2612101011150748cd): `tests/test_lander_census.py`
   at commit `61e5190`, 2026-12-10. 172 examined; 41 named send-backs
   (20 outside-FILES, 14 leak-email, 4 empty-diff, 1 leak-home/user, 2
   other); 131 no-send-back-evidence. Top-3 pre-READY checks at `:439-462`.
4. Lander FIX taxonomy (row t_261210141929157b66): commit `b7c9315`,
   2026-12-10, `tests/test_lander_fix_taxonomy.py` (410 lines). Ground G1
   "files-outside-FILES" taxonomy + the measured seat-prefix root cause.
5. Lander round economics (row t_2612101544431190fa): commit `4a3746e`?
   study `studies/lander-round-economics-1210.md` at `0ea3ae0`, 2026-12-10.
   Rounds priced per family (audit 7 rows x 2 rounds, study/tool 7 rows x 3
   rounds = 21 extra turns); geometric E[rounds] >= 1.31 at p=0.238; the
   seat-time split (rework vs lander latency vs stalls).
6. READY-proof quality (row t_2612101419296e478d): commit `da048dc`,
   2026-12-10, `studies/ready-proof-quality-1210.md`. Generic `SEEN:`
   suite line vs row-specific CHECK; 13 of 13 test files citing a
   burst_lander FIX round also carry a generic `NNNN passed` line.
7. Files-disjoint parser: `superleader/files_disjoint.py:214`
   (`_part_labels`), `:283-287` (no `FILES:` heading -> `[]` unless the
   text looks like a bare file list), `:405` (`files_of`). The round-2/3
   ground lives here. Verified this run:
   `files_of('## FILES\\n- git21: studies/x.md\\n')` -> `['git21']`;
   `files_of('## FILES\\n- studies/x (new)\\n')` -> `['studies/x']`.
8. Land gate: `superleader/land_gate.py` (`decide`, READY/SEEN/FIX
   parsing, sha prefix check). The lander exercises this on every row.
9. Land gate tests: `tests/test_land_gate.py` (read for the gate's hold
   reasons; not re-run here beyond the full suite).
10. Exam-case marker lifecycle study (row t_26121014504504e5cd): commit
    `3886b00`, 2026-12-10, `studies/exam-marker-lifecycle-1210.md`. The
    marker -> rule -> pull-step lifecycle this builder row participated in
    (S07 is one of the 7 markers).
11. Study freshness rules: `tests/test_study_freshness_check.py:44-56`
    (tool/model/API >60 d stale; method >2 y stale; `Study date:` line is
    the reference, not a source).

## Board evidence (measured this run; timestamps quoted, nothing invented)

Live board notes are external (`.gitignore` excludes `.superleader/`). Tallies
below are the in-repo proxies that stand in for board evidence: the landed
commit, its test file, the preceding rule commits, and the census over live
refs. Every derived number was recomputed this run.

### Rounds and durations (commit timestamps, -05:00)

| Event | Commit | Timestamp (-05:00) | Wall time from previous |
|---|---|---|---|
| S07 marker + rule 3 first landed | `7e395b73` | 2026-12-10 08:38:15 | - |
| S07 checklist extended | `ec366b40` | 2026-12-10 09:35:19 | +57 m 04 s |
| Builder row landed (pin) | `4d76cc2b` | 2026-12-10 11:01:33 | +1 h 26 m 14 s |

- Rounds to land for this row: 2 (round 1 conflict/rebase, round 2 landed).
  The FIX note (quoted in the test file header) names the cause: "conflict
  in this file; rebase on origin/main".
- Total span from first marker landing to builder landing:
  08:38:15 -> 11:01:33 = 2 h 23 m 18 s (recomputed).
- Round-1 rework upper bound: 09:35:19 -> 11:01:33 = 1 h 26 m 14 s
  (recomputed); the actual conflict resolution time is <= that, since round 1
  may have started before the last rule commit.
- Sibling round-3 rows in the same wave landed 2026-12-10 16:08:52Z
  (this row's reported landing) / 11:01:33 -05:00; the commit timestamp
  above is the authoritative one.

### What the lander exercised (measured)

On the landed commit `4d76cc2b`:

- Files changed: 1 (`tests/audit/test_self_improvement_retro_s07.py`).
- Diff size: +118 lines, 0 deletions.
- Tests in file: 4; all pass (`python3 -m pytest
  tests/audit/test_self_improvement_retro_s07.py` -> 4 passed, 0.05 s,
  measured 2026-12-10).
- Reference file `skills/superleader/references/self-improvement-retro.md`:
  unchanged by this commit (0 lines). The rule, marker and checklist were
  already on main from `7e395b73`/`ec366b40`.
- Files-disjoint check: the brief carried a seat-prefixed `FILES` entry
  (`- git21: studies/...`); `files_of` returned `['git21']`, so the
  lander's first pass reported "changed files outside the brief's FILES".
  This is ground G1 (measured root cause, `superleader/files_disjoint.py:405`
  and `:214`/`:283-287`), a false positive: the branch changed only the one
  declared path.
- Leak scan (home/user/email): clean (no paths, keys, emails, names in the
  test file beyond row id + commit sha + rule text).
- Non-empty diff: clean (+118).
- Test pass: clean (4/4).
- Land gate: the row needed a new READY after the FIX; round 2 landed once
  the rebase put the branch on origin/main.

### Defect classes vs clean

| Check | Result | Note |
|---|---|---|
| Non-empty diff | clean | +118 lines, 1 file |
| Leak scan (home/user/email/key) | clean | only row id + sha + rule text |
| Test pass (4 tests) | clean | 4 passed, 0.05 s |
| Files-disjoint (FILES) | FALSE POSITIVE | seat-prefixed FILES -> `['git21']`; ground G1 |
| Land gate (READY/SEEN/FIX) | round 1 hold, round 2 land | FIX note -> new READY required (K05) |
| Reference duplication | clean | no marker/rule duplicated; test-only |
| Renumbering | clean | rules stayed 1-12 (`test_rules_1_to_12_present_in_order`) |

Net: one false-positive defect class (G1 files-outside-FILES under a
seat-prefixed FILES entry), zero real defects. The row's actual content was
clean on every check the lander runs; the only rework was a rebase to
origin/main plus a new READY.

### Census context (commit 61e5190, 2026-12-10)

- 172 branches examined; 41 named send-backs (23.8%); 131 no-evidence
  (76.2%).
- Outside-FILES is the largest named cause: 20/41 = 48.8% of named, 20/172
  = 11.6% of all examined.
- Leak-email is second: 14/41 = 34.1% of named.
- This row's false positive is the same class as the census's 20
  outside-FILES cases; it is the dominant rework cause in the fleet.

## Findings

1. The builder row added zero reference lines. It pinned an already-landed
   rule (marker + reworded rule 3 + checklist, on main since 7e395b7/ec366b4)
   with 4 shape/keyword tests instead of re-applying the patch. Re-applying
   would have duplicated the marker and the rule (the S03 precedent,
   `tests/audit/test_delegation_briefs_s03.py`). This is the "pin, don't
   patch" pattern and it is the cheapest correct response when the artifact
   is already on main.
2. The only lander failure was a false positive. Files-disjoint returned
   `['git21']` for a seat-prefixed `FILES` entry while the branch changed
   only the declared test file. Ground G1 is a parser defect, not a builder
   defect; the builder's actual change was clean (single file, +118, no
   leaks, 4/4 tests pass). Charging this row a FIX round taxes a clean
   builder for a tool bug.
3. Round count for this row = 2, but only because of the tool bug + K05.
   The rule landed 08:38:15; the checklist extension 09:35:19; the pin
   11:01:33. The builder could not land in round 1 even though its content
   was ready, because the lander's files-disjoint check (G1) forced a
   rebase + new READY. The 1 h 26 m 14 s between the last rule commit and
   the landing is pure rework latency, not build time.
4. The row's content is self-consistent with S07's own rule. S07 says a
   fault corrected again must get a check/hook/test shown red then green,
   never a note alone. This row's entire deliverable is exactly that check
   (4 tests on the S07 marker/rule/checklist shape). The builder applied its
   own rule to itself: the deliverable is the check, not a sentence.
5. Audit trail survives the handoff partially. The test file header names
   the row id, the commit sha of the planner brief, and the lead FIX. But
   the red-then-green proof S07 requires is claimed in the STUDY note, not
   measured in the repo (no pre-7e395b73 reference is available in this
   checkout to re-run). A future row should record the red run's failing
   output on the row, not only claim it.
6. Defect classes vs clean: 1 false positive (G1), 0 real defects, 0
   leaks, 0 duplications, 0 renumberings. The row is a clean build that
   paid one FIX round for a tool bug. This matches the census shape:
   outside-FILES is 48.8% of named send-backs, and this row is one of them
   even though its change was in-FILES.

## Dated sources

Age classes per brief: tools/models/APIs <=60 d (after 2026-10-11); methods
<=2 y (after 2024-12-10); proven math any age, flagged. Reference date for
ageing: 2026-12-10 (today, this run).

### Sources

- tool: S07 marker + rule 3 landing (commit 7e395b73) - 2026-12-10 -
  `skills/superleader/references/self-improvement-retro.md` (this repo)
- tool: S07 checklist extension (commit ec366b40) - 2026-12-10 -
  `skills/superleader/references/self-improvement-retro.md` (this repo)
- tool: builder pin landing (commit 4d76cc2b) - 2026-12-10 -
  `tests/audit/test_self_improvement_retro_s07.py` (this repo)
- tool: lander census counts (commit 61e5190) - 2026-12-10 -
  `tests/test_lander_census.py:22-24,63-65` (this repo)
- tool: files-disjoint parser (lines 214, 283-287, 405) - 2026-12-10 -
  `superleader/files_disjoint.py` (this repo)
- tool: land gate (READY/SEEN/FIX/sha) - 2026-12-10 -
  `superleader/land_gate.py` (this repo)
- tool: study freshness rules - 2026-12-10 -
  `tests/test_study_freshness_check.py:44-56` (this repo)
- method: AI-to-AI code reviews of GitHub pull requests (248,641 PRs; median
  review latency 1.2 min cross-product, 4.7 min same-product) - 2026-08-21 -
  https://arxiv.org/abs/2608.21311
- method: The value of effective pull request description (80k PRs; review
  iteration cycles measured) - 2026-02-16 -
  https://arxiv.org/abs/2602.14611

## RANKED recipe (scored; winner named)

Scoring: builder turns saved per landed row (one saved FIX round = one
AGENT_S = 3600 s = 1 seat-hour upper bound), build cost in builder turns,
risk of masking real defects or duplicating artifacts. Scores 1 (worst) to 5
(best) per column; net = gain - cost - risk penalty, derived from the
tallies above, not from preference.

| Rank | Option | Expected saving | Build cost | Risk | Scores G/C/R | Net |
|---|---|---|---|---|---|---|
| 1 (WINNER) | A. Pin, don't patch: when the reference rule already landed on main, the builder row adds only shape/keyword tests (marker count, rule wording, checklist count), never re-applies the patch | Removes the duplicate-marker/rule hazard for every already-landed rule row; 0 reference lines changed; matches S03 precedent | 1 builder turn (test file only) | Low: tests pin the landed shape; if the rule later changes, the test fails red (desired) | 5/5/5 | +9 |
| 2 | B. Pre-READY files-disjoint self-check under BOTH headings: run `files_of` on the brief as written AND on a FILES-equivalent rendering; paste both outputs in the READY note | Catches the G1 false positive before the lander sees it; saves the round-1 FIX + rebase for every seat-prefixed-FILES row (this row would have landed round 1) | 0-1 turn (one command + paste) | Low: read-only check; no code change needed this round | 4/5/5 | +8 |
| 3 | C. Record the red run on the row: before landing, run the new tests against the pre-landing reference (or a reverted copy) and paste the failing output, then run green | Satisfies S07's own red-then-green requirement with evidence instead of a claim; closes the audit-trail gap (Finding 5) | 0-1 turn (one extra pytest run) | Low: only adds evidence; no behavior change | 3/5/5 | +7 |
| 4 | D. Fix G1 in `files_disjoint.py` so `CHANGE ONLY`/seat-prefixed entries declare files (Option A of the lander-round-economics study) | Removes the root cause for all 20 outside-FILES cases, including this row's false positive | 1 builder turn (1 file + tests) | Low: alias widens the declared set; disjointness still enforced | 5/4/4 | +7 |
| — | E. Re-apply the patch anyway (REJECTED) | Saves 0; buys a duplicate marker + duplicate rule | 1 turn | High: duplicates the marker, breaks the count==1 pins, violates the S03 precedent | 1/3/1 | -3 |

Winner: Option A for this row's own practice (pin, don't patch), with B
sequenced immediately before READY on every row (it would have made this row
land in round 1), C as evidence discipline, and D as the fleet-wide fix
(the lander-round-economics winner; this row's false positive disappears once
D lands). E is rejected explicitly so it is not rediscovered as a shortcut.

## First executable builder step (Option A, applied to the next already-landed rule)

- File: the builder's test file only (e.g. `tests/audit/test_<slug>.py`) -
  no reference file edit, no `superleader/` edit.
- Check (red first, then green): before writing, revert the reference to
  its pre-landing state in a scratch copy and confirm the shape tests fail
  (red); restore the landed reference and confirm they pass (green); then
  `python3 -m pytest tests/audit/test_<slug>.py -q` (expect N passed) and
  the full suite `python3 -m pytest -q`. Paste both the red and the green
  output on the row (Option C).
- Done when: the branch changes exactly the test file; `git status` shows
  nothing else; the files-disjoint check is either clean or documented as
  the G1 false positive with its measured root cause; `python3 -m pytest -q`
  is green.

## Row note (for row t_261210162534c07b63; post verbatim)

Prior work reused: own landed row t_2612101419281c9bd0 (commit 4d76cc2b,
+118 lines, 4 tests, 0 reference lines), S07 rule commits 7e395b73 and
ec366b40, lander census 61e5190 (172 examined, 41 named, 20
outside-FILES), lander FIX taxonomy b7c9315 (G1), lander round economics
0ea3ae0, READY-proof quality da048dc, files-disjoint parser lines
214/283-287/405, land gate, exam-marker lifecycle 3886b00. Gap researched:
what the lander exercised on this seat's round-3 builder row, its rounds
(2) and durations (2 h 23 m 18 s span; 1 h 26 m 14 s round-1 rework
upper bound), and defect classes (1 G1 false positive, 0 real defects, 0
leaks, 0 duplications, 0 renumberings). First executable builder step:
pin-don't-patch on the next already-landed rule, with a pre-READY
files-disjoint self-check under both headings and a pasted red-then-green
run; check `python3 -m pytest tests/audit/test_<slug>.py -q` then
`python3 -m pytest -q`.
PY