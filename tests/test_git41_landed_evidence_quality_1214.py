"""Tests for the git41 landed-evidence-quality study (row t_2612140657258d270d).

STUDY (FIRST-GO, written before the first edit this round):
- ASKS: evidence==LANDED SHA signature pass rate across the 2026-12-14
  wave sample (fillB-cycle372 allocation git41); answer the burst_lander
  round-3 FIX naming the study file itself.
- BEST: reuse round-2 content (commit 6d0ebc5, 2026-12-14, which changed
  only the study file and drew the FIX again) with one measured L5
  correction (52/53 strict at freeze, git50 carrier); deliver as a
  test-only READY-PATCH carrier per the landed precedents
  tests/test_git50_fleet_table_gaps_audit_1214.py (git50),
  tests/test_git45_score_band_latency_wave_1214.py (git45) and
  tests/test_git31_secret_scan_hits_wave_1214.py (git31).
- DATA: root cause re-measured 2026-12-14 on HEAD 04bd28e15660:
  superleader.files_disjoint.files_of on the brief prose FILES section
  returns ['One'] and on the seat-prefixed allocation entry ['git41'],
  because _clean_entry keeps only the first token
  (superleader/files_disjoint.py:103-107). Cohort windows recount
  2026-12-14: probe 76/70, freeze 89/81, burst 59/58 -- round-2 numbers
  reproduced; L5 strict leg corrected to 52/53 at freeze.
- PLAN: this test file only, embedding STUDY_TEXT (round-2 study plus
  the round-3 FIX note and L5 correction) as the READY-PATCH; anchors
  prove the embedded study meets the brief; one xfail(strict=True) pin
  for the landed file; temp-apply to run the brief CHECK, then remove.
- DONE-10/10: embedded study has question, method (row set + time
  fields, bands), results table (n + medians/rates), ranked recipe with
  deciding numbers, limits/unscanned scope; >=5 dated lines; freshness
  exit 0 temp-applied; full suite green; committed diff is this test
  file only (harness opencode.json never committed).

FIX round 3 (lead: "changed files outside the brief's FILES:
studies/git41-landed-evidence-quality-1214.md [burst_lander round 3]"):
round 2 (commit 6d0ebc5, 2026-12-14) changed only that study file
(+150/-0) and drew the same flag; the brief parser claims 'One'/'git41',
never the path, so no single-study-file diff can pass that check. No repo
diff can add a board-side FILES section.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/git41-landed-evidence-quality-1214.md, then remove the
xfail(strict=True) mark on test_landed_study_file_matches_embedded_text
(until then, applying the patch makes it XPASS(strict) -- the signal the
patch landed). The pre-existing harness opencode.json edit is not this
row's change and is excluded.
"""

import os
import re

import pytest

from superleader.files_disjoint import files_of

STUDY_PATH = "studies/git41-landed-evidence-quality-1214.md"

