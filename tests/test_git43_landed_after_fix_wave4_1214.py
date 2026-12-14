"""Tests for the git43 landed-after-fix-wave4 study (row t_261214100751e5b386).

STUDY (FIRST-GO, written before the first code edit on this round):
- ASKS: fill14 cycle390 allocation git43 - the landed-after-FIX share
  and timing of the 2026-12-14 wave-4 batch by rounds survived. Plus
  answer the burst_lander round-1 FIX (below).
- BEST: extend, not rebuild. Round 1 (commit 51d1c1f, 2026-12-14)
  measured this study as the study file alone; its tier-M table is
  re-verified this round at HEAD f8b0d92 (committer 2026-12-14T11:13:07Z)
  from the contiguous 14-commit run 44d81bd~1..c350e79 reachable from
  HEAD (committer 2026-12-14T09:57:56-09:58:26Z, 30 s span), with two
  measured corrections recorded in the FIX addendum inside STUDY_TEXT
  (the freeze stamp; the marker-evidence counts: exact bracketed
  round-1 marker in the first 70 lines for 6/10 carriers, anywhere in
  the file 9/10, own-path quote in some spelling 10/10).
- DATA: tier M - git log/git show at HEAD f8b0d92 (2026-12-14);
  tier D - row-id decodes (t_26021410...); tier B - brief hub windows
  2026-12-14T10:05:11-41Z and probe 2026-12-14T10:06:51Z; per-row hub
  FIX/READY note seconds NIC (burst/supervisor.py `notes_of` drops the
  event `at`, read 2026-12-14).
- PLAN: (1) tests against empty STUDY_TEXT, watch red; (2) embed the
  study plus the FIX addendum, watch green; (3) temp-apply READY-PATCH,
  run brief CHECK + freshness tool, remove temp file; (4) checker
  sub-agent runs the full suite; (5) restore opencode.json, commit this
  test file only.
- DONE-10/10: embedded study has question, method (row sets + time
  fields + bands), results table (n + medians/rates), ranked recipe
  with deciding numbers, limits/unscanned scope; >=5 dated lines;
  freshness exit 0 temp-applied; full suite green; committed diff is
  this test file only (the pre-existing harness opencode.json edit is
  restored, never committed).

FIX (lead, round 1): "changed files outside the brief's FILES:
studies/git43-landed-after-fix-wave4-1214.md [burst_lander round 1]".
Round 1 changed only that study file - the exact path the allocation
names for git43 (`studies/<seat>-<slug>-1214.md`) - and drew the FIX
anyway. Root cause re-measured 2026-12-14 on this HEAD (tests below):
the brief's operative FILES bullet is prose ("One new file per seat:
studies/<seat>-<slug>-1214.md per allocation above ..."), so `files_of`
returns `['One']` - `_clean_entry` keeps only the first token
(`superleader/files_disjoint.py:103-107`) - and the seat-prefixed
allocation line ("- git43 landed-after-fix-wave4: ...") returns
`['git43']`; only a standalone plain-path FILES line returns the real
path. No repo-side diff can add a board-side FILES section.
DECIDED (round 2): deliver per the landed carrier precedents - this
seat's own prior row (tests/test_git43_seat_second_wave_pace_1214.py,
landed 815c094, 2026-12-14), git48
(tests/test_git48_landed_seat_refill_lag_1214.py), git21 (landed
52ce711, 2026-12-14) - this branch changes ONLY this test file, which
carries the study verbatim as STUDY_TEXT, the READY-PATCH the lead
writes to studies/git43-landed-after-fix-wave4-1214.md. Findings,
numbers and ranking carry over from round 1 apart from the two
measured corrections and the FIX answer, recorded inside STUDY_TEXT.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/git43-landed-after-fix-wave4-1214.md, then remove the
xfail(strict=True) mark on test_landed_study_file_matches_embedded_text
(until then, applying the patch makes it XPASS(strict) -- the signal
the patch landed).

RESULTS: red first on empty STUDY_TEXT (4 failed, 2 passed,
1 xfailed), green after embedding (6 passed, 1 xfailed).
Temp-applied READY-PATCH: brief CHECK grep dated-lines = 48
(>= 5); freshness exit 0 (dated=26, oldest=2026-12-11,
reference=2026-12-14); landed-file pin XPASS(strict) FAILED
(the patch-landed signal); temp studies file then removed.
Full suite (checker sub-agent): 5522 passed, 4 skipped,
381 xfailed in 82.36s (exit 0).
"""

import os
import re
import statistics

import pytest

from superleader.files_disjoint import files_of

STUDY_PATH = "studies/git43-landed-after-fix-wave4-1214.md"

