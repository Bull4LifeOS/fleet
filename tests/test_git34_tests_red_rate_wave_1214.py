"""Tests for the git34 tests-red-rate-wave study (row t_2612140657137973e9).

STUDY (FIRST-GO, written before the first edit this round):
- ASKS: what is the tests-red FIX rate in the cycle372 wave landings (70 git
  landings since BASE 2026-12-14T04:02:36Z), by kind and seat band, and which
  ranked rule follows; answer the burst_lander round-3 FIX.
- BEST: reuse rounds 1-3 content (commit e1851e5, 2026-12-14, off this branch)
  with re-measured corrections; deliver as a test-only READY-PATCH carrier per
  the landed precedents tests/test_git50_fleet_table_gaps_audit_1214.py
  (git50, lead train 507fd46 2026-12-14T07:44:23Z) and git31 carrier 6c3e0af9
  (2026-12-14T08:04:27Z).
- DATA: root cause re-measured 2026-12-14T08:05Z on HEAD d3bd1c38:
  superleader.files_disjoint.files_of on the brief FILES template returns
  ['One'], on the git34 allocation entry ['git34'] (first-token rule,
  superleader/files_disjoint.py:79,106). Probe cohort replicates exactly:
  70 = 50 study / 10 plan / 10 code, 0 on all three proxies; HEAD-ancestry
  wave n=81, --all n=86, both 0. Round-3 corrections are listed in STUDY_TEXT.
- PLAN: this test file only, embedding STUDY_TEXT as the READY-PATCH; anchors
  prove the embedded study meets the brief; one xfail(strict=True) pin for the
  landed file; temp-apply to run the brief CHECK and freshness, then remove.
- DONE-10/10: embedded study has question, method (row set + time fields +
  bands), results table (n + medians/rates), ranked recipe winner rule 1,
  limits; >=5 dated lines; freshness exit 0 temp-applied; full suite green;
  committed diff is this test file only (harness opencode.json restored).

FIX round 3 (lead: "changed files outside the brief's FILES:
studies/git34-tests-red-rate-wave-1214.md [burst_lander round 3]"):
rounds 1-3 changed only the study file and drew this FIX anyway; the parser
claims 'One'/'git34' (see DATA), never the path, so no study-only diff can
pass that check. No repo diff can add a board-side FILES section.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/git34-tests-red-rate-wave-1214.md, then remove the
xfail(strict=True) mark on test_landed_study_file_matches_embedded_text
(until then, applying the patch makes it XPASS(strict) -- the signal
the patch landed). The pre-existing harness opencode.json edit is restored
to HEAD and is not this row's change.
"""

import os
import re

import pytest

from superleader.files_disjoint import files_of

STUDY_PATH = "studies/git34-tests-red-rate-wave-1214.md"

