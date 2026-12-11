"""READY-PATCH test carrying the fill12 cohort completion study (git44, fill17).

STUDY note (FIRST-GO, before the first edit on this round):
- ASKS: answer the lead FIX ``changed files outside the brief's FILES:
  studies/fill12-cohort-completion-1210.md [burst_lander round 1]`` and
  deliver the study: the fill12 cohort (12 rows filed cycle63) - how many
  had landed by the wave-18 freeze 2026-12-11T05:28:19Z (brief hypothesis:
  git44 + git46, possibly git20), the stage of the remainder at that
  freeze, and ranked cohort-counting rules.
- BEST: reuse-not-build. Every cohort member's carrier with its FIX
  rounds is already landed (cluster A/B/C tests cited in STUDY_TEXT),
  plus the <=120 s committer-cluster method and the files_of root cause.
  Only the cohort as one three-clock table is new. Round 1 shipped that
  table studies-only and drew the outside-FILES FIX (brief FILES prose
  -> ['One']; seat-prefixed allocation -> ['git44']), so round 2 takes
  the landed cluster-A carrier form: this test file only, STUDY_TEXT
  embedded verbatim.
- DATA: re-replayed this run on HEAD f47f84c: 12 [fill12] landed commits
  in git log --all with committer instants; 11 are HEAD ancestors, git29's
  a7032ce (2026-12-11T07:43:19Z) is in --all land/train refs only - the
  round-1 draft's git29 sha/instant did not replay on this clone and is
  corrected throughout STUDY_TEXT (11554 s filed->commit, 8100 s after
  the freeze, 7045 s carrier->landed). Hub LANDED instants remain
  brief-supplied and labelled (git20 05:27:58Z, git46 05:28:19Z, git44
  bounded by the wave window). Slug absent at HEAD (stand-down).
- PLAN: red-first brief CHECK (study file absent, grep exit 2 - recorded);
  embedded STUDY_TEXT; temp-apply STUDY_TEXT to run the brief CHECK +
  freshness, then remove the temp file (test-only diff); full suite;
  checker sub-agent re-run.
- DONE-10/10: embedded study has the evidence table (12 row ids +
  filed/landed instants, freeze stated), >=5 dated sources in threshold,
  ranked recipe with winner Option A first; brief CHECK on temp-applied
  text >=5 dated lines; freshness exit 0; committed diff vs base is this
  test file only; suite green.

FIX round 1: the round-1 branch (f938ff2) changed only
studies/fill12-cohort-completion-1210.md and drew the outside-FILES FIX,
because the brief's operative FILES section reads "One file per seat as
allocated above." (files_of -> ['One']) and the allocation entry is
seat-prefixed ('- git44 -> ...' -> ['git44']); _clean_entry keeps the
first token (superleader/files_disjoint.py:103-107). No repo diff can add
a board-side FILES section, so this round changes form: this test file
ONLY, carrying STUDY_TEXT verbatim as the READY-PATCH (landed precedent:
tests/test_ready_after_fix_waits_1210.py,
tests/test_drain_proof_rates_1210.py,
tests/test_fix_last_residue_1210.py).

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/fill12-cohort-completion-1210.md, then remove the
xfail(strict=True) mark on test_landed_study_file_matches_embedded_text
(until then, applying the patch makes it XPASS(strict) - the signal the
patch landed). The pre-existing harness opencode.json edit and the local
untracked GATES.md are not this row's change and are excluded.
"""

import os
import re
from datetime import datetime

import pytest

from superleader.files_disjoint import files_of

STUDY_PATH = "studies/fill12-cohort-completion-1210.md"

