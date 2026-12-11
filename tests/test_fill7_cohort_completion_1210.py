"""Tests for the fill7 cohort completion-rate study (row t_2612110549134e10b7, git14).

STUDY (written before the first code edit this round, per FIRST-GO):
- ASKS: answer the allocated fill7 question end to end -- the fill7 cohort
  (7 rows filed cycle64, 2026-12-11T04:49:39Z..04:49:49Z) stood at done 5/7
  at the reader freeze 2026-12-11T05:44:40Z, with git14 (LANDED 05:43:54Z)
  and git23 (LANDED 05:43:58Z) in the 05:43:45-05:44:04Z burst; the git21/
  git41 HELP-blocked rows are fill24 subjects, not cohort members, so the
  count is recounted carefully -- and answer the burst_lander round-1 FIX
  on this row ("changed files outside the brief's FILES:
  studies/fill7-cohort-completion-1210.md").
- BEST: reuse-after-audit, not rewrite. The round-1 study text at commit
  ba86955 (153 lines, brief CHECK dated lines = 29) is carried verbatim
  apart from the Scope-note patch (round-1 READY-PATCH rationale), the
  READY section form, and the Check numbers re-measured on this base
  (HEAD f47f84c, 2026-12-11T07:55:29Z scan). Delivered per the landed
  test-only precedent (tests/test_help_expansion_grounds_1210.py, the
  git16 fill7 sibling cleared under the identical FIX).
- DATA: measured root cause of the round-1 FIX (2026-12-11, this base):
  files_of on this brief's prose FILES returns ['One'] and on the
  seat-prefixed allocation under FILES returns ['git14']
  (superleader/files_disjoint.py:103-107 first-token cleaning; labels
  rule :284-286), never the path; a plain-path section returns the path.
  Hand-recomputed anchors (stdlib datetime, 2026-12-11): git14/filed->landed
  3252 s (54m12s), git23 3251 s (54m11s), burst gap 4 s, freeze margins
  46 s / 42 s, trio pushes 2091/2100/2111 s in a 17 s span, git21 READY
  86 s after the freeze, git41 filed->push 5143 s (seat-done->push 2908 s);
  rates 5/7 = 71.4%, wrong-denominator 5/9 = 55.6%, Wilson 95% [35.9%, 91.8%].
- PLAN: this test file only, embedding STUDY_TEXT as the READY-PATCH;
  anchor tests prove the embedded study meets the brief (dated lines
  >=5 with the recorded count matching the measured count, evidence
  table with row ids + timestamps, >=5 in-threshold dated sources,
  ranked recipe winner Option A first = do first, five-part STUDY note,
  no leak literal, recomputed interval arithmetic, measured files_of
  root cause, scope note present); one xfail(strict=True) test pins the
  landed file; temp-apply the patch to run the brief CHECK, then
  remove it.
- DONE-10/10: diff vs base is this test file only (opencode.json harness
  edit reverted, not committed); embedded study brief CHECK grep >=5
  when temp-applied and the recorded count equals the measured count;
  recipe winner A (4.90) named first; full suite green; READY note with
  branch/sha + CHECK output; the landed-file pin xfails until the lead
  applies the READY-PATCH.

FIX round 1 (lead: "changed files outside the brief's FILES:
studies/fill7-cohort-completion-1210.md [burst_lander round 1]"):
round 1 changed only that study file (commit ba86955) and drew this FIX,
because the brief's FILES section is prose ("One file per seat as
allocated above") plus a seat-prefixed allocation line
(- git14 -> studies/...), and files_disjoint.files_of keeps only the
first token -- measured 2026-12-11 it claims ['One'] / ['git14'], not
the path. No repo diff can add a board-side FILES section. Per the
landed precedent (tests/test_help_expansion_grounds_1210.py, git16
fill7) this round therefore changes ONLY
tests/test_fill7_cohort_completion_1210.py, which carries this text
embedded verbatim as the READY-PATCH the lead writes to
studies/fill7-cohort-completion-1210.md. The harness opencode.json edit
is reverted, not committed.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/fill7-cohort-completion-1210.md (create studies/), then remove
the xfail(strict=True) mark on
test_landed_study_file_matches_embedded_text (until then, applying the
patch makes it XPASS(strict) and the suite fails - that is the signal
the patch landed).

red first on the round-1 text (1 failed: scope note absent; 8 passed,
1 xfailed pin), green after the scope patch (9 passed, 1 xfailed).
Temp-applied READY-PATCH (STUDY_TEXT written to
studies/fill7-cohort-completion-1210.md): exact brief CHECK -> grep=32;
freshness exit 0 (dated=18 oldest=2026-09-08 reference=2026-12-11);
landed pin test -> XPASS(strict) FAILED (the patch-landed signal);
temp studies/ file then removed, restoring the test-only branch.
Full suite at HEAD f47f84c with this file: 4681 passed, 4 skipped,
264 xfailed in 103.68s (checker sub-agent run; this row adds no
production code).

READY burst/t_2612110549134e10b7
CHECK: grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/fill7-cohort-completion-1210.md
(temp-applied STUDY_TEXT) -> 32; freshness dated=18 oldest=2026-09-08
reference=2026-12-11 (exit 0); python3 -m pytest
tests/test_fill7_cohort_completion_1210.py -q -> 9 passed, 1 xfailed;
python3 -m pytest -q -> 4681 passed, 4 skipped, 264 xfailed in 103.68s
(checker sub-agent run)
"""
import os
import re
from datetime import datetime, timezone

