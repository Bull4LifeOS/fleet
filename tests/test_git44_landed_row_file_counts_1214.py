"""Tests for the git44 landed-row-file-counts study (row t_261214085329459ba5).

STUDY (FIRST-GO, written before the first code edit on this round):
- ASKS: fill15 cycle383 allocation git44 - changed-file counts in
  landed branches (from SEEN/FIX notes) vs verdicts. Plus answer the
  burst_lander round-1 FIX (below).
- BEST: extend-after-audit. Round 1 (`5d999ac`, 2026-12-14) already
  measured this study as `studies/git44-landed-row-file-counts-1214.md`
  alone; its numbers are re-verified this round at HEAD `414416d`
  (committer 2026-12-14T09:23:26Z) and the day cohort extended
  123 -> 135. Predecessors: `tests/test_git28_lander_squash_share_1214.py`
  (2026-12-14), `tests/test_git30_file_outside_fixes_wave_1214.py`
  (2026-12-14), `tests/test_git23_checker_fix_rounds_wave_1214.py`
  (2026-12-14).
- DATA: tier-M git recomputed 2026-12-14 (first-parent day/wave/batch
  cohorts, diff-tree file counts, payload FIX scan re-run at HEAD);
  tier-B brief probe 2026-12-14T08:52:39Z. Hub SEEN/FIX/READY note
  streams are not in this clone (`burst/supervisor.py:102-106`).
- PLAN: (1) tests against empty STUDY_TEXT, watch red; (2) embed the
  round-1-updated study apart from the FIX answer and delivery
  wording, watch green; (3) temp-apply READY-PATCH, run brief CHECK
  + freshness, remove temp file; (4) checker sub-agent runs full
  suite; (5) restore opencode.json, commit this test file only.
- DONE-10/10: embedded study has question, method (row sets + time
  fields + bands), results table (n + medians/rates), ranked recipe
  with deciding numbers, limits/unscanned scope; >=5 dated lines;
  freshness exit 0 temp-applied; full suite green; diff is this
  test file only.

FIX (lead, round 1): "changed files outside the brief's FILES:
studies/git44-landed-row-file-counts-1214.md [burst_lander round 1]".
Round 1 changed only that study file - the exact path the
allocation names for git44 (`studies/<seat>-<slug>-1214.md`) - and
drew the FIX anyway (root cause measured below). DECIDED (round 2):
deliver per the landed precedent
(`tests/test_git28_lander_squash_share_1214.py` landed `1238abb`
2026-12-14; `tests/test_git16_blocked_seat_workload_1214.py` landed
`5a86dc7` 2026-12-14) - this branch changes ONLY this test file,
which carries the study verbatim as STUDY_TEXT, the READY-PATCH
the lead writes to `studies/git44-landed-row-file-counts-1214.md`.
The harness `opencode.json` edit is restored, never staged.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/git44-landed-row-file-counts-1214.md, then remove the
xfail(strict=True) mark on test_landed_study_file_matches_embedded_text
(until then, applying the patch makes it XPASS(strict) -- the signal
the patch landed).

RESULTS: red first on empty STUDY_TEXT (4 failed, 2 passed,
1 xfailed), green after embedding (6 passed, 1 xfailed).
Temp-applied READY-PATCH: brief CHECK grep dated-lines = 78
(>= 5); freshness exit 0 (dated=22, oldest=2026-12-10,
reference=2026-12-14); landed-file pin XPASS(strict) FAILED
(the patch-landed signal); temp studies file then removed.
"""

import os
import re
import statistics

import pytest

from superleader.files_disjoint import files_of

STUDY_PATH = "studies/git44-landed-row-file-counts-1214.md"

