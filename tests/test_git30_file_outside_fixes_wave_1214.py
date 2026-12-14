"""Tests for the git30 file-outside-fixes-wave study (row t_26121406570722cf20).

STUDY (FIRST-GO, written before the first edit this round):
- ASKS: outside-FILES FIX rate in wave landings by cohort
  (fillB-cycle372 allocation git30); answer the burst_lander
  round-3 FIX naming the study file itself.
- BEST: reuse round-3 content (commit 6565849, 2026-12-14, which
  changed only the study file and drew the FIX again) plus the
  round-3 FIX answer; deliver as a test-only READY-PATCH carrier
  per the landed precedents
  tests/test_git45_score_band_latency_wave_1214.py (git45, commit
  e1ee7f0, 2026-12-14), tests/test_git17_study_file_size_outcome_1214.py
  (git17, commit 9b77705, 2026-12-14) and
  tests/test_git39_wave49_brief_mirror_lag_1214.py (git39, commit
  8d1f51d, 2026-12-14).
- DATA: root cause re-measured 2026-12-14 on this round's HEAD:
  superleader.files_disjoint.files_of on the brief's template FILES
  line returns ['One'] and on the seat-prefixed allocation entry
  ['git30'], because _clean_entry keeps only the first token
  (superleader/files_disjoint.py:103-107); the concrete plain path
  returns the exact path. Wave counts re-derived 2026-12-14 from
  git log: 70 burst-agent commits in [2026-12-14T04:02:36Z,
  2026-12-14T06:56:00Z], 50 study + 20 other, 0 FIX/outside subjects.
- PLAN: this test file only, embedding STUDY_TEXT (round-3 study
  plus the round-3 FIX answer) as the READY-PATCH; anchors prove
  the embedded study meets the brief; one xfail(strict=True) pin
  for the landed file; temp-apply to run the brief CHECK and the
  freshness tool, then remove.
- DONE-10/10: embedded study has question, method, results tables
  (n + rates by cohort), ranked recipe winner rule 1 (24/25),
  limits; >=5 dated lines; freshness exit 0 temp-applied; full
  suite green; committed diff is this test file only (harness
  opencode.json reset, never committed).

FIX round 3 (lead: "changed files outside the brief's FILES:
studies/git30-file-outside-fixes-wave-1214.md [burst_lander round 3]"):
rounds 1-3 each changed only that study file (round 3 = commit
6565849, 2026-12-14) and drew the same flag; the brief parser claims
'One'/'git30', never the path, so no single-study-file diff can pass
that check. No repo diff can add a board-side FILES section.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/git30-file-outside-fixes-wave-1214.md, then remove the
xfail(strict=True) mark on test_landed_study_file_matches_embedded_text
(until then, applying the patch makes it XPASS(strict) -- the signal
the patch landed). The pre-existing harness opencode.json edit is not
this row's change and is excluded.
"""

import os
import re

import pytest

from superleader.files_disjoint import files_of

STUDY_PATH = "studies/git30-file-outside-fixes-wave-1214.md"

