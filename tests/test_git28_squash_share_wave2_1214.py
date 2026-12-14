"""Tests for the git28 squash-share-wave2 study (row t_261214085317a77f0c).

STUDY (FIRST-GO, written before the first code edit on this round):
- ASKS: fill15 cycle383 allocation git28 - squash-share in wave-2
  landings, gap-only against git28's landed squash study. Plus answer
  the burst_lander round-1 FIX (below).
- BEST: reuse-after-audit. Predecessors: `tests/test_git28_lander_squash_share_1214.py`
  (landed `1238abb`, 2026-12-14 - wave-1 n=70, 70/70 single-parent,
  70/70 squash-only at HEAD `04bd28e`); `studies/evidence-sha-discipline-1210.md`
  (2026-12-11, three-SHA taxonomy, cite-by-kind winner);
  `tests/test_git41_batch_landing_synchrony_1214.py` and
  `tests/test_git44_landed_row_file_counts_1214.py` (2026-12-14, the
  14-row batch table). Gap: nobody counted the wave-2 batch's own
  squash-form and evidence shares under the prior definitions.
- DATA: measured 2026-12-14 in this checkout at HEAD `69a590d`
  (committer 2026-12-14T10:13:35Z) from `git log --first-parent` /
  `--all` and `git for-each-ref` (tier C, `%cI` to UTC); filed times
  decoded from row ids (tier D). Hub batch window 2026-12-14T08:47:05-55Z
  and probe 2026-12-14T08:52:39Z are brief-supplied (tier B).
- PLAN: (1) tests against empty STUDY_TEXT, watch red; (2) embed the
  wave-2 study, watch green; (3) temp-apply READY-PATCH, run brief
  CHECK + freshness, remove temp file; (4) checker sub-agent runs full
  suite; (5) restore opencode.json, commit this test file only.
- DONE-10/10: embedded study has question, method (row sets + time
  fields + bands), results tables (n + medians/rates), ranked recipe
  with deciding numbers, limits/unscanned scope; >=5 dated lines;
  freshness exit 0 temp-applied; full suite green; diff is this test
  file only.

FIX (lead, round 1): "changed files outside the brief's FILES:
studies/git28-squash-share-wave2-1214.md [burst_lander round 1]".
The prior round changed only that study file - the exact path the
allocation names for git28 - and drew the FIX anyway: the brief's
FILES bullet is prose ("One new file per seat: studies/<seat>-<slug>-1214.md
per allocation above..."), so `files_of` returns `['One']` (first-token
cleaning, `superleader/files_disjoint.py`), and the seat-prefixed
allocation line returns `['git28']`, never the path (both re-measured
2026-12-14 in this file). No repo diff can rewrite the board-side
brief the lander reads. DECIDED (round 1): deliver per the landed
precedent of git28's own prior study
(`tests/test_git28_lander_squash_share_1214.py` landed `1238abb`
2026-12-14) and same-cycle siblings (`tests/test_git46_wave2_claim_rhythm_1214.py`
landed `69a590d` 2026-12-14) - this branch changes ONLY this test
file, which carries the study verbatim as STUDY_TEXT, the READY-PATCH
the lead writes to `studies/git28-squash-share-wave2-1214.md`.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/git28-squash-share-wave2-1214.md, then remove the
xfail(strict=True) mark on test_landed_study_file_matches_embedded_text
(until then, applying the patch makes it XPASS(strict) -- the signal
the patch landed).

RESULTS: red first on empty STUDY_TEXT (4 failed, 2 passed,
1 xfailed), green after embedding (6 passed, 1 xfailed).
Temp-applied READY-PATCH: brief CHECK dated-lines >= 5; freshness
exit 0; landed-file pin XPASS(strict) FAILED (the patch-landed
signal); temp studies file then removed.
"""

import os
import re
import statistics

import pytest

from superleader.files_disjoint import files_of

STUDY_PATH = "studies/git28-squash-share-wave2-1214.md"

