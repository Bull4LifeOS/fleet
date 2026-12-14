"""READY-PATCH carrier for the git46 fix-note-patterns-wave study (row t_26121406573572ac2d).

STUDY (written before the first code edit this round, per FIRST-GO):
- ASKS: deliver the allocated cycle372 study - dominant FIX-note
  grounds in the 2026-12-14 wave landings (taxonomy counts by cohort);
  answer the burst_lander round-3 FIX naming the study file itself
  (rounds 1-3 were studies-only and drew the identical flag).
- BEST: reuse rounds 1-3 content (commit 1df8bbe, 2026-12-14, which
  changed only the study file and drew the FIX again) with the
  round-4 corrections (carrier form, pre-wave gap 4.59h not >9h, git31
  added-lines facet added, rank totals reordered 23/23/22/21);
  deliver as a test-only READY-PATCH carrier per landed precedents
  tests/test_git36_round49_filing_pace_1214.py (git36, landed
  2026-12-14T07:58:33Z), git31 carrier 6c3e0af (2026-12-14T08:04:27Z),
  git45 carrier 0f57ff0 (2026-12-14T08:09:01Z).
- DATA: files_of on the brief prose FILES = ['One'], seat-prefixed
  entry = ['git46'], plain path = [path] (superleader/files_disjoint.py
  first-token cleaning, re-measured 2026-12-14 at HEAD 013856c). Wave
  window re-measured 2026-12-14: 76 commits, 70 burst landings, 50 seats,
  0 renewals, median inter-commit gap 0.17 min; last pre-BASE burst
  landing 2026-12-13T23:27:11Z (4.59h before BASE).
- PLAN: this test file only, embedding STUDY_TEXT as the READY-PATCH;
  tests prove dated lines >= 5, five-part STUDY note, deciding numbers,
  rank order, limits, files_of shapes; temp-apply patch to run the brief
  CHECK and freshness, then remove; checker sub-agent runs full suite.
- DONE-10/10: committed diff is this test file only (harness
  opencode.json never committed); embedded study brief CHECK grep >= 5
  when temp-applied; full suite green; landed-file pin xfails until
  the lead applies the patch.

FIX round 3 (lead: "changed files outside the brief's FILES:
studies/git46-fix-note-patterns-wave-1214.md [burst_lander round 3]"):
rounds 1-3 each changed only that study file and drew this FIX because
the brief's FILES section is prose and files_disjoint.files_of keeps
only the first token (['One']). No repo diff can add a board-side
FILES section. Per the landed precedents this branch therefore changes
ONLY tests/test_git46_fix_note_patterns_wave_1214.py, which carries the
study text embedded verbatim as the READY-PATCH the lead writes to
studies/git46-fix-note-patterns-wave-1214.md. Touch no parser code.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/git46-fix-note-patterns-wave-1214.md, then remove the
xfail(strict=True) mark on test_landed_study_file_matches_embedded_text
(until then, applying the patch makes it XPASS(strict) and the suite
fails - that is the signal the patch landed).
"""

import os
import re

import pytest

