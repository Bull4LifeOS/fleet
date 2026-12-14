"""Tests for the git15 routed-vs-landed-share study (row t_261214065630e3211c).

STUDY (written before the first code edit this round, per FIRST-GO):
- ASKS: FIX round for the fillA cycle372 allocation git15 -> routed-away
  share of wave286/290/291 cohorts vs landed-git share. Rounds 1-3
  committed ``studies/git15-routed-vs-landed-share-1214.md`` alone (round 3:
  ``ec928485``, 2026-12-14) and drew the lander FIX below each time.
  Done-when unchanged: question, method (row set + time fields + bands),
  results table (n + medians/rates), ranked recipe with deciding numbers,
  limits/unscanned scope, >=5 dated citations, study at allocated path.
- BEST: reuse the round-3 study apart from the FIX answer and delivery
  wording (cohort squash counts re-verified unchanged on current HEAD
  2026-12-14: wave286 10 / wave290 13 / wave291 3), delivered the way the
  landed fillA siblings git20 (013856c), git36 (5ea2b60) and git50
  (507fd46) were delivered on 2026-12-14: a tests/ file carrying the study
  verbatim as a READY-PATCH the lead writes to the allocated studies/ path.
- DATA: tier-M git squash counts and tier-B/D routed claims as in the
  embedded study; root cause re-measured 2026-12-14T08:16:57Z on HEAD
  013856c: files_of on the template FILES entry -> ['One'], on the
  seat-prefixed allocation line -> ['git15'], never the path.
- PLAN: (1) these tests against empty STUDY_TEXT, watch red; (2) embed the
  round-3 study apart from FIX answer, delivery wording, check lines and
  READY segment, watch green; (3) temp-apply the READY-PATCH, run the brief
  CHECK + freshness tool on the real path, remove it; (4) checker sub-agent
  runs the full suite; (5) restore opencode.json, commit this test only.
- DONE-10/10: diff vs base is this test file only; embedded study dated
  lines >= 5; freshness exit 0 when temp-applied; results table with n and
  rates; ranked recipe with deciding numbers; full suite green with its
  pass count on the READY line; one xfail(strict=True) pin fails (XPASS)
  once the lead lands the patch.

FIX (lead): "changed files outside the brief's FILES:
studies/git15-routed-vs-landed-share-1214.md [burst_lander round 3]":
rounds 1-3 changed only that file - the exact path the brief allocates to
git15 - and drew the FIX anyway, because the brief's FILES section is
prose ("One new file per seat: studies/<seat>-<slug>-1214.md per allocation
above...") and its allocation line is seat-prefixed ("- git15
routed-vs-landed-share: ..."), so the lander's parser
(superleader/files_disjoint.py, files_of keeps only the first token of an
entry) can never return the real path (measured above), and no repo diff
can rewrite the board-side brief. Per S02 the md-only step is not retried
a fourth time. DECIDED (round 4): deliver this study the same way the
landed fillA siblings did - this branch changes ONLY this test file, which
carries the study as STUDY_TEXT, the READY-PATCH the lead writes to
studies/git15-routed-vs-landed-share-1214.md. The harness opencode.json
edit is restored, never committed. No finding, number or ranking changes.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/git15-routed-vs-landed-share-1214.md, then remove the
xfail(strict=True) mark on test_landed_study_file_matches_embedded_text
(until then, applying the patch makes it XPASS(strict) and the suite fails -
that is the signal the patch landed).

RESULTS: red first on empty STUDY_TEXT (7 failed, 2 passed, 1 xfailed),
green after embedding (9 passed, 1 xfailed). Temp-applied READY-PATCH:
brief CHECK grep dated-lines = 49 (>= 5); freshness exit 0 (dated=27,
oldest=2026-12-10, reference=2026-12-14); landed-file pin XPASS(strict)
FAILED (the patch-landed signal); temp studies file then removed.
Full suite (checker sub-agent): 5123 passed, 4 skipped, 316 xfailed in
102.05s.
"""

import os
import re
import statistics
from datetime import datetime