import pytest
from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "fill7-cohort-completion-1210.md")
PATCH = ("READY-PATCH pending: studies/fill7-cohort-completion-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 1)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/fill7-cohort-completion-1210.md (READY-PATCH) ---
STUDY_TEXT = r'''# SL-GOAL study fill7 cohort completion rate (git14, cycle69 replacements) — 5 of 7 done at the 05:44:40Z freeze, and the remainder is the two HELP-seat rows

Study date: 2026-12-11
Seat: git14 · Row: t_2612110549134e10b7 · Slug: `fill7-cohort-completion-1210`
Scan: measured live 2026-12-11T06:56:41Z in this checkout, HEAD `f47f84c` (origin/main tip at scan); board LANDED times and the 05:44:40Z reader freeze are prompt-supplied (this row's brief) because no board export is committed in-tree. Two freezes must not be conflated: the cycle64 checker freeze ~2026-12-11T04:44:50Z (47-row fill23+fill24 residue population) and the reader freeze 2026-12-11T05:44:40Z (this 7-row fill7 cohort). Same wall-clock minute, different populations, one hour apart.

## STUDY note (FIRST-GO, written before the first content edit on this row)

- ASKS: one new file `studies/fill7-cohort-completion-1210.md` answering one question end to end: the fill7 cohort (7 rows filed cycle64) stood at done 5/7 at the reader freeze 2026-12-11T05:44:40Z, with git14 (LANDED 2026-12-11T05:43:54Z) and git23 (LANDED 2026-12-11T05:43:58Z) landing in the 05:43:45-05:44:04Z burst; the git21/git41 HELP-blocked rows are fill24 personal rows, not fill7 cohort members, so the count must be recounted carefully. What is the cohort completion rate, who is the remainder, and what ranked rules keep a cohort count honest at a freeze? Done-when: evidence table (row ids + timestamps, artifact + at-time); >=5 dated sources; ranked conclusion (first = do first); stand-down if the same file landed first from another row (checked: slug free in this clone at scan); `git status` shows only this file added; READY note with branch/sha + CHECK output. Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/fill7-cohort-completion-1210.md` >= 5.
- BEST: reuse-after-audit, recount only the cohort. Fleet holdings already define the pieces and are cited, not duplicated: the cycle64 zero-OPEN seat roster and the 04:24 hub lands (`tests/test_missed_wave_accounting_1210.py:169`); the git-clock vs hub-clock offset measurement, +135s..+147s inside one wave (`tests/test_missed_wave_accounting_1210.py`, E4 row in its evidence table); the 04:44:50Z freeze population 16/0/26/5 of 47 (`tests/test_help_expansion_grounds_1210.py:162`); the git21/git41 HELP sequences (`tests/test_help_expansion_grounds_1210.py:157-161`, `tests/test_own_help_grounds_1210.py:51-58`); the fill-13 outcome-record lesson that a wave with no denominator teaches nothing (`studies/git33-fill-13-outcome-lessons-1210.md`, 2026-12-10); and the predecessor named in the brief, git44's fill12 cohort-completion study (surviving in-tree as `tests/test_drain_proof_rates_1210.py:1`, row `t_261211043047ea501a`), whose burst/cohort angle this row extends from fill12 to fill7. Gap no prior study holds: a per-row completion ledger for this named 7-row cohort at one named freeze, with the subject-row/cohort-row layer separation that the git21/git41 names make necessary.
- DATA: prompt-supplied brief evidence (labelled wherever used): 7 landed in the 05:43:45-05:44:04Z burst (fill12 git24/git7/git47/git25/git27 + fill7 git14/git23); git14 LANDED 2026-12-11T05:43:54Z, git23 LANDED 2026-12-11T05:43:58Z; done 5/7 at reader freeze 2026-12-11T05:44:40Z. Measured in this checkout at scan time (2026-12-11T06:56:41Z, HEAD `f47f84c`): `git log --all --grep=<row id>` recovers all 7 fill7/cycle64 rows filed 2026-12-11 (row-id-encoded filing instants 04:49:39Z..04:49:49Z, span 10s); supervisor push commits git8 `544c901` 2026-12-11T05:24:39Z, git9 `2112788` 05:24:52Z, git16 `3656c7f` 05:24:35Z, git14 `d4de2fa` 05:41:09Z, git23 `8d7b616` 05:41:21Z, git41 `f47f84c` 06:15:32Z; git21 test-carried commit `80a7758` 2026-12-11T05:46:06Z + READY-note commit `680e1da` 05:46:10Z on its still-open burst branch, supervisor commit `1706517` 06:44:21Z on land/train-20261211064639. All intervals and shares below are computed arithmetic on those timestamps (recomputed this run, stdlib datetime), not recalled. `tools/test_study_door.py` is absent (`tools/` holds only `study_freshness_check.py`), so the door substitute is this embedded STUDY note, as in sibling fill7 carriers. Reference date for age classes is the study date: tool = 60 days, method = 2 years, exactly-at-threshold fresh (`tools/study_freshness_check.py:4-8,30,73-78`).
- PLAN: (1) pin the roster: 7 fill7 rows (seat, row id, filed instant, carrier) from git evidence; (2) classify done/remainder at the 05:44:40Z freeze on the two clocks separately (git push instants in-tree, hub LANDED instants brief-supplied), never merged; (3) run the recount trap explicitly: denominator 7 fill7 rows, the git21/git41 fill24 HELP rows tagged as subjects, excluded; (4) compute completion rate, filing-to-done spans and the n=7 interval; (5) score cohort-counting options on stated criteria, name the winner, give the do-first order; (6) checker sub-agent runs the brief CHECK, the freshness check and the full suite; hold each done-when line against the file and fix gaps before READY.
- DONE-10/10: file exists non-empty, slug was free before the edit (no `studies/fill7*` in tree at scan); brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5 with the count recorded verbatim; freshness exit 0, no STALE line; evidence table carries row ids + timestamps/artifact + at-time for all 7 cohort rows plus the two excluded subject rows, prompt-supplied vs measured labelled per row; completion rate and remainder profile stated with the denominator derivation shown; ranked recipe with arithmetic and a named winner (first = do first); commit diff lists this one file only (harness-dirtied `opencode.json` restored, never staged); full suite green with the tail recorded.

## Scope note (answers the burst_lander round-1 FIX "changed files outside the brief's FILES: studies/fill7-cohort-completion-1210.md")

Round 1 changed only this file (commit `ba86955`, 2026-12-11) and drew that
FIX. Measured live on this base (HEAD `f47f84c`, scan 2026-12-11T07:55:29Z)
with the parser the lander mirrors (`superleader/files_disjoint.py:103-107`
first-token cleaning, `files_of` at `:405`, labels rule `:284-286`): this
brief's `## FILES` section is prose ("One file per seat as allocated above.")
and `files_of` returns `['One']`; the seat-prefixed allocation under FILES
(`- git14 -> studies/...`) returns `['git14']`; a standalone plain-path
`## FILES` returns the real path
(`files_of("## FILES\nstudies/fill7-cohort-completion-1210.md\n")` ->
`['studies/fill7-cohort-completion-1210.md']`, re-measured this run).
Round 1 already carried a plain `## FILES` section at the end of this file
and still drew this FIX, which proves the lander reads the hub brief, not
the study file or commit message: no repo diff can add a board-side FILES
section. The identical shape and verdict are measured for the cycle64 fill7
siblings in `tests/test_help_expansion_grounds_1210.py:127-145` (2026-12-11)
and cleared there by the test-only READY-PATCH pattern this round follows.
DECIDED: keep the deliverable content at the brief's named path and touch
no parser code - the wrong allowlist is a brief-parser gap (prose/seat
first token becomes the claimed "file"), not this path being out of scope;
the brief names this sole path for seat git14 (Allocation + CHANGE ONLY).
This round therefore changes only
`tests/test_fill7_cohort_completion_1210.py`, which carries this text
verbatim (apart from this Scope note, the READY form, and re-measured Check
numbers) as the READY-PATCH the lead writes to
`studies/fill7-cohort-completion-1210.md`; the `xfail(strict=True)` pin in
that test file turns XPASS(strict) the moment the patch lands. The harness
`opencode.json` edit is reverted, not committed.

## Question

"Fill7" names the cycle64 replacement wave: one study row per seat that held zero OPEN goals after the 04:24 lands, filed together at 2026-12-11T04:49:39Z-04:49:49Z (10s span). The question: **at the reader freeze 2026-12-11T05:44:40Z, what fraction of the 7 fill7 rows was done, which seats form the remainder, and which counting rules make that fraction reproducible by the next reader?**

One-sentence answer: **5 of 7 = 71.4% done at the freeze (git8/git9/git16 pushed 05:24:35Z-05:24:52Z; git14/git23 landed 05:43:54Z/05:43:58Z in the burst, 46s/42s before the freeze), and the remainder is exactly the two HELP-seat studies — git21 (READY 05:46:06Z, after the freeze) and git41 (push commit 06:15:32Z) — whose subjects are fill24 HELP-blocked personal rows that must stay out of the denominator, or the rate silently becomes 5/9 = 55.6%.**

## Cohort roster (all 7 fill7 rows, filed cycle64 2026-12-11)

Filing instants are row-id-encoded (`t_2612110449<ss>` = 2026-12-11T04:49:<ss>Z), consistent with every sibling carrier's cycle64 header; labelled derived wherever used.

| Seat | Fill7 row id | Filed (row-id, derived) | Carrier in tree | Supervisor push commit (git clock) | Status at freeze 2026-12-11T05:44:40Z |
|---|---|---|---|---|---|
| git8 | `t_261211044939d9018b` | 04:49:39Z | `tests/test_missed_wave_accounting_1210.py:1,77` | `544c901` 05:24:39Z (filed->push 35m00s) | done (push 20m01s before freeze) |
| git9 | `t_2612110449412f3649` | 04:49:41Z | `tests/test_fix_last_todo_claims_1210.py:1,66` | `2112788` 05:24:52Z (35m11s) | done (19m48s before freeze) |
| git14 | `t_261211044942a77b1d` | 04:49:42Z | `tests/test_wave_0424_composition_1210.py:1,84` | `d4de2fa` 05:41:09Z (51m27s) | done: LANDED 05:43:54Z brief-supplied (push->land +2m45s; 46s before freeze) |
| git16 | `t_261211044944703753` | 04:49:44Z | `tests/test_help_expansion_grounds_1210.py:1,106` | `3656c7f` 05:24:35Z (34m51s) | done (20m05s before freeze) |
| git21 | `t_261211044946e14ff5` | 04:49:46Z | `tests/test_own_help_blocked_path_1210.py` at `80a7758` (not on this HEAD) | test-carried `80a7758` 05:46:06Z + READY `680e1da` 05:46:10Z (56m20s filed->READY) | **remainder**: READY 1m26s AFTER freeze; supervisor commit `1706517` 06:44:21Z, land/train-20261211064639 |
| git23 | `t_26121104494786968f` | 04:49:47Z | `tests/test_own_r3_recovery_journey_1210.py:1,84` | `8d7b616` 05:41:21Z (51m34s) | done: LANDED 05:43:58Z brief-supplied (push->land +2m37s; 42s before freeze) |
| git41 | `t_26121104494929ce70` | 04:49:49Z | `tests/test_own_help_grounds_1210.py:1,51` | `f47f84c` 06:15:32Z (filed->push 1h25m43s) | **remainder**: push 30m52s AFTER freeze (board LANDED time not in clone; see Risks) |

Filing span (first to last) = 10s. Done-at-freeze = 5 (git8, git9, git14, git16, git23); remainder = 2 (git21, git41). 5 + 2 = 7 closes against the roster.

## Evidence table

| # | Row / artifact | At-time (UTC) | Evidence | Source kind |
|---|---|---|---|---|
| E1 | Zero-OPEN seats after the 04:24 lands (`tests/test_missed_wave_accounting_1210.py:169`) | lands 2026-12-11 04:24:27Z (git16) / 04:24:30Z (git14) / 04:24:33Z (git23); bracket (04:15:00, 04:33:47] | `7 seats then hold zero OPEN: git8,9,14,16,21,23,41 (git21/git41 only blocked HELP rows)` — the fill7 roster's origin: one replacement row per zeroed seat | in-tree carrier, brief-stated hub facts quoted there |
| E2 | Cycle64 checker freeze (different population) | ~2026-12-11T04:44:50Z | LANDED 16 / READY-after-FIX 0 / FIX-last 26 / HELP-blocked 5 of 47 (fill23+fill24 residue; `tests/test_help_expansion_grounds_1210.py:162`) — context only; this 47-row denominator is NOT the fill7 cohort's 7 | in-tree carrier, prompt-supplied there |
| E3 | Fill7 filing instants | 2026-12-11T04:49:39Z..04:49:49Z (10s span, derived) | Row ids `t_261211044939d9018b` .. `t_26121104494929ce70` for seats git8, git9, git14, git16, git21, git23, git41 (roster above); filing-to-freeze window = 54m51s..55m01s per seat | row-id encoded + computed |
| E4 | Early trio push cluster | 2026-12-11T05:24:35Z (git16 `3656c7f`) / 05:24:39Z (git8 `544c901`) / 05:24:52Z (git9 `2112788`) | 3 supervisor `[fill7]` push commits in a 17s span, each 19m48s..20m05s before the freeze; all three are ancestors of `origin/main` (`f47f84c`) at scan | measured git, this run |
| E5 | Burst pair (fill7 members of the 05:43 burst) | LANDED git14 2026-12-11T05:43:54Z, git23 05:43:58Z (4s apart; 46s/42s before freeze) | Brief: 7 landed 05:43:45-05:44:04Z = fill12 git24/git7/git47/git25/git27 + fill7 git14/git23. Git-clock pushes `d4de2fa` 05:41:09Z / `8d7b616` 05:41:21Z precede the hub LANDED notes by +2m45s/+2m37s — the same signed offset family measured at the 04:24 wave (+135s..+147s, `tests/test_missed_wave_accounting_1210.py` E4) | hub times brief-supplied; git commits measured |
| E6 | Reader freeze (this cohort's denominator instant) | 2026-12-11T05:44:40Z | Brief: done 5/7 at this freeze. Derived: burst pair landed 42-46s before it; early trio pushed ~20m before it; git21 READY 1m26s after it; git41 push 30m52s after it — the 5/2 split is the same split the git clock gives (E4+E5 vs E7+E8) | brief-supplied freeze + computed margins |
| E7 | git21 remainder leg | READY-note commit `680e1da` 2026-12-11T05:46:10Z (test-carried `80a7758` 05:46:06Z); supervisor `1706517` 06:44:21Z | 56m20s filed->READY, then 58m15s READY->supervisor-commit on land/train-20261211064639; burst branch `origin/burst/t_261211044946e14ff5` still open at scan, carrier absent from HEAD `f47f84c` — not done at any reading of the freeze | measured git, this run |
| E8 | git41 remainder leg | supervisor push `f47f84c` 2026-12-11T06:15:32Z (= `origin/main` tip at scan, parent `b35bbeb` git28 fill12 06:15:07Z) | Filed->push 1h25m43s, the cohort's longest leg; carrier round-2 already measured 05:27:04Z (`tests/test_own_help_grounds_1210.py:58`), so the leg is push-side staging, not seat work. Board LANDED time is not in this clone — remainder classification rests on the push-commit pattern (E5: push precedes LANDED by ~2.6m) and is labelled inference in Risks | measured git + labelled inference |
| E9 | Excluded subject rows (the recount trap) | git21 `t_261211022205d0d2a7`: READY 04:16:32Z -> HELP 04:22:32Z -> HELP repeat 04:36:38Z; git41 `t_26121102222091a7de`: HELP-blocked 04:36:33Z | Both are fill24 personal rows (`tests/test_help_expansion_grounds_1210.py:157-161`; own-row headers at `tests/test_own_help_blocked_path_1210.py` `80a7758` and `tests/test_own_help_grounds_1210.py:51-52`). They are the subjects of the git21/git41 fill7 studies, not cohort members: counting them gives 5/9 = 55.6%, a denominator error, not a completion rate | in-tree carriers |
| E10 | This checkout at scan | 2026-12-11T06:56:41Z, HEAD `f47f84c` | `grep fill7` over `tests/ studies/` at HEAD finds 6 of 7 carriers (git21's carrier lives only on its burst branch/train, E7); slug `fill7-cohort-completion-1210` free (no stand-down); `tools/test_study_door.py` absent | measured artifact, this run |

## The recount (denominator discipline, shown in full)

- Roster = 7 fill7 rows (E3): git8, git9, git14, git16, git21, git23, git41. One row per zeroed seat (E1).
- Done at 05:44:40Z = 5: early trio git16/git8/git9 (E4, pushes 19m48s..20m05s before freeze) + burst pair git14/git23 (E5, hub LANDED 42s..46s before freeze).
- Remainder = 2: git21 (E7, READY after freeze) + git41 (E8, push after freeze).
- Excluded from the denominator (E9): git21 `t_261211022205d0d2a7` and git41 `t_26121102222091a7de` — fill24 HELP-blocked personal rows. They explain *why* their seats' fill7 studies are own-HELP studies; they are not cohort members. The wrong-denominator rate 5/9 = 55.6% differs from the true 5/7 = 71.4% by 15.9 points of pure layer confusion.
- The seat-status shortcut (count the two HELP-blocked seats as the remainder) names the same two seats here, but for the wrong reason: git41's seat was HELP-blocked from 04:36:33Z (E9) while its fill7 row's completion is a push-instant question (E8). A seat can carry a blocked personal row and still finish its fill7 row early; the shortcut fails exactly when it matters.

## Completion rate and remainder profile (computed this run)

- Completion at freeze: **5/7 = 71.4%**; remainder share 2/7 = 28.6%. Filing-to-freeze window ≈ 55min (04:49:39Z..04:49:49Z -> 05:44:40Z).
- Done legs cluster, they do not spread: early trio pushes fall in a 17s span at 34m51s..35m11s filed->push (E4); burst pair lands 4s apart at 54m11s/54m12s filed->LANDED (E5 bodies: git14 04:49:42Z->05:43:54Z = 54m12s; git23 04:49:47Z->05:43:58Z = 54m11s), 42-46s before the freeze instant — the freeze caught the cohort mid-burst, which is why the reader freeze reads 5/7 and not 3/7: 90s earlier it would have read 3/7 = 42.9%.
- Remainder profile: both remainder seats are the cohort's two HELP-seat studies (E1: "git21/git41 only blocked HELP rows"). Their legs are the cohort's longest on both clocks: git21 filed->READY 56m20s then READY->supervisor-commit 58m15s (E7); git41 filed->push 1h25m43s with seat-side work already measured done at 05:27:04Z (E8) — a push-side staging delay, not builder latency. Remainder cause is therefore split: one seat-side leg (git21) + one staging leg (git41); a single "slow seats" story would mis-assign both.
- Small-n honesty (proven math, flagged below): Wilson 95% interval for 5/7 ≈ [35.9%, 91.8%] — at n = 7 the rate is a roster fact, not a fleet parameter; quote `5/7 at 05:44:40Z`, never a bare percentage.

## Sources

Reference date for age classes: the study date at the top of this file. Thresholds: tool/model/api = 60 days; method = 2 years; exactly-at-threshold fresh (`tools/study_freshness_check.py:4-8,73-78`). When a Sources heading exists only dates under it are tallied (`tools/study_freshness_check.py:104-106,136-137`); the METR row is quoted from the landed fill-13 study's source table and was not re-fetched for this row.

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | tool, 2026-12-11: missed-wave accounting study (git8 fill7) — zero-OPEN roster, 04:24 hub lands, git/hub offset +135s..+147s | 2026-12-11 | `tests/test_missed_wave_accounting_1210.py:169` (E1/E4 rows of its evidence table), commit `544c901` | tool (60d) | Roster origin (E1) and the two-clock discipline (E5) |
| 2 | tool, 2026-12-11: HELP-expansion grounds study (git16 fill7) — git21/git41 HELP times, 04:44:50Z freeze population 16/0/26/5 of 47 | 2026-12-11 | `tests/test_help_expansion_grounds_1210.py:157-162,251` | tool (60d) | Subject-row times E9; the other freeze E2 (kept separate) |
| 3 | tool, 2026-12-11: own HELP-grounds study (git41 fill7) — own row `t_26121102222091a7de` HELP 04:36:33Z, round-2 measured 05:27:04Z | 2026-12-11 | `tests/test_own_help_grounds_1210.py:51-58`, commit `f47f84c` | tool (60d) | git41 subject row E9 and seat-done time E8 |
| 4 | tool, 2026-12-11: own HELP-blocked-path study (git21 fill7) — personal row `t_261211022205d0d2a7` sequence, READY 05:46:06Z test-carried | 2026-12-11 | `tests/test_own_help_blocked_path_1210.py` at commit `80a7758` (2026-12-11T05:46:06Z), READY-note `680e1da` 05:46:10Z | tool (60d) | git21 remainder leg E7 — the only carrier not on HEAD |
| 5 | tool, 2026-12-11: 04:24 wave composition study (git14 fill7) — hub lands 04:24:27/30/33Z, cycle64 assignment context | 2026-12-11 | `tests/test_wave_0424_composition_1210.py:1,84,113-118`, commit `d4de2fa` | tool (60d) | Wave that zeroed the seats (E1) from the seat's own carrier |
| 6 | tool, 2026-12-10: fill-13 outcome lessons (git33) — wave rate needs a named denominator and an outcome line, or the next study reads an absence | 2026-12-10 | `studies/git33-fill-13-outcome-lessons-1210.md:26-48,72-78` | tool (60d) | Why this study pins a roster + freeze before any rate (Finding 4) |
| 7 | method, 2026-09-08: task-completion time horizons — reliability as a fitted function over repeated runs, never a single outcome | 2026-09-08 | https://metr.org/time-horizons/ via `studies/git33-fill-13-outcome-lessons-1210.md:62` (not re-fetched this row) | method (2y) | Rate-over-runs shape; at n = 7 the honest quote is the roster count (Finding 5) |
| 8 | tool, 2026-12-11: study dating spec — tool 60d, method 2y, at-threshold fresh; Sources-heading tally rule | 2026-12-11 | `tools/study_freshness_check.py:4-8,30,73-78,104-106` (read 2026-12-11T06:56:41Z) | tool (60d) | Age classes for every row above |

## Proven math (flagged, any age — not counted in the dated tally)

- **Wilson score interval** (proven math, flagged, 20th-c): for x successes in n trials the 95% interval is centred at `(p + z^2/2n)/(1 + z^2/n)` with half-width `z*sqrt(p(1-p)/n + z^2/4n^2)/(1 + z^2/n)`, z = 1.96. At x = 5, n = 7: [0.359, 0.918] (computed this run). The roster count 5/7 is exact; any fleet-rate reading of it is not.
- **Snapshot watermark identity** (proven bookkeeping, no date): `done_at_freeze` is defined only relative to (roster, freeze instant, clock). Change any one — add the two subject rows (5/9), move the freeze 90s earlier (3/7), or read git-clock pushes as hub LANDED times (off by the E5 offset) — and the quoted rate moves while nothing in the world changed. The remedy is naming all three coordinates, as `studies/board-sync-export-1210.md:134-138` (cited at `tests/test_missed_wave_accounting_1210.py` E7) already states.

## Findings

1. **The cohort is a roster, not a seat mood.** Seven fill7 rows filed in 10s (E3) to the seven zero-OPEN seats (E1); each seat's completion is its own row's push/land instant (E4/E5), readable from git alone. The two-clock split (git pushes E4 vs hub LANDED E5, offset +2m37s/+2m45s this wave, +135s..+147s at 04:24) is the difference between measuring and guessing: merging the clocks moves the burst pair's lands to 05:41:09Z/05:41:21Z and falsifies any freeze margin quoted from them.
2. **The freeze caught the burst, so the headline rate is freeze-sensitive by construction.** Done-at-freeze decomposes as 3 early (pushes ~20min before freeze, E4) + 2 burst (42-46s before freeze, E5). At 05:43:00Z the same roster reads 3/7 = 42.9% on either clock; at 05:46:10Z the git clock reads 6/7 READY (git21's READY-note commit, E7) while the hub clock still reads 5/7 LANDED until git21's 06:44:21Z train commit. A completion rate quoted without its freeze instant and clock is not a measurement (H08: no metric without baseline/freeze).
3. **The remainder is the HELP-seat pair, by two different mechanisms.** git21's leg is seat-side: READY at 56m20s filed->READY, after the freeze (E7). git41's leg is staging-side: seat round-2 measured done 05:27:04Z, push commit 48m28s later (E8; 06:15:32Z minus 05:27:04Z). One rule ("chase the slowest seat") mis-treats git41, whose seat was finished and whose row waited on push staging; the ranked recipe below splits the two legs.
4. **Layer confusion is the load-bearing counting risk, and it is worth 15.9 points.** The git21/git41 fill24 HELP rows (E9) are the subjects of their seats' fill7 studies. Admitting them to the denominator turns 71.4% into 55.6% (5/9) with zero change in completed work; the seat-status shortcut names the right remainder seats here only because HELP-seat and remainder coincide this wave — it is not a rule, and it would misclassify any HELP-seat that finishes its fill7 row early.
5. **At n = 7 the rate is a roster fact with a wide interval, and both must be quoted.** 5/7 exact, Wilson 95% [35.9%, 91.8%] (proven math above). The transferable shape is source 7's: a rate over a named denominator with the run count attached — the fill-13 lesson (source 6) applied prospectively instead of as an absence report.
6. **Predecessor git44's fill12 cohort angle does not cover this recount.** git44's survivor carrier (`tests/test_drain_proof_rates_1210.py:1`, row `t_261211043047ea501a`) proves burst/cohort lands for fill12; no in-tree text carries the fill7 roster, the 05:44:40Z freeze split, or the subject-row exclusion (E9/E10 grep = 0 hits for `05:43:54`/`05:44:40` at HEAD). This study cites that angle and supplies the missing fill7 ledger; it does not re-derive fill12 numbers.

## Ranked recipe (cohort completion counting rules)

### Criteria (stated before scoring)

| Criterion | Weight | What 5 means |
|---|---|---|
| C1 Denominator correctness | 0.30 | Roster rows only; subject rows excluded by tag, every recount re-derivable |
| C2 Freeze/clock honesty | 0.25 | Roster + freeze instant + clock named; git and hub instants never merged |
| C3 Remainder actionability | 0.20 | Remainder split by leg (seat vs staging) so the next step is obvious (H01) |
| C4 Falsifiability | 0.15 | One re-run (git log roster + freeze) confirms or refutes the rate |
| C5 Cost / reuse | 0.10 | Rides existing carriers, row ids and git refs; no new board machinery |

### Options scored

| Option | C1 0.30 | C2 0.25 | C3 0.20 | C4 0.15 | C5 0.10 | Weighted |
|---|---|---|---|---|---|---|
| A. Roster+freeze ledger: name the roster rows with layer tags, stamp the freeze instant and clock, quote done/roster with margins (winner) | 5 | 5 | 5 | 5 | 4 | **4.90** |
| B. Seat-status shortcut: HELP-blocked seats = remainder, others done | 2 | 3 | 2 | 4 | 5 | 2.85 |
| C. Commit-clock only: supervisor push instant treated as LANDED time | 3 | 2 | 2 | 5 | 4 | 2.95 |
| D. Narrative retro: lead recounts done seats from board notes after the wave | 2 | 2 | 1 | 5 | 3 | 2.35 |

Arithmetic: A = 5x.30 + 5x.25 + 5x.20 + 5x.15 + 4x.10 = 1.50+1.25+1.00+0.75+0.40 = 4.90. B = 0.60+0.75+0.40+0.60+0.50 = 2.85. C = 0.90+0.50+0.40+0.75+0.40 = 2.95. D = 0.60+0.50+0.20+0.75+0.30 = 2.35.

**Winner: Option A** — roster+freeze ledger with row-layer tags. First = do first. B coincides with the answer this wave (Finding 4) and fails as a rule; C is refuted by the measured offsets (E5 vs source 1); D is the fill-13 absence (source 6) with extra steps.

### Winner order (first = do first)

1. **Write the roster at filing.** Seat -> row id -> layer tag (`cohort` vs `subject`), filed instant. The fill7 roster is 7 rows in 10s (E3); had the two fill24 subject rows been tagged `subject` at filing, the 5/9 error (Finding 4) could not occur.
2. **Stamp every freeze with instant + clock + roster.** Quote `done/roster at <freeze> (<clock>)` with per-row margins (E6: burst pair +42s/+46s, trio ~20min, git21 -1m26s). A freeze inside a burst cluster must say so — the rate is mid-flight (Finding 2).
3. **Split the remainder by leg before acting.** Seat-side leg (git21: READY after freeze, E7) -> seat continues its own study; staging leg (git41: seat done 05:27:04Z, push 06:15:32Z, E8) -> push path, not seat pressure (H01: the seat is free, the row is not done — different rows, different moves).
4. **Keep the two clocks in separate columns.** Git push instants (in-tree) and hub LANDED instants (brief/board) quoted side by side with their offset (E5: +2m37s/+2m45s); never convert with a borrowed constant — offsets are per-wave measurements (source 1).
5. **Quote n with the rate.** `5/7 = 71.4% at 2026-12-11T05:44:40Z, Wilson 95% [35.9%, 91.8%]` — the count is the fact, the percentage is the gloss (Finding 5).

### Measurable check (falsifier for the next cohort)

Re-run at any later freeze F2: roster = the 7 row ids in the table above; done(F2) = rows with a hub LANDED instant <= F2 (board) cross-checked against supervisor push commits on `origin/main` (git). Predictions this study makes: done(2026-12-11T05:44:40Z) = 5 with margins as in E6; git21's first main-line trace is `1706517` 06:44:21Z / train-20261211064639 (E7); git41's board LANDED instant, when read from the hub, falls within ~3min after its 06:15:32Z push if the E5 offset pattern holds — a hub instant <= 05:44:40Z for git41 refutes E8's remainder leg and forces a rescore (see Risks). Denominator stays 7 under every recount that keeps subject rows tagged out; any recount landing on 9 has re-admitted E9.

## Risks and open questions

- **git41's remainder leg is inference, labelled.** Its board LANDED instant is not in this clone (E8/E10). The classification rests on: push commit `f47f84c` 06:15:32Z is the only git trace, sitting in the 06:14-06:15Z main-tip train (parents `b35bbeb` 06:15:07Z, `576d6db` 06:14:37Z); at the burst pair the push->LANDED lag was +2m37s/+2m45s (E5), so a pre-freeze landing would need a ~31min negative staging lag. The hub note settles it; the falsifier in the recipe names the exact refutation.
- **Early-trio board LANDED instants are likewise not in-tree.** git8/git9/git16 are classed done at freeze from push instants 19m48s..20m05s before it (E4/E6) plus the brief's aggregate 5/7; a staging lag >20min on any of the three would move it to the remainder and break the brief's count — the brief count and the git clock agree, which is the evidence quoted, no more.
- **Filing instants are row-id-encoded (derived).** The `t_2612110449<ss>` pattern matches every sibling carrier's cycle64 header, but the encoding itself is not documented in-tree; intervals filed->push inherit this assumption (a 1-minute encoding error would change no class at the freeze, margins are 42s..20min on the classified side except git21's -1m26s, which flips only under a >86s error).
- **Two freezes share a wall-clock minute.** 04:44:50Z (47-row cycle64 population, E2) vs 05:44:40Z (7-row fill7 cohort, E6) differ by 59m50s and by scope; quoting one freeze's denominator against the other's rate is the same layer error as E9, one level up.
- **This study changes no code, queue or provider rule** (C10/C12 unaffected): it orders existing rows, commits and notes only.

## FILES

- studies/fill7-cohort-completion-1210.md (new; this row's only file)

## Check lines

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/fill7-cohort-completion-1210.md` -> `32` (exit 0; >= 5 required; checker-verified)
- Freshness: `python3 tools/study_freshness_check.py studies/fill7-cohort-completion-1210.md --today 2026-12-11` -> `dated=18 oldest=2026-09-08 reference=2026-12-11` (exit 0; no STALE line; checker-verified)
- Full suite: `python3 -m pytest -q` -> `4681 passed, 4 skipped, 264 xfailed in 103.68s` (exit 0; checker sub-agent run; this row adds no code)

## READY

READY burst/t_2612110549134e10b7 (branch burst/t_2612110549134e10b7; this branch changes only the carrying test file tests/test_fill7_cohort_completion_1210.py - the lead writes STUDY_TEXT verbatim to studies/fill7-cohort-completion-1210.md per the Scope note; the row note at push carries the pushed head sha and the CHECK output, per done-when 3)
'''
# --- END studies/fill7-cohort-completion-1210.md (READY-PATCH) ---


def _delta(a, b):
    fmt = "%Y-%m-%dT%H:%M:%SZ"
    return int((datetime.strptime(b, fmt).replace(tzinfo=timezone.utc)
                - datetime.strptime(a, fmt).replace(tzinfo=timezone.utc)).total_seconds())


def test_embedded_study_passes_brief_check_shape():
    dated = [ln for ln in STUDY_TEXT.splitlines()
             if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]
    assert len(dated) >= 5, len(dated)


def test_recorded_check_count_matches_measured_count():
    m = re.search(r"Brief CHECK:.*-> `(\d+)`", STUDY_TEXT)
    assert m, "recorded CHECK count line not found"
    dated_lines = len([ln for ln in STUDY_TEXT.splitlines()
                       if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)])
    assert int(m.group(1)) == dated_lines