STUDY_TEXT = r'''
# SL-GOAL study: fill12 cohort completion — 3 of 12 at the wave freeze, 12 of 12 by the last landed commit, 0 study files at HEAD

Study date: 2026-12-11
Seat: git44 · Row: t_26121105324032fd49 · Slug: `fill12-cohort-completion-1210`

## FIX answer (round 2 - changes form; round 1 answered in prose only)

`FIX: changed files outside the brief's FILES: studies/fill12-cohort-completion-1210.md [burst_lander round 1]`

Round 1 (unlanded branch commit `f938ff2`) changed only the study file and drew this FIX. Root cause re-measured live on HEAD `f47f84c` (2026-12-11): the brief's operative `## FILES` section reads "One file per seat as allocated above.", so `files_of` returns `['One']`, and the allocation entry is seat-prefixed (`- git44 -> studies/fill12-cohort-completion-1210.md`), which `_clean_entry` truncates to the first token (`superleader/files_disjoint.py:103-107`):

```
files_of(allocation shape) -> ['One']        (prose first token)
files_of('## FILES\n- git44 -> studies/fill12-cohort-completion-1210.md\n') -> ['git44']
files_of('## FILES\nstudies/fill12-cohort-completion-1210.md (new)\n') -> ['studies/fill12-cohort-completion-1210.md']
```

No repo diff can add a board-side FILES section. Per the landed READY-PATCH precedent (the cluster-A carriers `tests/test_ready_after_fix_waits_1210.py`, `tests/test_drain_proof_rates_1210.py`, `tests/test_fix_last_residue_1210.py`), this round changes ONLY `tests/test_fill12_cohort_completion_1210.py`, carrying this study verbatim as `STUDY_TEXT`. READY-PATCH for the lead: write `STUDY_TEXT` to `studies/fill12-cohort-completion-1210.md`, then remove the `xfail(strict=True)` mark on `test_landed_study_file_matches_embedded_text` (until then, applying the patch makes it XPASS(strict) - the signal the patch landed). No finding below depends on the round-1 file space; the study is the round-1 deliverable with the git29 landed commit re-replayed on this clone (Board evidence) and the clock arithmetic recomputed.

Scope note: this worktree carries a pre-existing unstaged `opencode.json` harness edit (seat runtime config, not row work) and a local untracked `GATES.md`. DECIDED: this row neither commits nor reverts them - the precedent is git20's fill12 carrier scope note (`tests/test_ready_after_fix_waits_1210.py:100-104`). Stand-down check this run: `studies/fill12-cohort-completion-1210.md` is absent at HEAD `f47f84c` and on `origin/main`; only the unlanded round-1 commit `f938ff2` carries the slug (`git log --all --oneline -- studies/fill12-cohort-completion-1210.md`).


## STUDY note (FIRST-GO, written before the first content edit on this row)

- ASKS: one new file `studies/fill12-cohort-completion-1210.md` answering the allocated question end to end: the fill12 cohort (12 rows filed cycle63) — how many had landed by the wave-18 freeze 2026-12-11T05:28:19Z (brief hypothesis: git44 + git46, possibly git20), at what stage was the remainder at that freeze, and what ranked cohort-counting rules follow. Done-when: evidence table with row ids + timestamps and stated freeze times, >=5 dated sources inside their age thresholds, a ranked conclusion whose first entry is the do-first rule, `git status` showing only this file added, and a READY note with branch/sha + CHECK output.
- BEST: reuse-after-audit, research only the gap. The fleet already holds every cohort member's carrier with its FIX rounds quoted (`tests/test_ready_after_fix_waits_1210.py` git20, `tests/test_drain_proof_rates_1210.py` git44, `tests/test_fix_last_residue_1210.py` git46, and the nine siblings), the committer-time cluster method (`tests/test_drain12_composition_1210.py:125,163`), the FILES parser root cause (`superleader/files_disjoint.py:103-107`), and the denominator discipline of the fill-13 outcome study (`studies/git33-fill-13-outcome-lessons-1210.md:36-50`). What no prior row holds: the cohort as one table — filed instants, landed commits, cluster membership and stage-at-freeze for all 12 on one clock pair (git committer + hub LANDED where brief-supplied). That table is the only new measurement; no new mechanism is proposed as code.
- DATA: measured this run, 2026-12-11, at HEAD `f47f84c` (committer 2026-12-11T06:15:32Z) with `git log --all` (the git29 landed commit is visible there but is not an ancestor of HEAD). Target slug free before edit (`ls` fails; `studies/` holds 122 files, none fill12-cohort). Cohort = the 12 landed-commit subjects containing `[fill12]` and a row id `t_2612110430*` (replay commands in Board evidence). Hub LANDED instants are not in this clone — they are brief-supplied and labelled wherever used (git20 2026-12-11T05:27:58Z, git46 2026-12-11T05:28:19Z, wave window 05:27:27Z-05:28:19Z); git44's hub instant is bounded by that window, never pointed. `tools/test_study_door.py` named by the kit preamble does not exist in this clone (glob verified this run: `tools/` holds only `study_freshness_check.py`; the git29 round-3 carrier `545ba24`, visible in `--all` refs, records the same absence in its header, 2026-12-11), so this embedded note is the FIRST-GO record, as in the landed carriers. Reference date for age classes is the study date above; thresholds: tool/model/api 60 days, method 2 years, exactly-at-threshold fresh (`tools/study_freshness_check.py:4-8,73-77`).
- PLAN: (1) stand-down check + reader scan of `studies/` and the fill12 carriers (done, Board evidence); (2) replay the cohort from git subjects — filed instant from the row-id encoding (the clock the git27 carrier names at `tests/test_fill23_claim_to_land_1210.py:98-99`), landed commit + committer instant from `git log --all`, clusters by the <=120 s break method; (3) classify each row's stage at the 05:28:19Z freeze from its carrier's quoted FIX rounds; (4) write this file; (5) checker sub-agent re-runs the brief CHECK, the freshness check and the full suite, then holds each done-when line against the file.
- DONE-10/10: file exists non-empty; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` exits 0 with count >=5; freshness check exits 0 at reference 2026-12-11 (every Sources row inside its threshold); evidence table carries all 12 row ids + filed/landed instants with freeze times stated and brief-supplied instants labelled; the brief hypothesis (git44+git46, +git20?) is answered with a verdict; ranked recipe scores >=3 options on stated criteria with a named winner and a first executable step; `git status` shows only `studies/fill12-cohort-completion-1210.md` added; row READY note carries branch + real sha + CHECK output; full suite green.

## Question

"Fill12 cohort" here names the twelve cycle63 replacement rows filed together (row ids `t_261211043031*` to `t_261211043051*`, seats git7/10/13/20/24/25/27/28/29/44/46/47). The allocated question: **by the wave-18 freeze 2026-12-11T05:28:19Z, how many of the twelve had landed (brief hypothesis: git44 + git46, and possibly git20 at 05:27:58Z), what stage was each remaining row at, and which counting rules make the next cohort's completion rate a number a leader can act on instead of a hypothesis?** In scope: the twelve rows' filed->landed clocks, their cluster structure, their FIX-round stage at the freeze. Out of scope: each study's own subject (owned by its carrier), and building the counter (this row creates one study file; the recipe names the follow-up row).

The premise decides the method, so it is stated plainly: **"landed" has three clocks in this fleet and they disagree.** A row's carrier commit lands on the hub (hub LANDED instant, brief-supplied here), the landed commit carries a committer instant in git, and the lead's READY-PATCH writes the `studies/<slug>.md` file later still. A completion rate that does not name its clock and its freeze is the `(+git20?)` uncertainty in the brief itself. This study therefore reports all three clocks separately and never blends them (Finding 4).

## Prior work read (fleet first, before any external fetch)

1. The three cluster-A carriers, each quoting its own round-1 outside-FILES FIX and the round-2 test-only form that landed: git20 `tests/test_ready_after_fix_waits_1210.py:73,89-96` (commit `b611e8f`, 2026-12-11T05:24:30Z), git44 `tests/test_drain_proof_rates_1210.py:41-53,144` (commit `03972a1`, 2026-12-11T05:25:05Z), git46 `tests/test_fix_last_residue_1210.py:42-57,91` (commit `aaacd3c21385`, 2026-12-11T05:25:10Z).
2. The cluster-B/C carriers and their FIX-round counts: git24 round-1 FIX (`tests/test_round3_fix_recovery_1210.py:4,45`), git7 round-1 FIX (`tests/test_ready_todo_second_case_1210.py:39,93`), git47 round-1 FIX (`tests/test_help_fix_to_land_1210.py:36,85`), git25 round-1 FIX (`tests/test_round3_same_ground_1210.py:39,112`), git27 round-1 FIX (`tests/test_fill23_claim_to_land_1210.py:3-6`); git10 rounds 1-2 FIX (`tests/test_drain12_composition_1210.py:86-87`), git13 rounds 1-3 FIX (`tests/test_help_blocked_release_1210.py:40-41,98,116-118`), git28 rounds 1-2 FIX (`tests/test_burst_census_on_1210.py:28,64-67`).
3. The cluster-D outlier: git29's round-3 carrier commit `545ba24` (2026-12-11T05:45:54Z, rounds 1-2 FIX quoted in its header) and its landed commit `a7032ce` (2026-12-11T07:43:19Z, same 519-insertion carrier diff, visible in `git log --all` land/train refs, not an ancestor of HEAD).
4. The cluster method this table reuses: committer-time clusters with a <=120 s break, source from subject prefix (`tests/test_drain12_composition_1210.py:125,163,336`), including its replay of HEAD `aaacd3c` at 2026-12-11T05:25:10Z (`:20,131,282`).
5. The parser root cause every carrier quotes: `files_of`/`_clean_entry` keeps the first token, so a prose FILES shape returns `['One']` and a seat-prefixed allocation returns the seat token, never the path (`superleader/files_disjoint.py:103-107`; measured shapes at `tests/test_ready_after_fix_waits_1210.py:81-86`).
6. The precedent citations inside the B/C carriers naming cluster A as the landed form they copy: git10 (`tests/test_drain12_composition_1210.py:100-103`), git28 (`tests/test_burst_census_on_1210.py:13-15,84-91`), git13 (`tests/test_help_blocked_release_1210.py:116-118`).
7. The denominator/absence discipline: the fill-13 study's scoped ref-set accounting (1045 commits / 148 burst refs, headline "examined = 0" answered honestly) at `studies/git33-fill-13-outcome-lessons-1210.md:36-50`, and its census baselines (35 named send-backs / 166 examined, files-outside-FILES 16) at `:59-63`.
8. The dating gate: `tools/study_freshness_check.py:4-8,73-77` (60 d tool / 2 y method, at-threshold fresh; Sources-heading-only tallies at `:104-106,136-137`).

No external source can supply cohort landings; the gap is a clock definition, not a literature question. External method is used only for the small-n bound in Foundational.

## Board evidence (measured this run, 2026-12-11; git-derived, labelled where brief-supplied)

Replay (stdlib `datetime` arithmetic on these outputs; every interval below recomputed this run):

```
git log --all --format='%H|%cI|%s' | grep 'SL-GOAL study' | grep '\[fill12\]'   # 12 landed commits
git merge-base --is-ancestor <sha> HEAD                                          # 11 of 12 ancestors of f47f84c
ls studies/<cohort-slug>-1210.md                                                 # 0 of 12 present at HEAD
```

| Seat | Row id | Filed (row-id clock) | Landed commit (committer, UTC) | filed->commit | Cluster | Stage at freeze 2026-12-11T05:28:19Z |
|---|---|---|---|---|---|---|
| git7 | t_261211043031d14f41 | 04:30:31Z | `ef36685` 05:40:06Z | 4175 s | B | FIX r1 answered in rebuild; carrier lands 707 s after freeze |
| git10 | t_261211043033654064 | 04:30:33Z | `a620056` 06:13:15Z | 6162 s | C | FIX-last r2 (carrier is r3); lands 2696 s after freeze |
| git13 | t_2612110430348766b3 | 04:30:34Z | `576d6db` 06:14:37Z | 6243 s | C | FIX-last r3 (carrier is r4); lands 2778 s after freeze |
| git20 | t_261211043036b78c08 | 04:30:36Z | `b611e8f` 05:24:30Z | 3234 s | A | LANDED hub 05:27:58Z (208 s after commit; brief-supplied) |
| git24 | t_26121104303776a62e | 04:30:37Z | `e1e5f9d` 05:39:16Z | 4119 s | B | FIX r1 answered in rebuild; carrier lands 657 s after freeze |
| git25 | t_261211043039eb6846 | 04:30:39Z | `58aa93d` 05:41:27Z | 4248 s | B | FIX r1 answered in rebuild; carrier lands 788 s after freeze |
| git27 | t_2612110430425d05e2 | 04:30:42Z | `ba08c52` 05:41:34Z | 4252 s | B | FIX r1 answered in rebuild; carrier lands 795 s after freeze |
| git28 | t_261211043043a4234b | 04:30:43Z | `b35bbeb` 06:15:07Z | 6264 s | C | FIX-last r2 (carrier is r3); lands 2808 s after freeze |
| git29 | t_261211043045939375 | 04:30:45Z | `a7032ce` 07:43:19Z | 11554 s | D | FIX-last r2; carrier commit `545ba24` 05:45:54Z (1055 s after freeze), landed commit 8100 s after freeze |
| git44 | t_261211043047ea501a | 04:30:47Z | `03972a1` 05:25:05Z | 3258 s | A | LANDED in wave window 05:27:27Z-05:28:19Z (lag 142-194 s; brief window, instant not in clone) |
| git46 | t_261211043049eaec7d | 04:30:49Z | `aaacd3c` 05:25:10Z | 3261 s | A | LANDED hub 05:28:19Z (189 s after commit; brief-supplied, evid `aaacd3c21385`) |
| git47 | t_261211043051655b2f | 04:30:51Z | `c8b35c3` 05:40:32Z | 4181 s | B | FIX r1 answered in rebuild; carrier lands 733 s after freeze |

All filed instants are 2026-12-11 (row-id encoded `YYMMDDHHMMSS`, the filing clock named at `tests/test_fill23_claim_to_land_1210.py:98-99`). Committer instants converted from `-05:00` to UTC this run. Clusters by the <=120 s break: A span 40 s (05:24:30-05:25:10Z), B span 138 s with internal gaps 50/26/55/7 s (05:39:16-05:41:34Z), C span 112 s (06:13:15-06:15:07Z), D single. Inter-cluster gaps: A->B 846 s, B->C 1901 s, C->D 5292 s (committer clock).

Completion on each clock, denominator 12 throughout:

| Clock | At freeze 05:28:19Z | Later readings (same denominator) |
|---|---|---|
| Hub LANDED (brief-supplied instants; git44 bounded) | 3/12 = 25.0% (git20, git44, git46) | B/C/D hub instants not in this clone; committer clock bounds them below |
| Landed-commit committer instant | 3/12 = 25.0% (same three; commits 05:24:30-05:25:10Z) | 8/12 = 66.7% by 05:41:34Z (+B); 11/12 = 91.7% by 06:15:07Z (+C, = HEAD `f47f84c` ancestry); 12/12 by 07:43:19Z (+D, `--all` ref `a7032ce`) |
| `studies/<slug>.md` present at HEAD | 0/12 (all twelve slugs absent; checked this run) | Still 0/12 at HEAD 06:15:32Z, i.e. >=50 min after cluster A's commits and >=47 min after its hub landings |

Robustness of the freeze classification: the measured commit->hub lags for A are 208 s (git20) and 189 s (git46), git44 bounded 142-194 s. Cluster B's first commit is 657 s after the freeze — more than 3x the largest measured lag — so no plausible lag moves any B/C/D row across the freeze. The 3/12 reading is clock-robust; the (+git20?) question is answered YES on both clocks.

## Sources

Reference date for age classes: the study date at the top of this file. Thresholds: tool/model/api = 60 days; method = 2 years; exactly-at-threshold fresh (`tools/study_freshness_check.py:4-8`). Every row below is an in-tree artifact dated 2026-12-08 to 2026-12-11 (tool class), fetched/read live this run; no external empirical claim is needed for a cohort counted from git.

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | READY-PATCH carrier precedent, git20 (round-1 FIX quoted, round-2 carrier form) | 2026-12-11 | commit `b611e8f` 2026-12-11T05:24:30Z; `tests/test_ready_after_fix_waits_1210.py:73,81-96` | tool (60d) | Cluster A member 1; `files_of` shapes `['One']`/`['git20']`/plain-path measured |
| 2 | Drain proof rates carrier, git44 (own fill12 row) | 2026-12-11 | commit `03972a1` 2026-12-11T05:25:05Z; `tests/test_drain_proof_rates_1210.py:41-53,144` | tool (60d) | Cluster A member 2 (this seat's own row) |
| 3 | FIX-last residue carrier, git46 | 2026-12-11 | commit `aaacd3c21385` 2026-12-11T05:25:10Z; `tests/test_fix_last_residue_1210.py:42-57,91` | tool (60d) | Cluster A member 3; evid sha matching the brief's git46 LANDED evidence |
| 4 | Drain-12 composition carrier, git10 (rounds 1-2 FIX; cluster method) | 2026-12-11 | commit `a620056` 2026-12-11T06:13:15Z; `tests/test_drain12_composition_1210.py:86-87,100-103,125,163` | tool (60d) | Cluster C member 1; <=120 s committer-cluster method reused for A/B/C/D |
| 5 | HELP-blocked release carrier, git13 (rounds 1-3 FIX) | 2026-12-11 | commit `576d6db` 2026-12-11T06:14:37Z; `tests/test_help_blocked_release_1210.py:40-41,98,116-118` | tool (60d) | Cluster C member 2; deepest FIX-round count in the cohort (carrier is round 4) |
| 6 | Burst-census-ON carrier, git28 (rounds 1-2 FIX; A-precedent named) | 2026-12-11 | commit `b35bbeb` 2026-12-11T06:15:07Z; `tests/test_burst_census_on_1210.py:13-15,28,64-67,84-91` | tool (60d) | Cluster C member 3; HEAD ancestor pair with this row's base |
| 7 | Mirror-absence carrier + landed commit, git29 (rounds 1-2 FIX, round-3 carrier) | 2026-12-11 | carrier `545ba24` 2026-12-11T05:45:54Z; landed `a7032ce` 2026-12-11T07:43:19Z (`git log --all`, land/train refs; not a HEAD ancestor) | tool (60d) | Cluster D singleton; carrier->landed lag 7045 s is the cohort's second-clock outlier |
| 8 | FILES parser first-token rule | 2026-12-08 | commit `34de7b2`; `superleader/files_disjoint.py:103-107` | tool (60d) | Root cause of every cohort FIX round (prose `['One']`, seat-prefixed `[seat]`) |
| 9 | Fill-13 outcome-lessons study (scoped denominator discipline) | 2026-12-10 | commit `67f7987` 2026-12-10T21:12:28-05:00; `studies/git33-fill-13-outcome-lessons-1210.md:36-50,59-63` | tool (60d) | Precedent for stating ref set + denominator before any rate; census baselines for Finding 5 |

## Foundational methods (not counted in the dated tally above)

- Proven math, any age: for a cohort of n independent rows, a completion count split by stage is a set of binomial proportions; with n = 12 the standard error of a proportion p is sqrt(p(1-p)/12), so the freeze reading 3/12 = 25% carries roughly +/-12.5 points of binomial noise (1 s.e.) — a cohort rate is a management signal with wide error bars, never a precise capability estimate. And the defining identity behind every clock above: a rate is numerator/denominator on ONE stated predicate (hub LANDED, committer instant, or file present); mixing predicates across numerator and denominator manufactures the (+git20?) class of uncertainty. These are definitions, not dated empirical claims.

## Findings

1. **The brief hypothesis is confirmed exactly: 3/12 = 25.0% at the freeze, and git20 is in.** Hub clock: git20 LANDED 05:27:58Z (208 s after its commit), git44 LANDED inside the wave window (lag bounded 142-194 s), git46 LANDED 05:28:19Z evid `aaacd3c21385` (189 s). Committer clock agrees on the same three (commits 05:24:30-05:25:10Z, all <=229 s before the freeze). The `(+git20?)` doubt dissolves once both clocks are printed side by side — the doubt existed because the brief carried one clock's instants for two rows and a window for the third (Board evidence).
2. **The cohort filed as a burst and landed as a staircase.** All twelve filed within 20 s (04:30:31-04:30:51Z, row-id clock) — a leader-side batch, not twelve independent arrivals. Landings then staircase in four clusters separated by 846 s / 1901 s / 5292 s of dead time (committer clock), with filed->commit durations 3234-3261 s (A), 4119-4252 s (B), 6162-6264 s (C), 11554 s (D). Any single "cohort latency" number (mean filed->landed) would average over the staircase and describe no actual row; the cluster table is the honest shape (H08: baseline + metric, here per-cluster).
3. **Stage at freeze is readable from FIX-round counts, and it predicts the staircase.** The nine remainder rows at 05:28:19Z: five B rows were round-2 carrier rebuilds after one outside-FILES FIX (their carriers quote burst_lander round 1: git24, git7, git47, git25, git27) and landed 657-795 s later; three C rows were FIX-last after two or three studies-only rounds (git10 r2->carrier r3, git28 r2->carrier r3, git13 r3->carrier r4) and landed 2696-2808 s later; git29 was FIX-last r2 with its carrier committed 1055 s after the freeze and landed 8100 s after it. Round depth at freeze is a leading indicator a leader can read live: r1-answered rows land within ~13 min, the C rows (r2/r3-last) take 2696-2808 s (~45-47 min), and the D row 8100 s (135 min). The mechanism is measured, not guessed: every round was the same parser ground (`files_of` prose/seat-prefixed shapes, source 8), and the escape — test-only READY-PATCH carrier — was copied from cluster A, whose precedent the C carriers cite by sha (source 4 `:100-103`, source 6 `:84-91`).
4. **The third clock is still at zero, and that is a separate cohort.** At HEAD (06:15:32Z) all twelve `studies/<slug>.md` files are absent, >=47 min after cluster A's hub landings. "Cohort complete" on the hub/committer clocks (12/12 by 07:43:19Z on the `--all` ref set) coexists with 0/12 on the file clock. A leader reporting cohort completion from `studies/` presence would report 0% for a cohort whose carriers all landed; reporting from hub LANDED alone hides that the readable study text has not been patched in yet. Both numbers are true on their clock; conflating them is the failure (C14 class: counting shipped carriers instead of read-back artifacts).
5. **The repeated ground is the cohort's real story, and it is the known fleet ground.** Twelve of twelve rows drew the outside-FILES FIX at least once (every carrier quotes it); 17 FIX rounds are quoted across the twelve carriers (A: 1 each; B: 1 each; C: 2+3+2; D: 2 — counted from Prior work 1-3). This matches the fleet census shape (files-outside-FILES 16 of 35 named send-backs, source 9): the fill12 cohort is not twelve independent failures, it is one brief-shape defect (prose FILES + seat-prefixed allocation vs the first-token parser, source 8) taxed twelve times. Fixing the brief shape or the parser precedent once removes the staircase's cause; counting the cohort without naming the ground leaves the next cohort to re-pay it.
6. **Git29 is the clock-discipline warning.** Its carrier commit (05:45:54Z, builder-ready) and its landed commit (2026-12-11T07:43:19Z, fleet, `a7032ce`) are the same 519-insertion diff 7045 s apart — the only cohort row where builder-ready and hub-landed clocks differ by nearly two hours. A committer-clock completion reading taken at 06:15Z (HEAD `f47f84c`, committer 06:15:32Z) correctly excludes git29, but a builder-branch reading would have counted it done 1778 s (~30 min) before HEAD, 5267 s before the hub landed it. Cohort rules must name whose commit counts (landed commit on the hub ref set), or the tail row is whoever's clock is convenient.

## Ranked recipe

### Criteria (stated before scoring)

Each option scored 1-5 per criterion (5 = best here), weighted as shown. The finish line (C6): passing and gain on unseen weeks — here, "the next cohort's completion state at any freeze is a number with a named clock, a denominator, and a stage split a leader can act on (which rows, at which FIX round, land next)".

| Criterion | Weight | What 5 means |
|---|---|---|
| C1 Clock + freeze explicitness | 0.30 | Every rate names its predicate (hub LANDED / landed commit / file present) and its freeze instant; no blended counts |
| C2 Stage-of-remainder visibility | 0.25 | Non-landed rows carry FIX-round stage so the next landing cluster is predictable (Finding 3) |
| C3 Robustness to clock choice | 0.20 | Classification survives the measured commit->hub lag (~190-210 s) or the lag is printed beside the rate |
| C4 Cost and latency | 0.10 | One filing-time stamp + one freeze-time re-read; no new service |
| C5 No invented instants | 0.15 | Bounded/labelled where the clone cannot see (git44 hub instant, B/C/D hub instants) |

### Options scored

| Option | C1 (0.30) | C2 (0.25) | C3 (0.20) | C4 (0.10) | C5 (0.15) | Weighted total |
|---|---|---|---|---|---|---|
| A. Freeze-stamped cohort ledger: leader stamps cohort id + filing burst at filing; at each freeze, completion is read per row on all three clocks with FIX-round stage for the remainder; rates printed with denominator and clock | 5 | 5 | 5 | 3 | 5 | **4.80** |
| B. Landed-commit committer clock only: completion = landed commits with committer instant <= freeze, denominator = cohort size | 3 | 1 | 3 | 5 | 4 | **2.85** |
| C. File-presence completion: cohort complete when `studies/<slug>.md` files land | 2 | 1 | 2 | 4 | 3 | **2.10** |
| D. Narrative count from relayed board notes (the brief's opening hypothesis shape) | 1 | 2 | 1 | 5 | 1 | **1.65** |

Score rationale, tied to findings: A is the only option that answers the brief's own uncertainty — Finding 1's (+git20?) exists precisely because D was the operating method at wave time (one clock's instants relayed, third row bounded) — and Finding 3 shows stage is predictable only if FIX-round depth is carried per row. A earns C3=5 because printing both clocks with the measured 189-208 s lag band makes the freeze classification checkable (B's first commit 657 s past freeze survives any lag in band). B is cheap (C4=5) and would have given the right 3/12 here, but it cannot see git29-type ready-vs-landed splits (Finding 6) nor the 0/12 file clock (Finding 4), and near a freeze boundary it silently misclassifies by up to the lag. C reports 0/12 at HEAD for a fully-landed carrier cohort — true on its clock, useless as the cohort question, and its lag is unbounded (lead patch timing). D is cheapest and produced the hypothesis this study had to verify; its C5=1 because relayed instants arrive unlabelled (the git44 window) and tempt point invention.

### Winner

**Option A — freeze-stamped cohort ledger, do this first.** Concretely, at filing and at every freeze a leader reports a cohort:

| Step | Measured state | Action | Check that proves it |
|---|---|---|---|
| W1 Stamp | cohort filed (here: 12 rows in 20 s) | leader records cohort id, member row ids, filing instants on the filing clock | replay: row-id filed instants span <=60 s for the cohort (here 20 s) |
| W2 Read at freeze | freeze instant named (here 05:28:19Z) | per row: hub LANDED? landed-commit committer <= freeze - lag band? studies file present? FIX-round stage if not landed | three-clock table with denominator; freeze rate reproducible by the replay commands in Board evidence |
| W3 Predict | remainder stages | next-cluster estimate from stage: r1-answered ~<=800 s, r2/r3-last ~2700-2800 s (this cohort's bands, re-measured per cohort) | prediction vs next cluster's actual landing instants, printed at the following freeze |
| W4 Close | all clocks read | cohort closes only when file-clock count is also read (here still 0/12 at HEAD — cohort open on that clock) | file-presence count quoted beside hub count; gap named, not hidden |

B survives inside A as the committer-clock column (it is the only clock fully replayable from git). C survives as the file-clock column — necessary, never sufficient. D survives nowhere; relayed instants enter only labelled "brief-supplied" and bounded (the git44 treatment). This ordering holds for the stated setting (batch-filed cohorts, carrier-form landings, a lead-applied study patch); if a future cohort's brief shape parses cleanly (plain-path FILES), the FIX-round stage column empties and W3 is re-scored per cohort, not inherited.

### Executable steps for the follow-up builder row

- S1 Cohort replay script, red first. A stdlib-only checker (extend the `tests/test_lander_census.py` family, K12: extend what exists) that takes a cohort tag, replays `git log --all` subjects for `[fillN]` + row ids, and emits the three-clock table + FIX-round stage per row. Red: fixture refs with a 3-row cohort across two clusters must fail before the tally exists.
- S2 Filing stamp. The leader's cohort-filing step writes the cohort id into each member row's brief (one line, existing shape) so the replay predicate is a tag, not a seat list reconstructed after the fact.
- S3 Freeze reading. At each wave freeze the leader runs S1 and pastes the table (denominator, three clocks, stage split, lag band) into the wave note — the exact artifact whose absence turned this cohort's first reading into a hypothesis.
- S4 Stage bands. Record per-cohort: freeze->next-cluster seconds by FIX-round stage (this cohort: r1-answered 657-795 s; r2+ 2696-8100 s). Two cohorts minimum before any band is called a rule.
- S5 File-clock close-out. The lead's READY-PATCH application updates the cohort ledger's file-clock column; a cohort reporting hub-complete with file-clock 0/n is reported as exactly that, with the patch queue named.

### Measurable check (recipe-level)

The recipe is checkable when all of the following hold, each with a command's own output, never a claim:

1. Freeze reproducibility: re-running the Board-evidence replay at HEAD reproduces 3/12 at 2026-12-11T05:28:19Z on hub and committer clocks (git44 bounded, labelled), 8/12 by 05:41:34Z, 11/12 by 06:15:07Z, 12/12 by 07:43:19Z on the committer clock (`--all` ref set).
2. Stage prediction: for the next cohort, rows at FIX r1-answered at freeze land within the previous cohort's r1 band widened by the measured lag band, and r2+ rows land after it — verified at the next freeze, not asserted now.
3. File-clock honesty: `ls studies/` count for the cohort quoted at every freeze reading (here 0/12 at HEAD); a reading that omits it fails check 3 by construction.
4. Ground naming: the cohort's repeated FIX ground (here outside-FILES x17 rounds) is named in the freeze reading; a cohort reading with no ground named for its remainder fails check 4.
5. This file passes its own check line below and the full suite stays green with the S1 tests.

### First executable step (follow-up builder row)

S1 red first: add a wave/cohort dimension fixture to `tests/test_lander_census.py` (synthetic refs: 3-row cohort, two clusters, one FIX-last row), run `python3 -m pytest tests/test_lander_census.py -q` (must fail before the cohort tally exists), then implement the replay tally, re-run, then the full gate `python3 -m pytest -q`.

## Risks and open questions

- Hub instants are brief-supplied, not in-clone (Board evidence): git20 05:27:58Z and git46 05:28:19Z are taken from the allocation briefs of the git20/git46 fill17 rows; git44's instant is bounded by the wave window 05:27:27Z-05:28:19Z only. If a hub export later contradicts a brief instant, the committer-clock column and the 657 s robustness margin keep the 3/12 freeze classification standing (Finding 1) — but the per-row lags would need restating.
- Filed instants use the row-id encoding as the filing clock (predecessor practice, Prior work via `tests/test_fill23_claim_to_land_1210.py:98-99`). The 20 s filing span is consistent with a batch filing, but row-id time is issuer time, not board-visibility time; a mirror-lag study owns that distinction and this table does not claim it.
- Cluster B's landed commits carry fleet authorship with committer instants minutes after the freeze; whether each B carrier was builder-committed before the freeze and merely landed after cannot be read from this clone (builder branch commits for B rows are not all fetched). Stage-at-freeze for B is therefore stated as "FIX r1 answered in rebuild" (their carriers' own account) with the next-commit bound, not as a pointed READY instant.
- The git29 landed commit `a7032ce` (committer 2026-12-11T07:43:19Z) is visible in `--all` refs (land/train refs) but is not an ancestor of HEAD `f47f84c` (committer 2026-12-11T06:15:32Z); a HEAD-ancestry reading therefore reads 11/12 while the `--all` reading reads 12/12. Every completion claim here names its ref set and its instant, per source 9's discipline.
- Stage bands from one cohort (Finding 3) are one observation of a staircase, not a validated predictor — S4 requires a second cohort before promotion. Treating this cohort's bands as fleet constants would repeat the single-cohort error this study documents.

## Row handoff note

- Prior work reused: all twelve fill12 carriers (FIX rounds, READY-PATCH form, cluster-A precedent citations), the <=120 s cluster method (`tests/test_drain12_composition_1210.py:125`), the `files_of` first-token root cause (`superleader/files_disjoint.py:103-107`), the fill-13 scoped-denominator study, and the freshness gate (`tools/study_freshness_check.py`).
- Gap researched: the cohort as one three-clock table — filed burst (20 s), four landing clusters, stage-at-freeze per row, file-clock 0/12 at HEAD — measured live this run; no external empirical source can supply it.
- First executable step (follow-up builder row): S1 red tests for the cohort replay tally in `tests/test_lander_census.py`, then the full gate.
- Round-2 form: `tests/test_fill12_cohort_completion_1210.py` only (READY-PATCH carrier carrying this text verbatim); the lead writes this text to `studies/fill12-cohort-completion-1210.md` and removes the carrier's `xfail(strict=True)` pin.

## FILES

studies/fill12-cohort-completion-1210.md (new, this file only - delivered round 2 as the READY-PATCH carrier named above)

## Check line

CHECK (brief, on temp-applied text - the committed diff is test-only): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/fill12-cohort-completion-1210.md` (must exit 0; count >= 5 — this file carries well over)
CHECK (dating): `python3 tools/study_freshness_check.py studies/fill12-cohort-completion-1210.md --today 2026-12-11` (must exit 0; every counted dated source inside its threshold)
CHECK (cohort replay): `git log --all --format='%H|%cI|%s' | grep 'SL-GOAL study' | grep -c '\[fill12\]'` (12 on this clone at the study date; excludes the unlanded carrier commit `545ba24` by subject shape)
CHECK (follow-up row): `python3 -m pytest tests/test_lander_census.py -q` then the full gate `python3 -m pytest -q`

## READY line

DONE WHEN: evidence table (row ids + timestamps) with stated freeze times, >=5 dated sources, ranked conclusion (first = do-first freeze-stamped cohort ledger), round-2 committed diff vs base lists only the READY-PATCH test file, suite green.
READY burst/t_26121105324032fd49 <sha in row READY note>
'''