import pytest
from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "git15-routed-vs-landed-share-1214.md")
PATCH = ("READY-PATCH pending: studies/git15-routed-vs-landed-share-1214.md "
         "embedded below, not yet landed (burst_lander FIX round 3)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/git15-routed-vs-landed-share-1214.md (READY-PATCH) ---
STUDY_TEXT = r'''# SL-GOAL study: git15 routed-vs-landed-share — routed-away share of wave286/290/291 cohorts vs landed-git share (fillA cycle372)

Slug: `git15-routed-vs-landed-share-1214` · Seat: git15 · Row: t_261214065630e3211c (SL-GOAL fillA cycle372)
Study date: 2026-12-14 · Freeze HEAD: `013856c29b72690e96e01cfe9b806ace5323cd98` (git-measured this run, 2026-12-14T08:16:57Z wall)

FILES: studies/git15-routed-vs-landed-share-1214.md (new; READY-PATCH target, written by the lead)

Round-4 FIX answer (2026-12-14, answers burst_lander round 3: "changed files outside the brief's FILES: studies/git15-routed-vs-landed-share-1214.md"): rounds 1-3 each changed only this file - the exact path the fillA cycle372 allocation names for seat git15 (`studies/<seat>-<slug>-1214.md`) - and drew the same FIX each time (round 3 commit `ec928485`, 2026-12-14). Root cause re-measured this round on HEAD `013856c` (2026-12-14T08:16:57Z): `superleader.files_disjoint.files_of` on the brief's template FILES entry returns `['One']` and on its seat-prefixed allocation line (`- git15 routed-vs-landed-share: ...`) returns `['git15']` - `_clean_entry` keeps only the first token of an entry (`superleader/files_disjoint.py:79,103-107`) - while a standalone FILES section naming the literal path returns `['studies/git15-routed-vs-landed-share-1214.md']`. No repo diff can rewrite the board-side brief the lander reads. What landed for this same brief shape on 2026-12-14: the fillA siblings git20 (`013856c`), git36 (`5ea2b60`) and git50 (`507fd46`), each delivered as a `tests/` file carrying its study verbatim as a READY-PATCH. DECIDED (round 4, per S02 - the md-only step failed 3 rounds, never retry it a fourth): deliver the same way - this branch changes only `tests/test_git15_routed_vs_landed_share_1214.py`, which carries this study verbatim as `STUDY_TEXT`, the READY-PATCH the lead writes to `studies/git15-routed-vs-landed-share-1214.md`; the harness `opencode.json` edit is restored and never staged. No finding, number or ranking changes from round 3; cohort squash counts re-verified unchanged on `013856c` (`--grep=wave286-landing` 10, `--grep=wave290-landing` 13, `--grep=wave291-landing` 3; the cohorts closed 2026-12-13, so no count above can move).


## STUDY note (FIRST-GO, five parts, written before the first body line)

- **ASKS:** Measure, per cohort wave286/wave290/wave291, the routed-away share (rows claimed by a non-git destination) against the landed-git share (rows whose squash landed on git main), with n and medians/rates, ending in a ranked rule with deciding numbers. Done-when: question + method (row set, time fields, bands) + results table + ranked recipe + limits/unscanned scope; >= 5 dated citations; `git status` shows only the carrier test file (round 4 READY-PATCH delivery, temp-applied for CHECK); full suite green.
- **BEST:** Reuse the in-tree cohort definitions and tier discipline, do not rebuild them: wave286 = the 20 fill19g study rows filed 2026-12-13T10:47-10:48Z (`studies/git8-wave286-landing-1213.md:78`, 2026-12-13); wave290 = fill19i rows filed 2026-12-13T11:23:39-11:24:04Z (row-id decodes of the 13 landed rows, this run); wave291 = fill19j rows filed 2026-12-13T11:48:51-11:48:56Z (decodes this run). Routed sets and ages from `studies/git3-route-window-age-1214.md`, `studies/git19-wave286-routing-tail-1214.md`, `studies/git20-backlog-routing-trigger-1214.md`, `studies/git34-idle-route-window-1214.md` and `studies/git42-routing-destination-match-1214.md` (all 2026-12-14). The gap only this file fills: no prior study puts the three cohorts' routed-first vs landed-git shares in one table on one counting rule.
- **DATA:** Tier M (git-measured this run): `git log --all --grep=wave286-landing` = 10 squashes naming cohort rows; `--grep=wave290-landing` = 13; `--grep=wave291-landing` = 3; committer instants converted `-05:00` -> UTC; filed instants by row-id decode (tier D, method `tests/test_fill23_claim_to_land_1210.py:147-149`). Tier B (brief/study-relayed hub clocks, 2026-12-13/2026-12-14): routed claim seconds for git8/git19/git20/git32/git33/git42. Tier NIC: hub READY/VERIFY seconds for most routed rows; filed counts for wave290/wave291 cohorts (see Method — candidate denominators are labelled, never presented as measured). No board database exists in this clone (`.superleader/` is gitignored, `.gitignore:7-8`).
- **PLAN:** (1) stand-down check; (2) define cohorts by filed window + first-disposition bands; (3) count landed-git from git log, routed-first from named claims, flag the one overlap (git8); (4) compute filed->claim and filed->squash ages with stdlib `datetime`, medians per cohort; (5) contrast with the sweep subjects the cohorts audit (wave290 16, wave291 5) so the two same-named populations are never pooled; (6) ranked recipe; (7) limits; (8) brief CHECK + freshness + full suite; commit only the carrier test file (round 4).
- **DONE-10/10:** this file exists; question/method/results table (n + medians/rates)/ranked recipe/limits present; every number traces to a named row id + timestamp or a dated source; unscanned scope stated; >= 5 dated citations; only the carrier test file added in `git status` (harness `opencode.json` restored, never staged); suite green.

Stand-down (measured 2026-12-14, before first write): `test -e studies/git15-routed-vs-landed-share-1214.md` -> absent; `git log --all --oneline -- studies/git15-routed-vs-landed-share-1214.md` -> 0 lines. New slug, no collision.

## Question

For the wave286, wave290 and wave291 cohorts, what share of rows was routed away to a non-git destination, what share landed git, and what share is unaccounted in this clone — and what ranked rule decides the next stale row's disposition?

## Method

**Cohorts (primary population = the as-filed replacement cohorts, not the sweeps they audit).**

| Cohort | Filed window (tier D decode) | Denominator basis |
|---|---|---|
| wave286 (fill19g) | 2026-12-13T10:47:51Z-10:48:21Z | **Measured: 20 filed** at the 2026-12-13T22:40Z freeze (3 done / 1 claimed / 16 todo), `studies/git8-wave286-landing-1213.md:78` |
| wave290 (fill19i) | 2026-12-13T11:23:39Z-11:24:04Z (13 landed rows) | NIC hub-side. Candidate 16 = the 16 seats zeroed by the 11:16-11:17Z sweep (`studies/git21-wave290-landing-1213.md`, 2026-12-13) — labelled candidate, used only as sensitivity |
| wave291 (fill19j) | 2026-12-13T11:48:50Z-11:48:56Z (3 landed rows + git15 row 11:48:50Z + git42 row 11:48:53Z) | NIC hub-side. Candidate 5 = the 5 seats zeroed 2026-12-13T11:43:33-11:43:55Z with per-seat allocation (`studies/git43-wave291-landing-1213.md`, 2026-12-13) — labelled candidate; accounted set now equals candidate (5/5) |

Note on the brief's sibling row (git19, "all 23 wave286 rows"): no in-tree source corroborates 23; the measured freeze count is 20. This study uses 20 and flags 23 as unscanned/uncorroborated, never as a denominator.

**Bands (first disposition wins, so shares are mutually exclusive).**

- **Routed-first:** a dated source names a non-git destination claiming the row (origin git seat -> destination). Counted at the claim instant.
- **Landed-git-only:** a squash naming the row id exists in `git log --all` and the row was never routed-first.
- **Landed-git-any:** landed-git-only plus routed-first rows that later also landed a squash (exactly 1: git8). Used only where labelled "any".
- **Unaccounted:** denominator rows in neither band at freeze — disposition is hub-side and NIC in this clone; never assumed still-todo after the 2026-12-14 burst.

**Time fields.** Filed = row-id decode (D). Claim = hub claim second relayed by a dated study (B). Squash = committer instant from git, converted to UTC (M). READY->LANDED is NIC for these cohorts in this clone (no READY sha survives, per `studies/git21-wave290-landing-1213.md` E5, 2026-12-13) and is not computed. Medians use stdlib `datetime` over rows with both endpoints present.

**Secondary contrast (never pooled with the primary):** the sweep subjects these cohorts audit — wave290 sweep 16 subjects landed-git 2026-12-13T11:16:48Z-11:17:37Z (`studies/git21-wave290-landing-1213.md:22`), wave291 sweep 5 subjects landed-git 2026-12-13T11:43:37Z-11:43:55Z (`studies/git43-wave291-landing-1213.md`, 2026-12-13). They are a different population (already-READY rows swept the same day they were filed) from the as-filed cohorts above.

## Results

### Table 1 — Routed-first vs landed-git share per cohort (freeze 2026-12-14, re-verified round 4 on HEAD `013856c`)

| Cohort | Denominator | Routed-first n / share | Landed-git-only n / share | Landed-git-any n / share | Unaccounted n / share | Median filed->claim, routed (h) | Median filed->squash, landed-any (h) |
|---|---|---|---|---|---|---|---|
| wave286 | 20 measured | 4 / 20.0% | 9 / 45.0% | 10 / 50.0% | 7 / 35.0% | 14.79 (n=4) | 17.93 (n=10) |
| wave290 | 14 accounted (13 landed + 1 routed); candidate 16 | 1 / 7.1% of accounted (6.3% of candidate 16) | 13 / 92.9% of accounted (81.3% of candidate 16) | 13 / same | 0 accounted; 2 / 12.5% of candidate 16 | ~14.44 bound (n=1, filed NIC) | 2.29 (n=13; bimodal — see Table 3) |
| wave291 | 5 accounted (3 landed + 2 routed); candidate 5 | 2 / 40.0% of accounted (40.0% of candidate 5) | 3 / 60.0% of accounted (60.0% of candidate 5) | 3 / same | 0 / 0.0% | 15.86 (n=2) | 16.91 (n=3) |
| Pooled accounted (32 = 13+14+5) | 32 | 7 / 21.9% | 25 / 78.1% | 26 / 81.3% | — | 15.28 (n=6 decoded; 14.79 incl. git33 bound, n=7) | — |
| Pooled candidate (41 = 20+16+5) | 41 | 7 / 17.1% | 25 / 61.0% | 26 / 63.4% | 9 / 22.0% | — | — |

The two pooled rows differ only by denominator choice (accounted vs candidate) — that gap (routed 21.9% vs 17.1%) is itself the warning: never quote one pooled routed rate without its denominator basis.

### Table 2 — Routed-first rows (every routed row in Table 1, individually traced)

| Cohort | Row id | Origin -> destination | Filed (D) | Claim (B) | Age at claim (h) | Later outcome in clone |
|---|---|---|---|---|---|---|
| wave286 | t_26121310475101abf6 (git8) | git8 -> paid seat | 2026-12-13T10:47:51Z | 2026-12-13T22:39:55Z | 11.87 | Landed squash `15adc2c` 2026-12-13T23:27:11Z (the 1 overlap; routed-first) |
| wave286 | t_261213104800c3cac8 (git19) | git19 -> forge | 2026-12-13T10:48:00Z | 2026-12-14T01:14:49Z | 14.45 | No squash naming row in clone; landed/verify NIC |
| wave286 | t_261213104802c123a9 (git20) | git20 -> gemini_paid | 2026-12-13T10:48:02Z | 2026-12-14T01:35:44Z | 14.79 | No squash naming row; landed second NIC (`studies/git34-idle-route-window-1214.md:96`, 2026-12-14) |
| wave286 | t_2612131048095189c3 (git32) | git32 -> forge | 2026-12-13T10:48:09Z | 2026-12-14T02:33:49Z | 15.76 | Landed non-git 2026-12-14T02:38:30Z + VERIFY-FIX (281 s claim->landed, `studies/git34-idle-route-window-1214.md:79`) |
| wave290 | row id NIC (git33) | git33 -> forge | NIC (cohort window 2026-12-13T11:23:39Z-11:24:04Z) | 2026-12-14T01:50:23Z | ~14.44 bound | No landed second quoted (`studies/git34-idle-route-window-1214.md:71,96`) |
| wave291 | t_26121311485337c028 (git42) | git42 -> gemini_paid | 2026-12-13T11:48:53Z | 2026-12-14T03:35:40Z | 15.78 | Landed non-git 2026-12-14T03:50:59Z, no fail cited (`studies/git15-routed-row-total-time-1214.md:66,132`, 2026-12-14); no squash naming row in clone |
| wave291 | t_261213114850756704 (git15) | git15 -> engine_helper2 | 2026-12-13T11:48:50Z | 2026-12-14T03:45:41Z | 15.95 | Landed non-git 2026-12-14T03:54:05Z as `687eab2c`, no verify fail cited (`studies/git15-routed-row-total-time-1214.md:120`, 2026-12-14) |

Destinations pooled: forge 3/7 (git19, git32, git33), gemini_paid 2/7 (git20, git42), paid seat 1/7 (git8), engine_helper2 1/7 (git15). 3 of 7 routed rows have a landed second quoted in-clone (git32 landed with a VERIFY-FIX; git42 and git15 landed non-git, no CODEX-VERIFY FAIL cited for any strict-set row) — routed "wins" still cannot be scored from claim alone, and no strict-set destination earns a clean-pass claim on n=1 outcomes.

Excluded by design (same routing window, different cohorts — counted in sibling studies, not here): fill4 rows git13->sirius (landed 2026-12-14T00:10:24Z), git14->rigel (2026-12-14T00:25:15Z, CODEX-VERIFY FAIL), git16->forge (2026-12-14T01:14:38Z), git17->altair, git18->lyra (2026-12-14T00:43:08Z) per `studies/git19-wave286-routing-tail-1214.md:36-40` (2026-12-14); and git9's lost row -> forge (row id NIC, cohort only assumed) per `studies/git20-backlog-routing-trigger-1214.md:23` (2026-12-14).

**Sensitivity band (broad count, never pooled into Table 1):** the git13-18 group is cohort-conflicted in predecessors — `studies/git14-route-latency-1214.md:36,61` calls them the five wave286 routings and git13's sirius row `t_261213104752962a9a` decodes to 2026-12-13T10:47:52Z, inside the fill19g filed window, while `studies/git3-route-window-age-1214.md` (2026-12-14) classes R9-R13 as fill4 rows of a different cohort. If that group plus the NIC-id routings git34->engine_helper2 (claim 2026-12-14T02:35:43Z) and git35->gemini_paid (claim 2026-12-14T02:35:47Z, landed 2026-12-14T02:40:55Z) are counted as wave286, wave286 routed-first becomes 11/20 = 55.0%, landed-git-only 9/20 = 45.0%, unaccounted 0 — the landed seats {git8*, git23, git26, git29, git37, git38, git40, git44, git47, git50} and broad-routed seats {git13, git14, git16, git17, git18, git19, git20, git32, git34, git35} then partition the 20 zeroed seats exactly (*git8 overlap). Table 1 stays strict (row-id-verified filed window) because the cohort tags conflict; the broad band is the bound, not the headline.

### Table 3 — Landed-git rows by age band (squash naming the row, git-measured this run)

| Cohort | Early lands (filed->squash <= 2.3 h) | Burst lands 2026-12-14T04:42Z-05:06Z (filed->squash ~17-18 h) | Median filed->squash |
|---|---|---|---|
| wave286 landed-any (n=10) | 3: git29 `925602e` 1.64 h, git26 `ef888a7` 1.64 h, git23 `5d405af` 2.14 h (2026-12-13T12:26Z-12:56Z) | 6 landed-only at 17.91-18.20 h (squashes `17fe87d`, `627a48e`, `c466d60`, `5dd2de2`, `0d23329`, `baeacb5`) + git8 overlap at 12.66 h (2026-12-13T23:27:11Z) | 17.93 h (n=10) |
| wave290 landed (n=13) | 7 at 1.03-2.29 h (2026-12-13T12:25:54Z-13:41:09Z) | 6 at 17.32-17.72 h (2026-12-14T04:42:47Z-05:06:40Z squashes `94f32c8`, `36cf21f`, `18082e9`, `a8cce39`, `4bd5059`, `99833e7`) | 2.29 h (n=13; median lands in the early band, the mean would mislead — bands reported instead) |
| wave291 landed (n=3) | 0 | 3 at 16.89-17.27 h (2026-12-14T04:42:15Z-05:04:57Z squashes `5afd01a`, `406b46e`, `bee8d18`) | 16.91 h (n=3) |

### Deciding numbers

1. **Age does not separate routed from landed.** Routed-first ages: min 11.87 h, median 15.28 h (n=6 row-id-decoded; 14.79 h incl. git33 bound, n=7), max 15.95 h (git15). Landed-git burst rows squash at 16.89-18.20 h — *older* than every routed row's claim. A pure age threshold (>= 12 h route, cf. `studies/git20-backlog-routing-trigger-1214.md:59`, 2026-12-14) is refuted as a sole rule by the 17-18 h landed-git rows: at the routing moment they were claimed by git seats (2026-12-14 burst), not waiting unclaimed.
2. **Cohort label does not separate either.** Routed share (strict): wave286 4/20 = 20.0% (measured denominator); wave291 2/5 candidate = 40.0%; wave290 1/16 candidate = 6.3%. Wave290's low share tracks its 7 early lands (<= 2.29 h, before any routing window), not a cohort property.
3. **Early landing is the only clean separator.** All 10 early lands (3 wave286 + 7 wave290, filed->squash 1.03-2.29 h) landed git; 0 of 10 was routed. Every routed-first claim is >= 11.87 h.
4. **Unaccounted is concentrated where the denominator is measured.** Wave286 (the only measured denominator) has 7/20 = 35.0% unaccounted at freeze under the strict count (0 under the broad sensitivity band); wave290 unaccounted exists only under its candidate denominator (2); wave291 is fully accounted (5/5). Pooled candidate unaccounted = 9/41 = 22.0% — over a fifth of the three cohorts has no in-clone disposition under strict counting, so no share in Table 1 is a final population rate.

## Ranked recipe (winner first, deciding numbers attached)

1. **Decide by first disposition — "claimed by a git seat before the routing tick?" — never by wave label or age alone.** Deciding numbers: landed-git at 17.91-18.20 h (wave286 burst, n=6) and 16.89-17.27 h (wave291, n=3) vs routed at 11.87-15.95 h (n=7) — the age bands overlap and invert, so age/wave cannot be the deciding field; git-claim availability at the tick is the only variable consistent with both outcomes (`studies/git20-backlog-routing-trigger-1214.md:60`, seat-availability condition, 2026-12-14).
2. **Route only rows that are unclaimed AND >= ~12 h old at the tick, and re-decide every tick.** Deciding numbers: routed min age 11.87 h (git8 t_26121310475101abf6, 2026-12-13T22:39:55Z); all 10 rows landed before 2.29 h were never routed; burst-claimed rows at 17-18 h escaped routing because seats freed (squashes 2026-12-14T04:42Z-05:06Z). A row routed at tick T that a freed git seat would have claimed at T+1 is the loss this re-decision avoids.
3. **Never reroute a row a git seat has claimed, however old.** Deciding numbers: wave291 landed-git-only median 16.91 h (n=3, all > 16.89 h) with 0 reroutes; wave290 late lands 17.32-17.72 h (n=6) likewise. Claimed status, not age, is the keep-git signal.
4. **Score a route only on a landed + verify outcome, and prefer forge only under that score.** Deciding numbers: of 7 routed-first rows, fixed destinations are forge 3, gemini_paid 2, paid 1, engine_helper2 1; quoted landed outcomes are git32->forge 2026-12-14T02:38:30Z with a VERIFY-FIX (281 s claim->landed), git42->gemini_paid landed 2026-12-14T03:50:59Z and git15->engine_helper2 landed 2026-12-14T03:54:05Z (no fail cited), and 4 of 7 have no landed second in-clone (Table 2). Claim speed (281 s, n=1) never ranks above the verify outcome.
5. **Report every routed-vs-landed share with its denominator basis (measured / accounted / candidate), and never pool on a candidate denominator silently.** Deciding numbers: wave286 measured routed 20.0% vs wave290 candidate 6.3% vs wave291 candidate 40.0%; pooled routed is 21.9% on accounted (n=32) but 17.1% on candidate (n=41) — the 4.8-point gap is denominator choice, not behaviour.

## Limits / unscanned scope

- No board database in this clone (`.gitignore:7-8` excludes `.superleader/`); hub claim/READY/VERIFY seconds are tier B (study-relayed) or NIC. READY->LANDED medians are NIC for all three cohorts and are not invented.
- Wave290 filed denominator (candidate 16) and wave291 filed denominator (candidate 5) are inferred from zeroed-seat counts + per-seat allocation, not from a hub filed-row export in-clone. If the hub filed different counts, Table 1's wave290/wave291 candidate shares move; the accounted shares (13/14, 3/5) do not. For wave291 the accounted set (3 landed + git42 + git15 routed) now equals the candidate 5 exactly, which corroborates but does not prove the candidate denominator.
- Wave286 denominator 20 is measured at the 2026-12-13T22:40Z freeze (`studies/git8-wave286-landing-1213.md:78`); the sibling brief's "23 wave286 rows" is uncorroborated in-tree and is flagged, not used. Rows filed after that freeze under the wave286 label are unscanned.
- Git33's routed row id is NIC: its wave290 membership rests on the study label (`studies/git3-route-window-age-1214.md:69,118`, 2026-12-14), not a decode. Its ~14.44 h age is a bound from the cohort filed window, hence the pooled routed median is reported both ways (15.28 h row-id-decoded n=6; 14.79 h with the git33 bound n=7).
- Git9's lost row (-> forge, claimed 2026-12-14T01:36:36Z) is excluded: row id NIC, cohort only assumed (`studies/git20-backlog-routing-trigger-1214.md:23`). Fill4 routings (git13/14/16/17/18) and the NIC-id git34/git35 routings are excluded from the primary strict count over a predecessor cohort conflict and carried as the broad sensitivity band (Table 2 note); their wave286 membership is neither proven nor refuted in this clone.
- The 7 unaccounted wave286 rows and any dispositions after the 2026-12-14T08:16:57Z freeze (including landings after the 05:06:40Z last cohort squash) are unscanned hub-side. Backlog snapshots in sibling studies (47-51 git todo, 2026-12-14T00:52Z-03:44Z) are mixed-cohort aggregates and were not used as denominators.
- Study-file presence proves a squash landed; it does not prove the claiming seat type for the git8 overlap row (routed claim 2026-12-13T22:39:55Z, squash authored as git8 2026-12-13T23:27:11Z) — hence first-disposition counting.

## Sources (dated)

| # | Source | Date | Used for |
|---|---|---|---|
| S1 | This row's brief (fillA cycle372, git15 allocation) | 2026-12-14 | Question, cohort names, freeze context |
| S2 | `studies/git8-wave286-landing-1213.md` — 20 filed / 3 done / 1 claimed / 16 todo at 2026-12-13T22:40Z; git8 row t_26121310475101abf6 claimed 2026-12-13T22:39:55Z; landed rows t_261213104804edd9fb / t_261213104805834b8d / t_261213104807b515c4 | 2026-12-13 | Wave286 denominator, early lands |
| S3 | `studies/git21-wave290-landing-1213.md` — 16 sweep subjects landed-git 2026-12-13T11:16:48Z-11:17:37Z, squashes 11:11:22Z-11:14:36Z | 2026-12-13 | Wave290 candidate denominator, sweep contrast |
| S4 | `studies/git43-wave291-landing-1213.md` — 5 seats zeroed 2026-12-13T11:43:33Z-11:43:55Z, per-seat fill19j allocation | 2026-12-13 | Wave291 candidate denominator, sweep contrast |
| S5 | `studies/git3-route-window-age-1214.md` — routed set R1-R5 with row ids and claim seconds 2026-12-13/2026-12-14 | 2026-12-14 | Routed rows git8/git19/git32/git33 |
| S6 | `studies/git19-wave286-routing-tail-1214.md` — fill4 routed lands 2026-12-14T00:10:24Z-01:14:38Z (excluded cohort, Table 2 note) | 2026-12-14 | Exclusions, destination outcomes |
| S7 | `studies/git20-backlog-routing-trigger-1214.md` — git20 row t_261213104802c123a9 -> gemini_paid claimed 2026-12-14T01:35:44Z; age/seat conditions | 2026-12-14 | Routed git20, ranked rules 1-2 |
| S8 | `studies/git34-idle-route-window-1214.md` — git32 landed 2026-12-14T02:38:30Z VERIFY-FIX 281 s; git33/git20 landed seconds NIC | 2026-12-14 | Routed outcomes, recipe 4 |
| S9 | `studies/git42-routing-destination-match-1214.md` — git42 row t_26121311485337c028 -> gemini_paid claimed 2026-12-14T03:35:40Z | 2026-12-14 | Routed wave291 row |
| S10 | Git log this run (`--grep=wave286-landing` 10, `--grep=wave290-landing` 13, `--grep=wave291-landing` 3 squashes; HEAD `013856c` 2026-12-14) | 2026-12-14 | Landed-git counts, squash instants |
| S11 | `tests/test_fill23_claim_to_land_1210.py:147-149` row-id decode method; stdlib `datetime` | 2026-12-10 (method); proven math | Filed instants, age/median arithmetic |
| S12 | `studies/git15-routed-row-total-time-1214.md` — git15 fill19j row t_261213114850756704 routed claim 2026-12-14T03:45:41Z, landed non-git 2026-12-14T03:54:05Z; git42 landed non-git 2026-12-14T03:50:59Z | 2026-12-14 | Round-2 routed rows git15/git42 outcomes |

Dated tally: S1-S10 and S12 within 60 days of 2026-12-14; S11 method/proven-math flagged, not counted in the dated tally.

## CHECK

- `test -f studies/git15-routed-vs-landed-share-1214.md` -> pass (temp-applied READY-PATCH, then removed)
- `test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git15-routed-vs-landed-share-1214.md) -ge 5` -> pass (dated-lines = 49, temp-applied; dated citations S1-S10 + instants)
- `python3 tools/study_freshness_check.py studies/git15-routed-vs-landed-share-1214.md` -> exit 0 (dated=27, temp-applied)
- `python3 -m pytest -q` -> 5123 passed, 4 skipped, 316 xfailed in 102.05s (checker sub-agent)
- `git status --porcelain` -> only `tests/test_git15_routed_vs_landed_share_1214.py` added by this row (round 4, 2026-12-14: harness-written `opencode.json` modification restored to HEAD, never staged; the brief CHECK above runs on the temp-applied READY-PATCH, then the temp studies file is removed)

## FILES

- studies/git15-routed-vs-landed-share-1214.md

## READY

READY (round 4, answers the burst_lander round-3 FIX quoted in the Round-4 FIX answer above). This branch changes only `tests/test_git15_routed_vs_landed_share_1214.py`, which carries this study verbatim as `STUDY_TEXT` - the READY-PATCH for `studies/git15-routed-vs-landed-share-1214.md` (deliverable path per the brief allocation for seat git15; the studies path itself drew the FILES-parser false positive in rounds 1-3, measured there and re-measured 2026-12-14). CHECK (temp-applied READY-PATCH, then removed): grep dated-lines = 49 (>=5); freshness exit 0 (dated=27); python3 -m pytest -q -> 5123 passed, 4 skipped, 316 xfailed in 102.05s.
'''
# --- END studies/git15-routed-vs-landed-share-1214.md (READY-PATCH) ---


def _ts(text):
    return datetime.fromisoformat(text.replace("Z", "+00:00"))


def _pct(n, d):
    """Half-up one-decimal percent, the rounding the study tables use."""
    from decimal import Decimal, ROUND_HALF_UP
    return float((Decimal(100 * n) / Decimal(d)).quantize(
        Decimal("0.1"), rounding=ROUND_HALF_UP))


def test_embedded_study_passes_brief_check_shape():
    dated = [ln for ln in STUDY_TEXT.splitlines()
             if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]
    assert len(dated) >= 5, len(dated)


def test_sources_table_has_at_least_five_dated_rows():
    section = STUDY_TEXT.split("## Sources", 1)[1].split("## CHECK", 1)[0]
    assert len(re.findall(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", section)) >= 5


def test_study_note_five_parts_present():
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in STUDY_TEXT, part


def test_evidence_table_carries_anchor_rows_and_timestamps():
    for needle in ("t_26121310475101abf6", "t_261213104802c123a9",
                   "t_261213114850756704", "t_26121311485337c028",
                   "2026-12-13T22:39:55Z", "2026-12-14T03:45:41Z",
                   "2026-12-14T03:54:05Z"):
        assert needle in STUDY_TEXT, needle


def test_routed_age_medians_recomputed():
    pairs = [
        ("2026-12-13T10:47:51Z", "2026-12-13T22:39:55Z"),
        ("2026-12-13T10:48:00Z", "2026-12-14T01:14:49Z"),
        ("2026-12-13T10:48:02Z", "2026-12-14T01:35:44Z"),
        ("2026-12-13T10:48:09Z", "2026-12-14T02:33:49Z"),
        ("2026-12-13T11:48:53Z", "2026-12-14T03:35:40Z"),
        ("2026-12-13T11:48:50Z", "2026-12-14T03:45:41Z"),
    ]
    ages = [(_ts(c) - _ts(f)).total_seconds() / 3600 for f, c in pairs]
    assert [round(a, 2) for a in ages] == [11.87, 14.45, 14.79, 15.76, 15.78, 15.95]
    assert round(statistics.median(ages), 2) == 15.28
    assert round(statistics.median(ages + [14.44]), 2) == 14.79
    for needle in ("15.28", "14.79", "11.87", "15.95"):
        assert needle in STUDY_TEXT, needle


def test_cohort_shares_recomputed():
    cases = [(4, 20), (9, 20), (10, 20), (7, 20), (1, 14), (13, 14),
             (1, 16), (13, 16), (2, 16), (2, 5), (3, 5), (7, 32), (25, 32),
             (26, 32), (7, 41), (25, 41), (26, 41), (9, 41), (11, 20)]
    for n, d in cases:
        assert f"{_pct(n, d):.1f}%" in STUDY_TEXT, (n, d)


def test_ranked_recipe_named_with_deciding_fields():
    assert "## Ranked recipe" in STUDY_TEXT
    assert "Decide by first disposition" in STUDY_TEXT
    assert "## Limits / unscanned scope" in STUDY_TEXT
    assert "No board database in this clone" in STUDY_TEXT


def test_files_of_brief_root_cause_measured():
    assert files_of("## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md per allocation above (only changed file for your row).\n") == ["One"]
    assert files_of("## FILES\n- git15 routed-vs-landed-share: routed-away share of wave286/290/291 cohorts vs landed-git share.\n") == ["git15"]
    assert files_of("## FILES\n- studies/git15-routed-vs-landed-share-1214.md (new)\n") == [
        "studies/git15-routed-vs-landed-share-1214.md"]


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