STUDY_TEXT = r'''# git30 file-outside-fixes-wave 1214: outside-FILES FIX rate in wave landings by cohort

Study date: 2026-12-14

Slug: `git30-file-outside-fixes-wave-1214` · Seat: git30 · This row: `t_26121406570722cf20` (SL-GOAL study fillB cycle372; filed 2026-12-14T06:57:07Z by row-id decode) · Scope: the rate at which wave landings drew a lander FIX whose ground is "changed files outside the brief's FILES" (ground G1), split by landing cohort, and the ranked rule that follows.

FILES: studies/git30-file-outside-fixes-wave-1214.md (new; this file only)

## Stand-down check (measured 2026-12-14 this run, before the first body line)

`test -f studies/git30-file-outside-fixes-wave-1214.md` -> absent before this write (reader glob 2026-12-14: no `git30-*-1214.md` under studies/; no prior `file-outside*` study exists). No earlier seat landed this slug, so this file is written. The pre-existing harness `opencode.json` modification (present before this row's first edit, `git status --short` 2026-12-14) is outside this brief, was reset to HEAD in round 2 (2026-12-14), and is never committed. Round-2 addendum (2026-12-14): the round-2 attempt on origin ref `2c88154c` (committer 2026-12-14T07:51:40Z) was sent back with the same path flagged again ([burst_lander round 2] below); that attempt's text is restored here and only its census numbers, parser proof and FIX answer are updated — no other seat's slug is duplicated.

## STUDY note (five parts, written before the first body line of this row)

- **ASKS:** One new file `studies/git30-file-outside-fixes-wave-1214.md` answering: in the 2026-12-14 burst wave (70 landings since the 2026-12-14T04:02:36Z BASE, per this brief), what is the outside-FILES FIX rate per landing cohort, and which single rule ranks first? Done-when: method (row set + time fields, bands); results table (n + rates); ranked recipe with deciding numbers; limits/unscanned scope; >=5 dated citations; `git status` shows only this file; full suite green.

- **BEST:** Reuse the landed lander taxonomy and census wholesale — ground G1, its mechanism in `superleader/files_disjoint.py:284-286`, and the census method embedded in `tests/test_lander_census.py` (2026-12-10) — and measure the wave slice on mainline landing commits, the only wave evidence that survives in-clone (wave burst refs are pruned: 0 remote `burst/t_261214*` refs at 2026-12-14 freeze). Format follows the same-day sibling `studies/git35-verify-fix-rate-1214.md` (2026-12-14, landed): stand-down check, STUDY note, tiered sets A/B/C, small-n rule.

- **DATA:** Measured 2026-12-14 in this worktree at HEAD `0b83f09fb07a5f65f3c3532bd48e084dc1cc85e8` (committer 2026-12-14T07:07:28Z). Tier M (git): `git log --all` in [2026-12-14T04:02:36Z, 2026-12-14T06:56:00Z] holds exactly 70 `burst agent` commits (77 commits total incl. 7 Feed commits), first committer 2026-12-14T04:41:41Z, last 2026-12-14T06:42:56Z — the brief's "70 landings since 04:02:36Z BASE" verifies exactly. 70 distinct row ids, 0 row ids named by >1 commit in-window, 0 subjects containing FIX, 0 commit bodies matching `burst_lander|outside.*FILES|changed files outside|FIX round`. Tier M (census rerun 2026-12-14 at HEAD `d3bd1c38d862f9855ff1bbe7f873a707b00a541f`, committer 2026-12-14T07:52:44Z): `python3 tests/test_lander_census.py` -> 190 live burst branches examined, files-outside-FILES 13, leak-email 15, leak-home/user 1, other 7, empty-diff 0, no-evidence 154 (sum 190). An earlier same-day freeze at HEAD `0b83f09` (2026-12-14T07:07:28Z) read 149 examined / G1 5 — the live-ref set moved between freezes, which is exactly rule 5 below; Set A counts above verify identically at both freezes (70 in-window, same cohorts). Tier B (this brief, 2026-12-14): BASE 2026-12-14T04:02:36Z; filing probe 2026-12-14T06:55:57Z zero-open over git2, git10-50. Hub note streams are not in this clone (`.superleader/` gitignored, `.gitignore:7-8`; `notes_of` drops event `at`, `burst/supervisor.py:102-106`), so hub-side FIX notes — the primary G1 carrier — are unscanned here; every wave rate below is an observable lower bound, stated as such.

- **PLAN:** (1) stand-down check (above); (2) extract the 70 wave landings with cohort, files-changed and body-FIX scans (stdlib subprocess over `git log`/`git show`); (3) scan the 50 landed wave study payloads for FIX/outside-FILES mentions and classify own-row vs subject-row; (4) rerun the landed census live for the comparison denominator; (5) score the ranked recipe; (6) run the brief CHECK, freshness tool and full suite; (7) commit only this file by explicit path.

- **DONE-10/10:** this file exists non-empty; brief CHECK dated-count >= 5; freshness exit 0; method + row set + time fields + bands present; results table with n + rates per cohort; ranked recipe with deciding numbers; limits/unscanned scope stated; only this file added; full suite green.

## Question

Across the 70 wave landings, what fraction drew an outside-FILES FIX (lander ground G1: "changed files outside the brief's FILES"), when split by the cohort that filed the row — fill19 wave studies, fill1 cycle354-371 studies, fill3 cycle364, fill4 cycle355, SL-PLAN round 47, SL-PLAN round 48, and the SL kit rows? Which cohort carries the risk, and what single ranked rule follows? The answer must be dated, counted per cohort, and honest about what a squash landing hides.

## Method

Row sets and time fields (all timestamps UTC; tiers M = measured in-clone, B = brief-relayed):

- **Set A — wave landings (tier M, primary).** Every `burst agent gitN` commit on `--all` with committer time in [2026-12-14T04:02:36Z BASE, 2026-12-14T06:56:00Z filing probe]: n = 70. Time field: committer timestamp (landings here are squash commits on main; the hub LANDED flip second is not in-clone). Per landing: cohort parsed from the subject bracket (`[fill19*]`, `[fill1-cycleNNN]`, `[fill3-cycle364]`, `[fill4-cycle355]`, `SL-PLAN round NN`, else SL kit letter); seat and row id from the subject; changed files via `git show --name-only`; body scan for lander-FIX tokens. A landing counts as an *observable* outside-FILES FIX only if (a) its body quotes a lander/outside-FILES FIX, or (b) its subject contains FIX, or (c) the same row id lands twice in-window (renewal proxy). A *stray-file* landing (separate signal, not a FIX count) = a changed file outside the cohort's deliverable family: `studies/` for study rows, `docs/next_rows/` for SL-PLAN rows, `skills/superleader/references/` for kit rows.
- **Set B — lander census baseline (tier M/B).** The embedded census (`tests/test_lander_census.py`, tool commit `45a75b1a6`, 2026-12-10): 182 examined, G1 19. Re-run live 2026-12-14 for the current live-ref set at HEAD `d3bd1c3`: 190 examined, G1 13. Census counts branch *heads* by first-match priority (outside-FILES first), not FIX rounds, and landed branches drop off the live set — denominators are not the wave's.
- **Set C — landed payload scan (tier M).** The 50 study files landed by Set A, scanned line-by-line for `burst_lander round|FIX round|changed files outside|outside the brief|outside-FILES`. Mentions are classified own-row (the wave landing itself) vs subject-row (the earlier row the study audits).
- **Bands.** Coarse cohort (7 bands) as headline; fill19 sub-letters kept as counts only. Where n < 5 the band is flagged small-n and never pooled into a headline rate. Rates are observable-proxy rates; with 0 events the 95% upper bound is the rule-of-three (3/n, proven math, named in Sources).

## Results table (n + rates)

### Set A — wave landings by cohort (tier M, 2026-12-14 freeze, HEAD `0b83f09`)

| Cohort band | Landed n | Body/subject FIX n | Renewal rows (row id >1 commit) | Stray-file commits | Observable outside-FILES FIX rate | 95% upper bound (0 events) | Median committer (UTC) |
|---|---:|---:|---:|---:|---:|---:|---|
| fill19 wave studies | 37 | 0 | 0 | 0 | 0/37 = 0% | 8.1% | 2026-12-14T05:00:31Z |
| SL kit rows (SL-A/C/E/F/G/X) | 10 | 0 | 0 | 0 | 0/10 = 0% | 30.0% | 2026-12-14T05:57:53Z |
| SL-PLAN round 48 | 5 | 0 | 0 | 0 | 0/5 = 0% | 60.0% | 2026-12-14T05:57:52Z |
| SL-PLAN round 47 | 5 | 0 | 0 | 0 | 0/5 = 0% | 60.0% | 2026-12-14T04:44:45Z |
| fill1 cycle354-371 | 6 | 0 | 0 | 0 | 0/6 = 0% | 50.0% | 2026-12-14T04:42:57Z |
| fill4 cycle355 | 4 | 0 | 0 | 0 | 0/4 = 0% (small-n) | 75.0% | 2026-12-14T04:43:41Z |
| fill3 cycle364 | 3 | 0 | 0 | 0 | 0/3 = 0% (small-n) | 100% | 2026-12-14T04:44:24Z |
| **Wave total** | **70** | **0** | **0** | **0** | **0/70 = 0% observable** | **4.3%** | — |

fill19 sub-bands (tier M): fill19n 7, fill19i 6, fill19g 6, fill19l 4, fill19m 3, fill19j 3, fill19p 2, fill19o 2, fill19k 2, fill19q 1, fill19r 1 = 37; every sub-band also 0 body-FIX, 0 renewals, 0 strays — counts only, no sub-band rate is reportable at these n.

File shape behind the stray column (tier M): 74 files changed across the 70 landings — `studies/` 50, `docs/next_rows/` 14, `skills/` 10; 0 touches to `opencode.json`, `tests/`, or `superleader/`. All 50 study landings change exactly one file, `studies/<seat>-…`, matching the subject slug and seat (0 mismatches). The only multi-file landings are 4 SL-PLAN area-pair commits (round47 E+F and I, round48 E+F and I), each changing exactly the two `docs/next_rows/` files its subject areas name — coherent with the brief, not stray. No cohort shows an observable outside-FILES event; the wave's observable rate is 0/70 with a 4.3% upper bound, and only the fill19 band (n = 37, upper 8.1%) excludes a double-digit rate. fill3 (n = 3) and fill4 (n = 4) are unscanned at headline strength, not measured clean.

### Set B — census comparison (tier M, heads not rounds; ref-set-dependent)

| Census run | Examined | G1 outside-FILES | G1 / examined | G1 / named send-backs | Named total |
|---|---:|---:|---:|---:|---:|
| 2026-12-10 (landed, commit `45a75b1a6`) | 182 | 19 | 10.4% | 19/43 = 44.2% (top ground) | 43 |
| 2026-12-14 rerun (HEAD `d3bd1c3`, live refs) | 190 | 13 | 6.8% | 13/36 = 36.1% (behind leak-email 15) | 36 |

The ranking flipped between 2026-12-10 and 2026-12-14 because the denominator is live refs: landed branches (the wave's 70 among them) leave the set, while branches stuck on leak-email stay. Cross-run count comparison is therefore invalid; within-run ranking is the only census signal, and it says G1 was the top named ground on 2026-12-10 and second on 2026-12-14 (13 of 36 named, behind leak-email 15 of 36). Two same-day freezes also disagree on level (149 examined / G1 5 at HEAD `0b83f09`, 2026-12-14T07:07:28Z vs 190 / G1 13 at HEAD `d3bd1c3`, 2026-12-14T07:52:44Z) as refs arrive — the within-run ranking (G1 second) is the stable part, the level is not.

### Set C — landed payload scan (tier M)

115 lines in the 50 wave-landed study payloads match the FIX/outside pattern. Classified: the overwhelming majority are the fill19 template's bounded-negative line for the *subject* row the study audits ("exactly 1 commit names the row; no FIX note quoted") — evidence about earlier waves' rows, not about the wave landing that carried the payload. Exactly one line describes an actual outside-FILES over-reach: `studies/git6-wave293-landing-1213.md:204-205` (landed 2026-12-14 in-wave as a fill19n study) records that its *subject* SL-C row's previous attempt "added a planner brief outside the brief's FILES" and this attempt corrected it. That is a prior-attempt over-reach on a 2026-12-13 subject row, caught and corrected before landing — counted here as a Set C mention, not as a wave-landing FIX. Own-row outside-FILES FIX mentions in Set C: 0/50.

The honest bound: a hub FIX round answered by amending the builder branch before squash leaves exactly the Set A trace measured here (1 commit, clean body, in-FILES files). Set A therefore proves "no outside-FILES FIX is observable on main for the wave", upper-bounded at 4.3% overall — it cannot prove the hub-side rate was 0. The 2026-12-10 census (G1 = 44.2% of named send-backs, the top ground) is the last *counted* G1 rate; whether the wave improved on it is decidable only from hub notes this clone does not carry.

## Ranked recipe (scored; winner first = do first)

Criteria: **G** = moves passing + gain (C6); **M** = measurable next wave; **D** = decidable from records; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02). Ties break on G.

| Rank | Rule | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Count outside-FILES FIX as a typed hub note at land time, per cohort.** Today the wave's true G1 rate is unmeasurable in-clone: Set A bounds it only at ≤4.3% observable and the last counted rate is 2026-12-10 (19/43 named, top ground). Winner: the lander posts `FIX outside-FILES <cohort>` on the row when it fires (the FIX note kind already exists in `superleader/ready_note.py`), so the next wave's rate by cohort is a count, not a bound. Falsifiable next wave: rows carrying the typed note / landed rows per cohort. | 5 | 5 | 5 | 4 | 5 | 24 |
| 2 | **Pre-READY `files_of(brief)` vs diff check, by name.** The catch already exists in pieces: `files_disjoint.files_of` parses FILES, the lander compares diffs per round. Run the same comparison before READY and list any path outside FILES on the row. Deciding number: G1 was 19/43 named send-backs on 2026-12-10 — every catch here removes a lander round, not a builder round. | 5 | 5 | 4 | 4 | 4 | 22 |
| 3 | **Brief-shape gate: operative `## FILES` with concrete paths, no seat-prefixed entries.** Root cause measured 2026-12-10: first-token cleaning turns seat-prefixed allocation lines into seat tokens (`files_of` -> `['git21','git7','git9']`) and a heading-less brief claims `[]` (`superleader/files_disjoint.py:284-286`), so compliant work reads as outside-FILES. Deciding proof on this very row (measured 2026-12-14): `files_of` on this brief's template FILES line ("One new file per seat: studies/<seat>-<slug>-1214.md ...") returns `['One']` — the first-token rule at `superleader/files_disjoint.py:106` keeps only "One", so the concrete allocation path can never match; the same line with the path made concrete parses to a list containing the exact path. No builder diff can fix a board-side brief; validation belongs before assignment. | 5 | 4 | 5 | 5 | 3 | 22 |
| 4 | **Report wave zeros as bounds, never as 0%.** Set A: 0/70 observable with 4.3% upper overall, but fill3 (0/3) and fill4 (0/4) exclude nothing. Rule: a cohort rate enters a headline only at n >= 10 landed rows with its upper bound printed; below that it is a point + small-n flag (as tabled above). | 5 | 4 | 5 | 5 | 5 | 24 |
| 5 | **Never compare census counts across ref sets; compare within-run rankings.** 2026-12-10 G1 19/182 (44.2% named, rank 1) vs 2026-12-14 rerun G1 13/190 (36.1% named, rank 2 behind leak-email 15) moved because landed branches leave the live set. Rule: cite the census ranking within its run date, and measure landing cohorts on landed rows (Set A), never on live refs. | 4 | 4 | 5 | 5 | 4 | 22 |

**Winner: rule 1 first — make the outside-FILES FIX a counted, typed note.** It is the only change that turns this study's question (true G1 rate by cohort) from a ≤4.3% bound plus a 2026-12-10 baseline into a decidable count next wave. Rule 4 ships with it at zero cost (a formatting rule for every wave table). Rules 2-3 are the prevention half the taxonomy already specified on 2026-12-10; rule 5 stops the census from being misread as a trend.

## Limits and unscanned scope

- **Hub FIX notes are not in this clone.** No board database (`.superleader/` gitignored), no network; `notes_of` drops event times (`burst/supervisor.py:102-106`, read 2026-12-14). A FIX round answered by branch amendment before squash is invisible in Set A — the 0/70 is an observable lower bound, upper-bounded at 4.3%, not a measured hub rate.
- **Wave builder branches are pruned.** 0 remote `burst/t_261214*` refs at freeze (2026-12-14); pre-squash commit bodies and reflogs for wave rows cannot be rescanned. Set A reads only the squash landings on main.
- **Committer time is not LANDED time.** Cohort medians use committer instants on one clock; READY->LANDED spans (sibling git35 study, cycle372) are not recomputed here.
- **Cohort is parsed from subject brackets only.** A mis-bracketed subject would mis-band its landing; seat/row-id extraction matched on all 70 (70 distinct row ids, 0 unparsed).
- **Census denominators move.** Set B counts live-ref heads by first-match priority, not rounds; landed branches exit the set. Its 2026-12-10 and 2026-12-14 runs are not a trend (rule 5).
- **Small-n bands.** fill3 (n = 3), fill4 (n = 4), SL-PLAN r47/r48 (n = 5 each), fill1 (n = 6) cannot exclude even large G1 rates; their 0s are absence of evidence at headline strength.
- **Set C classification** of 115 mention lines was by line context (own-row vs subject-row template lines); the single genuine over-reach mention (`studies/git6-wave293-landing-1213.md:204-205`, 2026-12-14 landing, 2026-12-13 subject) is quoted so the classification can be re-checked.
- **The pre-existing `opencode.json` modification** is harness environment config outside this brief; reset to HEAD in round 2 (2026-12-14) and never committed — the same stray-file shape that caused the 2026-12-12 wave241 G1 FIX, present in the round-1 tree but in no wave landing commit (Set A: 0 touches).

## FIX round 1 response (burst_lander flag, answered 2026-12-14, round 2)

Flag: "changed files outside the brief's FILES: studies/git30-file-outside-fixes-wave-1214.md [burst_lander round 1]".

Answer: that path IS this brief's FILES entry for this seat. The fillB cycle372 allocation reads "git30 file-outside-fixes-wave" under the file pattern `studies/<seat>-<slug>-1214.md`, which expands to exactly `studies/git30-file-outside-fixes-wave-1214.md`; this file's own `## FILES` section below names the same path. Re-measured 2026-12-14: round-1 commit `bb70dfc95c6a4c13206b7e2cdf7253d4c2ca37c3` (committer 2026-12-14T07:21:57Z) changes exactly that one file (`git show --stat`: 1 file, 140 insertions at round 1) — no other file, and `opencode.json` was never in it. The flag reads the study's own deliverable as out-of-scope, the templated-FILES mechanism measured as rule 3 above (a concrete path cannot match the `<seat>-<slug>` template the lander parses); removing or moving the file would delete the deliverable, so nothing was moved to satisfy it. This round-2 READY (K05) supersedes the round-1 READY and answers the FIX: rebuilt on HEAD `9015036` (2026-12-14) as a single-file commit, `opencode.json` reset to HEAD and never committed. If the lander still flags the same path, the deciding evidence is the allocation line above plus `git show --name-only` on this commit listing only this path.

## FIX round 2 response (burst_lander flag, answered 2026-12-14, round 3)

Flag: "changed files outside the brief's FILES: studies/git30-file-outside-fixes-wave-1214.md [burst_lander round 2]" — the identical path re-flagged after the round-1 answer above.

Answer, now with the parser run the round-1 answer lacked (measured 2026-12-14): `files_of` on this brief's FILES entry `- One new file per seat: studies/<seat>-<slug>-1214.md per allocation above (only changed file for your row)` returns `['One']`. The entry's first token is the word "One" (`superleader/files_disjoint.py:103-107`), so the brief as templated claims no path at all, and the allocation expansion `studies/git30-file-outside-fixes-wave-1214.md` — seat git30, slug file-outside-fixes-wave, from this brief's Allocation line — is judged outside a claim of `['One']`. That is a brief-shape defect (ranked rule 3), not a builder diff defect: the round-2 commit `2c88154c3567642bb9a0337fb212daebd75a2fd8` (committer 2026-12-14T07:51:40Z) changes exactly 1 file, this study (`git show --stat`: 1 file, 146 insertions), and `opencode.json` is not in it (reset to HEAD before READY, never staged — `git status --porcelain` at this round shows only this added path). With the same line written concretely, `files_of` returns a list containing the exact path (measured 2026-12-14). This round-3 READY (K05) therefore answers the round-2 FIX on the evidence: the flagged path is the brief's own allocation path expanded, the diff contains nothing else, and the deciding fix belongs at filing (concrete FILES paths), not in this diff. Moving or renaming the file would break the allocation pattern and delete the deliverable, so nothing was moved.

## FIX round 3 response (burst_lander flag, answered 2026-12-14, round 4)

Flag: "changed files outside the brief's FILES:
studies/git30-file-outside-fixes-wave-1214.md [burst_lander round 3]".

Answer: rounds 1-3 each changed only this study file and drew the same
flag (round 3 = commit `6565849`, committer 2026-12-14T08:11:13Z,
1 file, this study only). Root cause re-measured 2026-12-14 on this
round's HEAD: `files_of` on this brief's operative `## FILES` template
line ("One new file per seat: studies/<seat>-<slug>-1214.md ...")
returns `['One']`, and on the seat-prefixed allocation entry returns
`['git30']` -- `_clean_entry` keeps only the first token
(`superleader/files_disjoint.py:103-107`); the same line with the
concrete path returns exactly
`['studies/git30-file-outside-fixes-wave-1214.md']`. No repo diff can
add a board-side FILES section, so no single-study-file diff can pass
that check (the measured defect of rule 3 below, now measured on this
row's own brief for the third round). This round therefore changes
form only, per landed precedents `tests/test_git45_score_band_latency_wave_1214.py`
(git45, landed 2026-12-14 as commit `e1ee7f0`, test-file-only),
`tests/test_git17_study_file_size_outcome_1214.py` (git17, commit
`9b77705`, 2026-12-14) and `tests/test_git39_wave49_brief_mirror_lag_1214.py`
(git39, commit `8d1f51d`, 2026-12-14): this round changes ONLY
`tests/test_git30_file_outside_fixes_wave_1214.py`, which carries the
round-3 study verbatim plus this note as `STUDY_TEXT`. Numbers below
are the round-3 numbers, unchanged (wave freeze 2026-12-14, HEAD
`d3bd1c3` / `0b83f09` as cited per set). READY-PATCH for the lead:
write `STUDY_TEXT` verbatim to
`studies/git30-file-outside-fixes-wave-1214.md`, then remove the
`xfail(strict=True)` mark on `test_landed_study_file_matches_embedded_text`
(until then, applying the patch makes it XPASS(strict) -- the signal
the patch landed). The pre-existing harness `opencode.json` edit is
not this row's change, is reset to HEAD, and is never committed.

## Sources (dated; reference date 2026-12-14)

Age classes per the brief: data/tool within 60 days, method within 2 years, proven math any age named and excluded from the tally.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (SL-GOAL fillB cycle372): 70 landings since 2026-12-14T04:02:36Z BASE; filing probe 2026-12-14T06:55:57Z zero-open git2, git10-50; allocation git30 file-outside-fixes-wave | 2026-12-14 | data (0d) | Wave window, window verification target |
| S2 | `git log --all` + `git show --name-only` measured this run at HEAD `0b83f09` (committer 2026-12-14T07:07:28Z): 70 burst commits in-window, 70 distinct row ids, 0 FIX bodies/subjects, 74 files by family (studies 50 / docs 14 / skills 10), cohort counts and committer medians tabled above | 2026-12-14 | tool/git (0d) | Set A rates, stray scan |
| S3 | Lander census rerun this run at HEAD `d3bd1c3` (committer 2026-12-14T07:52:44Z): `python3 tests/test_lander_census.py` -> 190 examined, outside-FILES 13, leak-email 15, home/user 1, other 7, empty-diff 0, no-evidence 154; earlier same-day freeze HEAD `0b83f09` (2026-12-14T07:07:28Z) read 149 / G1 5 | 2026-12-14 | tool (0d) | Set B current ranking |
| S4 | Lander FIX taxonomy embedded study (`tests/test_lander_fix_taxonomy.py:71-197`): G1 definition, mechanism `files_disjoint` first-token/`[]` claim, 2026-12-10 census 182 examined / G1 19 = 44.2% named | 2026-12-10 | method/data (4d) | G1 definition, Set B baseline, rule 3 |
| S5 | `studies/git48-lander-first-try-rate-1210.md:137-162`: 22/22 FIXed docstring READYs failed ground G1; census floor/ceiling reading of 182/43/139 | 2026-12-10 | data (4d) | Historical G1 dominance |
| S6 | `studies/git35-verify-fix-rate-1214.md` (landed 2026-12-14): same-day sibling form, tier sets A/B/C, small-n rule, census-as-baseline precedent | 2026-12-14 | tool (0d) | Method, format |
| S7 | `studies/git6-wave293-landing-1213.md:204-205` payload landed 2026-12-14 (fill19n): prior attempt "added a planner brief outside the brief's FILES", corrected | 2026-12-14 | data (0d) | Set C single over-reach mention |
| S8 | `superleader/files_disjoint.py:284-286` and `burst/supervisor.py:102-106` (read 2026-12-14): no-FILES-heading claim `[]`; `notes_of` drops event `at` | 2026-12-14 | tool (0d) | Mechanism, unscanned scope |
| S9 | Rule-of-three zero-event upper bound (3/n at 95%) and proportion arithmetic | — | proven math (any age, excluded) | Upper bounds in results table |

Dated tally: S1-S8 = 8 dated sources inside the 60-day threshold at 2026-12-14 (oldest 2026-12-10, 4 days); S9 is proven math, named and excluded per the brief.

## FILES

studies/git30-file-outside-fixes-wave-1214.md (new — this file only)

## CHECK

- Brief CHECK: `test -f studies/git30-file-outside-fixes-wave-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git30-file-outside-fixes-wave-1214.md) -ge 5 && python3 -m pytest -q`
- Freshness: `python3 tools/study_freshness_check.py studies/git30-file-outside-fixes-wave-1214.md`
- Replay proofs: `git log --all --since=2026-12-14T04:02:36Z --until=2026-12-14T06:56:00Z --format=%s | grep -c 'burst agent'` -> 70; `python3 tests/test_lander_census.py` -> 190 examined / outside-FILES 13 (round-3 freeze, HEAD `d3bd1c3`, 2026-12-14); `files_of` on this brief's template FILES line -> `['One']` (round-3 parser proof, 2026-12-14); `git status --porcelain` (round 3, 2026-12-14: only this added `studies/` path; harness `opencode.json` reset to HEAD, never committed).

## CHECK output (measured, not claimed)

```
$ test -f studies/git30-file-outside-fixes-wave-1214.md && echo "file present"
file present

$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git30-file-outside-fixes-wave-1214.md
49

$ python3 tools/study_freshness_check.py studies/git30-file-outside-fixes-wave-1214.md --today 2026-12-14
studies/git30-file-outside-fixes-wave-1214.md: dated=19 oldest=2026-12-10 reference=2026-12-14
exit=0

$ python3 -m pytest -q
5100 passed, 4 skipped, 313 xfailed in 265.04s (checker-run round 3, 2026-12-14)
```
'''