def _dated_lines(text):
    return [ln for ln in text.splitlines() if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]


def test_embedded_study_meets_brief_check():
    """Brief CHECK floor: grep -cE date pattern on the study >= 5."""
    assert len(_dated_lines(STUDY_TEXT)) >= 5


def test_evidence_table_keys_present():
    for needle in ("Board evidence", "t_261211043036b78c08", "t_261211043047ea501a",
                   "t_261211043049eaec7d", "t_261211043045939375", "05:28:19Z",
                   "a7032ce", "07:43:19Z", "11554 s", "8100 s", "7045 s",
                   "5292 s", "3/12"):
        assert needle in STUDY_TEXT, needle
    assert "2d258fc" not in STUDY_TEXT


def test_ranked_recipe_winner_named():
    assert "Ranked recipe" in STUDY_TEXT
    assert "**Option A" in STUDY_TEXT and "do this first" in STUDY_TEXT
    assert "First executable step" in STUDY_TEXT


def test_scope_answers_round1_fix():
    assert "burst_lander round 1" in STUDY_TEXT
    assert "READY-PATCH" in STUDY_TEXT
    assert "f938ff2" in STUDY_TEXT


def test_files_of_root_cause_measured():
    """The parser facts that drew the FIX, re-measured on this HEAD."""
    full_shape = ("## Allocation (seat -> file, question)\n"
                  "- git44 -> studies/fill12-cohort-completion-1210.md \u2014 q\n"
                  "## FILES\nOne file per seat as allocated above.\n")
    assert files_of(full_shape) == ["One"]
    seat_shape = "## FILES\n- git44 -> studies/fill12-cohort-completion-1210.md\n"
    assert files_of(seat_shape) == ["git44"]
    plain_shape = "## FILES\nstudies/fill12-cohort-completion-1210.md (new)\n"
    assert files_of(plain_shape) == ["studies/fill12-cohort-completion-1210.md"]