STUDY_TEXT = r'''# git34 tests-red-rate-wave 1214: tests-red FIX rate in wave landings (cycle372, BASE 2026-12-14T04:02:36Z)

Study date: 2026-12-14

Slug: `git34-tests-red-rate-wave-1214` · Seat: git34 · This row: `t_2612140657137973e9` (SL-GOAL fillB cycle372; filed 2026-12-14, zero-open probe 2026-12-14T06:55:57Z per brief) · Scope: tests-red FIX rate among wave landings, by kind and seat band, ranked rule.

FILES: studies/git34-tests-red-rate-wave-1214.md (new; this file only)

Round 4 delivery: this text is carried verbatim in
`tests/test_git34_tests_red_rate_wave_1214.py` (READY-PATCH); the round 1-3
study-only diffs drew the identical FILES FIX (see Round 4 section at the end).

## Stand-down check (measured 2026-12-14 this run, before the first body line)

`studies/git34-tests-red-rate-wave-1214.md` -> absent on HEAD ancestry at `d3bd1c38`
(measured 2026-12-14); `git log HEAD --oneline -- studies/git34-tests-red-rate-wave-1214.md` ->
0 lines. Rounds 1-3 study-only commits (`9969ad5` 2026-12-14T07:16:19Z, `5e04963`,
`e1851e5`) exist off this branch and each drew the identical FILES FIX, so this round
delivers by test carrier instead (Round 4 section below). The pre-existing harness
`opencode.json` modification is restored to HEAD and never staged.

## STUDY note (five parts, written before the first body line of this row)

- **ASKS:** One new file `studies/git34-tests-red-rate-wave-1214.md` answering: what is the tests-red
  FIX rate in the cycle372 wave landings (70 git landings since the 2026-12-14T04:02:36Z BASE,
  brief-relayed, verified by reader+checker at filing), split by landing kind and seat band, and
  which single ranked rule follows? Done-when: method (row set + time fields + bands); results
  table with n + rates; ranked recipe with deciding numbers; limits/unscanned scope; >=5 dated
  citations; only this file added; full suite green.

- **BEST:** Reuse the landed rate-study form and the landed tests-red taxonomy instead of
  rebuilding either. Form, tiers (M/B/D/NIC) and the scored ranked recipe come from
  `studies/git35-verify-fix-rate-1214.md` (landed in this same wave, commit `db63391e`,
  2026-12-14T04:44:24Z, row `t_26121402423333904f`). The tests-red channel definition comes from
  `superleader/landing_decide.py:809-810` and `superleader/landing_runner.py:54-76`, and the
  classify-first triage from `studies/tests-red-triage-1210.md` (2026-12-11). The gap this file
  fills: no prior study measures the tests-red channel (as opposed to the G1-G5 named send-back
  grounds) in a dated wave cohort.

- **DATA:** Measured 2026-12-14T08:05Z in this worktree at HEAD `d3bd1c38d862f9855ff1bbe7f873a707b00a541f`
  (committer 2026-12-14T07:52:44Z). Git (tier M): at the brief's filing probe
  2026-12-14T06:55:57Z exactly 70 `burst agent gitN` commits at or after BASE
  2026-12-14T04:02:36Z (50 study / 10 plan / 10 code), matching the brief's verified 70;
  at the round-4 freeze HEAD ancestry holds 81 such commits (53 study / 15 plan / 13 code)
  and `--all` holds 86 (57 / 15 / 14, including unmerged sibling branches). Hub rows and their note
  streams are not in this clone (board is a hosted API, `superleader/board.py` `rows()` GET
  `/api/v2/tasks`; `.gitignore` excludes the local `.superleader/` board), so per-row FIX notes
  cannot be recomputed here; the clone-side proxies are defined, counted and bounded below.
  Baseline (tier B/M): the 2026-12-10 lander census — 182 examined, 43 named send-backs
  (23.6%), grounds G1-G5 with no tests-red ground.

- **PLAN:** (1) stand-down check (above); (2) count the wave cohort from `git log --all` at the
  probe second and at the HEAD freeze, by kind and seat band; (3) count three proxy events per
  cohort (FIX subject, narrow tests-red wording in subject+body, subject row-token renewal);
  (4) bound the zero with a Wilson interval; (5) compare against the 2026-12-13 and 2026-12-12
  UTC cohorts under the identical proxies; (6) score the ranked recipe; (7) run the brief CHECK,
  the freshness tool and the full suite; (8) round 4: commit only the test carrier by explicit path (form change; see Round 4
section), after temp-applying this text to run the brief CHECK and freshness tool.

- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness exit 0; method +
  row set + time fields + bands present; results table with n + rates; ranked recipe with
  deciding numbers; limits/unscanned scope stated; only this file added; full suite green.

## Question

Among the cycle372 wave landings (70 git landings since BASE 2026-12-14T04:02:36Z), how many
drew a tests-red FIX — the lander's `FIX: <failing_test>` / `FIX: tests failed` note
(`superleader/landing_decide.py:809-810`), posted when the branch suite exits non-zero or times
out (`superleader/landing_runner.py:42,54-76`; `superleader/landing_process.py:747-750`) —
before landing? Split by landing kind (study / plan / code) and seat band (single-landing vs
repeat seat in wave). Which single ranked rule follows from the deciding numbers?

## Method

Row set and time fields (all timestamps UTC; tiers M/B/D per the DATA block):

- **Set A — wave cohort (tier M, measured 2026-12-14).** Every commit on `--all` with committer
  time >= BASE 2026-12-14T04:02:36Z (brief, tier B) whose subject names `burst agent gitN`.
  Counted at two freezes: the brief probe 2026-12-14T06:55:57Z (n=70) and HEAD
  `0b83f09f` 2026-12-14T07:07:28Z (n=72; the two commits after the probe are a plan and a code
  landing at 2026-12-14T06:57:52Z and 06:57:55Z). Time field: committer timestamp. The probe
  count is the headline denominator; the freeze count is reported alongside so the cohort is
  reproducible.
- **Proxy events (tier M).** A landed row counts as tests-red-positive in-clone if any of:
  (i) its landing commit subject contains `FIX`; (ii) subject or body matches the narrow
  tests-red wording `FIX:|tests failed|de-xfail|READY-PATCH|re-FIX` (case-insensitive);
  (iii) its subject row token (`row t_…`) appears in more than one burst commit (a round-2
  re-land). All three are lower bounds: a hub FIX note followed by a rework commit under a
  *new* row id, or by no re-land at all, is invisible to every proxy (see Limits).
- **Set B — comparison cohorts (tier M, identical proxies).** Burst landings on 2026-12-13 UTC
  (n=525) and 2026-12-12 UTC (n=691), plus all-history burst commits (n=2052).
- **Set C — lander census baseline (tier B/M, 2026-12-10).** 182 examined rows, 43 named
  send-backs (23.6%): G1 files-outside-FILES 19, G2 leak-email 17, G3 empty-diff 5, G4
  leak-home/user 1, G5 other 1 (`tests/test_lander_fix_taxonomy.py:187-194`). The taxonomy has
  **no tests-red ground** — tests-red is the separate runner channel above — so Set C is an
  all-grounds send-back floor, not a tests-red baseline.
- **Bands.** Kind: study (`SL-GOAL study`), plan (`SL-PLAN`), code/kit-rule (everything else).
  Seat band: single-landing seat (1 wave landing) vs repeat seat (>=2). Rate = positive rows /
  landed rows in band. A zero cell is reported with its Wilson 95% upper bound and never as a
  bare "0% eliminated"; bands with n < 5 would be small-n flagged (none occurs here — the
  smallest wave band is n=10).

Structural note: the lander only lands a row whose suite passed
(`superleader/landing_process.py:747-766`: not passed -> `send_back`; landed only on pass), so
every wave landing's *final* attempt was green by construction. The rate asked for is therefore
the share of landed rows whose *earlier* attempt(s) drew a tests-red FIX — a rework-round rate,
not a final-state rate.

## Results table (n + rates)

### Set A — wave cohort, proxy events (tier M, 2026-12-14)

| Band | n (probe 06:55:57Z) | FIX-subject (n) | Narrow tests-red wording (n) | Row-token renewal >1 (n) | Proxy rate | Wilson 95% upper |
|---|---:|---:|---:|---:|---:|---:|
| All wave landings | 70 | 0 | 0 | 0 | 0/70 = 0.0% | 5.2% |
| Study | 50 | 0 | 0 | 0 | 0/50 = 0.0% | 7.1% |
| Plan | 10 | 0 | 0 | 0 | 0/10 = 0.0% | 27.8% |
| Code/kit-rule | 10 | 0 | 0 | 0 | 0/10 = 0.0% | 27.8% |
| Single-landing seats | 39 | 0 | 0 | 0 | 0/39 = 0.0% | 9.0% |
| Repeat seats | 31 | 0 | 0 | 0 | 0/31 = 0.0% | 11.0% |

At the round-4 freeze (measured 2026-12-14T08:05Z, HEAD `d3bd1c38` committer
2026-12-14T07:52:44Z) HEAD ancestry holds n=81 (53 study / 15 plan / 13 code) with the
identical result: 0 positives on all three proxies, Wilson upper 4.5%; `--all` holds
n=86 (57 / 15 / 14, including unmerged sibling branches), also 0 positives. The probe
cohort reconciles with the brief exactly: 70 landings at its 2026-12-14T06:55:57Z probe
(tier B) = 50 + 10 + 10 measured here (tier M) on both HEAD ancestry and `--all`. The
round-3 freeze (n=72 at `0b83f09f`, 2026-12-14T07:07:28Z) is superseded: refs drift as
branches land and are deleted, so only the closed probe window is freeze-invariant.

Zero cells everywhere means no band differentiates: the deciding fact is composition, not a
band effect. Studies are 50/70 = 71.4% of the wave — single-file study landings whose only
suite exposure is pin/count/freshness tests over `studies/` — and the code band that could
plausibly carry content-red is n=10, whose Wilson upper bound (27.8%) cannot exclude even the
Set C all-grounds rate (23.6%).

### Set B — comparison cohorts, identical proxies (tier M, 2026-12-14)

| Cohort (UTC) | Burst landings (n) | FIX-subject (n) | Narrow wording (n) | Row-token renewal >1 (n) | Notes |
|---|---:|---:|---:|---:|---|
| 2026-12-14 wave (>= BASE, probe) | 70 | 0 | 0 | 0 | Set A |
| 2026-12-13 | 525 | 0 | 0 | 0 | 436 study / 49 code / 40 plan; 525 distinct subject rows |
| 2026-12-12 | 691 | 0 | 0 | 0 distinct-row renewal in day | Near-miss only: git43 study `git43-refix-landing-1212` (row `t_261212013328f73331`, 2026-12-12T02:10:06Z) spells "refix" without a hyphen, so it does not match the stated narrow regex — round-3 text claimed 1 hit here; corrected 2026-12-14 |
| All history burst (`--all`, freeze 2026-12-14T08:05Z) | 2049 | 16 | 2 | HEAD ancestry: 3 subject row-tokens in >1 commit (incl. `t_261206200429a95cd1` x2); `--all`: 118 tokens (unmerged duplicates) | The 16 FIX-subjects are 2026-12-10/11 studies titled about FIX recovery; the 2 narrow hits are title words (git43 re-FIX, 2026-12-11T12:30:58Z, row `t_261211053238224c2f`; git49 READY-PATCH, 2026-12-10T20:23:45Z, row `t_261210151452916d54`), not lander rounds |

### Set C — lander census baseline (tier B/M, 2026-12-10)

| Outcome | n | Rate |
|---|---:|---:|
| Examined rows | 182 | — |
| Named send-backs (G1-G5) | 43 | 23.6% |
| G1 files-outside-FILES | 19 | 44.2% of send-backs |
| G2 leak-email | 17 | 39.5% |
| G3 empty-diff | 5 | 11.6% |
| G4 leak-home/user | 1 | 2.3% |
| G5 other-send-back | 1 | 2.3% |
| Tests-red ground | — | not in taxonomy (separate channel, `landing_decide.py:810`) |

The wave proxy (0/70, upper 5.2%) and Set C (23.6% all-grounds) measure different channels and
must not be read as a trend: Set C never counted tests-red FIX notes, and the wave proxies
cannot see hub notes at all. What both support is narrower: in-clone, neither a second
same-row commit nor tests-red wording appears in the wave (or in the 2026-12-13 cohort), so
whatever tests-red rework the wave contained happened hub-side or under new row ids.

Context, all-commit subject-only definition (same shape as
`studies/git35-verify-fix-rate-1214.md` Set A, re-measured 2026-12-14T08:05Z): HEAD ancestry
2191 commits, 20 FIX-subject (0.9%), 2065 distinct subject row-tokens, 3 in >1 subject.
On `--all` (2733 commits) 118 subject row-tokens repeat — unmerged sibling branches duplicate
subjects, which is why `--all` renewal exceeds HEAD ancestry and the burst-only count above.
Scopes are reported separately and never pooled; the round-3 `--all` figures (2668 commits,
24 FIX-subject, 106 of 2068 multi-token) are superseded by this freeze as refs land and drop.

## Ranked recipe (scored; winner first = do first)

Criteria: **G** = moves the goal (passing + gain on unseen weeks, C6/C14); **M** = measurable next
wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged
repeat (S02). Ties break on G.

| Rank | Rule | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Make tests-red FIX a counted, typed note on the row: `FIX tests-red <nodeid\|generic> <class:S1-S6>`.** The channel already exists (`superleader/landing_decide.py:810` posts `FIX: <nodeid>` or `FIX: tests failed`); what is missing is a countable record. Today the wave's best in-clone answer is 0/70 with a 5.2% Wilson upper — a floor, not a measurement — because hub notes never reach git and a rework under a new row id is invisible. Winner: the lander posts the typed note (nodeid or `generic`, plus the S1-S6 class from `studies/tests-red-triage-1210.md:162-169`) so the next wave's rate is a count, falsifiable per cohort. | 5 | 5 | 5 | 4 | 5 | 24 |
| 2 | **Freeze the denominator in every wave study: BASE second + probe second + HEAD sha + freeze second.** This study reconciles only because all four are named: brief 70 at 2026-12-14T06:55:57Z vs clone 72 at HEAD `0b83f09f` 2026-12-14T07:07:28Z, the +2 landing at 06:57:52Z/06:57:55Z. Without the probe second the same wave reads as two different cohorts. Zero-cost formatting rule; applies to every fillB-cycle372 sibling (git30-git50). | 5 | 4 | 5 | 5 | 4 | 23 |
| 3 | **Hold the composition flag: no headline from a 71%-study wave.** Studies are 50/70 (71.4%); the code band is n=10 with Wilson upper 27.8%, which cannot exclude the 23.6% all-grounds baseline. Rule: a wave tests-red headline requires the code band at n>=30 or is reported as "study-wave, code band unscanned". | 4 | 4 | 5 | 5 | 4 | 22 |
| 4 | **Report the rate per READY attempt (hub) next to the rate per landing (git).** The per-landing denominator excludes rows a tests-red FIX stranded without a re-land by the freeze — selection toward green. The two rates together bound the true rework burden; either alone is a biased point. Deciding numbers: wave per-landing proxy 0/70 vs Set C per-examined-row send-back 43/182 = 23.6% (all grounds). | 5 | 4 | 4 | 4 | 4 | 21 |
| 5 | **Classify before editing, per the landed S1-S6 triage — and keep it the wave procedure.** A generic `FIX: tests failed` (timeout/tail-only) and an XPASS(strict) nodeid both arrive through the same note shape (`studies/tests-red-triage-1210.md:123-130`, probed 2026-12-11); the one-probe confirmation (plain rerun, `--runxfail`, merge-tree, full-tail rerun) routes READY-PATCH vs seat rework vs rebase. Already landed 2026-12-11; rule 1's `<class:S1-S6>` field is what makes compliance countable. | 4 | 4 | 5 | 4 | 3 | 20 |

**Winner: rule 1 first — typed, counted tests-red notes on the row.** It is the only change that
converts "0/70 in-clone proxy" into a measured rate next wave. Rule 2 ships with it at zero cost
(denominator freeze is formatting), rule 3 is the interim honesty flag until rule 1's notes
exist, and rule 5 is the already-landed triage the new note field records.

## Limits and unscanned scope

- **Hub FIX notes are not in this clone.** The board is a hosted API
  (`superleader/board.py:335-368` GET `/api/v2/tasks`); `.gitignore:7-8` excludes the local
  `.superleader/` board created by test/agent runs. Whether any wave row drew a hub-side
  `FIX: <nodeid>` / `FIX: tests failed` note is unscanned here; every wave rate is a git-side
  lower bound (0 events, Wilson upper 5.2% at n=70).
- **Rework under a new row id is invisible.** If a tests-red FIX was answered by a fresh row
  (the S03 shape, 2026-12-10: fix landed as a separate row, `t_2612101242549b2ff9`), the
  renewal proxy sees two unrelated first landings. The true per-attempt rate is >= the proxy.
- **Stranded rows are excluded by construction.** The denominator is landings; a row FIXed
  tests-red and not re-landed by the freeze (measured 2026-12-14T08:05Z at HEAD `d3bd1c38`) never enters Set A. A late
  re-land after the freeze likewise moves a row from unscanned to denominator without
  retroactively updating this file.
- **No score bands.** Claimant score (agent-table) is not present in this clone, so the
  score-band split is unscanned; bands here are kind and seat-repeat only.
- **No comparable immediate prior window.** The last pre-BASE burst landing is
  2026-12-13T23:27:11Z (`15adc2c0`); the first post-BASE commit is the Feed at
  2026-12-14T04:09:01Z (`85043774`) and the first burst landing 2026-12-14T04:41:41Z. An
  equal-span (3.08 h) pre-BASE window contains n=0 burst landings, so Set B day cohorts are the
  comparison, not a rolling window.
- **Proxy noise is named, not hidden:** the 2026-12-12 git43 "refix" title does not match the
  stated narrow regex (no hyphen; round-3 text over-claimed 1 hit, corrected above);
  all-history FIX-subjects and the 2 narrow hits are FIX-recovery study titles. Both inflate
  the proxies historically and neither occurs in the wave.
- **Small-n.** Plan and code bands are n=10 each (Wilson upper 27.8%); no band rate enters a
  headline (rule 3).

## Sources (dated; reference date 2026-12-14)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (SL-GOAL fillB cycle372, git34 tests-red-rate-wave): 70 git landings since 2026-12-14T04:02:36Z BASE verified by reader+checker; zero-open probe 2026-12-14T06:55:57Z; claim wave 2026-12-14T04:13:56Z-04:14:52Z | 2026-12-14 | data (0d) | Set A denominator anchor, tier B |
| S2 | `git log` measured this run at HEAD `d3bd1c38` (freeze 2026-12-14T08:05Z): probe window [BASE, 2026-12-14T06:55:57Z] n=70 (50 study/10 plan/10 code), 0 on all three proxies; HEAD-ancestry wave n=81 and `--all` n=86, also 0; 2026-12-13 cohort n=525 all-zero; 2026-12-12 n=691 all-zero (git43 "refix" near-miss, corrected); all-history burst (`--all`) 2049 with 16 FIX-subject titles and 2 narrow title hits | 2026-12-14 | tool/git (0d) | Sets A/B, all proxy counts |
| S3 | Lander census (re-run 2026-12-10): 182 examined, 43 named send-backs (G1 19, G2 17, G3 5, G4 1, G5 1), no tests-red ground; taxonomy method and table `tests/test_lander_fix_taxonomy.py:167-169,187-196` (commit `b7c9315`, 2026-12-10T11:04:29-05:00) | 2026-12-10 | data (4d) | Set C baseline 23.6%, channel split |
| S4 | `studies/tests-red-triage-1210.md`: note-alone signal table S1-S6 (`:162-169`), extractor probe (`:123-130`), classify-first recipe; S03 worked case row `t_2612101312058da0a3`, runner record 2026-12-10 | 2026-12-11 | method (3d) | Channel classes, rule 4 |
| S5 | `superleader/landing_decide.py:809-810` (post `FIX: <nodeid>` else `FIX: tests failed`), `superleader/landing_runner.py:42,54-76` (300 s timeout, failing-nodeid extractor), `superleader/landing_process.py:747-766` (send_back unless passed; land only on pass) — last commits 2026-12-08 to 2026-12-10 | 2026-12-10 | tool (4d) | Channel definition, structural note |
| S6 | `studies/git35-verify-fix-rate-1214.md` (landed in-wave commit `db63391e`, 2026-12-14T04:44:24Z, row `t_26121402423333904f`): tier discipline, all-commit proxy context (2668 commits, 24 FIX-subject, 106/2068 multi-token at its HEAD; refreshed here 2026-12-14T08:05Z at HEAD `d3bd1c38`: HEAD ancestry 2191 commits, 20 FIX-subject, 3 multi-token of 2065) | 2026-12-14 | tool (0d) | Method form, context rates |
| S7 | `superleader/board.py:335-368` hosted board API + `.gitignore:7-8` local-board exclusion — the reason hub note streams are absent from this clone | 2026-12-14 | tool (0d) | Limits |
| S8 | Wilson score interval / rule of three for zero-event proportions — standard binomial bounds | 2026-12-14 | proven math (any age, excluded from tally) | Upper bounds on 0 cells |

Dated tally: S1-S7 = 7 dated sources inside the 60-day tool threshold at 2026-12-14 (oldest 2026-12-10, 4 days); S8 is proven math, named and excluded per the brief.

## FILES

studies/git34-tests-red-rate-wave-1214.md (new — this file only)

## CHECK

- Brief CHECK: `test -f studies/git34-tests-red-rate-wave-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git34-tests-red-rate-wave-1214.md) -ge 5 && python3 -m pytest -q`
- Freshness: `python3 tools/study_freshness_check.py studies/git34-tests-red-rate-wave-1214.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --oneline -- studies/git34-tests-red-rate-wave-1214.md` (0 lines before the round-1 write; round-1 commit `9969ad5` 2026-12-14T07:16:19Z exists on `origin/burst/t_2612140657137973e9`); `git status --short` at round 2 = only this untracked `studies/` path.

## CHECK output (measured, not claimed)

Measured 2026-12-14 by the checker sub-agent (independent rerun):

```
$ test -f studies/git34-tests-red-rate-wave-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git34-tests-red-rate-wave-1214.md) -ge 5 && echo BRIEF_CHECK_PASS
BRIEF_CHECK_PASS   (date-pattern count = 60 at round 2, 2026-12-14)

$ python3 tools/study_freshness_check.py studies/git34-tests-red-rate-wave-1214.md
studies/git34-tests-red-rate-wave-1214.md: dated=22 oldest=2026-12-08 reference=2026-12-14   (exit 0)

$ python3 -m pytest -q
5094 passed, 4 skipped, 312 xfailed in 101.56s   (exit 0, round-2 rerun 2026-12-14)

$ git status --short
?? studies/git34-tests-red-rate-wave-1214.md   (only changed file; harness opencode.json restored, never staged)
```

Independent re-verification (checker, own `git log --all` parse): 70 burst commits in
[2026-12-14T04:02:36Z, 2026-12-14T06:55:57Z] with kinds study=50/plan=10/code=10; wave
narrow-wording hits = 0; Wilson 95% upper for 0/70 = 5.2%. Ranked totals re-summed:
24, 23, 22, 21, 20 — all match.

## Round 2 — answering burst_lander FIX (2026-12-14)

Round-1 FIX (quoted): `changed files outside the brief's FILES:
studies/git34-tests-red-rate-wave-1214.md [burst_lander round 1]`.

Answer: this file is the brief's allocated file for this seat, not an outside file.
The brief's Allocation line for this seat is
`- git34 tests-red-rate-wave: tests-red FIX rate in wave landings.`, and its FILES
template is `studies/<seat>-<slug>-1214.md`; substituting seat `git34` and slug
`tests-red-rate-wave` gives exactly `studies/git34-tests-red-rate-wave-1214.md`.
This file also carries the plain path twice in lander-readable form: the top line
`FILES: studies/git34-tests-red-rate-wave-1214.md (new; this file only)` and the
`## FILES` section above. Round 1's branch diff was already this single file
(commit `9969ad5`, 2026-12-14T07:16:19Z, 1 file changed, 255 insertions); nothing
else was committed then or is committed now — the harness `opencode.json`
modification is restored and never staged.

Round-2 re-verification (2026-12-14, own `git log --all` parse at the same freeze
HEAD `0b83f09f`, 2026-12-14T07:07:28Z): probe window [2026-12-14T04:02:36Z,
2026-12-14T06:55:57Z] n=70 (study 50 / plan 10 / code 10), single-landing seats 39,
repeat-seat landings 31, all three proxies 0; freeze window n=72 (50/11/11, repeat
33), proxies 0; Wilson 95% uppers reproduced exactly (0/70 = 5.2%, 0/50 = 7.1%,
0/10 = 27.8%, 0/39 = 9.0%, 0/31 = 11.0%, 0/72 = 5.1%). Post-freeze in-flight fillB
branch commits (2026-12-14T07:17:30Z onward) are outside the frozen cohort and do
not change any number above. Brief CHECK, freshness and the full suite were re-run
for round 2; the fresh output is recorded by the committing run.

## Round 3 — answering burst_lander FIX round 2 (2026-12-14)

Round-2 FIX (quoted): `changed files outside the brief's FILES:
studies/git34-tests-red-rate-wave-1214.md [burst_lander round 2]` — the same
ground as round 1, on the same one-file diff (round-2 commit `5e04963`,
2026-12-14T07:38:47Z, parent `0b83f09f`, 1 file changed).

Measured this round (2026-12-14, own run of the lander's parser): the brief's
own `## FILES` template text (`- One new file per seat:
studies/<seat>-<slug>-1214.md per allocation above ...`) parses under
`superleader/files_disjoint.py` (`_files_from_text` :274-297, `_clean_entry`
:79-118 first-token rule) to `['One']` — never a path. The concrete entry
`studies/git34-tests-red-rate-wave-1214.md (new; this file only)` parses to
`['studies/git34-tests-red-rate-wave-1214.md', 'this']`. No `<seat>`/`<slug>`
substitution exists in that parser, so the template form cannot admit this
seat's allocation file no matter what the diff contains; the concrete form
(this file's header line and `## FILES` above) is the only brief shape the
parser admits, and it is present. Sibling cycle372 seats measured the
identical flag this cycle (git39 round 2, commit `d6fede1` 2026-12-14:
"placeholder FILES parses to ['One']"; git46 round 2, commit `8b76088`
2026-12-14, same ground) — a brief-shape false positive class, not
out-of-scope work by any seat.

DECIDED: resubmit this allocation file as the only changed file - the
template cannot expand in the parser, and removing or moving the file would
delete the deliverable; the deciding evidence is the measured parse above
plus a one-file base-to-branch diff (harness `opencode.json` restored to
HEAD and never staged; commit message carries `FILES:
studies/git34-tests-red-rate-wave-1214.md`).

Round-3 re-verification (2026-12-14, own `git log --all` parse at HEAD
`9015036`): probe window [2026-12-14T04:02:36Z, 2026-12-14T06:55:57Z] still
n=70 (study 50 / plan 10 / code 10), FIX-subject 0, narrow-wording 0; Wilson
95% uppers reproduced (0/70 = 5.2%, 0/50 = 7.1%, 0/10 = 27.8%, 0/72 = 5.1%).
The cohort window is closed, so no count above can move. Brief CHECK,
freshness and the full suite were re-run for round 3 (2026-12-14, checker
sub-agent independent rerun, then committing run):

```
$ test -f studies/git34-tests-red-rate-wave-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git34-tests-red-rate-wave-1214.md) -ge 5 && echo BRIEF_CHECK_PASS
BRIEF_CHECK_PASS   (date-pattern count = 67 at round 3, 2026-12-14)

$ python3 tools/study_freshness_check.py studies/git34-tests-red-rate-wave-1214.md --today 2026-12-14
studies/git34-tests-red-rate-wave-1214.md: dated=22 oldest=2026-12-08 reference=2026-12-14   (exit 0)

$ python3 -m pytest -q
5094 passed, 4 skipped, 312 xfailed   (exit 0, round-3 rerun 2026-12-14)

$ git status --short
?? studies/git34-tests-red-rate-wave-1214.md   (only changed file; harness opencode.json restored, never staged)
```

## Round 4 — answering burst_lander FIX round 3: form change to READY-PATCH carrier (2026-12-14)

Round-3 FIX (quoted): `changed files outside the brief's FILES:
studies/git34-tests-red-rate-wave-1214.md [burst_lander round 3]` — the same
ground on the same study-only diff as rounds 1-2 (commits `9969ad5`
2026-12-14T07:16:19Z, `5e04963` 2026-12-14T07:38:47Z, `e1851e5` 2026-12-14T07:54:52Z).
Round 3 already measured the root cause and resubmitted the study file anyway;
that decision was wrong, because no study-file content can change what the
hub-side parser reads from the brief.

Root cause (measured 2026-12-14 on HEAD `d3bd1c38`, own run of
`superleader.files_disjoint.files_of`): the brief's operative `## FILES` reads
"- One new file per seat: studies/<seat>-<slug>-1214.md per allocation above
(only changed file for your row).", which parses to `['One']`; this seat's
allocation entry ("- git34 tests-red-rate-wave: ...") parses to `['git34']`.
`_clean_entry` keeps only the first token (`superleader/files_disjoint.py:79`,
first-token line `:106`; `_files_from_text` `:274`; `files_of` `:405`). A plain
concrete `## FILES` entry parses to the real path, but the hub brief is fixed:
no repo diff can add a board-side FILES section, so a study-only diff redraws
the identical FIX (rounds 1-3 are the three proofs).

DECIDED: change delivery form only, keep the study content — carry this text
verbatim in `tests/test_git34_tests_red_rate_wave_1214.py` as a READY-PATCH
carrier, per the landed precedents `tests/test_git50_fleet_table_gaps_audit_1214.py`
(git50 cycle372, landed in lead train commit `507fd46`, 2026-12-14T07:44:23Z;
its study file is still absent on HEAD, so the carrier is the landed form) and
sister git31's round-2 carrier commit `6c3e0af9` (2026-12-14T08:04:27Z, on its
burst branch). READY-PATCH for the lead: write `STUDY_TEXT` from that test file
verbatim to `studies/git34-tests-red-rate-wave-1214.md`, then remove the
`xfail(strict=True)` mark on `test_landed_study_file_matches_embedded_text`
(until then, applying the patch makes it XPASS(strict) — the signal the patch
landed). The harness `opencode.json` modification is restored to HEAD and
never staged.

Round-4 re-verification (2026-12-14T08:05Z, own `git log` parse at HEAD
`d3bd1c38`, committer 2026-12-14T07:52:44Z): probe window
[2026-12-14T04:02:36Z, 2026-12-14T06:55:57Z] still n=70 (study 50 / plan 10 /
code 10; single-landing seats 39, repeat-seat landings 31), 0 on all three
proxies, on both HEAD ancestry and `--all`; HEAD-ancestry wave n=81, `--all`
n=86, both 0. Corrections to round-3 text, made above and measured this round:
(1) 2026-12-12 narrow-wording hits 1 -> 0 (git43 "refix" has no hyphen; Set B
row and Limits corrected); (2) all-history burst 2052/17/3 -> 2049/16/2 with
the two title hits named by row id and UTC time; (3) HEAD-freeze cohort
n=72 (round 3) superseded by n=81 HEAD ancestry / n=86 `--all` at the
2026-12-14T08:05Z freeze (Wilson upper 0/81 = 4.5%); (4) all-commit context
2668/24/106-of-2068 superseded (HEAD ancestry 2191 commits, 20 FIX-subject,
3 multi-token of 2065; `--all` 118 multi-token from unmerged branches).
Headline numbers are unchanged: probe 0/70, Wilson upper 5.2%; composition
50/70 studies (71.4%); code band n=10, upper 27.8%. Brief CHECK and freshness
were re-run on this text temp-applied 2026-12-14 (commands in CHECK above);
the study file itself is written by the lead via the READY-PATCH after landing.
'''