def test_sources_table_has_at_least_five_dated_rows():
    section = STUDY_TEXT.split("\n## Sources", 1)[1].split("\n## ", 1)[0]
    assert len(re.findall(r"2026-(?:09|12)-[0-9]{2}", section)) >= 5


def test_study_note_five_parts_present():
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in STUDY_TEXT, part


def test_evidence_table_row_ids_and_timestamps():
    for token in ("t_261211044939d9018b", "t_2612110449412f3649",
                  "t_261211044942a77b1d", "t_261211044944703753",
                  "t_261211044946e14ff5", "t_26121104494786968f",
                  "t_26121104494929ce70", "t_261211022205d0d2a7",
                  "t_26121102222091a7de", "05:43:54Z", "05:43:58Z",
                  "05:44:40Z", "05:24:35Z", "05:46:06Z", "06:15:32Z"):
        assert token in STUDY_TEXT, token


def test_recomputed_anchors_match_text():
    assert _delta("2026-12-11T04:49:42Z", "2026-12-11T05:43:54Z") == 3252
    assert _delta("2026-12-11T04:49:47Z", "2026-12-11T05:43:58Z") == 3251
    assert _delta("2026-12-11T05:43:54Z", "2026-12-11T05:43:58Z") == 4
    assert _delta("2026-12-11T05:43:54Z", "2026-12-11T05:44:40Z") == 46
    assert _delta("2026-12-11T05:43:58Z", "2026-12-11T05:44:40Z") == 42
    assert _delta("2026-12-11T04:49:44Z", "2026-12-11T05:24:35Z") == 2091
    assert _delta("2026-12-11T05:24:35Z", "2026-12-11T05:24:52Z") == 17
    assert _delta("2026-12-11T05:44:40Z", "2026-12-11T05:46:06Z") == 86
    assert _delta("2026-12-11T04:49:49Z", "2026-12-11T06:15:32Z") == 5143
    assert _delta("2026-12-11T05:27:04Z", "2026-12-11T06:15:32Z") == 2908
    assert round(5 / 7 * 100, 1) == 71.4 and round(5 / 9 * 100, 1) == 55.6
    for token in ("54m12s", "54m11s", "34m51s", "1h25m43s", "48m28s",
                  "5/7 = 71.4%", "5/9 = 55.6%", "[35.9%, 91.8%]"):
        assert token in STUDY_TEXT, token