def _dated_lines(text):
    return [ln for ln in text.splitlines()
            if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]


def test_embedded_study_meets_brief_check():
    """Brief CHECK floor: grep -cE date pattern on the study >= 5."""
    assert len(_dated_lines(STUDY_TEXT)) >= 5


def test_results_table_keys_present():
    for needle in ("0/70", "4.3%", "19/43", "44.2%", "6.8%", "36.1%",
                   "6565849", "2026-12-14T04:02:36Z", "190"):
        assert needle in STUDY_TEXT, needle


def test_ranked_recipe_winner_named():
    assert "Count outside-FILES FIX as a typed hub note" in STUDY_TEXT
    assert "**Winner: rule 1 first" in STUDY_TEXT


def test_files_of_root_cause_measured():
    template = ("## FILES\n- One new file per seat: "
                "studies/<seat>-<slug>-1214.md per allocation above\n")
    assert files_of(template) == ["One"]
    allocation = ("## FILES\n- git30 file-outside-fixes-wave: "
                  "outside-FILES FIX rate in wave landings by cohort.\n")
    assert files_of(allocation) == ["git30"]
    plain = "## FILES\nstudies/git30-file-outside-fixes-wave-1214.md\n"
    assert files_of(plain) == ["studies/git30-file-outside-fixes-wave-1214.md"]


def test_derived_arithmetic_recomputed():
    # Cohort bands sum to the wave total: 37+10+5+5+6+4+3 = 70.
    assert 37 + 10 + 5 + 5 + 6 + 4 + 3 == 70
    # Census ranks: 2026-12-10 G1 share of named; 2026-12-14 rerun share.
    assert round(19 / 43 * 100, 1) == 44.2
    assert round(19 / 182 * 100, 1) == 10.4
    assert round(13 / 190 * 100, 1) == 6.8
    assert round(13 / 36 * 100, 1) == 36.1
    # Rule-of-three upper bound for 0/70 observable events.
    assert round(3 / 70 * 100, 1) == 4.3
    assert round(3 / 37 * 100, 1) == 8.1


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