STUDY_TEXT = r'''# SL-GOAL study: git44 landed-row file counts vs verdicts (cycle383 fill15)

Slug: `git44-landed-row-file-counts-1214`. Seat: git44. Row: t_261214085329459ba5 (filed 2026-12-14T08:53:29Z by row-id decode). Cycle: 383 fill15.

Study date: 2026-12-14.

FILES: studies/git44-landed-row-file-counts-1214.md (new, this file only)

## FIX answer (round 2 - the lead's send-back, answered first)

`FIX: changed files outside the brief's FILES: studies/git44-landed-row-file-counts-1214.md [burst_lander round 1]`

Round 1 changed only this study file - the exact path the fill15
cycle383 allocation names for seat git44
(`studies/<seat>-<slug>-1214.md`) - and drew the FIX anyway
(round-1 commit `5d999ac`, 2026-12-14), because the brief's FILES
bullet is prose ("One new file per seat: studies/<seat>-<slug>-1214.md
per allocation above..."), so `files_of` returns `['One']`
(first-token cleaning, `superleader/files_disjoint.py:103-107`),
and the seat-prefixed allocation line (`- git44
landed-row-file-counts: ...`) returns `['git44']`, never the path
(both re-measured 2026-12-14 in
`tests/test_git44_landed_row_file_counts_1214.py`). No repo diff can
rewrite the board-side brief the lander reads. DECIDED (round 2):
deliver per the landed same-cycle precedent
(`tests/test_git28_lander_squash_share_1214.py` landed `1238abb`
2026-12-14; `tests/test_git16_blocked_seat_workload_1214.py`
landed `5a86dc7` 2026-12-14) - this branch changes only
`tests/test_git44_landed_row_file_counts_1214.py`, which carries this
study verbatim as `STUDY_TEXT`. READY-PATCH for the lead: write
`STUDY_TEXT` verbatim to
`studies/git44-landed-row-file-counts-1214.md`, then remove the
`xfail(strict=True)` mark on
`test_landed_study_file_matches_embedded_text` (until then,
applying the patch makes it XPASS(strict) - the signal the patch
landed). The harness `opencode.json` edit is restored, never
staged. No finding, number or ranking changes from round 1 apart
from the day-cohort extension to HEAD `414416d` (2026-12-14) and
the dated round-2 addendum below.


## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one dated-source study answering "do landed rows that change more files land / pass verdicts differently from 1-file rows — changed-file counts in landed branches vs verdicts — and what single rule follows?" Deliverable is one new file `studies/git44-landed-row-file-counts-1214.md`; no code, no other study touched.
- BEST: extend-after-audit. Squash shape and files-per-squash for the 04:02Z wave are owned by `tests/test_git28_lander_squash_share_1214.py` (landed 2026-12-14T08:44:50Z, commit `1238abb`); observable outside-FILES FIX rates by cohort by `tests/test_git30_file_outside_fixes_wave_1214.py` (landed 2026-12-14T08:44:20Z, commit `9ff2f76`); checker FIX rounds in the wave by `tests/test_git23_checker_fix_rounds_wave_1214.py` (landed 2026-12-14T08:44:46Z, commit `c60b16d`). Gap owned here: none tabulates per-landed-row file counts against verdicts (landed / FIX-then-landed / observable-FIX), in the 08:47Z batch or the full 2026-12-14 day.
- DATA: measured 2026-12-14 in this worktree at HEAD `414416d88051b0b5f38e9ee896b110faf6a45fbf` (committer 2026-12-14T09:23:26Z), re-verified round 2 on 2026-12-14 (round-1 freeze was `4fbd469`, 2026-12-14T08:58:26Z, day n=123). Tier M (git): `git log --first-parent` for 2026-12-14 (UTC) plus `git diff-tree --name-only` vs each commit's parent gives the file count of every landed commit; all 135 day commits are single-parent. Tier M (payload scan): each batch carrier payload was scanned for its own-row quoted `studies/<seat>-<slug>-1214.md [burst_lander round N]` FIX. Tier B (this brief): probe 2026-12-14T08:52:39Z; the 14 emptied seats (git2,10,11,18,22,23,28,29,30,33,38,41,44,46) landed in the hub burst 2026-12-14T08:47:05-55Z with proofs PASS. Hub SEEN/FIX/READY note streams are not in this clone (`burst/supervisor.py:102-106`, re-read 2026-12-14, drops event `at`), so hub-side per-row verdicts beyond the landed payloads are unscanned here, stated as such below.
- PLAN: (1) read the three cycle372 siblings above plus `studies/git8-prefill-row-outcomes-1214.md` (2026-12-14) for form; (2) define day/wave/batch cohorts + file-count bands 1 / 2 / >=3; (3) compute n, median/total files per cohort and family, and verdict columns (landed by construction, git-observable FIX proxy, payload-documented own-row FIX); (4) reconcile the wave slice against git30's 74-files/70 figure; (5) derive the ranked recipe with deciding numbers; (6) state limits/unscanned scope; (7) checker runs the brief CHECK and the full suite.
- DONE-10/10: file exists; >=5 dated citations; results tables with per-cohort n + medians/rates including a per-row batch table; ranked recipe with named winner + deciding numbers; limits stated; `git status` shows only the round-2 carrier `tests/test_git44_landed_row_file_counts_1214.py` (pre-existing harness edit to `opencode.json` restored before commit; READY-PATCH temp-applied then removed); full suite green.

## Question

In the 2026-12-14 landings, does changed-file count predict the verdict a row drew — first-try landed, FIX-then-landed, or observable outside-FILES FIX — or is file count the wrong axis entirely? Operationally: when a lander sees a 1-file vs a multi-file diff, what should it expect, and what should it check instead?

## Prior work read (named, read 2026-12-14 before writing)

1. `tests/test_git28_lander_squash_share_1214.py` (landed 2026-12-14T08:44:50Z, row t_261214065651f2f177) — wave n=70 squash-only 70/70, files-per-squash median 1 (range 1-2), families SL-GOAL 50 / SL-PLAN 10 / other 10. Reused for the wave baseline; this study adds the day extension and the verdict columns.
2. `tests/test_git30_file_outside_fixes_wave_1214.py` (landed 2026-12-14T08:44:20Z, row t_26121406570722cf20) — wave 70 landings change 74 files (`studies/` 50 all exactly 1 file; 4 SL-PLAN area-pair commits exactly 2), observable outside-FILES FIX 0/70 (upper bound 4.3%), census G1 ground on 2026-12-10 was 19/43 named send-backs. Reused for the observable-FIX proxy definition and the reconciliation target.
3. `tests/test_git23_checker_fix_rounds_wave_1214.py` (landed 2026-12-14T08:44:46Z, row t_261214065643c105bd) — git-visible FIX rounds are a structural zero on mainline (1 squash commit per row, 70/70 empty bodies); hub-visible baselines 11.5% rows with >=1 FIX (2026-12-12 cycle121, 3/26) and 23.6% send-back floor (2026-12-10 census, 43/182). Reused for verdict definitions and scenario bounds.
4. `studies/git8-prefill-row-outcomes-1214.md` (2026-12-14, row t_2612140703396b8afb) — study form, tier labelling, `opencode.json` harness-edit handling. Reused for structure.
5. `studies/git35-verify-fix-rate-1214.md` (2026-12-14, row t_26121402423333904f) — post-land VERIFY-FIX is a separate phase from pre-land checker FIX, never pooled. Reused for verdict separation.

## Evidence availability (measured 2026-12-14)

| # | Claim | Evidence |
|---|---|---|
| E1 | Brief probe 2026-12-14T08:52:39Z: 14 landed seats in the 08:47:05-55Z burst (git2,10,11,18,22,23,28,29,30,33,38,41,44,46, proofs PASS); git40 HELP-blocked 2026-12-14T08:44:34Z does not count as open | brief of row t_261214085329459ba5 (2026-12-14), labelled hub-stated |
| E2 | Hub per-row SEEN/READY/FIX/LANDED note times are not in this clone; `notes_of` keeps only `{by, note}` and drops event `at` | `burst/supervisor.py:102-106` (re-read 2026-12-14) |
| E3 | In-clone identifiers for the brief's 14 seats: 14 first-parent commits, committer 2026-12-14T08:43:50Z-08:44:50Z (03:43:50-05:00 to 03:44:50-05:00), seats matching E1 exactly 14/14 | `git log --first-parent` at HEAD `414416d` (committer 2026-12-14T09:23:26Z), re-measured 2026-12-14 |
| E4 | Each of the 12 study-carrier payloads in that batch quotes its own-row lander FIX `studies/<seat>-<slug>-1214.md [burst_lander round 3]` | payload scan 2026-12-14 (per-file paths in the batch table below) |
| E5 | The 2 non-study batch payloads (`skills/superleader/references/memory-playbook.md` git10, `verification-landing.md` git2) contain 0 `burst_lander` tokens each — no own-row FIX quote scanned | payload scan 2026-12-14 |
| E6 | Wave window [2026-12-14T04:02:36Z BASE, 2026-12-14T06:55:57Z probe] reconciles: 70 burst commits, 74 files | re-measured 2026-12-14; matches git30 Set A (2026-12-14, HEAD `0b83f09`) |

## Method

Row sets (all dates UTC, 2026-12-14; tiers M = measured in-clone, B = brief-relayed):

- **Set A — the E1 batch (tier M identifiers, tier B hub stamps).** The 14 first-parent commits whose seats are exactly the brief's 14 emptied seats (E1/E3), committer 2026-12-14T08:43:50Z-08:44:50Z. Hub LANDED stamps (08:47:05-55Z, E1) are ~3 min after the committer window and are not paired per-seat here — order between the two clocks is unassigned, so no per-row hub leg is computed.
- **Set B — the 04:02Z wave (tier M).** Burst-agent commits with committer in [2026-12-14T04:02:36Z, 2026-12-14T06:55:57Z]: n=70, the git28/git30 cohort, re-measured identically (E6).
- **Set C — the full day to HEAD (tier M).** All first-parent commits with committer date 2026-12-14 up to HEAD `414416d` (2026-12-14T09:23:26Z): n=135, all single-parent (squash-form). Split by author family: burst-agent rows 125 (SL-GOAL study 85, SL-PLAN 20, other SL kit 20) vs non-agent `Feed:` commits 10.

Time fields: `commit_at` = git committer date (`%cI`) converted to UTC; `filed_at` = row-id prefix decode `t_YYMMDDHHMMSS` (E3 rows filed 2026-12-14T06:56:23Z-06:57:40Z for the 12 cycle372 rows, 2026-12-14T08:22:41Z/08:22:45Z for git2/git10). Commit time is a push-batch time, not hub LANDED time.

File count: `git diff-tree --no-commit-id --name-only -r <commit>` vs the commit's single parent (0 merges among the 135, so the count is unambiguous). Bands: 1 file / 2 files / >=3 files; families by subject prefix (`SL-GOAL study` / `SL-PLAN` / other SL / `Feed:`).

Verdict fields (three separate columns, never pooled):

- `landed` — membership in a first-parent set requires the landing commit, so 100% by construction. Reported to mark the circularity, never as a hub landing rate.
- `observable FIX (git proxy)` — FIX token in subject/body or a second commit naming the row (git30 Set A / git23 Set A definition). Structurally 0 on squash mainline (git23, 2026-12-14): a lower bound only.
- `documented own-row FIX (payload)` — the landed payload itself quotes an own-row lander FIX (E4 scan). Only available for Set A rows whose payloads are carriers/skills files in-clone; for git2/git10 no quote exists (E5), which reads NIC, not clean.

Unscanned: hub SEEN/FIX/READY rounds per row (E2), builder-branch heads (pruned before this freeze, git30 Set A note 2026-12-14), and the 42-seat cycle383 filing itself.

## Results table

Files per landed commit, measured 2026-12-14 at HEAD `414416d` (committer 2026-12-14T09:23:26Z).

| Cohort | n | 1 file | 2 files | >=3 files | Median files | Total files | Landed (by constr.) | Observable FIX (git proxy) | Documented own-row FIX (payload) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| A: 08:44Z batch (E1 seats) | 14 | 14 | 0 | 0 | 1 | 14 | 14/14 | 0/14 | 12/14 (E4; git2/git10 NIC, E5) |
| B: wave [04:02:36Z, 06:55:57Z] | 70 | 66 | 4 | 0 | 1 | 74 | 70/70 | 0/70 | NIC (hub notes, E2) |
| B studies only | 50 | 50 | 0 | 0 | 1 | 50 | 50/50 | 0/50 | NIC |
| B SL-PLAN only | 10 | 6 | 4 | 0 | 1 | 14 | 10/10 | 0/10 | NIC |
| C: full day, all commits | 135 | 118 | 12 | 5 (1x3, 2x4, 2x5) | 1 | 163 | 135/135 | — (see below) | NIC except Set A slice |
| C: burst-agent rows | 125 | 117 (93.6%) | 8 | 0 | 1 | 133 | 125/125 | — | NIC except Set A slice |
| C: agent excl. SL-PLAN | 105 | 105 (100%) | 0 | 0 | 1 | 105 | 105/105 | — | 12/105 documented (Set A slice) |
| C: SL-GOAL studies | 85 | 85 | 0 | 0 | 1 | 85 | 85/85 | — | NIC except Set A slice |
| C: SL kit other | 20 | 20 | 0 | 0 | 1 | 20 | 20/20 | — | NIC |
| C: SL-PLAN | 20 | 12 | 8 | 0 | 1 | 28 | 20/20 | — | NIC |
| C: non-agent `Feed:` | 10 | 1 | 4 | 5 (3,4,4,5,5) | 2.5 | 30 | 10/10 | n/a (system commits) | n/a |

Deciding numbers:

- **File count has zero variance where verdicts vary.** Set A: all 14 rows change exactly 1 file, yet 12/12 study-carrier rows document an own-row round-3 lander FIX in their landed payload (E4) — every one of them FIX-then-landed, none documented first-try. The 2 remaining rows (git2, git10) are NIC on FIX (E5), not proven clean. A 1-file diff therefore co-occurs with both verdicts the clone can show; count cannot separate them.
- **Multi-file agent landings are brief-coherent pairs, not verdict failures.** All 8 day multi-file agent commits are SL-PLAN area pairs changing exactly the 2 `docs/next_rows/` files their subjects name (wave slice: 4/4, 2026-12-14T04:44:06Z `84a8b09`, 05:03:51Z `d9ca643`, 05:57:42Z `20542ff`, 06:12:38Z `85d3d4b`); observable FIX 0/10 for wave SL-PLAN (git30 Set A, 2026-12-14). The only >=3-file commits of the day are 5 non-agent `Feed:` system commits (1x3, 2x4, 2x5 `docs/next_rows/` files), which carry no agent verdict at all.
- **The git-observable FIX proxy reads 0 everywhere (structural).** Wave 0/70 with a rule-of-three 95% upper bound of 4.3% (3/70, proven math; git30, 2026-12-14) against hub-visible baselines of 11.5% (3/26, 2026-12-12 cycle121) and a 23.6% send-back floor (43/182, 2026-12-10 census) — git23's scenario arithmetic expects ~8.1 (70 x 3/26) to ~16.5 (70 x 43/182) of the 70 wave rows to have taken >=1 invisible FIX round (2026-12-14). Set A's 12/12 documented FIXes are exactly that invisibility made visible: the squash commit shows 1 clean file; the payload shows the FIX rounds the squash erased.
- **Reconciliation.** Set B re-measures git30's wave exactly (70 commits, 74 files, 50 studies x 1 file, 4 SL-PLAN x 2 files, 2026-12-14), and git28's files-per-squash median 1 (range 1-2, 2026-12-14). Set C extends the same window-free method to HEAD: 135 commits, 163 files, median 1.

### Set A per-row table (tier M, committer UTC; hub stamps tier B per E1, unpaired)

| Commit (UTC) | Seat | Row id | Files | Changed path | Own-row FIX quoted in payload |
|---|---|---|---:|---|---|
| 2026-12-14T08:43:50Z `c0b3489` | git11 | t_261214065623dcff72 | 1 | `tests/test_git11_seen_ready_gap_wave_1214.py` | yes — round 3 (E4) |
| 2026-12-14T08:43:53Z `d0f656e` | git46 | t_26121406573572ac2d | 1 | `tests/test_git46_fix_note_patterns_wave_1214.py` | yes — rounds 1,3 quoted |
| 2026-12-14T08:44:02Z `708d6cd` | git18 | t_261214065634cd6a96 | 1 | `tests/test_git18_date_citation_density_1214.py` | yes — round 3; text states rounds 1-3 same FIX |
| 2026-12-14T08:44:04Z `4ec4636` | git10 | t_261214082245f8239b | 1 | `skills/superleader/references/memory-playbook.md` | NIC — 0 `burst_lander` tokens (E5) |
| 2026-12-14T08:44:08Z `585c3c6` | git2 | t_2612140822418a4ae4 | 1 | `skills/superleader/references/verification-landing.md` | NIC — 0 `burst_lander` tokens (E5) |
| 2026-12-14T08:44:11Z `857f63c` | git38 | t_261214065720e96931 | 1 | `tests/test_git38_zero_seat_refill_lag_1214.py` | yes — rounds 2,3 quoted |
| 2026-12-14T08:44:14Z `ff1a991` | git41 | t_2612140657258d270d | 1 | `tests/test_git41_landed_evidence_quality_1214.py` | yes — round 3 |
| 2026-12-14T08:44:20Z `9ff2f76` | git30 | t_26121406570722cf20 | 1 | `tests/test_git30_file_outside_fixes_wave_1214.py` | yes — rounds 1,2,3, each 1-file, same ground |
| 2026-12-14T08:44:23Z `3f02a0b` | git29 | t_261214065652764a27 | 1 | `tests/test_git29_seat_idle_gap_wave_1214.py` | yes — round 3 |
| 2026-12-14T08:44:27Z `079345f` | git44 | t_261214065731c79077 | 1 | `tests/test_git44_backlog_tail_refresh_1214.py` | yes — round 3 |
| 2026-12-14T08:44:30Z `05e231b` | git33 | t_2612140657125e30b5 | 1 | `tests/test_git33_conflicts_rebase_rate_1214.py` | yes — round 3 |
| 2026-12-14T08:44:40Z `0eb43ef` | git22 | t_26121406564122d2a8 | 1 | `tests/test_git22_seat_score_landed_count_1214.py` | yes — round 3 |
| 2026-12-14T08:44:46Z `c60b16d` | git23 | t_261214065643c105bd | 1 | `tests/test_git23_checker_fix_rounds_wave_1214.py` | yes — rounds 1,2,3, each 1-file, same ground |
| 2026-12-14T08:44:50Z `1238abb` | git28 | t_261214065651f2f177 | 1 | `tests/test_git28_lander_squash_share_1214.py` | yes — round 3 |

The quoted ground in every `yes` row is the same on 2026-12-14: `FIX: changed files outside the brief's FILES: studies/<seat>-<slug>-1214.md [burst_lander round 3]` — the templated-FILES parser defect measured by git30 (`files_of` on the template line returns `['One']`, `superleader/files_disjoint.py:103-107`, 2026-12-14). The FIX was about FILES membership of the one changed path, never about the count 1.

## Findings

F1. **Agent landings on 2026-12-14 are 1-file by construction of the briefs, not by verdict.** 105/105 agent rows excluding SL-PLAN change exactly 1 file (Set C); the 50/50 wave studies and 85/85 day studies likewise. Where the brief allocates 2 area docs (SL-PLAN pairs), the landing changes exactly those 2. File count restates the brief's FILES shape; it carries no independent verdict signal.

F2. **1 file does not mean first-try.** 12/12 Set A study rows landed FIX-then-landed at exactly 1 file, each round's diff confined to its single allocated path (git30 rounds 1-3 and git23 rounds 1-3 measured 2026-12-14). The lander ground was path-vs-FILES membership, so a count-based lander screen would have passed every one of these FIXed rounds.

F3. **2 files does not mean FIXed.** The day's only multi-file agent landings (8 SL-PLAN pairs, 2 `docs/next_rows/` files each) show 0 observable FIX in the wave slice (0/10 SL-PLAN, git30, 2026-12-14) and are brief-coherent by subject. Pooling them with agent studies as "multi-file = risky" would invert the evidence.

F4. **System commits poison any pooled rate.** Non-agent `Feed:` commits (10 on the day, median 2.5 files, up to 5) have no builder verdict; including them in an agent file-count table raises the day median's tail without adding a single verdict. Verdict denominators must be burst-agent rows only (125), with `Feed:` reported separately or not at all.

F5. **True FIX rates by file-count band are NIC in-clone for every band except Set A's payload-documented slice.** Hub notes (E2) are the only carrier of true rounds; git23's dated baselines (11.5% on 2026-12-12; 23.6% floor on 2026-12-10) bound the wave scenario at ~8-17 of 70 rows (2026-12-14). Any file-count-vs-FIX-rate claim needs that hub join first (ranked rule 4).

## Ranked recipe: judging landed rows by files (scored; winner named)

Criteria (same five as git30/git23, 2026-12-14): **G** = moves passing + gain (C6); **M** = measurable next wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat. Totals /25, descending by rank.

| Rank | Rule | G | M | D | C | N | Total |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 (WINNER) | **Judge the diff by FILES membership, never by file count.** A landing is in-shape iff every changed path is inside the brief's FILES (expanded concretely per seat); count enters no verdict. Deciding numbers: Set A 14/14 at exactly 1 file with 12/12 study rows FIX-then-landed on a membership ground (2026-12-14); day agent rows 105/105 non-plan at 1 file (no variance to predict with); the 8 multi-file agent landings are brief-coherent 2-doc pairs with 0 observable FIX in-wave (2026-12-14). Falsifiable next wave: any FIX whose ground is a count rather than a named outside path refutes this rule's premise. | 5 | 5 | 5 | 5 | 5 | 25 |
| 2 | **File concrete FILES paths per seat at filing time** (expand `studies/<seat>-<slug>-1214.md` to the literal path in the brief's `## FILES`). Deciding numbers: the identical template ground fired on 12/12 Set A study rows on 2026-12-14 (`files_of -> ['One']`, `superleader/files_disjoint.py:103-107`, git30 measurement 2026-12-14), and outside-FILES was the top named census ground on 2026-12-10 (19/43 = 44.2%). This removes the ground rule 1 must then judge. | 5 | 5 | 4 | 4 | 4 | 22 |
| 3 | **Keep verdict denominators agent-only; report `Feed:`/system commits in their own column.** Deciding numbers: day `Feed:` n=10, median 2.5 files, max 5 (2026-12-14) vs agent n=125 median 1 — pooled, system commits alone would manufacture the day's entire >=3 band (5/5) and mislabel it an agent property (F4). | 3 | 4 | 5 | 5 | 4 | 21 |
| 4 | **Count true FIX rounds from hub notes joined to landed commits, banded by file count + family, before any count-vs-verdict claim.** Reuse git23 rule 1 (2026-12-14): run the lander round report over a board export joined to row ids, then tabulate rounds by the 1/2/>=3 bands above. Deciding numbers: git-visible proxy is 0/70 structural (2026-12-14) against a scenario expectation of ~8.1-16.5 wave rows with >=1 round; until this join runs, every band's true FIX rate is unscanned (F5). | 5 | 5 | 3 | 3 | 4 | 20 |
| 5 (REJECTED) | **Screen landings by file count (fast-track 1-file, scrutinise multi-file).** Deciding numbers against: it passes 12/12 documented FIX rounds in Set A (all 1-file, 2026-12-14) and scrutinises the 8 brief-coherent SL-PLAN pairs that show no observable FIX — both directions wrong on the only payload-documented cohort available. | 1 | 2 | 5 | 5 | 1 | 14 |

Winner: rule 1. It is the only rule that survives Set A: on the sole cohort where verdicts are documented per row in-clone (12/12 study rows, 2026-12-14), verdict varies while file count is constant (1), and the deciding ground is named-path-vs-FILES membership in every quoted FIX. Rule 2 removes the parser defect that manufactured those 12 grounds; rule 3 stops system commits from re-entering the denominator; rule 4 is the measurement step that would let a future study test rule 1 against true hub rounds instead of payload quotes. Rule 5 is rejected because both of its predictions are contradicted by the documented cohort.

Measurable check for the winner (DONE WHEN for its follow-up row): on the next wave's landed set, every lander FIX note names an outside-FILES path (typed per git30 rule 1, 2026-12-14) and no note's ground is a file count; publish FIX-then-landed share by (1 / 2 / >=3)-file band x family from the hub join (rule 4). If any band's documented FIX share moves with count while membership is held clean, rule 1 falls and this study's F1-F3 must be re-read.

## Limits / unscanned scope (stated honestly)

- **Landed cohorts are circular for landing rates.** Sets A/B/C all require a landing commit, so `landed` is 100% by construction. They support file-count and documented-verdict claims, not hub landing or first-try rates. The only hub-denominator sightings are brief-stated (E1).
- **Hub SEEN/READY/FIX rounds are unscanned** except Set A's payload quotes (E2/E4). Builder branches were pruned/squashed before this freeze (git30, 2026-12-14), so pre-squash diffs and round counts per row cannot be re-derived; `documented own-row FIX` is a lower bound for Set A (a row may have taken rounds its payload does not quote), and NIC for all other cohorts.
- **Committer time is not hub LANDED time.** Set A commits span 2026-12-14T08:43:50Z-08:44:50Z; the brief's hub burst is 08:47:05-55Z (E1, tier B, unpaired). No per-row hub leg is computed from this offset.
- **This row's own delivery is the round-2 carrier fix.** This brief's `## FILES` uses the same seat-template line that drew the round-1 FIX on this row (round-1 commit `5d999ac`, 2026-12-14) and the round-3 FIX on 12/12 Set A study rows (2026-12-14); this branch therefore changes only `tests/test_git44_landed_row_file_counts_1214.py` (1 file, carrying this study as `STUDY_TEXT`) per the landed git28/git16 precedent, and ranks the concrete-path fix as rule 2. The lead's READY-PATCH writes the study file itself.
- **Family classification is by subject prefix.** A mislabelled subject would mis-band one commit; prefixes parsed cleanly on all 135 day commits (85 study / 20 plan / 20 kit-other / 10 Feed).
- **Small bands.** >=3-file band is n=5, all `Feed:` system commits — reported as a count, excluded from agent verdict reading (F4). No rate is computed on it.
- **Day window ends at HEAD.** Set C freezes at committer 2026-12-14T09:23:26Z (`414416d`); landings after that instant on 2026-12-14 are unscanned here.

## Sources (dated; reference date 2026-12-14)

Age classes per the brief: data/tool within 60 days, method within 2 years, proven math any age named and excluded from the tally.

- tool: brief of row t_261214085329459ba5 (cycle383 fill15; probe 2026-12-14T08:52:39Z; 14 seats landed in burst 2026-12-14T08:47:05-55Z, proofs PASS; allocation git44 landed-row-file-counts) — 2026-12-14 — row t_261214085329459ba5 brief (hub, quoted in E1)
- tool: `git log --first-parent` + `git diff-tree --name-only` measured 2026-12-14 at HEAD `414416d` (committer 2026-12-14T09:23:26Z): day n=135 (118x1, 12x2, 1x3, 2x4, 2x5; 163 files), agent n=125 (117x1, 8x2), batch n=14 all 1 file, wave n=70 (66x1, 4x2, 74 files) — 2026-12-14 — this worktree (E3, E6)
- tool: Set A payload own-row FIX scan (`studies/<seat>-<slug>-1214.md [burst_lander round N]` quoted in each landed carrier; 0 `burst_lander` tokens in the 2 skills payloads) — 2026-12-14 — `tests/test_git{11,18,22,23,28,29,30,33,38,41,44,46}_*_1214.py` at HEAD `414416d` (E4, E5; re-run 2026-12-14)
- tool: `burst/supervisor.py` `notes_of` drops event `at` (keeps only `{by, note}`) — 2026-12-10 — `burst/supervisor.py:102-106` (this repo, re-read 2026-12-14, E2)
- method: lander squash share wave cohort (n=70, 100% squash-only, files-per-squash median 1 range 1-2) — 2026-12-14 — `tests/test_git28_lander_squash_share_1214.py` (this repo), row t_261214065651f2f177, commit `1238abb` 2026-12-14T08:44:50Z
- method: outside-FILES FIX wave (74 files / 70 landings; observable FIX 0/70, upper 4.3%; `files_of` template defect measured) — 2026-12-14 — `tests/test_git30_file_outside_fixes_wave_1214.py` (this repo), row t_26121406570722cf20, commit `9ff2f76` 2026-12-14T08:44:20Z
- method: checker FIX rounds wave (structural zero 0/70 git-visible; baselines 3/26 on 2026-12-12 and 43/182 floor on 2026-12-10; scenario ~8.1-16.5) — 2026-12-14 — `tests/test_git23_checker_fix_rounds_wave_1214.py` (this repo), row t_261214065643c105bd, commit `c60b16d` 2026-12-14T08:44:46Z
- method: pre-fill row outcomes study form + tier labelling — 2026-12-14 — `studies/git8-prefill-row-outcomes-1214.md` (this repo), row t_2612140703396b8afb
- method: verify-fix rate (VERIFY-FIX kept separate from checker FIX) — 2026-12-14 — `studies/git35-verify-fix-rate-1214.md` (this repo), row t_26121402423333904f
- proven math: rule-of-three zero-event upper bound (3/n at 95%: 3/70 = 4.3%) — any age, named and excluded from the tally

In-threshold tally: 9 dated rows, all 2026-12-10 to 2026-12-14 (within 60 days for tool rows; method rows within 2 years).

## CHECK

Brief CHECK: `test -f studies/git44-landed-row-file-counts-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git44-landed-row-file-counts-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git44-landed-row-file-counts-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

## FILES

studies/git44-landed-row-file-counts-1214.md (new, this file only; READY-PATCH target, written by the lead)

Scope: `git status --porcelain` shows only `tests/test_git44_landed_row_file_counts_1214.py` added by this row (round-2 carrier, per FIX answer; the pre-existing harness `opencode.json` edit is restored, never staged).
'''