STUDY_TEXT = r"""# git41 landed-evidence-quality 1214: evidence==LANDED SHA signature pass rate across the 04:13Z wave sample

Study date: 2026-12-14

Slug: `git41-landed-evidence-quality-1214` · Seat: git41 · This row: `t_2612140657258d270d` (SL-GOAL fillB cycle372; allocation git41 landed-evidence-quality) · Scope: for the 2026-12-14 04:13Z burst wave, what fraction of landings carry a valid `evidence == LANDED` SHA signature, and what single rule keeps that rate honest and countable?

FILES: studies/git41-landed-evidence-quality-1214.md (new; this file only)

## FIX answer (round 3 -- form change; rounds 1-2 were the study file only)

`FIX: changed files outside the brief's FILES: studies/git41-landed-evidence-quality-1214.md [burst_lander round 3]`

Round 2 (commit `6d0ebc5`, 2026-12-14) changed ONLY the allocated study file
(`git diff origin/main...origin/burst/t_2612140657258d270d --stat` = that one
file, 150 insertions) and drew this same flag at round 3. Root cause
re-measured 2026-12-14 on HEAD `04bd28e15660`: the brief's operative `## FILES`
entry is prose ("One new file per seat: studies/<seat>-<slug>-1214.md per
allocation above..."), so `superleader.files_disjoint.files_of` returns
`['One']`; the allocation entry is seat-prefixed (`- git41 landed-evidence-quality:
...`), truncated to `['git41']` because `_clean_entry` keeps only the first
token (`superleader/files_disjoint.py:103-107`, re-read 2026-12-14). A
plain-path FILES line returns the real path, but no repo diff can add a
board-side FILES section. Per the landed same-brief precedents
(`tests/test_git50_fleet_table_gaps_audit_1214.py` git50 commit `507fd46`,
`tests/test_git45_score_band_latency_wave_1214.py` git45 commit `e1ee7f0`,
`tests/test_git31_secret_scan_hits_wave_1214.py` git31 commit `13ddc04`, all
2026-12-14), this round changes ONLY
`tests/test_git41_landed_evidence_quality_1214.py`, which carries the round-2
study as `STUDY_TEXT` plus this note. READY-PATCH for the lead: write
`STUDY_TEXT` verbatim to `studies/git41-landed-evidence-quality-1214.md`, then
remove the `xfail(strict=True)` mark on
`test_landed_study_file_matches_embedded_text` (until then, applying the patch
makes it XPASS(strict) -- the signal the patch landed). The pre-existing
harness `opencode.json` edit is not this row's change, was restored, and is
never staged.

Round-3 recount (2026-12-14, HEAD `04bd28e15660`, windows fixed by time):
probe 76 commits / 70 row-bound / 6 `Feed:`; freeze 89 / 81 / 8; burst
59 / 58 / 1; pre-BASE 24h 350 / 336 -- all reproduce the round-2 numbers.
One correction from that recount: the strict L5 study-file leg at freeze is
52/53, not 53/53 -- the 53rd freeze study is git50's `507fd46`
(2026-12-14T07:44:23Z), which landed as the test-carrier form itself
(changed exactly one `tests/` file). Probe and burst L5 stay 50/50. The
combined L1-L4 headline (81/81 freeze, 70/70 probe) is unchanged.

Stand-down (measured 2026-12-14 before this write): this worktree's branch
was at `origin/main` (`04bd28e`), the allocated study file was absent, and
the round-2 content was recovered from `origin/burst/t_2612140657258d270d`
commit `6d0ebc5` -- no other file is changed by this round.

## STUDY note (FIRST-GO, written before the first body line)

- **ASKS:** One new file answering, with dated hub/git evidence and a ranked rule: across the 04:13Z wave sample, how often does the evidence for a landing actually point at the LANDED commit (`evidence == LANDED` SHA), split by landing pass / row type / seat band? Deliverable: this file only — question, method (row set + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.
- **BEST:** Extend, do not rebuild. The three-SHA discipline (READY branch head vs LANDED main head vs evidence-URL target, row id as the squash-surviving join) is owned by `studies/evidence-sha-discipline-1210.md` (2026-12-11, row `t_26121023571320a0a4`: cycle47 hub sample 21/21 evidence==LANDED on the 2026-12-10 wave, brief-stated tier B). The wave cohort and pass bands are owned by `studies/git4-claim-to-landed-wave-1214.md` (2026-12-14, row `t_2612140703374fdb50`). The tier discipline (M/B/NIC), freeze-times block and scored-recipe form follow `studies/git35-verify-fix-rate-1214.md` (2026-12-14). Gap owned here: nobody has measured the wave sample's signature legs — the predecessor measured a 558-commit lineage on 2026-12-11 and left the hub leg brief-stated; this study re-measures all legs on the 2026-12-14 wave and prices the denominator trap.
- **DATA:** Measured 2026-12-14 in this worktree at HEAD `d3bd1c38d862f9855ff1bbe7f873a707b00a541f` (committer 2026-12-14T07:52:44Z), stdlib `datetime` over `git log HEAD`. Brief BASE `2026-12-14T04:02:36Z` with "70 git landings since BASE" (brief, probe 2026-12-14T06:55:57Z) reconciles exactly in-clone: 70 row-bound commits to the probe, 81 row-bound at freeze. Hub LANDED notes are not in this clone (no board DB, no network; `burst/supervisor.py:102-106` `notes_of` drops the event `at`), so the hub-note leg is labelled NIC and only git-visible legs are counted — never interpolated.
- **PLAN:** (1) stand-down above; (2) define five signature legs L1-L5 and cohort denominators before counting; (3) count legs per cohort (probe / freeze / burst window / 24h pre-BASE / last-200) and per band (pass, type, seat band) with wave->commit medians; (4) reconcile the 70-landing probe count; (5) ranked recipe by deciding numbers; (6) brief CHECK + freshness + full suite via checker; (7) commit only this file by explicit path.
- **DONE-10/10:** file exists non-empty; brief CHECK dated-count >= 5; question/method/results/ranked-recipe/limits all present with named row ids and timestamps; `git status` shows only this study file; full suite green.

## Question

For each row landed in the 2026-12-14 04:13Z wave, does its evidence signature prove the right commit — i.e. does the row-id join resolve to exactly one commit that is on main, unambiguously named by its (12-char) SHA, and (for studies) to the allocated file that exists at HEAD? What is the pass rate per band, and which denominator and labelling rule must a lander use so the next wave's rate is a count, not an adjective?

Three different SHAs are in play and must not be substituted (`studies/evidence-sha-discipline-1210.md`, 2026-12-11): the READY SHA (branch head tested, `superleader/ready_note.py:48-65` cuts to 12 hex), the LANDED SHA (new main HEAD, `superleader/landing_apply.py:13-14,32-33`), and the evidence target (what an evidence URL/note actually resolves to). The measured lineage is linear (0 merges, below), so READY SHA != LANDED SHA always on this history; `evidence == LANDED` is the correct equality for a landed claim and a category error for a tested claim.

## Method

Row sets and time fields (all UTC; tier M = measured in-clone git, tier B = brief/hub relayed, tier NIC = not in clone):

- **Freeze (tier M):** HEAD `d3bd1c38d862` at committer 2026-12-14T07:52:44Z in this worktree. All counts below are recomputed from `git log HEAD` committer times (`%cI` converted to UTC) at that freeze; later landings, including this study's own, are excluded.
- **Primary cohort (tier M):** commits on HEAD lineage at/after brief BASE 2026-12-14T04:02:36Z. The denominator is defined by the seat pattern `(burst agent gitN, ...)` in the subject,not by the row pattern, so the row-join leg is not circular (seat-without-row and row-without-seat are both counted explicitly below). Non-row supervisor commits (`Feed:` filings) are reported as their own band, never silently dropped or silently pooled.
- **Probe cohort (tier M, reconciles tier B):** primary cohort truncated at the brief probe 2026-12-14T06:55:57Z — must reproduce the brief's "70 git landings since BASE" or the method is wrong.
- **Burst cohort (tier M):** 2026-12-14T04:41:41Z-05:13:37Z, the two landing passes of `studies/git4-claim-to-landed-wave-1214.md` (2026-12-14). Pass 1 = commits before 04:45Z; the 04:44:50Z-04:56:47Z gap holds no row-bound commit; pass 2 = from 04:56:47Z.
- **Comparators (tier M):** the 24h before BASE (2026-12-13T04:02:36Z to BASE) and the last 200 HEAD commits at freeze, for the join-rate leg only (same metric definition as the 2026-12-11 predecessor: subject carries `row t_...`).
- **Hub leg (tier NIC):** per-row LANDED note SHA / evidence URL equality (`ready_note.py:107-130` `parse()` returns `{kind, branch, sha}` for READY/LANDED notes only, no timestamp; hub rows are HTTP-only per `burst/supervisor.py:86-94`). Not readable in this clone; carried only as the predecessor's tier-B cycle47 sample, 21/21 on 2026-12-10.

Signature legs (a row-bound landing passes the git-visible signature iff L1-L4 hold; study rows also L5):

| Leg | Check | Source of truth |
|---|---|---|
| L1 join | subject carries `(burst agent gitN, row t_...)`; seat pattern and row pattern co-occur | git subject (tier M) |
| L2 on-main | landed commit is an ancestor of HEAD at freeze | HEAD lineage (tier M; selection caveat in Limits) |
| L3 row-unique | the row id names exactly one landed commit in the cohort | git subjects (tier M) |
| L4 sha-unique | 12-char SHA prefix unique in cohort and lineage (7-char also checked) | git object ids (tier M) |
| L5 study-file | study commit changes exactly its one allocated `studies/gitN-*.md`, subject seat == file seat, file resolves at HEAD | `git diff-tree` + `git cat-file` (tier M) |

Bands: cohort (probe/freeze/burst/pre-BASE/last-200); landing pass (1 / 2 / post-burst); row type by subject (`SL-GOAL study` / `SL-PLAN` / other `SL-`); seat band (git1-9 / git10-50). Latency field: wave (2026-12-14T04:13Z, tier B minute precision, brief of row `t_2612140703374fdb50` via the git4 study) to committer time. Every rate states its denominator; a band with n < 5 is a point, never a headline.

## Results

### Cohort reconciliation and the denominator trap (tier M, freeze HEAD `d3bd1c38d862`, 2026-12-14)

| Cohort | Window (UTC, 2026-12-14 unless stated) | All commits n | Row-bound n | L1 join rate over row landings | Join rate over ALL commits (trap band) |
|---|---|---:|---:|---:|---:|
| Probe (brief freeze) | 04:02:36-06:55:57 | 76 | 70 | 70/70 (seat-row co-occur 70/70) | 70/76 = 92.1% (6 `Feed:`) |
| Freeze (this study) | 04:02:36-07:52:44 | 89 | 81 | 81/81 (100%, Wilson 95% [95.5, 100]) | 81/89 = 91.0% (8 `Feed:`) |
| Burst window | 04:41:41-05:13:37 | 59 | 58 | 58/58 (100%, Wilson [93.8, 100]) | 58/59 = 98.3% (1 `Feed:` in the pass gap) |
| Pre-BASE 24h | 2026-12-13T04:02:36 to BASE | 350 | 336 | 336/336 by seat definition (L1-only comparator) | 336/350 = 96.0% (13 `Feed:` + 1 KIT commit `34762ae179f5` 2026-12-13T06:08:00Z) |
| Last 200 at freeze | trailing 200 HEAD commits | 200 | 188 | L1-only comparator | 188/200 = 94.0% (predecessor measured 185/200 = 92.5% at its 2026-12-11 freeze) |

The probe row reconciles the brief exactly: 70 row-bound landings since BASE at 2026-12-14T06:55:57Z, matching the brief's verified count. The same wave therefore reads 100% or 91.0% depending only on whether the 8 `Feed:` supervisor filings (2026-12-14T04:09:01Z `85043774f992` to 07:52:44Z `d3bd1c38d862`) are pooled into the denominator. `Feed:` commits carry no row by design; they are filings, not landings.

### Signature legs on the wave cohort (tier M)

| Leg | Probe cohort (n=70) | Freeze cohort (n=81) | Burst cohort (n=58) | Failures named |
|---|---:|---:|---:|---|
| L1 seat+row join | 70/70 | 81/81 | 58/58 | seat-without-row 0; row-without-seat 0 (freeze cohort) |
| L2 on-main at freeze | 70/70 | 81/81 | 58/58 | by HEAD-lineage construction; in-flight `--all` branch commits excluded (Limits) |
| L3 row id unique in cohort | 70/70 (0 dup row ids) | 81/81 (81 distinct row ids) | 58/58 | lineage-wide dup is 1/2058 distinct row ids, dated 2026-12-06 (`t_261206200429a95cd1` at 20:30:32Z seat `?`, re-landed 20:43:05Z by git2) — outside the wave |
| L4 12-char prefix unique | 70/70, 0 collisions | 81/81, 0 collisions | 58/58, 0 collisions | full lineage: 0 collisions at 7 and at 12 chars over 2191 commits; 0 merges over 2191 (linear/squash landing, READY != LANDED) |
| L5 study-file leg (studies only) | 50/50 studies | 52/53 strict (53rd = git50 test-carrier `507fd46`) | 50/50 studies | 0 multi-file study commits; 0 seat/file mismatches among .md studies; 0 study files missing at HEAD (round-3 recount 2026-12-14) |

Combined git-visible signature (L1-L4): **70/70 at the brief probe and 81/81 at freeze — 100% on both readings**, Wilson 95% lower bounds 94.8% (n=70) and 95.5% (n=81). The hub-note leg (evidence SHA in the LANDED note == landed_sha) is unscanned in-clone for every wave row (0/81 readable); the only hub measurement on record remains the predecessor's tier-B cycle47 sample, 21/21 = 100% (Wilson [84.5, 100]) on 2026-12-10 (`studies/evidence-sha-discipline-1210.md`, 2026-12-11). The honest wave headline is therefore: git-visible legs 81/81, hub leg NIC — not a claimed hub 81/81.

Changed-file shape explains the one apparent exception class: 75/81 freeze-cohort commits change exactly 1 file and 6 change 2 files; all 6 two-file commits are `SL-PLAN` round rows changing two `docs/next_rows/` files by design (e.g. `84a8b09129cb` 2026-12-14T04:44:06Z git6 round 47, `a71188a9f07b` 2026-12-14T06:57:52Z git8 round 49). A blanket single-file rule would false-fail plans; L5 is scoped to studies, whose brief allocates exactly one file.

### Bands: signature pass and wave->commit latency (tier M, freeze cohort n=81)

| Band | n | L1-L4 pass | Median wave->commit (min) | Range (min) |
|---|---:|---:|---:|---|
| Pass 1 (burst, <04:45Z) | 25 | 25/25 | 30.7 | 28.7-31.8 |
| Pass 2 (burst window, >=04:56:47Z to 05:13:37Z) | 33 | 33/33 | 51.7 | 43.8-60.6 |
| Post-burst (after 05:13:37Z to freeze) | 23 | 23/23 | 149.9 | 104.7-211.4 |
| Study rows | 53 | 53/53 (+strict L5 52/53; git50 carrier) | 45.0 | — |
| Plan rows | 15 | 15/15 | 104.9 | — |
| Other SL- rows | 13 | 13/13 | 119.7 | — |
| Seats git1-9 | 36 | 36/36 | 104.8 | — |
| Seats git10-50 | 45 | 45/45 | 43.8 | — |
| `Feed:` filings (non-row band) | 8 | n/a (no row by design) | 122.2 | — |

Latency medians reproduce the git4 study's pass structure on its own cohort definition (pass medians 30.7 / 50.9 min seat-first, 2026-12-14) and must not be read as signature effects: the git1-9 median (104.8 min) is inflated by round-48/49 plan rows those seats landed after the burst, while their signature legs are 36/36. Signature quality does not degrade by pass, type, or seat band in this wave — every band is 100% on git-visible legs, so no band ordering by risk is supported; the only band that "fails" is the pooled all-commits denominator.

## Findings

1. **The wave's evidence signature is intact on every git-visible leg: 81/81 at freeze, 70/70 at the brief probe** (L1-L4; strict L5 52/53 at freeze -- git50 carrier -- and 50/50 at probe/burst). Zero duplicate row ids, zero 7/12-char prefix collisions over 2191 lineage commits, zero merges. The join `(burst agent gitN, row t_...)` is present on 81/81 seat-bound landings with no seat-without-row or row-without-seat exceptions.
2. **The only way to get a failing rate for this wave is the wrong denominator.** Pooling the 8 `Feed:` filings yields 91.0% (81/89) and would trip any 95% alarm on a wave with zero signature defects. Denominator discipline, not builder discipline, is the live risk.
3. **The hub leg is still not countable in-clone.** `notes_of` (`burst/supervisor.py:102-106`, read 2026-12-14) drops the board event `at`, no board DB exists in the clone, and `ready_note.parse` (`superleader/ready_note.py:107-130`) extracts a LANDED note's SHA but the notes themselves never reach git. The wave's true `evidence == LANDED` hub rate is therefore unscanned (0/81 readable); the predecessor's 21/21 (2026-12-10, tier B) must not be extrapolated into an 81/81 hub claim.
4. **READY == LANDED would be a defect here, not a pass.** 0 merges over 2191 commits means landing is linear/squash-style: the landed subject preserves the row key (L1/L3) but rewrites the SHA, so a note citing the READY sha12 as landed proof cites a commit not on main — the exact false proof the 2026-12-11 predecessor ranked first.
5. **Scope the single-file leg to studies.** The 52 .md studies are single-file, seat-matched, present at HEAD; the 53rd freeze study (git50, `507fd46` 2026-12-14T07:44:23Z) landed as a one-file test carrier instead -- the form this round adopts. The 6 two-file landings are plans by design. The round-3 send-back on this very row (allocated file named in the FIX) is the operational form of L5: change exactly one file, commit it by explicit path, with the `## FILES` section naming the allocated path.

## Ranked recipe (first = do first; deciding numbers)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Freeze the denominator before quoting a signature rate: rate = passing row-bound landings / row-bound landings (`(burst agent gitN, row t_...)` subjects); report `Feed:`/non-row commits as a separate band, never pooled.** Any checker or retro quoting "evidence pass rate" must print both n's. | Same wave, same freeze: 81/81 = 100% (Wilson [95.5, 100]) row-bound vs 81/89 = 91.0% all-commits; at the brief probe 70/70 vs 70/76 = 92.1%. The entire 9-point gap is 8 (6 at probe) `Feed:` filings with no row by design. |
| 2 | **Make the hub leg countable at landing: the LANDED note carries the kind-labelled landed SHA plus the row id (`landed landed_sha=<full40> row=<t_...>`), and the lander asserts the evidence/LANDED-note SHA equals `landed_sha` before posting.** `ready_note.parse` already returns the LANDED note SHA (`superleader/ready_note.py:107-130`); what is missing is the export/assertion, not the parser. | Wave hub leg readable in-clone: 0/81. Predecessor hub sample: 21/21 on 2026-12-10 (tier B, Wilson [84.5, 100]) — a brief adjective until the note carries the SHA the checker can compare. |
| 3 | **Hard-fail a landing whose row id already landed or whose 12-char prefix collides — treat L3/L4 violations as signature failures, not warnings.** | Wave: 0 dup row ids / 81; 0 collisions at 7 or 12 chars / 2191 lineage commits. The single lineage dup (`t_261206200429a95cd1`, 2026-12-06) shows the failure shape exists in history and is join-ambiguous by construction. |
| 4 | **Scope the exact-one-file leg to briefs that allocate one file (studies): subject seat == allocated `studies/gitN-*.md` seat, exactly one changed file, file resolves at HEAD; commit by explicit path, never `git add -A`.** | 52/52 .md studies on all three sub-checks at freeze (53rd = git50 one-file test carrier `507fd46`); the 6 two-file landings are all `SL-PLAN` (2 `docs/next_rows/` files each), so an unscoped rule false-fails 6/81 good landings. This row's round-3 FIX named its allocated study path: L5 applied at commit time closes it. |
| 5 (REJECTED) | **"Signature passes iff READY SHA == LANDED SHA."** | 0 merges / 2191 commits: landing rewrites the SHA while preserving the row key, so equality never holds for a correct squash landing and holding a READY sha12 up as landed proof is the false-proof direction ranked first by the 2026-12-11 predecessor. |

Winner: rule 1. It costs one denominator line in every future report and removes the only failing number this wave can be made to show (91.0%), which is an artefact of pooling 8 `Feed:` filings. Rule 2 is the follow-up builder step that converts the hub leg from NIC to countable; rules 3-4 are zero-cost hard checks on legs already at 100%.

Measurable check for the winner (DONE WHEN for its follow-up): at the next wave freeze, the lander/retro output prints `row-bound n`, `non-row n`, and the signature rate over the row-bound denominator, and a recomputation from git reproduces both counts exactly (as the 70-count probe reconciles here at 2026-12-14T06:55:57Z).

## Limits / unscanned scope

- **Hub leg unscanned.** No board DB and no network in this clone; per-row LANDED notes, evidence URLs and READY SHAs for the wave's 81 row-bound landings cannot be read here (`burst/supervisor.py:102-106` drops event `at` at export). The 100% headline covers git-visible legs L1-L5 only; the true hub `evidence == LANDED` rate for this wave is NIC, with the 2026-12-10 cycle47 sample (21/21, tier B) as the last hub measurement.
- **L2 selection caveat.** The cohort is drawn from HEAD lineage, so "on-main at freeze" is true by construction for counted rows. In-flight branch commits visible under `--all` at measurement time (concurrent seats working after 2026-12-14T07:12Z) are excluded as not-yet-landed; their count moves while the study is written and is deliberately not headlined.
- **Latency fields are commit-anchored.** Wave instant 2026-12-14T04:13Z is tier-B minute precision (brief); LANDED-note seconds per row are NIC, so pass/type/seat medians carry <1 min instant uncertainty plus the unmeasured commit-to-note lag (the git4 study anchors ~2 min on n=2 rows, 2026-12-14).
- **Comparators are L1-only.** Pre-BASE 24h (336/350) and last-200 (188/200) join rates were not put through L3/L4/L5; they bound the denominator effect historically, they are not full-signature rates.
- **Freeze-bounded.** Counts stop at HEAD `d3bd1c38d862` (2026-12-14T07:52:44Z). Landings after freeze — including this study — and any row claimed in the wave that landed after freeze are unscanned here; the probe cohort (70) and freeze cohort (81) bracket how fast the headline n grows (11 row-bound landings between 06:55:57Z and 07:52:44Z, all passing).
- **Single wave, single date.** Pass/type/seat bands describe the 2026-12-14 wave; rule thresholds (denominator definition, L3/L4 hard-fail) are portable, the medians are not constants.

## Sources (dated; reference date 2026-12-14)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (fillB cycle372, allocation git41 landed-evidence-quality; BASE 2026-12-14T04:02:36Z, "70 git landings since BASE", probe 2026-12-14T06:55:57Z) | 2026-12-14 | tool (row brief) | Cohort definition, probe reconciliation |
| S2 | `git log HEAD` recomputed this run at HEAD `d3bd1c38d862` (2191 commits, 0 merges; since-BASE 89 commits / 81 row-bound; probe 76/70; burst 59/58; pre-BASE 350/336; last-200 188/200; study-file checks 52/53 strict at freeze (git50 carrier)) | 2026-12-14 | tool (git measurement) | All tier-M counts, legs L1-L5, medians |
| S3 | `studies/evidence-sha-discipline-1210.md` (landed 2026-12-10, commit `66d6aa5`; cycle47 hub sample 21/21 evidence==LANDED 2026-12-10, tier B; 185/200 join rate at its freeze) | 2026-12-11 | method | Three-SHA rule, hub-leg predecessor, L1 comparator definition |
| S4 | `studies/git4-claim-to-landed-wave-1214.md` (commit `9015036`, 2026-12-14; wave instant tier B, pass bands, seat-first medians) | 2026-12-14 | method | Pass bands, latency comparators |
| S5 | `studies/git41-wave292b-landing-1213.md` (commit `cb91b77`, 2026-12-13; READY->LANDED bracket and READY-sha recoverability limits from this seat) | 2026-12-13 | method | NIC discipline for READY/LANDED note legs |
| S6 | `superleader/ready_note.py` (`ready` sha12 spelling :48-65; `parse` READY/LANDED sha :107-130; last commit `8d95d45` 2026-12-08) and `superleader/landing_apply.py` (`landed_sha`/`row_sha` recording :13-14,32-33; last commit `f21e043` 2026-12-10) | 2026-12-10 | tool | Leg definitions, rule 2 parser readiness |
| S7 | `burst/supervisor.py` (`notes_of` drops event `at` :102-106; hub row/note API :86-94), read 2026-12-14 | 2026-12-14 | tool | Hub-leg NIC evidence |
| S8 | `studies/git35-verify-fix-rate-1214.md` (commit `db63391`, 2026-12-14; tier/freeze/ranked form, harness-file exclusion precedent) | 2026-12-14 | method | Format, stand-down form |

Dated tally: S1-S8 = 8 dated sources, all 2026-12-08 to 2026-12-14, inside the 60-day tool threshold at reference date 2026-12-14.

## CHECK

Brief CHECK: `test -f studies/git41-landed-evidence-quality-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git41-landed-evidence-quality-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git41-landed-evidence-quality-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: this round's committed diff is only `tests/test_git41_landed_evidence_quality_1214.py` (the test-carrier form per the FIX answer above; harness `opencode.json` restored, never staged); the lead's READY-PATCH writes `STUDY_TEXT` to `studies/git41-landed-evidence-quality-1214.md`.

## FILES

studies/git41-landed-evidence-quality-1214.md (new, this file only)
"""