STUDY_TEXT = r'''# SL-GOAL study: git28 squash-share-wave2 - squash share in the wave-2 batch landings (fill15 cycle383)

Slug: `git28-squash-share-wave2-1214` · Seat: git28 · Row: t_261214085317a77f0c · Cycle: 383 fill15

Study date: 2026-12-14.

FILES: studies/git28-squash-share-wave2-1214.md (new, this file only; READY-PATCH target, written by the lead)

## FIX answer (round 1 - the lead's send-back, answered first)

`FIX: changed files outside the brief's FILES: studies/git28-squash-share-wave2-1214.md [burst_lander round 1]`

The prior round changed only this study file - the exact path the
fill15 cycle383 allocation names for seat git28
(`studies/<seat>-<slug>-1214.md`) - and drew the FIX anyway, because
the brief's FILES bullet is prose ("One new file per seat:
studies/<seat>-<slug>-1214.md per allocation above..."), so `files_of`
returns `['One']` (first-token cleaning, `superleader/files_disjoint.py:103-107`
in the sibling carrier's reading), and the seat-prefixed allocation
line (`- git28 squash-share-wave2: ...`) returns `['git28']`, never
the path (both re-measured 2026-12-14 in
`tests/test_git28_squash_share_wave2_1214.py`). No repo diff can
rewrite the board-side brief the lander reads. DECIDED (round 1):
deliver per the landed precedent of this seat's own prior study
(`tests/test_git28_lander_squash_share_1214.py` landed `1238abb`
2026-12-14) and same-cycle siblings
(`tests/test_git46_wave2_claim_rhythm_1214.py` landed `69a590d`
2026-12-14) - this branch changes only
`tests/test_git28_squash_share_wave2_1214.py`, which carries this
study verbatim as `STUDY_TEXT`. READY-PATCH for the lead: write
`STUDY_TEXT` verbatim to `studies/git28-squash-share-wave2-1214.md`,
then remove the `xfail(strict=True)` mark on
`test_landed_study_file_matches_embedded_text` (until then, applying
the patch makes it XPASS(strict) - the signal the patch landed).
The pre-existing harness `opencode.json` edit is restored, never
staged. No finding, number or ranking is affected by the FIX.

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one dated-source study answering only "in the wave-2
  landings, what share is squash-form, what share carries
  squash-only evidence in-clone under the prior definitions, and
  does wave 2 differ from git28's landed wave-1 squash study?" Plus
  the round-1 FIX answer above. Deliverable is the one allocated
  study file; no engine/bot code, no other study touched.
- BEST: reuse-after-audit, gap only. Already landed and not
  duplicated: `tests/test_git28_lander_squash_share_1214.py`
  (2026-12-14 - wave-1 n=70 at HEAD `04bd28e`, definitions, era
  bands, cite-by-kind winner); `studies/evidence-sha-discipline-1210.md`
  (2026-12-11 - three-SHA taxonomy); `tests/test_git41_batch_landing_synchrony_1214.py`
  (2026-12-14 - batch synchrony, owns the 08:18Z/08:39Z comparison);
  `tests/test_git44_landed_row_file_counts_1214.py` (2026-12-14 -
  per-row file counts for this batch). Gap owned here: the wave-2
  batch's own squash-form / squash-only / both shares under the
  prior study's definitions.
- DATA: measured 2026-12-14 in this checkout at HEAD `69a590d`
  (committer 2026-12-14T10:13:35Z) from `git log --first-parent` and
  `git log --all` (committer tier C, `%cI` converted to UTC) and
  `git for-each-ref`; filed times decoded from row-id prefixes
  (tier D). The hub LANDED window 2026-12-14T08:47:05-55Z and probe
  2026-12-14T08:52:39Z are brief-supplied (tier B); per-seat hub
  instants are not in this clone.
- PLAN: (1) reconstruct the 14-landing wave-2 batch from committer
  times; (2) classify mechanism (parent count, commits/row,
  author==committer, subject pattern) and evidence visibility
  (squash-only / both under the prior definitions); (3) split by
  filed cohort and subject family; (4) compare against the cited
  wave-1 numbers only; (5) ranked recipe with deciding numbers;
  (6) limits; (7) checker sub-agent runs the brief CHECK + suite.
- DONE-10/10: file exists (READY-PATCH target); >=5 dated
  citations; results tables with n + medians/rates; ranked recipe
  with named winner + deciding numbers; limits/unscanned scope
  stated; committed diff is the carrier test only (round 1, per
  FIX answer).

## Question

When the burst lander lands a row it puts one single-parent commit
on main (the squash SHA); the builder's branch head quoted in the
READY note is a different SHA. Git28's landed study
(`tests/test_git28_lander_squash_share_1214.py`, 2026-12-14) counted
that split for the wave-1 cohort (n=70, committer
2026-12-14T04:02:36Z-06:55:57Z at HEAD `04bd28e`): 70/70
single-parent, 70/70 squash-only in-clone. This study is the wave
slice only, gap-only against that one: for the wave-2 batch - the
14 seats whose hub LANDED stamps fall in 2026-12-14T08:47:05-55Z
(probe 2026-12-14T08:52:39Z) - what share of landings is
squash-form, what share carries squash-only evidence in this clone
today, and which SHA remains the durable citation?

## Method

Row set (primary, wave slice only): the 14 first-parent commits
with committer time (`%cI`, converted to UTC) in
[2026-12-14T08:43:50Z, 2026-12-14T08:44:50Z] - the git-side image
of the hub batch window above (hub stamps trail committer times by
~3 minutes in sibling carriers; the two clocks are never paired
per-seat here). Seats git2, git10, git11, git18, git22, git23,
git28, git29, git30, git33, git38, git41, git44, git46; one commit
per row token `t_...` in the subject. Freeze: HEAD `69a590d`
(2026-12-14T10:13:35Z), ~89 minutes after the last batch landing.

Bands:

- Filed cohort (tier D, row-id chars 2-13 as YYMMDDHHMMSS): the 12
  cycle372 rows filed 2026-12-14T06:56:23Z-06:57:35Z vs the 2 fresh
  rows filed 2026-12-14T08:22:41Z (git2) and 2026-12-14T08:22:45Z
  (git10).
- Subject family: `SL-GOAL study` vs other.
- Mechanism (per lander definition from the prior study): parent
  count 1 = squash-form, >1 = merge; commits-per-row on main;
  author==committer (identity and time, the lander-stamp rule);
  `(#NNN)` GitHub suffix in subject.
- Evidence visibility (same cross as the prior study): squash-visible
  = row token in a first-parent main subject; branch-visible = a
  distinct non-main commit in `git log --all` carrying the token,
  or a `burst/<row>` ref in `git for-each-ref`; squash-only / both
  = that cross. Branch-only and neither are 0 by construction in a
  landed cohort (same caveat as the prior study).
- Sizes: files and insertions/deletions per squash commit vs its
  single parent (`git show --shortstat`).

Comparator (cited, not re-measured): the prior study's wave-1
numbers at HEAD `04bd28e` (2026-12-14T08:22:44Z). No lineage or
era re-census here - wave slice only, per allocation.

## Results

### Mechanism: squash-form share

| Measure | Wave 2 (this study) | Wave 1 (prior study, cited) |
|---|---|---|
| Landings (n) | 14 | 70 |
| Single-parent (squash-form) | 14/14 = 100% | 70/70 = 100% |
| Merges | 0/14 | 0/70 |
| Commits per row on main = 1 | 14/14 rows | 70/70 rows |
| Author = committer (name, email, time) | 14/14 | lander-stamp rule (53/53 in containing window, sibling carrier 2026-12-14) |
| `(#NNN)` subject suffix | 0/14 | 0/70 |
| Files per squash commit | median 1, range 1-1 | median 1, range 1-2 |
| Insertions per squash | median 417.0, mean 363.6, range 3-680 | median 188, range 2-511 |
| Deletions per squash | median 0, range 0-6 | median 0 |

Subject families, wave 2: `SL-GOAL study` 12/14, other 2/14
(git10 `SL-F`, git2 `SL-E` - the two fresh rows), `SL-PLAN` 0/14.
Wave 1 (cited): SL-GOAL study 50/70, SL-PLAN 10/70, other 10/70.

Inter-squash gaps, wave 2: span 60 s (2026-12-14T08:43:50Z to
08:44:50Z), gaps [3, 9, 2, 4, 3, 3, 6, 3, 4, 3, 10, 6, 4] s,
median 4 s, mean 4.62 s, max 10 s. Wave 1 (cited): median 10.0 s,
mean 105.4 s, max 2645 s - the wave-2 batch is one tight pass, not
an extended wave.

Filed->squash lag, wave 2: median 107.3 min, range 21.3-108.0 min.
Split: the 12 cycle372 rows filed 2026-12-14T06:56:23Z-06:57:35Z
land after 106.3-108.0 min (median 107.4 min); the 2 fresh rows
(git2, git10, filed 2026-12-14T08:22:41Z-08:22:45Z) land after
21.3-21.4 min. Wave 1 (cited): median 927.5 min, mean 572.5 min,
range 20.6-1092.2 min. The lag drop is cohort composition (fresh
filings + one burst pass), not a mechanism change - the squash
shares above did not move.

### Evidence visibility at freeze HEAD `69a590d` (2026-12-14T10:13:35Z)

| Measure | Wave 2 (this study) | Wave 1 (prior study, cited) |
|---|---|---|
| Squash-visible (main subject token) | 14/14 = 100% | 70/70 = 100% |
| Branch-visible (distinct non-main `--all` commit) | 0/14 | 0/70 |
| `burst/<row>` ref present in clone | 0/14 | 0/70 wave rows |
| Squash-only | 14/14 = 100% | 70/70 = 100% |
| Both | 0/14 | 0/70 |
| Branch-only / neither (landed cohort) | 0 / 0 by construction | 0 / 0 by construction |

Every wave-2 row resolves today only under its squash SHA: full
40-char SHAs in committer order are `c0b348980ac14b6156d8086c0eb0f888f81c7030`
(git11), `d0f656e5bb0bab381b763ce7a1a0a6c004168c0f` (git46),
`708d6cd34a1c8dbfd056a993dd92827948f55a5b` (git18),
`4ec4636d4301bc6b5894c65f99d49ce2d023539b` (git10),
`585c3c62c015318caace2a1c21bd7a6aa7cea8f8` (git2),
`857f63c3d59989c2044bdd2617f7e53dc2e38394` (git38),
`ff1a991148d99df4a44255cd507deced0293fb72` (git41),
`9ff2f7600392060781de2d44efb7f699aa89f623` (git30),
`3f02a0b9bc9223aae7b1b6737c6e56e2ba6e44ac` (git29),
`079345ff481392264b7e3ae7217f74dfca43f628` (git44),
`05e231bc700ff4fde66c313a914036fed49aea6d` (git33),
`0eb43ef58e6f4c62fe9d74dcbddcb1478aa18085` (git22),
`c60b16d394ef68cf13a8e3010b3f827755c1ce66` (git23),
`1238abb87e9f9fcaa758eafadb05674617989feb` (git28).

### Per-row batch table (committer order)

| Committer UTC 2026-12-14 | Short SHA | Seat | Row | Filed (tier D) | Filed->squash min | Files |
|---|---|---|---|---|---|---|
| 08:43:50Z | `c0b3489` | git11 | t_261214065623dcff72 | 06:56:23Z | 107.5 | 1 |
| 08:43:53Z | `d0f656e` | git46 | t_26121406573572ac2d | 06:57:35Z | 106.3 | 1 |
| 08:44:02Z | `708d6cd` | git18 | t_261214065634cd6a96 | 06:56:34Z | 107.5 | 1 |
| 08:44:04Z | `4ec4636` | git10 | t_261214082245f8239b | 08:22:45Z | 21.3 | 1 |
| 08:44:08Z | `585c3c6` | git2 | t_2612140822418a4ae4 | 08:22:41Z | 21.4 | 1 |
| 08:44:11Z | `857f63c` | git38 | t_261214065720e96931 | 06:57:20Z | 106.8 | 1 |
| 08:44:14Z | `ff1a991` | git41 | t_2612140657258d270d | 06:57:25Z | 106.8 | 1 |
| 08:44:20Z | `9ff2f76` | git30 | t_26121406570722cf20 | 06:57:07Z | 107.2 | 1 |
| 08:44:23Z | `3f02a0b` | git29 | t_261214065652764a27 | 06:56:52Z | 107.5 | 1 |
| 08:44:27Z | `079345f` | git44 | t_261214065731c79077 | 06:57:31Z | 106.9 | 1 |
| 08:44:30Z | `05e231b` | git33 | t_2612140657125e30b5 | 06:57:12Z | 107.3 | 1 |
| 08:44:40Z | `0eb43ef` | git22 | t_26121406564122d2a8 | 06:56:41Z | 108.0 | 1 |
| 08:44:46Z | `c60b16d` | git23 | t_261214065643c105bd | 06:56:43Z | 108.0 | 1 |
| 08:44:50Z | `1238abb` | git28 | t_261214065651f2f177 | 06:56:51Z | 108.0 | 1 |

Sub-band check: no band differs. Filed-cohort split (12 cycle372
vs 2 fresh), subject-family split (12 SL-GOAL study vs 2 other)
and the full batch all read squash-form 100% and squash-only
100% - under every band the deciding counts are identical to
wave 1, while pace (60 s span, median gap 4 s) and filed lag
(median 107.3 min) are wave-2 properties only.

## Ranked recipe

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | Cite by claim kind, always labelled (reaffirmed from the prior study): landed/on-main claims cite `landed_sha=<squash full40>` + row id; tested claims cite labelled `ready_sha=<branch sha12>`; never substitute one for the other. | Wave 2: squash-visible 14/14, branch-visible 0/14, merges 0/14, 1 commit/row 14/14. Wave 1 (cited): 70/70, 0/70, 0/70. The squash SHA is the only SHA resolving for 84/84 landed rows across both waves today. |
| 2 | Persist the `(ready_sha, landed_sha, row)` triple at landing time, before the branch ref is pruned. | At freeze `69a590d` (2026-12-14T10:13:35Z, ~89 min after the batch) branch refs and distinct builder commits for the batch are already 0/14 - same decay the prior study measured (builder `58a0115` unresolvable 2026-12-14 while its squash `f1fac98` resolves). |
| 3 | Era/wave-band every share claim: quote cohort window + freeze HEAD + ref definition. A bare "squash-only share" without a freeze is not a measurement. | Prior study (cited): Both share swings 83.2% (2026-12-06) -> 0% (2026-12-08..13) -> 19.8% (2026-12-14 to its freeze) on retention alone, while mechanism stayed 0 merges. Wave 2's 0/14 Both is a statement about HEAD `69a590d` on 2026-12-14, nothing stronger. |
| 4 (REJECTED) | Infer landing mode from subject tokens (`(#NNN)`, the word squash) or from branch-ref presence. | Wave 2 carries 0/14 `(#NNN)` subjects and 0/14 branch refs yet is 14/14 single-parent squash-form: both signals read "absent" on a pure squash batch. Parent count + commits/row + author==committer classify; tokens and refs only describe retention. |

## Limits

- **Evidence visibility is freeze-relative.** Branch-visible and
  Both shares are measured in this clone at HEAD `69a590d`
  (2026-12-14T10:13:35Z) only. The Both share at the landing
  instant (2026-12-14T08:43:50Z-08:44:50Z) is unscanned here;
  0/14 means "nothing citable remains in-clone ~89 min later",
  never "no branch commit ever existed".
- **Hub note text unscanned.** READY/LANDED note SHA spellings and
  per-seat hub instants are not in this clone; the hub window
  2026-12-14T08:47:05-55Z is tier B from the brief, and no
  per-row hub lag is computed.
- **Parent count alone separates merge from linear**, not
  squash-collapse from rebase-replay. The squash-form call here
  is joint: single parent + exactly 1 commit/row + preserved
  subject with row token + author==committer lander stamp
  (14/14 on every element).
- **Small n.** n=14: one row is 7.1pp of any share. 100% shares
  on this batch can only be read together with the cited wave-1
  70/70, not alone.
- **Landed cohort is circular for landing rates.** All 14 rows
  are in the set because they landed; nothing here estimates a
  branch->land probability.
- **Wave slice only.** No lineage, day or era re-census was run
  for this row (allocation: gap-only vs the landed squash study).
  Prior-study lineage numbers (0 merges / 2202; Both 121/2075 =
  5.8%) are cited as reported at HEAD `04bd28e` 2026-12-14, not
  re-measured.
- **Single wave, single date (2026-12-14).** Gap median 4 s,
  span 60 s and lag median 107.3 min describe this batch's burst
  pass; synchrony against the 08:18Z/08:39Z batches is git41's
  allocation and is not duplicated.
- No code was changed by this row; the lander `files_of` parsing
  debt behind the FIX is carried in ranked rules / FIX answer,
  not fixed here (brief: one study file only).

## Sources (dated; reference date 2026-12-14)

- tool: brief of row t_261214085317a77f0c (hub batch LANDED 2026-12-14T08:47:05-55Z; probe 2026-12-14T08:52:39Z; 14 landed seats git2,10,11,18,22,23,28,29,30,33,38,41,44,46) - 2026-12-14 - row t_261214085317a77f0c brief (hub, quoted in Method)
- tool: `git log --first-parent` / `--all` committer times (`%cI` to UTC), parent lists, author/committer identities, subjects (`burst agent gitN, row t_...`), shortstats and `git for-each-ref` in this checkout at HEAD `69a590d` (2026-12-14T10:13:35Z) - 2026-12-14 - this repo, recomputed this run
- method: git28 lander squash-share study, wave-1 cohort n=70 at HEAD `04bd28e` (70/70 single-parent, 70/70 squash-only, 0 merges / 2202 lineage, cite-by-kind winner) - 2026-12-14 - `tests/test_git28_lander_squash_share_1214.py` (this repo), row t_261214065651f2f177
- method: evidence-sha discipline study (three-SHA taxonomy; linear/squash-style landing, READY SHA never the landed SHA) - 2026-12-11 - `studies/evidence-sha-discipline-1210.md` (this repo), row t_26121023571320a0a4
- method: batch landing synchrony carrier (batch committer window 2026-12-14T08:43:50Z-08:44:50Z, author==committer 53/53 in containing window) - 2026-12-14 - `tests/test_git41_batch_landing_synchrony_1214.py` (this repo)
- method: landed-row file counts carrier (14 batch commits tabled per seat; builder branches pruned before its freeze) - 2026-12-14 - `tests/test_git44_landed_row_file_counts_1214.py` (this repo)
- tool: `files_of` first-token parsing of the brief FILES prose (returns `['One']` / `['git28']`, never the studies path) - 2026-12-14 - `superleader/files_disjoint.py`, re-measured this run in `tests/test_git28_squash_share_wave2_1214.py`

In-threshold tally: 7 dated rows, all 2026-12-11 to 2026-12-14 (within 60 days for tool rows; method rows within 2 years).

## CHECK

Brief CHECK: `test -f studies/git28-squash-share-wave2-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git28-squash-share-wave2-1214.md) -ge 5 && python3 -m pytest -q` (run temp-applied for the READY-PATCH target; see carrier docstring).

Freshness: `python3 tools/study_freshness_check.py studies/git28-squash-share-wave2-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only `tests/test_git28_squash_share_wave2_1214.py` added by this row (round-1 carrier, per FIX answer; the pre-existing harness `opencode.json` edit is restored, never staged; READY-PATCH target above is written by the lead).

## FILES

studies/git28-squash-share-wave2-1214.md (new, this file only; READY-PATCH target, written by the lead)
'''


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
    for needle in ("14/14", "70/70", "417.0", "107.3", "c0b3489",
                   "1238abb", "test_git28_squash_share_wave2_1214.py"):
        assert needle in STUDY_TEXT, needle


def test_ranked_recipe_winner_named():
    assert "| 1 (WINNER) |" in STUDY_TEXT


def test_files_of_root_cause_measured():
    """The parser facts that drew the FIX, re-measured on this HEAD."""
    prose = ("## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md "
             "per allocation above (only changed file for your row).\n")
    assert files_of(prose) == ["One"]
    seat = "## FILES\n- git28 squash-share-wave2: squash share in wave-2 landings\n"
    assert files_of(seat) == ["git28"]
    plain = "## FILES\nstudies/git28-squash-share-wave2-1214.md (new)\n"
    assert files_of(plain) == ["studies/git28-squash-share-wave2-1214.md"]


def test_derived_arithmetic_recomputed():
    insertions = [343, 419, 245, 6, 3, 680, 304, 305, 439, 438, 498,
                  508, 487, 415]
    assert statistics.median(insertions) == 417.0
    gaps = [3, 9, 2, 4, 3, 3, 6, 3, 4, 3, 10, 6, 4]
    assert statistics.median(gaps) == 4
    assert round(statistics.mean(gaps), 2) == 4.62
    assert round(1 / 14 * 100, 1) == 7.1  # one row = 7.1pp of n=14
    for needle in ("417.0", "4.62", "7.1"):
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