def test_ranked_recipe_winner_first():
    assert "**Winner: Option A**" in STUDY_TEXT
    assert "4.90" in STUDY_TEXT
    order = STUDY_TEXT.split("### Winner order (first = do first)", 1)[1]
    first = next(ln for ln in order.splitlines() if ln.strip())
    assert first.startswith("1. **Write the roster at filing.**"), first


def test_scope_note_and_files_of_root_cause_measured():
    assert "## Scope note (answers the burst_lander round-1 FIX" in STUDY_TEXT
    assert files_of("## FILES\nOne file per seat as allocated above.\n") == ["One"]
    assert files_of("## FILES\n- git14 -> studies/fill7-cohort-completion-1210.md\n") == ["git14"]
    assert files_of("## FILES\nstudies/fill7-cohort-completion-1210.md\n") == [
        "studies/fill7-cohort-completion-1210.md"]
    assert "DECIDED:" in STUDY_TEXT


def test_no_leak_literal_in_embedded_study():
    at = chr(64)
    email_re = re.compile(r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    home_re = re.compile(r"/(?:" + "ho" + "me" + r"|" + "us" + "ers" + r")/")
    assert not email_re.search(STUDY_TEXT)
    assert not home_re.search(STUDY_TEXT)


@xfail_patch
def test_landed_study_file_matches_embedded_text():
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