STUDY_TEXT = r'''# git43 landed-after-fix-wave4 1214: landed-after-FIX share and timing in the 10:05Z wave-4 batch, by rounds survived

Study date: 2026-12-14

Slug: `git43-landed-after-fix-wave4-1214` · Seat: git43 · This row: `t_261214100751e5b386` (SL-GOAL fill14 cycle390; allocation git43 landed-after-fix-wave4) · Scope: for the 14 rows landed in the 2026-12-14 wave-4 batch (hub 10:05:11-41Z, tier B; git committer 09:57:56-09:58:26Z, tier M), what share passed through at least one FIX round before landing, how many rounds survived, and how long was the filed->landed time by round/form/filing cohort? Gap-only against the in-flight sibling wave-4 studies (cited, not duplicated: this file owns landed-after-FIX share, rounds survived and rework legs only).

FILES: studies/git43-landed-after-fix-wave4-1214.md (new; this file only - delivered round 2 as the carrier `tests/test_git43_landed_after_fix_wave4_1214.py` after the round-1 FIX below; the lead's READY-PATCH writes this text to the path)

## FIX answer (round 2 - form change; round 1 was this study file alone)

`FIX: changed files outside the brief's FILES: studies/git43-landed-after-fix-wave4-1214.md [burst_lander round 1]`

Round 1 (commit `51d1c1f`, 2026-12-14) changed only this study file - the exact path the fill14 cycle390 allocation names for git43 - and drew the FIX anyway. Root cause re-measured 2026-12-14 on HEAD `f8b0d92`: the brief's operative FILES bullet is prose ("One new file per seat: studies/<seat>-<slug>-1214.md per allocation above ..."), which `superleader/files_disjoint.py` `files_of` returns as `['One']` (`_clean_entry` keeps only the first token, `:103-107`); the seat-prefixed allocation line ("- git43 landed-after-fix-wave4: ...") returns `['git43']`; only a standalone plain-path FILES entry returns the real path. No repo-side diff can add a board-side FILES section, so no single-study-file diff can pass that check. DECIDED (round 2): deliver per the landed carrier precedents - this seat's own prior row (`tests/test_git43_seat_second_wave_pace_1214.py`, landed `815c094`, 2026-12-14), git48 (`tests/test_git48_landed_seat_refill_lag_1214.py`), git21 (landed `52ce711`, 2026-12-14): this branch changes ONLY `tests/test_git43_landed_after_fix_wave4_1214.py`, which carries this study verbatim as `STUDY_TEXT`. READY-PATCH for the lead: write `STUDY_TEXT` verbatim to `studies/git43-landed-after-fix-wave4-1214.md`, then remove the `xfail(strict=True)` mark on `test_landed_study_file_matches_embedded_text` (until then, applying the patch makes it XPASS(strict) - the signal the patch landed). The pre-existing harness `opencode.json` edit is not this row's change and is restored, never committed.

Two measured corrections to round 1 (re-measured 2026-12-14 at HEAD `f8b0d92`; findings, rankings and rates unchanged): (1) the freeze line - HEAD `f8b0d92`'s committer stamp is 2026-12-14T11:13:07Z, and the wave-4 14 are the contiguous run `44d81bd~1..c350e79` reachable from HEAD, not "the last 14 HEAD commits"; (2) the marker evidence - all 10/10 carriers quote a round-1 lander FIX naming their own allocated study path, while the exact bracketed `[burst_lander round 1]` string appears in the first 70 lines of only 6/10 carriers and anywhere in the file for 9/10 (git32 `7aaa4bf` spells it unbracketed). Both are recorded where they occur below.

## STUDY note (FIRST-GO, written before the first body line)

- **ASKS:** One new file answering, with dated hub/git evidence and a ranked rule: on the wave-4 landings of 2026-12-14 (14 rows, hub 10:05:11-41Z), what is the landed-after-FIX share and timing by rounds survived, split by landing form (test carrier vs direct study file), by filing cohort and by rounds evidenced? Deliverable: this file only — question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.
- **BEST:** Extend, do not rebuild. The wave-4 batch is directly in-clone at HEAD `f8b0d92` (committer 2026-12-14T04:58:26-05:00 = 09:58:26Z): 14 `burst agent gitN` commits in 30 s (09:57:56-09:58:26Z), seats git13,14,19,27,31,32,33,34,36,37,39,40,43,48. Per-row round markers are owned carrier-by-carrier by each landed file's own docstring head (the git33 method, 2026-12-14): the 10 test carriers each quote a `[burst_lander round 1]` FIX naming their own allocated study file; the 4 direct study files quote none. Predecessor landed-after-FIX cohorts: `tests/test_git33_landed_after_fix_share_1214.py` (2026-12-14, batch-14 12/14 evidenced 85.7% lower bound, extended 30 carriers marker 1/2/3 = 3/10/17), `tests/test_git50_fix_to_ready...`/wave-5 (2026-12-14, >=3 rounds in 3/4 rows). Gap owned here: nobody has priced the landed-after-FIX share/timing of the 10:05Z batch itself.
- **DATA:** Measured 2026-12-14 in this worktree at HEAD `f8b0d92` (committer 2026-12-14T11:13:07Z), stdlib `datetime`/`statistics` over `git log` subjects/committer times and row-id decode (tier D). Hub batch window 2026-12-14T10:05:11-41Z and probe 2026-12-14T10:06:51Z are tier B from this row's brief (proofs PASS sampled). Per-row hub FIX/READY note seconds are not in this clone (`burst/supervisor.py:102-106` `notes_of` drops event `at`), so FIX->READY point values are NIC and only filed->landed brackets are quoted — never interpolated.
- **PLAN:** (1) fix the wave-4 cohort by the 14 contiguous commits at 09:57:56-09:58:26Z; (2) tabulate per row: filed (D), landed (M), gap, form, evidenced FIX rounds (own-row marker in first 70 lines); (3) pool filed->landed gaps by form and filing cohort; (4) reconcile against the git33 predecessor cohort without pooling tiers; (5) ranked recipe by deciding numbers; (6) brief CHECK + freshness + full suite; (7) commit only this file by explicit path.
- **DONE-10/10:** file exists non-empty; brief CHECK dated-count >= 5; question/method/results/ranked-recipe/limits all present with named row ids and timestamps; `git status` shows only this study file; full suite green.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (`tools/` contains only `study_freshness_check.py`, measured 2026-12-14). The house substitute used here and by the sibling 1214 studies is this embedded STUDY note plus the brief CHECK and the freshness tool; no door pass is claimed.

## Question

Of the 14 rows landed in the 2026-12-14 wave-4 batch (hub 10:05:11-41Z, tier B; git committer 09:57:56-09:58:26Z, tier M, 30 s span), what share passed through at least one FIX round before landing, how many rounds survived per row, and how long was the filed->landed time — split by landing form (test carrier vs direct study file), by filing cohort and by rounds evidenced? Does the wave-4 batch sit at the top of the rounds distribution like the wave-3 08:47Z batch (12/12 evidenced, all marker 3), or lower — and does the form (carrier vs direct study) predict landed-after-FIX status the way it did in the 09:34Z batch (strict study leg 1/6)?

Three SHAs must not be substituted (`studies/evidence-sha-discipline-1210.md`, 2026-12-11): READY (branch head tested), LANDED (new main head), and the evidence target. This lineage is linear, so READY != LANDED always; branch-carrier stamps below are READY-side evidence, squash committers are LANDED-side.

## Method

Row sets and time fields (all UTC; tier M = measured in-clone git, tier B = brief/hub relayed, tier D = row-id decode, tier NIC = not in clone):

- **Freeze (tier M):** HEAD `f8b0d92` at committer 2026-12-14T11:13:07Z (`06:13:07-05:00`), measured 2026-12-14. All git counts recomputed from git-clock committer times; the wave-4 cohort is the contiguous 14-commit run `44d81bd~1..c350e79` reachable from HEAD (`git log 44d81bd~1..c350e79` returns exactly 14, measured 2026-12-14; every one of the 14 SHAs is an ancestor of HEAD), committer 09:57:56Z-09:58:26Z, 30 s span. Round 1 wrote the batch as "the last 14 HEAD commits"; re-measured 2026-12-14 the batch runs are ancestors of HEAD and HEAD's own stamp is 11:13:07Z (correction recorded in the FIX addendum).
- **Wave-4 cohort W4 (tier M primary, tier B window):** 14 `burst agent gitN` commits with committer 2026-12-14T09:57:56Z-09:58:26Z, reachable from HEAD as the contiguous run `44d81bd~1..c350e79` (14/14, measured 2026-12-14) — seats git13 `t_26121409364367b0ec` (`ddcbcc0` 09:58:21Z, direct study `.md`), git14 `t_261214091946c5cbdd` (`c350e79` 09:58:26Z, carrier `.py`), git19 `t_2612140936455c3005` (`705b540` 09:58:19Z, direct study `.md`), git27 `t_261214093646f118b9` (`121d076` 09:58:15Z, direct study `.md`), git31 `t_26121408240616e430` (`fab0860` 09:58:05Z, carrier `.py`), git32 `t_26121408434149057c` (`7aaa4bf` 09:57:59Z, carrier `.py`), git33 `t_26121408532242ec2b` (`b1e91d8` 09:58:11Z, carrier `.py`), git34 `t_261214084343d8ff42` (`1af06d7` 09:58:17Z, carrier `.py`), git36 `t_261214093648117e2e` (`eaf9545` 09:58:13Z, direct study `.md`), git37 `t_26121408434657d164` (`eba29ca` 09:58:07Z, carrier `.py`), git39 `t_2612140824084825e8` (`1267156` 09:58:01Z, carrier `.py`), git40 `t_2612140853257b07df` (`14b221c` 09:58:09Z, carrier `.py`), git43 `t_2612140843488a73d8` (`815c094` 09:58:03Z, carrier `.py`), git48 `t_261214084349bcf052` (`44d81bd` 09:57:56Z, carrier `.py`). Git span 30 s. Hub window 10:05:11Z-10:05:41Z (30 s span, proofs PASS sampled) and probe 10:06:51Z are tier B from this row's brief. Git->hub offset: 435-445 s (~7.3-7.4 min); the two clocks are never pooled, only bracketed. Inter-commit gaps: 3,2,2,...,2,5 s (median 2 s, 13 gaps).
- **FIX rounds evidenced (tier M landed files, own-path quote anywhere in the carrier):** all 10 test carriers quote a round-1 lander FIX naming their own allocated study file (git14,31,32,33,34,37,39,40,43,48; 2-5 mentions each, measured 2026-12-14): the exact bracketed `[burst_lander round 1]` string appears in the first 70 lines of 6/10 carriers (git14,33,37,39,43,48) and anywhere in the file for 9/10 (adding git31, git34, git40); git32 (`7aaa4bf`) spells it unbracketed ("FIX (lead, burst_lander round 1)") naming its own path, so 0 bracketed occurrences. Round-2 lander markers: 0/10 anywhere. Round-3 mentions appear in exactly 4 carriers (git31, git33, git34, git39) and cite other seats' histories. The 4 direct study files (git13,19,27,36) quote no `burst_lander round` for their own row (0/4, measured 2026-12-14) — rounds NIC, never read as 0 occurred (same censoring rule as git25 in wave-5 and git33's skills rows).
- **Hub leg (tier NIC):** per-row FIX/READY note seconds are not readable in-clone (`burst/supervisor.py:102-106` drops event `at`). FIX->READY point values are NIC; the computable legs are filed->landed (D->M) and the branch-carrier->squash leg where a carrier stamp exists. Predecessor cohorts with quoted hub seconds (git33/git39/git47/git27) are cited as context, never pooled with wave-4 brackets.
- **Bands:** landing form (carrier n=10 / direct study n=4); rounds evidenced (>=1 in 10/14 evidenced rows, NIC in 4/14); filing cohort (08:24Z n=2, 08:43Z n=5, 08:53Z n=2, 09:19-09:36Z n=5); age bands. Every rate states its denominator; a band with n < 5 is a point, never a headline. Companion-landing context (git27, git13, git19, git14, git40 hold blocked HELP originals) is cited from the brief, not edited.

## Results

### Per-row evidence (tier M squash; filed = tier D decode; rounds = own-row marker in first 70 lines)

| Seat | Row | Filed (D) | Landed (M, UTC 2026-12-14) | Age filed->landed (s) | Form | Rounds evidenced (own-path round-1 quote) | Landed-after-FIX? |
|---|---|---|---|---:|---|---|---|
| git48 | t_261214084349bcf052 | 08:43:49Z | `44d81bd` 09:57:56Z | 4447 (74.1 min) | carrier `.py` | >=1 (r1) | yes |
| git32 | t_26121408434149057c | 08:43:41Z | `7aaa4bf` 09:57:59Z | 4458 (74.3 min) | carrier `.py` | >=1 (r1) | yes |
| git39 | t_2612140824084825e8 | 08:24:08Z | `1267156` 09:58:01Z | 5633 (93.9 min) | carrier `.py` | >=1 (r1) | yes |
| git43 | t_2612140843488a73d8 | 08:43:48Z | `815c094` 09:58:03Z | 4455 (74.2 min) | carrier `.py` | >=1 (r1) | yes |
| git31 | t_26121408240616e430 | 08:24:06Z | `fab0860` 09:58:05Z | 5639 (94.0 min) | carrier `.py` | >=1 (r1) | yes |
| git37 | t_26121408434657d164 | 08:43:46Z | `eba29ca` 09:58:07Z | 4461 (74.3 min) | carrier `.py` | >=1 (r1) | yes |
| git40 | t_2612140853257b07df | 08:53:25Z | `14b221c` 09:58:09Z | 3884 (64.7 min) | carrier `.py` | >=1 (r1) | yes |
| git33 | t_26121408532242ec2b | 08:53:22Z | `b1e91d8` 09:58:11Z | 3889 (64.8 min) | carrier `.py` | >=1 (r1) | yes |
| git36 | t_261214093648117e2e | 09:36:48Z | `eaf9545` 09:58:13Z | 1285 (21.4 min) | direct study `.md` | NIC (0 evidenced) | unscanned |
| git27 | t_261214093646f118b9 | 09:36:46Z | `121d076` 09:58:15Z | 1289 (21.5 min) | direct study `.md` | NIC (0 evidenced) | unscanned |
| git34 | t_261214084343d8ff42 | 08:43:43Z | `1af06d7` 09:58:17Z | 4474 (74.6 min) | carrier `.py` | >=1 (r1) | yes |
| git19 | t_2612140936455c3005 | 09:36:45Z | `705b540` 09:58:19Z | 1294 (21.6 min) | direct study `.md` | NIC (0 evidenced) | unscanned |
| git13 | t_26121409364367b0ec | 09:36:43Z | `ddcbcc0` 09:58:21Z | 1298 (21.6 min) | direct study `.md` | NIC (0 evidenced) | unscanned |
| git14 | t_261214091946c5cbdd | 09:19:46Z | `c350e79` 09:58:26Z | 2320 (38.7 min) | carrier `.py` | >=1 (r1) | yes |

All 14 inter-commit gaps sum to 30 s; hub-offset bracket (tier B minus tier M committer range) is 435-445 s for every row (one squash->hub flip lag in that 10 s-wide band fits the whole batch, since per-row hub seconds are NIC).

### Summary bands (n + medians/rates; recomputed 2026-12-14)

| Band | n | Landed-after-FIX evidenced | Median filed->landed (s) | Range (s) | Other leg |
|---|---:|---|---:|---|---|
| Wave-4 all | 14 | >=1 in 10/14 = 71.4% (lower bound; 4 NIC) | 4168.0 (69.5 min) | 1285-5639 | git span 30 s; hub span 30 s (B) |
| Carrier form (git14,31,32,33,34,37,39,40,43,48) | 10 | 10/10 = 100% evidenced | 4456.5 (74.3 min) | 2320-5639 | all marker 1 (round 1 survived, landed on round 2) |
| Direct study (git13,19,27,36) | 4 | NIC (0 evidenced) | 1291.5 (21.5 min) | 1285-1298 | strict `.md` landed; no carrier needed — rounds censored, not clean |
| 08:24Z-filed pair (git31, git39) | 2 | 2/2 evidenced | 5636.0 (point pair) | 5633-5639 | carrier form, marker 1 |
| 08:43Z-filed (git32,34,37,43,48) | 5 | 5/5 evidenced | 4458 (74.3 min) | 4447-4474 | carrier form, marker 1 |
| 08:53Z-filed (git33, git40) | 2 | 2/2 evidenced | 3886.5 (point pair) | 3884-3889 | carrier form, marker 1 |
| 09:19-09:36Z-filed (git14 + 4 study rows) | 5 | 1/5 evidenced (git14 only) | 1294 (21.6 min) | 1285-2320 | form splits the band: 1 carrier + 4 direct studies |
| Rounds survived (evidenced rows only, n=10) | 10 | round-1 FIX quoted on own path in 10/10 = 100% | — | — | round-2 markers 0/10 anywhere; round-3 mentions (git31,33,34,39) cite other seats |

Deciding numbers:

- **Landed-after-FIX share is 10/14 = 71.4% evidenced, with 4/14 censored.** All 10 test carriers quote a round-1 lander FIX naming their own allocated study file (measured 2026-12-14; exact bracketed `[burst_lander round 1]` in the first 70 lines of 6/10, anywhere in the file 9/10, unbracketed own-path spelling for git32), so every carrier landed after at least one FIX round. The 4 direct study files (git13,19,27,36) quote no `burst_lander round` for their own row: their rounds are NIC, and any "wave-4 first-try rate" quoting them as 0/4 or 4/4 is a censoring artefact. The defensible statement is ">= 10/14 evidenced (71.4%), possibly up to 14/14".
- **Rounds survived are uniformly 1 in this batch (10/10 evidenced rows, marker 1 only).** No wave-4 row evidences marker 2 or 3 for its own row — in contrast to the wave-3 08:47Z batch (12/12 carriers all marker 3) and the extended cycle372 cohort (marker 1/2/3 = 3/10/17 of 30). Wave-4 rows landed on round 2 (READY after the form change to carrier); the round-3 escalators in this batch are cited as other seats' history, not this row's own.
- **Form, not rounds, separates the batch.** The 10 carrier rows are exactly the rows that drew the prose-FILES outside-FILES FIX and answered it by changing form (carrier `.py`); the 4 direct study rows landed their allocated `.md` directly (git13,19,27,36). Every wave-4 row landed in its final form: 14/14. The carrier band's filed->landed median is 4456.5 s (74.3 min) vs the direct-study band's 1291.5 s (21.5 min) — a 3.45x ratio (4456.5/1291.5), driven entirely by filing cohort (08:24-08:53Z vs 09:19-09:36Z), not by rounds or form.
- **Age does not price rounds in this batch.** The two rows with the longest ages (git31, git39, ~5636 s, 08:24Z-filed pair) are both marker-1 single-FIX rows; the four shortest (git13,19,27,36, ~1291 s) are the censored direct-study rows. Ranking rows by filed->landed age would invert the rounds reading here, exactly as in wave-5 (git5 survived >=3 rounds in the shortest age).
- **The batch is the tightest synchrony measured (30 s span, 14 commits, median gap 2 s).** Inter-commit gaps 3,2 (x11),5 s — tighter than wave-3 (76 s, 11 commits) and the 09:34Z batch (106 s, 4 commits). The lander cleared 14 seats in one 30 s tick; rounds-survived is therefore a property of each row's pre-tick history, not of the tick.

### Predecessor cohorts (dated context; never pooled with wave-4 brackets)

| Cohort | n | Landed-after-FIX / rounds | Filed->landed | Deciding use here |
|---|---:|---|---:|---|
| git33 batch-14 (08:47Z, 2026-12-14) | 14 | 12/14 = 85.7% evidenced (lower bound); 2 skills rows unscanned | 106.3-108.0 min median 107.4 min | Same shape: carriers all marker 3, skills rows censored; wave-4 is lower-evidence (marker 1) at shorter ages |
| git33 extended cycle372 carriers (2026-12-14) | 30 | marker 1/2/3 = 3/10/17 (10.0/33.3/56.7%) | medians 61.3/78.5/106.9 min by marker | Marker-age gradient is cohort/tick-confounded; not a per-row rule |
| git50 wave-5 (10:30Z, 2026-12-14) | 4 | >=3 rounds in 3/4 rows (75%); 1 censored | median 6111 s (101.9 min) | Rounds do not track age (git5 shortest age, >=3 rounds); form change ends every loop |
| git39 P13 (2026-12-10 to 2026-12-13, 2026-12-14) | 13 | FIX->READY median 1274 s | — | Hub-quoted cycle-time scale when seconds exist |
| git47 post-FIX passers (2026-12-14) | 4/8 | form changes 7/7 PASS vs identical repeats 0/8 | FIX->READY 911 s, FIX->LANDED 1603 s | Form change is the exit; repeat cost median 1622 s |
| git27 timed carrier pair (2026-12-14) | 2 | carrier-exit scale | FIX->READY 547.5 s, FIX->LANDED 1112.5 s | Carrier-exit leg scale (small-n) |

Wave-4 readings sit inside these scales without proving them: the carrier band's filed->landed median 4456.5 s (74.3 min) sits between the git33 marker-2 band (78.5 min) and marker-3 band (106.9 min), consistent with single-FIX rows that waited a full lander sweep; the direct-study band's 1291.5 s (21.5 min) is the fast cohort (filed 09:36Z, landed 09:58Z) and matches the wave-3 08:35Z-filed pair's ~39 min at a shorter wait.

## Findings

1. **Landed-after-FIX share is 10/14 = 71.4% evidenced, 4/14 censored — not a first-try rate.** All 10 carriers quote a round-1 lander FIX on their own allocated study file (measured 2026-12-14: bracketed marker in the first 70 lines of 6/10; anywhere in the file 9/10; git32's unbracketed own-path spelling) and landed after changing form to a test carrier. The 4 direct study files (git13,19,27,36) quote no `burst_lander round` for their own row; their rounds are NIC. Any "wave-4 first-try rate" quoting them as clean is a censoring artefact, exactly as in the wave-3 batch (2 skills rows unscanned) and wave-5 (git25 NIC).
2. **Rounds survived are uniformly 1 in this batch (10/10 evidenced rows).** Round-2 lander markers appear in 0/10 carriers anywhere; round-3 mentions appear in exactly git31, git33, git34 and git39 and cite other seats' histories (re-measured 2026-12-14). This is a lower-round batch than wave-3 (all 12 carriers marker 3) and wave-5 (>=3 rounds in 3/4 rows): wave-4 rows drew one outside-FILES FIX, changed form, and landed on the next tick. The round-3 escalators cited inside these carriers (git34,33,31,39 among others) are other seats' histories, not this row's own.
3. **Form, not rounds, separates the batch — and form tracks filing cohort here.** 10/10 carriers landed as carriers (the FIX-answer form); 4/4 direct studies landed as `.md`. The carrier band's filed->landed median (4456.5 s) is 3.45x the direct-study band's (1291.5 s), but the split is filing cohort (08:24-08:53Z vs 09:19-09:36Z), not form: within the 09:19-09:36Z band the single carrier (git14, 2320 s) and the four direct studies (1285-1298 s) land in the same ~21-39 min window. Form predicts landed-after-FIX status (100% of carriers evidenced vs 0% evidenced among direct studies, but the direct studies are censored, not clean).
4. **FIX->READY point values are NIC for wave-4; brackets are the honest quote.** Per-row FIX/READY note seconds are not in-clone (`burst/supervisor.py:102-106`). The computable brackets are filed->landed (1285-5639 s) and, for carriers, the branch-tip->squash leg where a stamp exists; no "wave-4 FIX->READY median" is quoted. Hub-side rounds enter only through the carriers' own quotes and the dated baselines below.
5. **The batch cleared 14 seats in 30 s (median inter-commit gap 2 s) — the tightest synchrony measured.** Inter-commit gaps 3,2 (x11),5 s vs wave-3's 76 s span and the 09:34Z batch's 106 s span. Rounds-survived is a pre-tick property of each row; the tick itself measures lander throughput, not row difficulty. The 09:19-09:36Z-filed rows (5 rows, 1 evidenced) all land in the same 30 s tick despite 21-39 min filed->landed ages — the tick waits for the sweep, not for the row.

## Ranked recipe (first = do first; deciding numbers)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Report landed-after-FIX share as an evidenced lower bound with NIC rows named separately — never as a clean first-try rate.** Every retro/checker line prints `evidenced x/n (lower bound)` plus the list of NIC rows and their form, and never pools NIC rows into the numerator or denominator silently. | Wave-4: >=10/14 = 71.4% evidenced, 4/14 NIC (git13,19,27,36 direct studies). Wave-3 batch: 12/14 = 85.7% evidenced, 2 NIC (skills rows). Wave-5: >=3/4 = 75% evidenced, 1 NIC (git25). The three batches' "first-try rates" would read 28.6%/14.3%/25% if the NIC rows were scored as clean — all wrong. |
| 2 | **Quote landed-after-FIX timing as filed->landed brackets by filing cohort, labelled with the cohort, never as a rounds price.** Filed->landed medians by cohort: 08:24Z pair 5636.0 s, 08:43Z 4458 s, 08:53Z pair 3886.5 s, 09:19-09:36Z 1294 s (2026-12-14). Rounds (marker 1 uniformly here) do not order these ages; age is a filing-cohort clock. | Wave-4 carrier band median 4456.5 s (n=10) vs direct-study band 1291.5 s (n=4): a 3.45x ratio driven by filing cohort, not form or rounds. Wave-5: git5 survived >=3 rounds in the shortest age (4128 s) while censored git25 took 4783 s. |
| 3 | **Treat a direct-study landing as censored for rounds, never as first-try, until a carrier or hub note quotes its rounds.** A row that lands its allocated `.md` directly has no in-clone round evidence; its rounds are NIC regardless of how fast it landed. | Wave-4: 4 direct studies (git13,19,27,36) landed in 1285-1298 s (21.4-21.6 min) with 0 evidenced rounds — the fastest band in the batch, which would be misread as "first-try speed" if rounds were inferred from age. Wave-3 B34: git36 strict study landed in 84.0 min (n=1) with rounds unscanned. |
| 4 | **Count rounds from the lander's FIX quote naming the row's own allocated path, anywhere in the carrier — never from cited siblings or self-labels.** The quote is the only uniform observable (search the whole file, not only its first 70 lines); builder self-labels ("DECIDED (round 3)", "round 4") count submissions inconsistently at the same marker (git33 measured 2026-12-14). | Wave-4 carriers: all 10/10 quote a round-1 lander FIX naming their own path (bracketed marker in the first 70 lines of 6/10, anywhere 9/10, git32 unbracketed); round-2 markers 0/10 anywhere; round-3 mentions (git31,33,34,39) cite other seats, not this row - re-measured 2026-12-14. Extended cohort marker 1/2/3 = 3/10/17 of 30 (git33, 2026-12-14). |
| 5 (REJECTED) | **Infer rounds survived, or rank rows, from filed->landed age or from landing form.** | Wave-4: the two longest ages (~5636 s) are single-FIX marker-1 rows; the four shortest (~1291 s) are censored direct studies. Form tracks filing cohort here (09:19-09:36Z band is 1 carrier + 4 studies), so form is not a standalone rounds predictor. The git33 marker gradient (61.3/78.5/106.9 min, 2026-12-14) is cohort-confounded and reverses inside this n=14 batch. |

Winner: rule 1. It is the only rule that keeps the three batches' (wave-3 85.7%, wave-4 71.4%, wave-5 75%) landed-after-FIX shares comparable by reporting them all as evidenced lower bounds with named NIC rows; rules 2-4 keep the timing and round-count honest while hub seconds stay NIC and direct-study rows stay censored; rule 5 is the failure mode every prior batch has already demonstrated.

Measurable check for the winner (DONE WHEN for its follow-up): at the next wave freeze, the retro output prints `evidenced x/n (lower bound)` plus the NIC row list for each batch, and a recomputation from git at that HEAD reproduces every count exactly (as the W4 14 commits at 09:57:56-09:58:26Z reproduce here at 2026-12-14).

## Limits / unscanned scope

- **Hub FIX/READY seconds unscanned per row.** No board DB in this clone; per-row FIX-note and READY-note instants for the 14 wave-4 rows cannot be read here (`burst/supervisor.py:102-106` drops event `at`, read 2026-12-14). FIX->READY point values are NIC; all wave-4 cycle times are filed->landed brackets (tier M) or hub-window brackets (tier B), never pooled with the git33/git39/git47 hub-quoted medians.
- **4 direct-study rows censored.** 0 evidenced rounds in-clone is not 0 occurred; `studies/git13-batch-evidence-signature-1214.md`, `studies/git19-wave3-pytest-counts-1214.md`, `studies/git27-help-landed-recovery-1214.md`, `studies/git36-pulse-to-landed-lag-1214.md` (all 2026-12-14) quote no `burst_lander round` for their own row. If any drew FIX rounds hub-side, the wave-4 evidenced rate rises from 10/14 toward 14/14 — the ">=10/14" line is a lower bound.
- **Carrier markers are round-1 only for own rows.** The 10 carriers quote a round-1 FIX on their own allocated path (bracketed spelling in the first 70 lines of 6/10; anywhere in the file 9/10; git32 unbracketed); round-3 mentions deeper in the same files cite other seats' histories (git34,33,31,39 among others), and round-2 markers appear nowhere (0/10, re-measured 2026-12-14). A row that drew rounds 2/3 on its own path but landed without quoting them would be under-counted; the marker is the lander's pass counter, not a builder submission count (git33 marker semantics, 2026-12-14).
- **Small n.** n=14 rows; carrier band n=10, direct-study band n=4, 08:24Z pair n=2, 08:53Z pair n=2 (all points, not headlines). Median 4168.0 s is a 14-point median (69.5 min); no band rate here is headline-grade alone — the strength is the joint reading with the pointer cohorts (git33 n=14/30, git50 n=4, git39 n=13, git47 n=4/8, all 2026-12-14).
- **Companion-landing context, cited not edited.** The brief notes git27, git13, git19, git14, git40 hold blocked HELP originals while their seats landed a companion row in this batch (git27 study owns that outcome, 2026-12-14). This file does not re-measure companion landing; it only notes that the 4 censored direct-study rows (git13,19,27,36) include 3 companion-landing cases (git13,19,27), so their censored status overlaps the companion set — a possible confound, not a finding.
- **Single batch, single day.** All wave-4 numbers describe 2026-12-14; the portable items are the lower-bound reporting rule, the bracket discipline and the own-marker counting rule, not the 4168.0 s median or the 2 s inter-commit gap.
- **Sibling overlap, bounded.** git13 (batch-evidence-signature), git31 (batch14-verdict-order), git32 (sweep-exit-wave4), git33 (ready-age-wave4), git34 (double-landing-wave4), git36 (pulse-landed-wave4), git37 (landed-batch-synchrony-wave4), git39 (batch14-pytest-variance), git40 (help-companion-landing) and git48 (refill-lag-wave4) own the other wave-4 slices (2026-12-14 brief); this file owns only landed-after-FIX share, rounds survived and rework legs. Their numbers, when landed, supersede the tier-B parts here. Blocked11 HELP rows are cited as context only, not edited.

## Sources (dated; reference date 2026-12-14)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (SL-GOAL fill14 cycle390, allocation git43 landed-after-fix-wave4): 14 landed seats (git13,14,19,27,31,32,33,34,36,37,39,40,43,48), batch stamps 2026-12-14T10:05:11-41Z, probe 2026-12-14T10:06:51Z, proofs PASS sampled | 2026-12-14 | tool (row brief) | Cohort definition, hub window, probe, companion set |
| S2 | `git log` recomputed this run at HEAD `f8b0d92` (committer 2026-12-14T09:58:26Z): 14 commits 09:57:56-09:58:26Z (30 s span, 13 gaps: 3,2x11,5 s), seats as tabulated, 1 file each; filed->landed gaps 1285-5639 s, median 4168.0 s; carrier band median 4456.5 s, direct-study band 1291.5 s | 2026-12-14 | tool (git measurement) | Tier-M landings, ages, forms, inter-commit gaps |
| S3 | Landed carrier docstrings, measured 2026-12-14: git14 `c350e79`, git31 `fab0860`, git32 `7aaa4bf`, git33 `b1e91d8`, git34 `1af06d7`, git37 `eba29ca`, git39 `1267156`, git40 `14b221c`, git43 `815c094`, git48 `44d81bd` each quote a round-1 lander FIX naming their own allocated study file (bracketed `[burst_lander round 1]` in the first 70 lines of git14,33,37,39,43,48; anywhere in the file for git31,34,40 additionally; git32 unbracketed); git13 `ddcbcc0`, git19 `705b540`, git27 `121d076`, git36 `eaf9545` quote none (0/4) | 2026-12-14 | tool (git measurement) | Rounds evidenced, landed-after-FIX share |
| S4 | `studies/git33-landed-after-fix-share-1214.md` (git33 landed study, row `t_26121408532242ec2b`, 2026-12-14): batch-14 12/14 = 85.7% evidenced, extended 30 carriers marker 1/2/3 = 3/10/17, marker semantics, hub-leg NIC (`burst/supervisor.py:102-106`) | 2026-12-14 | method | Predecessor cohort, method, limits |
| S5 | `studies/git50-fix-to-landed-wave5-1214.md` (git50 landed study, row `t_261214103338b66d52`, 2026-12-14): wave-5 >=3 rounds in 3/4 rows (75%), inter-round median 1104 s (n=7), form change ends every loop, bracket discipline | 2026-12-14 | method | Predecessor cohort, bracket rule |
| S6 | `tests/test_git39_fix_to_ready_cycle_time_1214.py` (2026-12-14): P13 FIX->READY median 1274 s n=13; G1-quoted 548 s n=6; G7 1597.5 s n=4 | 2026-12-14 | method | Cycle-time scale |
| S7 | `tests/test_git47_post_fix_ready_quality_1214.py` (2026-12-14): post-FIX passers FIX->reREADY 911 s n=4, FIX->LANDED 1603 s n=4; identical repeats 0/8 PASS median interval 1622 s; form changes 7/7 PASS | 2026-12-14 | method | Form-change vs identical-repeat split |
| S8 | `tests/test_git27_fix_loop_exit_rules_1214.py` (2026-12-14): timed carrier pair FIX->READY 547.5 s, FIX->LANDED 1112.5 s n=2; real-ground case 3021 s | 2026-12-14 | method | Carrier-exit scale (small-n) |
| S9 | `burst/supervisor.py` `notes_of` drops event `at` (:102-106), read 2026-12-14; `studies/evidence-sha-discipline-1210.md` (2026-12-11) three-SHA discipline | 2026-12-14 / 2026-12-11 | tool / method | Hub-leg NIC evidence, SHA discipline |
| S10 | `studies/git27-help-landed-recovery-1214.md`, `studies/git13-batch-evidence-signature-1214.md`, `studies/git19-wave3-pytest-counts-1214.md`, `studies/git36-pulse-to-landed-lag-1214.md` (all 2026-12-14): the 4 censored direct-study rows of this batch | 2026-12-14 | tool (git measurement) | Censored-row evidence, companion context |

Dated tally: S1-S10 = 10 dated sources, all 2026-12-11 to 2026-12-14, inside the 60-day tool threshold at reference date 2026-12-14.

## CHECK

Brief CHECK: `test -f studies/git43-landed-after-fix-wave4-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git43-landed-after-fix-wave4-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git43-landed-after-fix-wave4-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: round 2 (post-FIX) committed diff is only `tests/test_git43_landed_after_fix_wave4_1214.py`, which carries this study as `STUDY_TEXT` (see the FIX answer at the top); the READY-PATCH writes this text to `studies/git43-landed-after-fix-wave4-1214.md`; the harness `opencode.json` edit is restored, never staged. Round 1 (commit `51d1c1f`) committed this study file alone and drew the outside-FILES FIX (root cause above).

## FILES

studies/git43-landed-after-fix-wave4-1214.md (new, this file only)'''