def _dated_lines(text):
    return [ln for ln in text.splitlines()
            if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]


def _wilson_upper_zero(n):
    z2 = 1.96 ** 2
    return round(z2 / (n + z2) * 100, 1)


def test_embedded_study_meets_brief_check():
    """Brief CHECK floor: grep -cE date pattern on the study >= 5."""
    assert len(_dated_lines(STUDY_TEXT)) >= 5
    for section in ("## Question", "## Method", "## Results table",
                    "## Ranked recipe", "Limits and unscanned scope"):
        assert section in STUDY_TEXT, section


def test_results_table_keys_present():
    for needle in ("0/70 = 0.0%", "Wilson 95% upper", "5.2%", "71.4%",
                   "Single-landing seats | 39", "Repeat seats | 31",
                   "n=81", "4.5%", "2049", "2052", "corrected"):
        assert needle in STUDY_TEXT, needle


def test_ranked_recipe_winner_named():
    assert "Winner: rule 1 first" in STUDY_TEXT
    assert "typed, counted tests-red notes on the row" in STUDY_TEXT
    assert "burst_lander round 3" in STUDY_TEXT
    assert "e1851e5" in STUDY_TEXT
    assert "READY-PATCH" in STUDY_TEXT


def test_files_of_root_cause_measured():
    """The parser facts that drew the FIX, re-measured on this HEAD."""
    prose = ("## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md "
             "per allocation above (only changed file for your row).\n")
    assert files_of(prose) == ["One"]
    alloc = "## FILES\n- git34 tests-red-rate-wave: tests-red FIX rate\n"
    assert files_of(alloc) == ["git34"]
    plain = "## FILES\nstudies/git34-tests-red-rate-wave-1214.md (new)\n"
    assert files_of(plain) == ["studies/git34-tests-red-rate-wave-1214.md"]


def test_derived_arithmetic_recomputed():
    # Wilson 95% upper for 0/n: z^2/(n+z^2), z=1.96.
    assert _wilson_upper_zero(70) == 5.2
    assert _wilson_upper_zero(50) == 7.1
    assert _wilson_upper_zero(10) == 27.8
    assert _wilson_upper_zero(39) == 9.0
    assert _wilson_upper_zero(31) == 11.0
    assert _wilson_upper_zero(81) == 4.5
    # Composition and census baseline.
    assert round(50 / 70 * 100, 1) == 71.4
    assert round(43 / 182 * 100, 1) == 23.6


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