def test_derived_intervals_recomputed():
    fmt = "%Y-%m-%dT%H:%M:%SZ"

    def gap(a, b):
        return int((datetime.strptime(b, fmt) - datetime.strptime(a, fmt)).total_seconds())

    freeze = "2026-12-11T05:28:19Z"
    # Cluster A lags (brief-supplied hub instants; git44 bounded by the wave window)
    assert gap("2026-12-11T05:24:30Z", "2026-12-11T05:27:58Z") == 208   # git20 commit->hub
    assert gap("2026-12-11T05:25:10Z", freeze) == 189                    # git46 commit->hub
    assert gap("2026-12-11T05:25:05Z", "2026-12-11T05:27:27Z") == 142    # git44 lower bound
    assert gap("2026-12-11T05:25:05Z", freeze) == 194                    # git44 upper bound
    # Freeze classification: B/C/D first commits sit past the freeze
    assert gap(freeze, "2026-12-11T05:39:16Z") == 657                    # git24, first B commit
    assert gap(freeze, "2026-12-11T06:13:15Z") == 2696                   # git10, first C commit
    assert gap(freeze, "2026-12-11T07:43:19Z") == 8100                   # git29 landed commit
    # git29 legs (corrected replay: landed a7032ce, not the round-1 draft's sha)
    assert gap("2026-12-11T04:30:45Z", "2026-12-11T07:43:19Z") == 11554  # filed->landed commit
    assert gap(freeze, "2026-12-11T05:45:54Z") == 1055                   # freeze->carrier commit
    assert gap("2026-12-11T05:45:54Z", "2026-12-11T07:43:19Z") == 7045   # carrier->landed
    assert gap("2026-12-11T05:45:54Z", "2026-12-11T06:15:32Z") == 1778   # carrier->HEAD
    assert gap("2026-12-11T06:15:32Z", "2026-12-11T07:43:19Z") == 5267   # HEAD->landed
    # Cluster spans and inter-cluster gaps (committer clock)
    assert gap("2026-12-11T05:24:30Z", "2026-12-11T05:25:10Z") == 40     # A span
    assert gap("2026-12-11T05:39:16Z", "2026-12-11T05:41:34Z") == 138    # B span
    assert gap("2026-12-11T06:13:15Z", "2026-12-11T06:15:07Z") == 112    # C span
    assert gap("2026-12-11T05:25:10Z", "2026-12-11T05:39:16Z") == 846    # A->B
    assert gap("2026-12-11T05:41:34Z", "2026-12-11T06:13:15Z") == 1901   # B->C
    assert gap("2026-12-11T06:15:07Z", "2026-12-11T07:43:19Z") == 5292   # C->D
    assert "11554 s" in STUDY_TEXT and "8100 s" in STUDY_TEXT and "7045 s" in STUDY_TEXT


def test_no_leak_literal_in_embedded_study():
    at = chr(64)
    email_re = re.compile(r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    home_re = re.compile(r"/(?:" + "ho" + "me" + r"|" + "us" + "ers" + r")/")
    assert not email_re.search(STUDY_TEXT)
    assert not home_re.search(STUDY_TEXT)


@pytest.mark.xfail(strict=True, reason="READY-PATCH pin: passes once the lead writes STUDY_TEXT to STUDY_PATH and removes this mark")
def test_landed_study_file_matches_embedded_text():
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