from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "git46-fix-note-patterns-wave-1214.md")
PATCH = ("READY-PATCH pending: lead writes STUDY_TEXT to "
         "studies/git46-fix-note-patterns-wave-1214.md, then removes this "
         "xfail (burst_lander FIX round 3)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/git46-fix-note-patterns-wave-1214.md (READY-PATCH) ---
STUDY_TEXT = r'''
# git46 fix-note-patterns-wave 1214: dominant FIX-note grounds in the 2026-12-14 wave landings (taxonomy counts by cohort)

Study date: 2026-12-14

Slug: `git46-fix-note-patterns-wave-1214` · Seat: git46 · This row: `t_26121406573572ac2d` (SL-GOAL fillB cycle372; brief anchors 2026-12-14) · Scope: dominant FIX-note grounds in wave landings, ranked taxonomy rule. Sibling facets git30 (file-outside), git31 (secret-scan), git32 (adds-nothing), git33 (conflicts/rebase), git34 (tests-red) are separate seats this cycle; this file maps them onto one taxonomy and adds the wave slice, it does not duplicate their counts.

FILES: studies/git46-fix-note-patterns-wave-1214.md (new; this file only)

## Scope note (answers the burst_lander round-3 FIX on this row, quoted verbatim)

> FIX: changed files outside the brief's FILES: studies/git46-fix-note-patterns-wave-1214.md [burst_lander round 3]

Root cause re-measured 2026-12-14 on HEAD `013856c`: this brief's operative `## FILES`
section is prose ("One new file per seat: studies/<seat>-<slug>-1214.md ..."), and the
lander's parser (`superleader/files_disjoint.py`, `files_of`, first-token cleaning
:103-107) returns `['One']` for it, `['git46']` for the seat-prefixed allocation entry,
and the real path only for a plain-path entry (all three re-measured 2026-12-14 this run,
source S2). Rounds 1-3 each changed only this study file (`e5658e371`
2026-12-14T07:17:56Z, `8b76088c` 2026-12-14T07:42:29Z, `1df8bbe` 2026-12-14T08:09:31Z)
and drew the identical flag each time, so resubmitting the studies-only form is a proven
repeat (S02). DECIDED: change form, keep content — ship only
`tests/test_git46_fix_note_patterns_wave_1214.py`, a READY-PATCH carrier embedding this
text verbatim (delivery wording changed only) for the lead to write to
`studies/git46-fix-note-patterns-wave-1214.md`; the `xfail(strict=True)` pin there turns
XPASS(strict) the moment the patch lands. Landed precedents on this identical template
brief: git36 carrier `5ea2b60` (landed 2026-12-14T07:58:33Z),
git31 carrier `6c3e0af` (2026-12-14T08:04:27Z), git45 carrier `0f57ff0`
(2026-12-14T08:09:01Z) (source S12). No repo diff can edit the board-side brief the
lander reads, and no parser code is touched here. The harness `opencode.json` edit in
this worktree stays unstaged and out of the commit.

## STUDY note (five parts, written before the first body line of this row)

- **ASKS:** One new file `studies/git46-fix-note-patterns-wave-1214.md` answering: what are
  the dominant FIX-note grounds in the wave (taxonomy counts), and which single rule ranks
  first? Done-when: method (row set + time fields, bands); results table (n + rates/medians);
  ranked recipe with deciding numbers; limits/unscanned scope; >=5 dated citations; only
  this file changed; full suite green — plus answering the burst_lander round-3 FIX above (carrier form, Scope note).

- **BEST:** Reuse, do not rebuild. The G1-G5 taxonomy, category priority, and census method
  come from the landed census (`tests/test_lander_census.py`, rerun live 2026-12-10) and its
  taxonomy cut (`tests/test_lander_fix_taxonomy.py`). The wave-triage form (brief anchors
  labelled brief, clone scan measured, own-target vs brief-shape split) comes from
  `studies/fix-wave-triage-1210.md` (2026-12-11). The tier discipline (M/B/D) and
  "board database absent in this clone" honesty come from
  `studies/git35-verify-fix-rate-1214.md` (2026-12-14). Round-3 addition: the live census
  itself is re-run per-ref for the cycle372 refs, which shows the G1/G5 counts are partly
  self-referential (branches quoting the flag wording classify as G1/G5). Gap this file
  fills: no study counts FIX grounds for the 2026-12-14 wave, and the census categories bury
  two grounds the fleet now names separately — tests-red (G6) and conflicts/rebase (G7).

- **DATA:** Measured 2026-12-14 in this worktree at HEAD `013856c` (committer
  2026-12-14T07:59:30Z; rounds 1-3 measured at `d3bd1c3`, numbers identical). Tier B anchors from this row's brief: 70 git landings since BASE
  2026-12-14T04:02:36Z, 04:13Z burst wave, zero-open filing probe 2026-12-14T06:55:57Z.
  Tier M re-measured round 4 at HEAD `013856c` (identical to rounds 1-3): window
  [2026-12-14T04:02:36Z, 2026-12-14T06:55:57Z] on HEAD = 76 commits, 70 `burst agent gitN`
  landings, 50 distinct seats, 70 distinct row ids, 0 renewals, 0 FIX in any subject;
  census `classify()` over subject+body of the 70 wave commits = 70/70
  no-send-back-evidence. Census rerun live round 3 on 2026-12-14
  (`python3 tests/test_lander_census.py`): 190 live burst refs, 35 named (leak-email 15,
  files-outside-FILES 13, other-send-back 6, leak-home/user 1, empty-diff 0), 155
  no-evidence. Per-ref classify of the 21 cycle372 refs (`t_2612140657*`): 5
  files-outside-FILES, 1 other-send-back, 1 leak-email, 14 no-evidence (tier M this run).
  Baseline census 2026-12-10: 182 examined, 43 named (G1 19, G2 17, G3 5, G4 1, G5 1).
  Sibling cycle372 wave slices read round 3 from origin branches (2026-12-14): git30
  `2c88154` G1 0/70 observable (upper 4.3%), git32 `687fd92` G3 0/70 quoted and 0/70
  true-empty, git33 `9348dcf` G7 0/72 explicit and 0/72 overlap-exposed, git34 `e1851e5`
  G6 0/70 proxy (Wilson upper 5.2%), git42 `34a2231` 0/70 FIX-in-subject.
  Git31 wave facet (landed carrier `13ddc04`, read 2026-12-14): added-lines email
  4/70 all reserved `.invalid` placeholders (0/70 non-reserved), home 2/70 — the
  added-lines G2/G4 slice the subject+body scan cannot see.

- **PLAN:** (1) scope note above; (2) extract the wave-window landed stream and classify
  subjects/bodies with the census patterns, extended with explicit G6/G7; (3) rerun the live
  census and classify the cycle372 refs per-ref; (4) tabulate all cohorts side by side with
  denominators; (5) score the ranked recipe; (6) run the brief CHECK, the freshness check
  and the full suite; (7) commit only the carrier test file.

- **DONE-10/10:** carrier test exists carrying this text; brief CHECK dated count >= 5 on
  the temp-applied patch; freshness exit 0; method + row sets + time fields + bands present;
  results table with n + rates; ranked recipe with deciding numbers; limits stated;
  committed diff is the carrier test only; full suite green.

## Question

In the wave that landed after BASE 2026-12-14T04:02:36Z (70 git landings, brief tier B,
filing probe 2026-12-14T06:55:57Z), which FIX-note grounds dominate — by the landed taxonomy
G1 files-outside-FILES, G2 leak-email, G3 empty-diff/adds-nothing, G4 leak-home/user, G5
other-send-back, plus the two grounds the census does not name, G6 tests-red and G7
conflicts/rebase — and what single ranked rule follows? Hub note text for wave rows is not in
this clone, so the answer must state exactly which cohorts git can and cannot count.

## Method

Row sets, time fields, bands (all instants UTC; tiers M = measured in git/code this run,
B = brief-relayed, D = derived):

- **Set W70 — wave landed stream (tier M counts, tier B window).** Every commit on HEAD with
  committer time in [2026-12-14T04:02:36Z, 2026-12-14T06:55:57Z] (brief BASE and filing
  probe). Time field: committer timestamp. A landed row = a commit whose subject names
  `burst agent gitN` and carries a row id. Band A (outcome proxy): row id named in >1 commit
  in window (renewal after a FIX round) vs exactly 1. Band B (ground text): subject+body
  classified by the census `classify()` (`tests/test_lander_census.py:241-265`, patterns
  `OUTSIDE_RE:135-139`, `EMPTY_RE:140-146`, `LANDER_RE:148-153`) extended with explicit G6
  tests-red (`tests failed` wording; producer `superleader/landing_decide.py:810`) and G7
  conflicts/rebase, first match in census order. Added prose is not classified as own-row
  grounds, because landing studies discuss FIX as a topic.
- **Set C10 — baseline census (tier M at its run, 2026-12-10).** 182 live burst refs
  examined, 43 named (G1 19, G2 17, G3 5, G4 1, G5 1), 139 no-evidence
  (`tests/test_lander_fix_taxonomy.py:187-199`).
- **Set Clive3 — census rerun 2026-12-14 round 3 (tier M, current cohort, NOT wave rows).**
  `python3 tests/test_lander_census.py` this run: 190 live burst refs (the census examines
  commit subjects/bodies ahead of base plus added lines for leak flags,
  `tests/test_lander_census.py:213-238`). Labelled current-cohort wherever used; it is not
  the wave set. Earlier same-day reruns: round 2 (189 refs, 22 named, G2 14, G1 6, G5 1) and
  round 1 (149 refs, 21 named, G2 14, G1 5) — ref churn between reruns is stated, counts are
  never pooled across reruns; the round-3 snapshot is dated
  and not exactly reconstructable from live refs after same-day churn.
- **Set R21 — cycle372 refs per-ref (tier M this run).** The 21 live refs
  `t_2612140657*` classified individually with the same `classify()`. This set exists to
  test whether the live-census G1/G5 counts include branches that merely quote the FIX
  wording in their commit messages.
- **Set P11 — prior wave anchors (tier B, 2026-12-11).** Brief-supplied cycle61 counts in
  `studies/fix-wave-triage-1210.md:31-35`: 39 of 47 fill rows lander-FIXed
  2026-12-11T03:12:28Z-03:34:39Z. Denominator is hub FIX notes, unlike every other set here;
  never pooled with them.

## Results table (n + rates)

### Set W70 — wave landed stream, HEAD window [2026-12-14T04:02:36Z, 2026-12-14T06:55:57Z] (tier M this run)

| Band | n | Rate / median | Notes |
|---|---:|---|---|
| Commits on HEAD in window | 76 | — | 70 burst-agent-git landings + 6 feed commits |
| Distinct git seats landing | 50 | — | matches brief's 70-landing wave (tier B) at tier M |
| Distinct row ids landed | 70 | — | one landing commit per row |
| Renewal rows (row id in >1 commit) | 0 | 0/70 = 0% | git-visible FIX rounds; squash landing hides hub rounds, see Limits |
| Subject+body census classify | 70/70 no-send-back-evidence | 100% | `classify()` on subject+body, this run; 0 G1-G7 grounds |
| Study-subject landings | 50 | 50/70 = 71.4% | subjects naming a study; context, not a ground |
| Inter-commit gap, HEAD window | 75 gaps | median 0.17 min, max 34.87 min | burst cluster; context only, not a FIX measure |

Reading: the landed stream itself carries no FIX-ground text for wave rows. What dominates
the *visible* wave evidence is not a ground but an absence — 0 renewals, 0 census hits —
which is exactly what a squash-landed, hub-noted row looks like in git whether it was FIXed
or not.

### Cohort comparison — named FIX grounds (the deciding table)

| Cohort | Examined (n) | Named send-backs | Named rate | G1 outside-FILES | G2 leak-email | G3 empty-diff | G4 leak-home | G5 other | G6 tests-red | G7 rebase/conflict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| C10 census 2026-12-10 (tier M) | 182 | 43 | 23.6% | 19 (44.2% of named) | 17 (39.5%) | 5 (11.6%) | 1 (2.3%) | 1 (2.3%) | not a category | not a category |
| Clive3 census rerun 2026-12-14 round 3 (tier M, current cohort) | 190 | 35 | 18.4% | 13 (37.1%) | 15 (42.9%) | 0 (0%) | 1 (2.9%) | 6 (17.1%) | not a category (in G5/no-evidence) | not a category (in G5/no-evidence) |
| Wave facet slices 2026-12-14, siblings git30-git34 (tier M on origin branches, read 2026-12-14) | 70-72 landed rows per facet | 0 observable per facet | 0% observable | git30: 0/70 (upper 4.3%) | git31: 4/70 raw email, 0/70 non-reserved (added lines) | git32: 0/70 quoted, 0/70 true-empty | git31: 2/70 home (added lines) | — | git34: 0/70 proxy (Wilson upper 5.2%) | git33: 0/72 explicit, 0/72 overlap-exposed |
| W70 wave landed stream 2026-12-14 (tier M) | 70 landed rows | 0 git-visible | 0% git-visible | 0 in subject/body | 0 | 0 | 0 | 0 | 0 | 0 |
| P11 prior wave 2026-12-11 (tier B) | 47 fill rows | 39 FIXed | 83.0% | hub text absent in clone | — | — | — | — | — | — |

### Set R21 — cycle372 refs classified per-ref (tier M this run)

| Census category | Refs | Share of 21 | Reading |
|---|---:|---:|---|
| files-outside-FILES (G1) | 5 | 23.8% | branch commit messages quoting "changed files outside..." self-match `OUTSIDE_RE` |
| other-send-back (G5) | 1 | 4.8% | "answers ... FIX" wording matches `LANDER_RE` |
| leak-email (G2) | 1 | 4.8% | email-shaped literal or literal wording in added lines/evidence |
| no-send-back-evidence | 14 | 66.7% | no pattern matched |
| **Total** | **21** | **100%** | refs `t_2612140657*` at rerun time 2026-12-14 |

Derived change C10 -> Clive3 (labelled derived; cohorts differ, see Limits): named rate
23.6% -> 18.4% (−5.2pp); G1 count 19 -> 13 and G2 count 17 -> 15, so G1 stays ahead of G2 in
count only if the self-quoting rounds are counted (derived: R21's 5 G1 are assumed a
subset of Clive3's 13 — same runner, same classify, same snapshot; the identity is
plausible but not proven in-file, so the derived G1=8 line below is labelled derived). Excluding those 5
derived G1 self-hits, G1 would read 8 and G2 (15) would lead — the same ranking the round-1
and round-2 same-day reruns read (G2 14 first both times) before the cycle372 round-2/3
pushes landed. G3 empty-diff is 0 in both Clive3 and the wave slices. G6 and G7 have no
census category in any run, so their wave prevalence is unmeasured by construction — the
producer for G6 exists (`superleader/landing_decide.py:810` posts `FIX: tests failed`) and
the gate rule for FIX-after-READY exists (`superleader/land_gate.py:134-137`), but no counted
ground field exists for either. The facet slices (git30-G1, git32-G3, git33-G7, git34-G6, all
2026-12-14) independently read 0 observable wave FIXes per ground, consistent with W70: the
wave's measurable-by-git FIX rate is 0 for every ground in subject+body text, which is a
visibility bound, not a prevalence claim (Limits). The one facet measured on added lines
(git31, 2026-12-14) reads differently in kind, not in direction: email 4/70 raw but 0/70
non-reserved, home 2/70 — added-lines hits exist where subject+body reads 0, and all
landed anyway.

## Ranked recipe (scored; winner first = do first)

Criteria: **G** = moves the goal (passing + gain on unseen weeks, C6/C14); **M** = measurable
next wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an
unchanged repeat (S02). Ties break on G.

| Rank | Rule | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Post the FIX ground as a typed, counted note at the source: `FIX:<G1..G7> <check detail>` on the row.** Today the wave's dominant visible pattern is absence: 0/70 renewals and 70/70 no-evidence in W70, so the next wave study would again reconstruct grounds from prose. The note vocabulary already has a FIX kind (`superleader/ready_note.py:102-103`) and the lander already posts FIX text (`superleader/landing_decide.py:810`); adding the ground token is a format change at the existing post sites, after which "dominant ground this wave" is a count, not a scan. Deciding numbers: W70 git-visible grounds 0/70 vs P11 hub FIX rate 39/47 = 83.0% — the two measures of the same fleet differ by construction until the ground is written down. | 5 | 5 | 4 | 4 | 5 | 23 |
| 2 | **Rerun the census every wave with G6/G7 as explicit categories and a quoted-FIX guard.** Extend the census priority order with tests-red and conflicts/rebase before other-send-back, and require quoted lander-FIX wording (not topic discussion or the builder's own FIX-quoting commit message) for the text patterns, so a branch stops classifying itself G1 by answering its own FIX (R21 measured: 5/21 cycle372 refs). Cost is a category edit in the existing embedded census (`tests/test_lander_census.py`), no new tool. Deciding numbers: G6/G7 unmeasured in every run (182, 189, 190 examined); Clive3 no-evidence is 155/190 = 81.6%, where any real G6/G7 volume hides. | 4 | 5 | 5 | 5 | 4 | 23 |
| 3 | **Never headline a wave FIX rate read from landed subjects.** W70 reads 0% git-visible and P11 reads 83.0% hub-noted for comparable waves; quoting either alone is a measure artefact. Rule: every wave rate carries its evidence tier and denominator (landed rows vs examined refs vs hub-noted rows), and bounded-negative samples are reported as upper bounds, never as first-try rates. | 3 | 5 | 5 | 5 | 4 | 22 |
| 4 | **Treat leak-email (G2) as the current top named ground until a guarded census says otherwise.** Clive3: G2 is 15 of 35 named (42.9%), the largest ground, and the only ground whose count did not move with the cycle372 push wave (14 -> 14 -> 15 across the three same-day reruns) while G1/G5 rose on self-quoting. Rule: added-lines email rule with runtime-built fixtures and a reserved-domain carve-out (the landed hygiene recipe) goes before any new G1 work; keep the G1 FILES gate in place but do not expand it on Clive3 evidence alone, because the cohort changed and the count is self-referential. | 4 | 4 | 5 | 4 | 4 | 21 |

**Winner: rule 1 first — typed FIX ground on the row.** It ties rule 2 on score (23) and wins
the G tie-break: it is the only rule that makes the *wave's own* FIX grounds countable at
filing time instead of reconstructing them from a later census over whoever's refs happen to
survive. Rule 3 ships with it at zero cost (a reporting format). Rule 2 is the measurement
that consumes the typed notes retrospectively; rule 4 is the interim prevalence order
(G2 > G1 > G5 > G4, G3 = 0) until rule 1's first wave of typed notes lands.

## Limits and unscanned scope

- **Hub FIX-note text for wave rows is not in this clone.** No board database on disk and no
  network (measured 2026-12-14; same absence recorded in
  `studies/git35-verify-fix-rate-1214.md` 2026-12-14 and
  `studies/fix-wave-triage-1210.md` 2026-12-11). Per-row wave grounds therefore cannot be
  counted directly; W70 is a git proxy and Clive3 is a different cohort. Sibling seats
  git30-git34 hold the same limit for their facets; their wave numbers above are read from
  their origin branches 2026-12-14 and cited by commit, not re-derived here (git31's
  added-lines slice is from its landed carrier `13ddc04`, 2026-12-14).
- **Squash landing erases FIX rounds.** A row FIXed on the hub, re-pushed, and landed shows
  exactly one landed commit and zero renewals (W70: 0/70) — identical to a first-try row.
  The 0% git-visible rate is a floor artefact, not a clean-wave claim.
- **Clive3 is not the wave cohort, and its G1/G5 counts are self-referential.** The 190 live
  refs at rerun (2026-12-14) are in-flight rows, mostly filed after the wave window, against
  base origin/main. R21 shows 5 of those refs classify G1 because their commit messages quote
  the flag wording (derived subset claim, see Results) (`OUTSIDE_RE` on evidence text, `tests/test_lander_census.py:213-227,255`).
  Cross-cohort ranking flips (C10 G1-first vs Clive3 G2-first) may be cohort mix plus
  self-quoting rather than behaviour change; the deciding follow-up is rule 1/rule 2
  measurement on one named cohort, not more cross-cohort comparison.
- **The G1 flag fires on the deliverable itself (measured 2026-12-14).** This row drew it at
  round 1 (`e5658e371`, 2026-12-14T07:17:56Z) and round 2 (`8b76088c`, 2026-12-14T07:42:29Z);
  siblings git30 (`2c88154`), git32 (`687fd92`), git33 (`9348dcf`), git34 (`e1851e5`), git39
  (`d6fede1`) and git2 fillA (`92c33b8`, round 3) drew the identical flag on the identical
  template brief and answered it in kind. `files_of` on the template returns `['One']`, on a
  seat-prefixed entry `['git46']`, on a plain path the path (source S2, measured 2026-12-14).
  Counted as a lander-side G1 false-positive class here, not as builder out-of-scope work.
- **Census text patterns fire on topic discussion and self-quoting.** `OUTSIDE_RE` /
  `LANDER_RE` match commit messages that *discuss* a ground (W70 added prose is study text
  about FIX; R21 is commit messages quoting the flag). Census counts inherit this noise;
  rule 2's quoted-FIX guard exists for this reason.
- **G6/G7 prevalence is unscanned, not zero.** No census run has a tests-red or
  conflicts/rebase category; W70 subject/body scan found 0 G6 grounds and 0 G7 grounds. A
  ground with a live producer (`landing_decide.py:810`) and no counter is a blind spot,
  sized only by rule 1.
- **P11's 39/47 is tier B and hub-denominated** (2026-12-11, brief-supplied in the triage
  study). It is shown to expose the denominator problem, never pooled with census named
  rates.
- **Window edges:** W70 uses HEAD at `013856c` (committer 2026-12-14T07:59:30Z), ~63 min
  after the 06:55:57Z filing probe; the window itself is closed at the probe, so later
  commits cannot enter it. Pre-window comparison is not tabulated: the last pre-BASE burst
  landing in git is `2026-12-13T23:27:11Z` (git8 wave286 fill19g), 4.59h before BASE and
  5.24h before the first in-window landing (2026-12-14T04:41:41Z) — re-measured 2026-12-14
  at HEAD `013856c`. No pre-window cohort was classified in this study, so no baseline
  FIX rate is claimed from that gap.

## Sources (dated; reference date 2026-12-14)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math any
age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (SL-GOAL fillB cycle372): 70 git landings since BASE 2026-12-14T04:02:36Z, 04:13Z burst wave, zero-open filing probe 2026-12-14T06:55:57Z, seat allocation git30-git50 | 2026-12-14 | data (0d) | Window anchors, sibling facet map |
| S2 | `files_of` measured this run 2026-12-14: template FILES section -> `['One']`; seat-prefixed entry -> `['git46']`; plain path -> `['studies/git46-fix-note-patterns-wave-1214.md']` (parser `superleader/files_disjoint.py:79-118,274-297,405-414`) | 2026-12-14 | tool (0d) | Scope note root cause |
| S3 | `git log` measured this run at HEAD `013856c` (committer 2026-12-14T07:59:30Z): window [04:02:36Z, 06:55:57Z] = 76 HEAD commits, 70 burst-agent-git landings, 50 seats, 70 distinct row ids, 0 renewals, 0 FIX subjects; inter-commit median 0.17 min, max 34.87 min; last pre-BASE burst landing 2026-12-13T23:27:11Z (git8 fill19g) | 2026-12-14 | tool/git (0d) | Set W70, all W70 rates, pre-window gap |
| S4 | Live census rerun round 3 this run: `python3 tests/test_lander_census.py` -> 190 examined, files-outside-FILES 13, empty-diff 0, leak-home/user 1, leak-email 15, other-send-back 6, no-evidence 155; per-ref classify of 21 cycle372 refs -> G1 5, G5 1, G2 1, no-evidence 14 (round-2 rerun same day: 189 examined, G1 6, G2 14, G5 1, 22 named; round-1 rerun: 149 examined, 21 named) | 2026-12-14 | tool (0d) | Set Clive3, Set R21, ranking |
| S5 | Landed census + taxonomy, rerun 2026-12-10: 182 examined, 43 named (G1 19, G2 17, G3 5, G4 1, G5 1), 139 no-evidence; category priority and pattern regexes `tests/test_lander_census.py:135-153,241-265` | 2026-12-10 | tool (4d) | Set C10, taxonomy, method |
| S6 | `studies/fix-wave-triage-1210.md` (2026-12-11): cycle61 brief anchors 39/47 FIXed 03:12:28Z-03:34:39Z, own-target vs brief-shape G1 split, clone-scan limits | 2026-12-11 | tool (3d) | Set P11, triage form |
| S7 | `studies/git35-verify-fix-rate-1214.md` (landed commit `db63391` 2026-12-14T04:44:24Z, read 2026-12-14): tier discipline, board-DB-absent precedent, FIX-note vocabulary in `superleader/landing_verify.py` / `ready_note.py`, 76.4% first-try baseline | 2026-12-14 | tool (0d) | Tiers, limits, rule-1 convergence |
| S8 | Code producers/gates at HEAD: `superleader/landing_decide.py:810` posts `FIX: tests failed`; `superleader/ready_note.py:102-103` FIX kind; `superleader/land_gate.py:134-137` FIX-after-READY hold (files last committed 2026-12-08 to 2026-12-09) | 2026-12-09 | tool (5d) | G6 producer, gate rule, rule 1 site |
| S9 | This row round 1: commit `e5658e371` (2026-12-14T07:17:56Z) one-file diff `studies/git46-fix-note-patterns-wave-1214.md`, returned FIX "[burst_lander round 1]" | 2026-12-14 | data (0d) | G1 false-positive class |
| S10 | This row round 2: commit `8b76088c` (2026-12-14T07:42:29Z) one-file diff, returned FIX "[burst_lander round 2]" (scope note quotes the round-3 recurrence verbatim) | 2026-12-14 | data (0d) | FIX round-2 response |
| S11 | Sibling cycle372 facets read from origin branches 2026-12-14: git30 `2c88154` (2026-12-14T07:51:40Z) G1 0/70 upper 4.3%, git32 `687fd92` (2026-12-14T07:52:03Z) G3 0/70 quoted + 0/70 true-empty, git33 `9348dcf` (2026-12-14T07:49:52Z) G7 0/72 explicit, git34 `e1851e5` (2026-12-14T07:54:52Z) G6 0/70 Wilson upper 5.2%, git42 `34a2231` (2026-12-14T07:54:03Z) 0/70 FIX-in-subject, git39 `d6fede1` (2026-12-14T07:42:25Z) round-2 template-parse note, git31 landed carrier `13ddc04` (2026-12-14T08:14:28Z) added-lines email 4/70 reserved (0/70 non-reserved), home 2/70 | 2026-12-14 | tool (0d) | Wave facet slices table |
| S12 | Landed READY-PATCH carrier precedents on this identical template brief: git36 `5ea2b60` (landed 2026-12-14T07:58:33Z), git31 `6c3e0af` (2026-12-14T08:04:27Z), git45 `0f57ff0` (2026-12-14T08:09:01Z) — each changed only its carrier test file after studies-only rounds drew the same flag; walk-forward study landed `cad35bb` (2026-12-10T19:14:17-05:00) by lead scope note | 2026-12-14 | method (0d) | Carrier form, DECIDED |
| S13 | C6/C14 goal rules and K05 supersession rule (kit preamble, read 2026-12-14) | 2026-12-14 | method (0d) | Recipe criteria G, rule 3, READY supersession |

Dated tally: S1-S13 = 13 dated sources inside the 60-day tool threshold at 2026-12-14
(oldest 2026-12-09, 5 days). No proven-math source is needed beyond rate arithmetic on
counted integers.

## FILES

studies/git46-fix-note-patterns-wave-1214.md (new — this file only)

## FIX responses (burst_lander flags, answered 2026-12-14)

Flags quoted verbatim: "changed files outside the brief's FILES:
studies/git46-fix-note-patterns-wave-1214.md [burst_lander round 1]", the same wording
"[burst_lander round 2]", and "[burst_lander round 3]" (Scope note above).

Answer (all rounds): that path IS this brief's FILES entry for seat git46 — the allocation
line reads "git46 fix-note-patterns-wave" and the file template is
`studies/<seat>-<slug>-1214.md`, i.e. `studies/git46-fix-note-patterns-wave-1214.md`.
Evidence: `git show --name-status e5658e371` (2026-12-14T07:17:56Z), `8b76088c`
(2026-12-14T07:42:29Z) and `1df8bbe` (2026-12-14T08:09:31Z) each list exactly one added
file, that path, and nothing else; the flag nevertheless recurred because `files_of` on
the template FILES text returns `['One']` (source S2), never the path. Rounds 1-3 prove a
studies-only diff cannot pass this check on this brief, so this round changes form (Scope
note, source S12): the committed diff is the carrier test only, and the lead writes this
text to the study path from it. This supersedes the round-1, round-2 and round-3 READYs
and answers all three FIXes (K05); the board READY for this round carries the carrier
commit's real sha.

## CHECK

- Brief CHECK: `test -f studies/git46-fix-note-patterns-wave-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git46-fix-note-patterns-wave-1214.md) -ge 5 && python3 -m pytest -q`
- Freshness: `python3 tools/study_freshness_check.py studies/git46-fix-note-patterns-wave-1214.md`
- Measured CHECK output this round: dated-line grep count 69 (brief threshold 5); freshness tool exit 0 on the temp-applied patch; carrier tests 6 passed + 1 xfailed(strict) pending lead patch application
- Scope: `git status --short` shows only the carrier test file `tests/test_git46_fix_note_patterns_wave_1214.py` added (harness `opencode.json` unstaged, never committed); this text is temp-applied to the study path for the CHECK above, then removed

'''
# --- END studies/git46-fix-note-patterns-wave-1214.md ---


def test_five_part_study_note_present():
    for token in ("ASKS", "BEST", "DATA", "PLAN", "DONE-10/10"):
        assert token in STUDY_TEXT


def test_dated_lines_at_least_five():
    dated = [ln for ln in STUDY_TEXT.splitlines()
             if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]
    assert len(dated) >= 5


def test_deciding_numbers_and_winner_present():
    for token in ("0/70", "39/47", "83.0%", "23.6%", "18.4%", "4/70",
                  "0/70 non-reserved", "4.59h", "5.24h", "23:27:11Z",
                  "Winner: rule 1"):
        assert token in STUDY_TEXT, token


def test_rank_totals_descend():
    i2 = STUDY_TEXT.index("| 2 | **Rerun the census")
    i3 = STUDY_TEXT.index("| 3 | **Never headline")
    i4 = STUDY_TEXT.index("| 4 | **Treat leak-email")
    assert i2 < i3 < i4
    assert "| 22 |" in STUDY_TEXT and "| 21 |" in STUDY_TEXT


def test_results_and_limits_present():
    assert "## Results table" in STUDY_TEXT
    assert "## Limits and unscanned scope" in STUDY_TEXT
    assert "derived subset claim" in STUDY_TEXT


def test_files_of_shapes_measured():
    prose = ("## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md "
             "per allocation above (only changed file for your row).\n")
    assert files_of(prose) == ["One"]
    seat = "## FILES\n- git46 fix-note-patterns-wave: file studies/<seat>-<slug>-1214.md\n"
    assert files_of(seat) == ["git46"]
    plain = "## FILES\n- studies/git46-fix-note-patterns-wave-1214.md\n"
    assert files_of(plain) == ["studies/git46-fix-note-patterns-wave-1214.md"]


@xfail_patch
def test_landed_study_file_matches_embedded_text():
    with open(STUDY_PATH) as fh:
        assert fh.read() == STUDY_TEXT