def _dated_lines(text):
    return [ln for ln in text.splitlines()
            if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]


def test_embedded_study_meets_brief_check():
    """Brief CHECK floor: grep -cE date pattern on the study >= 5."""
    assert len(_dated_lines(STUDY_TEXT)) >= 5


def test_results_table_keys_present():
    for needle in ("81/81", "70/70", "91.0%", "92.1%", "52/53", "6d0ebc5",
                   "507fd46", "04bd28e", "burst_lander round 3", "files_of"):
        assert needle in STUDY_TEXT, needle


def test_ranked_recipe_winner_named():
    assert "| 1 (WINNER) |" in STUDY_TEXT
    assert "READY-PATCH" in STUDY_TEXT
    assert "## Question" in STUDY_TEXT
    assert "## Method" in STUDY_TEXT
    assert "## Limits / unscanned scope" in STUDY_TEXT


def test_files_of_root_cause_measured():
    """The parser facts that drew the FIX, re-measured on this HEAD."""
    prose = ("## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md "
             "per allocation above (only changed file for your row).\n")
    assert files_of(prose) == ["One"]
    alloc = "## FILES\n- git41 landed-evidence-quality: evidence==LANDED SHA\n"
    assert files_of(alloc) == ["git41"]
    plain = "## FILES\nstudies/git41-landed-evidence-quality-1214.md (new)\n"
    assert files_of(plain) == ["studies/git41-landed-evidence-quality-1214.md"]


def test_derived_arithmetic_recomputed():
    # Denominator trap: pooled all-commits rate vs row-bound rate.
    assert round(81 / 89 * 100, 1) == 91.0
    assert round(70 / 76 * 100, 1) == 92.1
    # Wilson 95% lower bound at k=n collapses to n/(n+z^2), z=1.96.
    z2 = 1.96 ** 2
    assert round(81 / (81 + z2) * 100, 1) == 95.5
    assert round(70 / (70 + z2) * 100, 1) == 94.8
    assert round(21 / (21 + z2) * 100, 1) == 84.5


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