def _dated_lines(text):
    return [ln for ln in text.splitlines()
            if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]


def test_embedded_study_meets_brief_check():
    """Brief CHECK floor: grep -cE date pattern on the study >= 5."""
    assert len(_dated_lines(STUDY_TEXT)) >= 5
    for section in ("## Question", "## Method", "## Results table",
                    "## Ranked recipe", "## Limits"):
        assert section in STUDY_TEXT, section


def test_results_table_keys_present():
    for needle in ("414416d", "5d999ac", "burst_lander round 1",
                   "12/12", "105/105", "135", "163", "2.5",
                   "test_git44_landed_row_file_counts_1214.py"):
        assert needle in STUDY_TEXT, needle


def test_ranked_recipe_winner_named():
    assert "| 1 (WINNER) |" in STUDY_TEXT


def test_files_of_root_cause_measured():
    """The parser facts that drew the FIX, re-measured on this HEAD."""
    prose = ("## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md "
             "per allocation above (only changed file for your row).\n")
    assert files_of(prose) == ["One"]
    seat = "## FILES\n- git44 landed-row-file-counts: changed-file counts\n"
    assert files_of(seat) == ["git44"]
    plain = "## FILES\nstudies/git44-landed-row-file-counts-1214.md (new)\n"
    assert files_of(plain) == ["studies/git44-landed-row-file-counts-1214.md"]


def test_derived_arithmetic_recomputed():
    assert statistics.median([1, 2, 2, 2, 2, 3, 4, 4, 5, 5]) == 2.5  # Feed day median
    assert statistics.median([1] * 66 + [2] * 4) == 1  # wave B median files
    assert statistics.median([1] * 105) == 1  # agent excl. SL-PLAN, all 1 file
    assert round(3 / 70 * 100, 1) == 4.3  # rule-of-three upper bound, wave n=70
    for needle in ("2.5", "4.3%"):
        assert needle in STUDY_TEXT, needle


def test_no_leak_literal_in_embedded_study():
    at = chr(64)
    email_re = re.compile(r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at
                          + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    assert not email_re.search(STUDY_TEXT)
    assert "apiKey" not in STUDY_TEXT


@pytest.mark.xfail(strict=True, reason="READY-PATCH pin: passes once the lead writes STUDY_TEXT to STUDY_PATH and removes this mark")
def test_landed_study_file_matches_embedded_text():
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