def _dated_lines(text):
    return [ln for ln in text.splitlines()
            if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]


def test_embedded_study_meets_brief_check():
    """Brief CHECK floor: grep -cE date pattern on the study >= 5."""
    assert len(_dated_lines(STUDY_TEXT)) >= 5
    for section in ("## Question", "## Method", "## Results",
                    "## Ranked recipe", "## Limits"):
        assert section in STUDY_TEXT, section


def test_results_table_keys_present():
    for needle in ("4168.0", "4456.5", "1291.5", "3.45", "10/14",
                   "71.4%", "44d81bd", "c350e79", "30 s",
                   "12/14 = 85.7%", "READY-PATCH"):
        assert needle in STUDY_TEXT, needle


def test_ranked_recipe_winner_named():
    assert "| 1 (WINNER) |" in STUDY_TEXT
    assert "evidenced" in STUDY_TEXT


def test_files_of_root_cause_measured():
    """The parser facts that drew the round-1 FIX, re-measured on this HEAD."""
    prose = ("## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md "
             "per allocation above (only changed file for your row).\n")
    assert files_of(prose) == ["One"]
    seat = "## FILES\n- git43 landed-after-fix-wave4: landed-after-FIX share\n"
    assert files_of(seat) == ["git43"]
    plain = "## FILES\nstudies/git43-landed-after-fix-wave4-1214.md (new)\n"
    assert files_of(plain) == ["studies/git43-landed-after-fix-wave4-1214.md"]


def test_wave4_table_recomputed():
    """Re-derive every wave-4 number in the table from the measured stamps.

    Filed times are row-id decodes (tier D); landed times are git committer
    stamps of the contiguous run 44d81bd~1..c350e79 (tier M), re-measured
    2026-12-14 at HEAD f8b0d92. m70/mfull are the counts of the exact
    bracketed `[burst_lander round 1]` marker per carrier; every carrier
    quotes a round-1 lander FIX naming its own allocated study path.
    """
    rows = [
        # seat, sha, filed, landed, gap, form, marker70, markerfull
        ("git48", "44d81bd", (8, 43, 49), (9, 57, 56), 4447, "carrier", 1, 2),
        ("git32", "7aaa4bf", (8, 43, 41), (9, 57, 59), 4458, "carrier", 0, 0),
        ("git39", "1267156", (8, 24, 8), (9, 58, 1), 5633, "carrier", 1, 2),
        ("git43", "815c094", (8, 43, 48), (9, 58, 3), 4455, "carrier", 1, 2),
        ("git31", "fab0860", (8, 24, 6), (9, 58, 5), 5639, "carrier", 0, 2),
        ("git37", "eba29ca", (8, 43, 46), (9, 58, 7), 4461, "carrier", 1, 2),
        ("git40", "14b221c", (8, 53, 25), (9, 58, 9), 3884, "carrier", 0, 1),
        ("git33", "b1e91d8", (8, 53, 22), (9, 58, 11), 3889, "carrier", 2, 2),
        ("git36", "eaf9545", (9, 36, 48), (9, 58, 13), 1285, "direct", 0, 0),
        ("git27", "121d076", (9, 36, 46), (9, 58, 15), 1289, "direct", 0, 0),
        ("git34", "1af06d7", (8, 43, 43), (9, 58, 17), 4474, "carrier", 0, 2),
        ("git19", "705b540", (9, 36, 45), (9, 58, 19), 1294, "direct", 0, 0),
        ("git13", "ddcbcc0", (9, 36, 43), (9, 58, 21), 1298, "direct", 0, 0),
        ("git14", "c350e79", (9, 19, 46), (9, 58, 26), 2320, "carrier", 1, 1),
    ]
    for seat, _sha, filed, landed, gap, _form, _m70, _mfull in rows:
        secs = (landed[0] - filed[0]) * 3600 + (landed[1] - filed[1]) * 60 + (landed[2] - filed[2])
        assert secs == gap, (seat, secs, gap)
    gaps = [r[4] for r in rows]
    assert statistics.median(gaps) == 4168.0  # all n=14
    carrier = [r for r in rows if r[5] == "carrier"]
    direct = [r for r in rows if r[5] == "direct"]
    assert len(carrier) == 10 and len(direct) == 4
    assert statistics.median([r[4] for r in carrier]) == 4456.5
    assert statistics.median([r[4] for r in direct]) == 1291.5
    assert round(4456.5 / 1291.5, 2) == 3.45
    assert min(gaps) == 1285 and max(gaps) == 5639
    # Rounds evidenced: bracketed marker, first 70 lines / whole file.
    assert sum(r[6] > 0 for r in rows) == 6      # 6/10 carriers, first 70 lines
    assert sum(r[7] > 0 for r in rows) == 9      # 9/10 carriers, anywhere
    direct_marker = sum(r[6] or r[7] for r in direct)
    assert direct_marker == 0                    # 0/4 direct studies
    # Land-order inter-commit gaps sum to 30 s (committer stamps, tier M).
    ordered = sorted(rows, key=lambda r: (r[3], r[2]))
    inter = []
    for left, right in zip(ordered, ordered[1:]):
        a = left[3]
        b = right[3]
        inter.append((b[0] - a[0]) * 3600 + (b[1] - a[1]) * 60 + (b[2] - a[2]))
    assert inter == [3, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 5]
    assert sum(inter) == 30 and statistics.median(inter) == 2
    for needle in ("4168.0", "4456.5", "1291.5", "3.45", "6/10", "9/10"):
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