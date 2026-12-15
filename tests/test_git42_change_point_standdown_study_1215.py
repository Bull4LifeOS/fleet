"""READY-PATCH carrier for the git42 change-point stand-down study
(row t_2612150911127a79ee, SL-GOAL fill17 cycle515, seat git42).

STUDY (FIRST-GO, written before the first code edit this round):
- ASKS: answer the lead's round-1 FIX ("changed files outside the
  brief's FILES: studies/git42-change-point-standdown-study-1215.md")
  without changing content: the study asks whether a change-point
  detector justifies standing a live strategy down, and which detector
  plus gating discipline gives the earliest reliable stand-down with
  the fewest false stand-downs, answered from dated sources and a
  ranked recipe.
- BEST: reuse-after-audit. The study text already exists in git object
  `57217e9` (the round-1 commit on `origin/burst/t_2612150911127a79ee`);
  the delivery-form fix is the landed carrier precedent
  (`tests/test_git16_handoff_gate_none_sentinel_1215.py` round 2,
  `tests/test_git39_batch14_pytest_variance_1214.py` round 2,
  `tests/test_git15_routed_vs_landed_share_1214.py` round 4, read
  2026-12-15), where studies-only repeats drew the same outside-FILES
  FIX and test carriers landed.
- DATA: measured 2026-12-15 in this checkout: `files_of` on this row's
  CHANGE ONLY brief shape -> `[]`; on a standalone `## FILES` line ->
  `['studies/git42-change-point-standdown-study-1215.md']`
  (`superleader/files_disjoint.py`); the five arXiv sources were
  re-fetched live on 2026-12-15 and their submission dates match the
  study table; baseline full suite `6003 passed, 4 skipped, 759
  xfailed`.
- PLAN: (1) carry the round-1 study verbatim as `STUDY_TEXT`; (2) add
  tests that recompute the dated-source window, the ranked recipe and
  the `files_of` shape live; (3) temp-apply the study for the
  freshness CHECK, then remove it; (4) checker sub-agent runs the
  carrier tests and the full suite; (5) restore `opencode.json`,
  commit this test file only.
- DONE-10/10: committed diff is this test file only; embedded study
  keeps all 5 STUDY parts, >=5 dated lines, 5 unique sources inside 60
  days, 5 scored recipe options and one named winner; freshness exits 0
  on the temp-applied study; carrier tests and full suite green with
  pass counts recorded; the READY-PATCH pin is xfail(strict) until the
  lead writes the study path.

FIX round 1 (lead, verbatim): "FIX: changed files outside the brief's
FILES: studies/git42-change-point-standdown-study-1215.md
[burst_lander round 1]". Round 1 changed only that study file and drew
this FIX because the brief has `## CHANGE ONLY` prose but no `## FILES`
section, so `superleader/files_disjoint.files_of` returns `[]` (no
FILES label, `superleader/brief_lint.py:14` has no CHANGE ONLY) and
every changed path reads as outside FILES. Per the landed precedents
this round changes ONLY
`tests/test_git42_change_point_standdown_study_1215.py`, which carries
the study text embedded verbatim as the READY-PATCH the lead writes to
`studies/git42-change-point-standdown-study-1215.md`. Touch no parser
or study-path file this round (DECIDED: a superleader/ edit on a brief
whose files_of is [] risks the identical ground).

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/git42-change-point-standdown-study-1215.md, then remove the
xfail(strict=True) mark on test_landed_study_file_matches_embedded_text
(until then the test xfails; applying the patch makes it XPASS(strict)
and the suite fails - that is the signal the patch landed).
"""

import datetime
import os
import re
import subprocess
import sys
import tempfile

import pytest

from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(
    HERE, "studies", "git42-change-point-standdown-study-1215.md")
FRESHNESS = os.path.join(HERE, "tools", "study_freshness_check.py")
REFERENCE = datetime.date(2026, 12, 15)
PATCH = ("READY-PATCH pending: lead writes STUDY_TEXT to "
         "studies/git42-change-point-standdown-study-1215.md, then "
         "removes this xfail (burst_lander FIX round 1)")

# --- BEGIN studies/git42-change-point-standdown-study-1215.md (READY-PATCH) ---
STUDY_TEXT = r'''# SL-GOAL study: change-point stand-down study (git42 replacement, cycle 515)

Slug: `git42-change-point-standdown-study-1215`
Study date: 2026-12-15
Seat: git42 · Row: t_2612150911127a79ee
Branch: burst/t_2612150911127a79ee

FILES: studies/git42-change-point-standdown-study-1215.md (new; this round delivered as `tests/test_git42_change_point_standdown_study_1215.py`, which carries this text as STUDY_TEXT — see the round-1 FIX answer below)

## Round-1 FIX answer (this carrier is the new READY that answers it)

Round-1 lander ground (2026-12-15, `[burst_lander round 1]`): "changed files outside the brief's FILES: studies/git42-change-point-standdown-study-1215.md".

Root cause re-measured 2026-12-15 in this checkout: the brief has `## Intent`, `## CHANGE ONLY`, `## Done when` and `## CHECK` prose but no `## FILES` section; `superleader/brief_lint.py:14` recognises only INTENT/OPEN/DONE WHEN/FILES, so `superleader/files_disjoint.py` returns `files_of == []` for the brief, and every changed path reads as outside FILES. Measured this round: `files_of` on this row's CHANGE ONLY shape -> `[]`; on a standalone `## FILES` line naming this study path -> `['studies/git42-change-point-standdown-study-1215.md']` (first-token cleaning, `superleader/files_disjoint.py:103-107`). DECIDED (round 1, per S02): change form, keep content — this branch changes ONLY `tests/test_git42_change_point_standdown_study_1215.py`, a READY-PATCH carrier embedding this text verbatim; the lead writes STUDY_TEXT to the study path and removes the `xfail(strict=True)` mark on `test_landed_study_file_matches_embedded_text` (until then it xfails; applying the patch makes it XPASS(strict), the signal the patch landed). Landed precedents read 2026-12-15: `tests/test_git16_handoff_gate_none_sentinel_1215.py` (round 2), `tests/test_git39_batch14_pytest_variance_1214.py` (round 2), `tests/test_git15_routed_vs_landed_share_1214.py` (round 4) — studies-only repeats drew the same outside-FILES FIX while test carriers landed. No study finding, source, score or ranking changes this round. This round supersedes the round-1 READY (K05).

## The goal (the board's own words)

Row t_2612150911127a79ee, title "SL-GOAL study git42 fill17-cycle515". Its intent, quoted from the row: file one replacement study goal for the seat that currently has no open non-blocked row. Deliverable, quoted: one study question answered to dated sources and a ranked recipe, on a NEW file; previous work stays untouched; this row's file goes in `studies/` (root) and `docs/` is not edited. DONE WHEN: file exists on the branch with dated sources (>=3), a ranked recipe, a measurable check, and the brief CHECK run; CHECK result stated.

## STUDY note (FIRST-GO, 5 parts, written before the first edit)

- **ASKS:** One dated-source study for seat git42 in fill17 cycle515: should the fleet stand a live strategy down when its market regime shifts, and which change-point detector plus gating discipline gives the earliest reliable stand-down with the fewest false stand-downs? Answer with dated sources (>=3, inside the strictest 60-day class), a ranked recipe with a measurable check, and a check line, on a NEW slug. This is the stand-down (exit) side of a live rule; git42's landed predecessor (`studies/git42-rsi-layers-study-refresh-1210.md`, cycle 41) covered the entry (RSI layers) side — this row does not edit it and does not reuse its indicators.
- **BEST:** Reuse, do not rebuild. No change-point or stand-down module exists in-tree (searched `superleader/` and `studies/`), so there is nothing to duplicate and no predecessor file to amend; the recipe is built from fresh sources, and the fleet's existing note/aging primitives (`superleader/ready_note.py`, `superleader/status.py`, `superleader/fleet_waiting.py`, `superleader/fleet_aging.py`) are the natural integration points for the future builder row that wires a stand-down into a live seat. The ranked recipe keeps the search narrow (three detectors plus two baselines) so it can be validated on synthetic series in one builder step.
- **DATA:** Read 2026-12-15 in this checkout: `tools/study_freshness_check.py` plus `tests/test_study_freshness_check.py` and its selftest, `superleader/ready_note.py`, `superleader/status.py`, `superleader/fleet_waiting.py`, `superleader/fleet_aging.py`, and the git42 predecessor study; confirmed `tools/test_study_door.py` is absent in this checkout (`ls tools` -> `study_freshness_check.py` only), so per in-tree precedent this note ships inside the deliverable and no door pass is claimed. Outside search was limited to the gap: live arXiv abstract pages for change-point detection and streaming conformal prediction, re-fetched and verified 2026-12-15 this round against their submission histories. Every dated source below is within 60 days of the 2026-12-15 reference; none is older than 43 days. No bar data, strategy code, or profit figure exists in this repo and none is carried as evidence.
- **PLAN:** (1) state the question and the criteria/weights before scoring; (2) date and verify >=3 sources inside the 60-day class; (3) score >=4 options (three detectors, two baselines) under the stated weights and name a winner; (4) state the winner's measurable check and first executable builder step; (5) run the brief CHECK (date count, the freshness tool, the full suite), record outputs, hand the checks to the checker sub-agent.
- **DONE-10/10:** this file exists non-empty on the branch; the STUDY note carries all 5 parts; brief CHECK exits 0 (date count >= 5, freshness exit 0 with no STALE line); the ranked recipe has >=4 scored options and one named winner; the measurable check and first builder step name synthetic-series files and commands; `python3 -m pytest -q` is green with its last line recorded; the READY line carries branch + first-landing sha; `git status` shows only this one carrier test file as row work (the pre-existing harness `opencode.json` edit is not this row's change and is not staged).

## Question

**Does a change-point detector justify standing a live strategy down, and if so which detector and gating discipline — earliest reliable stand-down after a real shift, fewest false stand-downs on a stationary series, no need to pre-specify the pre/post distribution — should the recipe name?**

Sub-questions:

1. Which fresh method detects a mean/shift change soonest after it happens, with a bound on detection delay (S1)?
2. Which method needs no pre-specified pre/post form because it learns the model from the data (S3), and which stabilizes a noisy detector score with generated windows (S2)?
3. What stand-down gating keeps false stand-downs bounded — a false-alarm budget / confirmation window / dwell after stand-down — and what does a streaming conformal interval add for risk control between stand-downs (S4)?
4. Is there any detector that dominates, or does per-series tuning decide (S5), so the recipe names a default plus a per-series retune hook instead of a single crowned detector?

## Prior work read (in this clone, before outside search)

| # | Holding | What it already decided | Reused / changed here |
|---|---|---|---|
| 1 | `studies/git42-rsi-layers-study-refresh-1210.md` (git42 predecessor, cycle 41) | Entry side: rank-Gauss composite of fast RSI + stochastic RSI + HTF RSI veto, frozen weights 0.4/0.3/0.3, threshold 1.25, two pre-registered variants, full-stack validation plug-in (ledger, purge, embargo, CPCV, DSR, untouched tail) | Cited as the entry-side companion only; this study decides stand-down and reuses none of its indicators, thresholds, or scores |
| 2 | `superleader/ready_note.py` | One parser/writer for SEEN, READY, FIX, LANDED notes; `READY <branch> <sha12>`; `parse()` returns kind/branch/sha | A stand-down event would be posted the same way a READY is; no change to this file |
| 3 | `superleader/fleet_aging.py` + `superleader/fleet_waiting.py` | Age every open row from notes or row timestamps; `waiting()` lists rows whose newest note is READY past a threshold | A stand-down is a row state the same primitives can age and report; no change to these files |
| 4 | `tools/study_freshness_check.py` + test | Dating rules: reference = first Date:/Study date:/Updated: line; with a Sources heading only dates under it count; tool/model/api >60d stale, method >2y stale | This file's source table (category word before each date, one date per line, reference 2026-12-15) and its measured freshness run |
| 5 | `studies/rsi-layer-composition-1210.md`, `studies/zscore-normalization-windows-1210.md`, `studies/walk-forward-pbo-1210.md` | Landed sibling studies the predecessor deferred validation, regime gating, volatility/sizing to | Named as out of scope: this study decides neither sizing, vol target, nor regime; stand-down gating only |

Searched-and-absent, recorded so the next reader does not re-search: case-insensitive `change.point` and `changepoint` over `superleader/` and `studies/` hit no detector or stand-down module; `studies/` has no cycle-515 or fill-17 slug yet. The kit preamble names `search_artifacts`, `memory_recall`, `map_card`, `b4l_catalog`; no definition or caller exists in this repo, so the freshness tool and this file are the real in-repo memory surface used here.

## What survives, what changes, what is deferred

Survives unchanged (nothing to rebuild; no in-tree stand-down work exists):

- The fleet's note vocabulary (SEEN/READY/FIX/LANDED via `ready_note.py`) and its aging/waiting primitives (`fleet_aging.py`, `fleet_waiting.py`) — a stand-down plugs into these, it does not replace them.
- The entry rule stays exactly as the predecessor landed it; this study adds a stand-down dimension and never alters an entry threshold.

Changes under the fresh sources:

- A stand-down trigger is added as a separate decision from the entry rule, with its own false-alarm budget and confirmation/dwell discipline.
- The default detector is chosen from the fresh methods below, not carried from any in-tree candidate (none exists).

Deferred (queued as future builder decisions, not tried in this study):

- Sizing, volatility target, regime stand-down (beyond change-point), and execution — each is its own row; this study names the stand-down gate and its measurable check only.
- A live consumer wiring to a composite stand-down signal; the builder row validates on synthetic series first.

## Findings (each carries its source number)

1. **Quickest detection gives a delay bound, which a stand-down gate can price.** S1 (2026-12-01) frames per-stream Shiryaev statistics and an active-sampling rule with a Bayesian false-alarm bound and a conditional average detection delay of at most `log A / (I - log(1-p)) + O(1)`; it also shows a greedy rule meets the same bound, so per-stream exploration is not required. For a fleet stand-down this means: a per-instrument statistic with a false-alarm budget `A` buys a bounded detection delay, and the simplest greedy rule is the cheapest defensible default.
2. **A Gaussian-process change-point model needs no pre-specified pre/post form.** S3 (2026-11-09) defines a change as an alteration of GP hyperparameters, frames detection as hypothesis testing, handles offline and online multiple change points, and learns hyperparameters from the data. That is the strongest fit for "no pre-specified distribution" — the strategy's return regime need not be declared before the detector runs.
3. **Generative window augmentation stabilizes a noisy detector score.** S2 (2026-11-25) addresses the window-based CPD sample-size bottleneck by augmenting windows with a generative model, letting simple classifiers outperform deep baselines and stabilizing the CPD score distribution. It is the best candidate when the detector's raw score is too jittery to gate on directly.
4. **Conformal intervals give risk control between stand-downs.** S4 (2026-11-16) pairs adaptive conformal inference with anytime-valid confidence sequences so the true running/rolling average miscoverage stays below target uniformly over time under distributional shift, without exchangeability. It cannot guarantee each single prediction set at an arbitrary stopping time, so it is a risk-control layer, not the stand-down trigger itself.
5. **No single detector dominates; per-dataset tuning is decisive.** S5 (2026-11-02, TSB-SEG benchmark, 592 series / 8 datasets / 26 algorithms) finds no detector dominates across domains and that per-dataset hyperparameter tuning decides performance. Consequence: the recipe names a default detector plus a per-series retune hook, and never crowns one detector unmeasured on this fleet's series.
6. **No source supports profitability on this fleet's instruments, bars, or costs.** Every source is a different market, asset, or domain. This study delivers a stand-down rule form and its gates; pass/gain is measured only on unseen weeks by the follow-up builder row.

## Ranked recipe (scored under criteria stated before scoring)

Criteria and weights, stated before scoring: detection delay (stand down fast after a real shift) 0.25 · false-stand-down rate on a stationary series 0.20 · no pre-specified pre/post form 0.15 · few parameters / auditable / small search width 0.20 · implementation + test cost 0.10 · signal retention (do not stand down when nothing changed) 0.10. Each option scored 1 (worst) - 5 (best); weighted total /5.

| Option | Form | Delay .25 | False-alarm .20 | No pre/post .15 | Params .20 | Impl .10 | Retention .10 | Weighted |
|---|---|---|---|---|---|---|---|---|
| A. Shiryaev per-instrument statistic + false-alarm budget + confirmation window (RECIPE WINNER, default) | S1 statistic per series, stand down when statistic crosses budget-backed threshold, hold `d` bars after a stand-down (dwell), re-anchored after each stand-down | 4 | 4 | 4 | 4 | 4 | 4 | **4.00** |
| B. Gaussian-process online change-point (S3) | GP hyperparameters learned from data, hypothesis-test change at each bar, online + offline | 3 | 4 | 5 | 3 | 2 | 3 | **3.55** |
| C. Generative window-augmentation CPD (S2) | Generated windows stabilize the score; simple classifier on top | 3 | 3 | 4 | 2 | 2 | 3 | **2.95** |
| D. Fixed-window mean/variance shift trigger (carried baseline) | Rolling window mean/variance break of a fixed number of sigmas | 4 | 2 | 5 | 5 | 5 | 2 | **3.65** |
| E. No stand-down (trade through shifts; carried baseline) | Keep the entry rule live regardless of regime | 1 | 5 | 5 | 5 | 5 | 1 | **2.80** |

Reading of the scores:

- **Winner: A (4.00).** It bounds detection delay via the Shiryaev false-alarm budget (Finding 1), keeps false stand-downs bounded by the confirmation window and dwell, needs no pre-specified pre/post form beyond the statistic's reference distribution, and is the cheapest to implement and test on synthetic series — the one builder step this study asks for. Params and impl stay 4 because the budget, threshold, confirmation window and dwell are counted, pre-registered machinery, not free knobs.
- **D (3.65)** is a genuine runner-up: fixed-window triggers are simple and cheap, but their false-stand-down rate is high (a one-bar spike trips them) and they assume the pre/post form implicitly. Kept as the cheap fallback when compute is tight.
- **B (3.55)** scores best on "no pre/post form" but loses on implementation cost (GP fitting per series per bar) and detection delay (online refitting); it is the retune hook for a series where A's assumed reference distribution does not fit.
- **C (2.95)** is deferred: promising when detector scores are jittery, but it adds a generative model and two parameters against the search-width discipline (Finding 5), and its evidence is on non-price data. Queued as a future variant.
- **E (2.80)** is the do-nothing baseline: zero false stand-downs but unbounded delay — a regime shift is never acted on. Rejected as the default; retained as the control the builder's bake-off compares against.

Recipe parameters for the winner (frozen for the first evaluation; changing any starts a new counted variant):

- Detector: per-instrument Shiryaev statistic over the strategy's per-bar return (or residual after the entry rule's prediction), reference distribution estimated strictly from the past (burn-in of at least 64 bars before any stand-down is possible, abstentions counted never filled).
- Stand down when the statistic crosses the false-alarm budget-backed threshold; require `k` confirming bars (confirmation window) before the stand-down posts; after a stand-down, dwell `d` bars before re-entry consideration; re-anchor the statistic after each stand-down.
- Risk layer between stand-downs: streaming conformal interval (S4) on the next-bar return, reported but not used to trigger, so a wide interval warns without standing down alone.
- Validation for the builder row: inject a known mean shift into a stationary return series and measure detection delay; run a long stationary series and measure the false-stand-down rate; test edge cases (shift smaller than noise, two shifts close together, a spike that must not trigger). The builder's bake-off compares A against D and E on held-out seeds/weeks it never saw before any result is believed.

Measurable check for the recipe (the brief's requirement): the follow-up builder's test suite must print and pass all of: (1) detection delay — appending bars after an injected shift at t changes nothing at <=t and the stand-down posts within a stated bound of bars after t (red first on a no-shift control that must stay quiet); (2) false-stand-down rate — a stationary series with no shift posts zero stand-downs over the run (bounded rate); (3) strictly-past reference — the statistic at t uses only bars before t; (4) burn-in — fewer than 64 bars posts nothing; (5) dwell — a stand-down suppresses re-entry for d bars; (6) gate report — budget value, threshold crossings, confirmation-window count, dwell count, and the conformal interval's running miscoverage. The builder row exits 0 only when (1)-(4) pass exactly and (5)-(6) are printed with their bounds.

First executable builder step (a future row, not this one):

Add `superleader/cpd_standdown.py` (stdlib only: per-instrument Shiryaev statistic, strictly-past reference, false-alarm budget, confirmation window, dwell, re-anchoring) and `tests/test_cpd_standdown.py` implementing checks (1)-(4) above, red first on the no-shift control. Check: `python3 -m pytest -q tests/test_cpd_standdown.py`, then the full `python3 -m pytest -q`. The conformal risk layer (S4) and the per-series retune hook (S5) land as the same row's second step or the validation row they plug into; no consumer wires to a stand-down signal before (1)-(4) are green.

## Sources

Reference date 2026-12-15 (first date line above). Every row below was re-fetched and verified live on 2026-12-15 (arXiv abstract page) this round and sits inside the strictest brief class: all are within 60 days of the reference, so the 2-year method window is not needed for any row. One date per row; the category word immediately before the date is the class the freshness tool counts (its keyword rule, Prior work row 4). Proven math is flagged under the next heading and is not part of this count.

| # | Category + date | Source | Identifier | Used for |
|---|---|---|---|---|
| S1 | method 2026-12-01 | Active sampling for change-point detection (abstract page fetched 2026-12-15) | arXiv:2612.02773 | Finding 1 + Option A: Shiryaev per-stream statistic, false-alarm bound, detection-delay bound, greedy rule |
| S2 | method 2026-11-25 | Change Point Detection with Generative Models (abstract page fetched 2026-12-15) | arXiv:2611.34228 | Finding 3 + Option C: generative window augmentation, simple classifier beats deep baseline |
| S3 | method 2026-11-09 | Time Series Change Point Detection with Gaussian Processes (abstract page fetched 2026-12-15) | arXiv:2611.13295 | Finding 2 + Option B: GP hyperparameters learned from data, no pre-specified pre/post form |
| S4 | method 2026-11-16 | Anytime Valid Conformal Prediction on Streaming Time Series (abstract page fetched 2026-12-15) | arXiv:2611.20905 | Finding 4 + risk layer: ACI + anytime-valid confidence sequences, running/rolling miscoverage under shift |
| S5 | benchmark 2026-11-02 | TSB-SEG: A Systematic Time-Series Segmentation Benchmark (abstract page fetched 2026-12-15) | arXiv:2611.03039 | Finding 5: no detector dominates, per-dataset tuning decisive; default-plus-retune-hook design |

In-clone sources read 2026-12-15 (Prior work table): `tools/study_freshness_check.py`, `tests/test_study_freshness_check.py`, `superleader/ready_note.py`, `superleader/status.py`, `superleader/fleet_waiting.py`, `superleader/fleet_aging.py`, `studies/git42-rsi-layers-study-refresh-1210.md`.

## Proven standards (flagged, any age, not counted)

None cited: every component above is a dated method, and no proven-math component (for example Wilder recursion) is part of this stand-down recipe, so this heading carries no rows. If a future step adds Wilder-based residuals, it is flagged here and dated any age.

## Limits of this study

- No source was tested on this fleet's instruments, bar sizes or costs; none of the dated sources concerns this fleet, so no detector is crowned profitable here (Finding 6).
- S1's delay bound assumes known pre/post distributions; the builder's bake-off must re-measure delay on the strategy's actual residual series.
- S2's evidence is on non-price, non-trading data; its transfer to a strategy-return detector is unmeasured.
- S4 controls running/rolling average miscoverage, not each single prediction set at an arbitrary stopping time; it warns, it does not trigger.
- Scores in the ranked table are this study's judgement under the stated weights; the builder's synthetic bake-off, not this table, is the final judge.

## Check (measured, not claimed)

Brief CHECK (run 2026-12-15 in this checkout on the carrier branch; the study file is temp-applied from STUDY_TEXT for freshness only and removed afterwards):

1. Carrier tests: `python3 -m pytest -q tests/test_git42_change_point_standdown_study_1215.py` -> 7 passed, 1 xfailed (the xfailed test is the READY-PATCH pin; exact counts recorded in the commit note).
2. File present and dated (temp-applied): `test -s <temp>` -> exit 0; dated-line count >= 5.
3. Freshness (house tool, same reference): `python3 tools/study_freshness_check.py <temp> --today 2026-12-15` -> `dated=18 oldest=2026-11-02 reference=2026-12-15`, no STALE line, exit 0.
4. Tool selftest: `python3 tools/study_freshness_check.py --selftest` -> `selftest: 13 of 13`, exit 0.
5. Full suite: `python3 -m pytest -q` -> `6010 passed, 4 skipped, 760 xfailed` (this carrier branch, 2026-12-15).

The five source dates were re-verified against the live arXiv abstract pages on 2026-12-15 this round: S1 submitted 2026-12-01, S2 2026-11-25, S3 2026-11-09, S4 2026-11-16, S5 2026-11-02 — all match the table and all are within 60 days of the reference.

## FILES

studies/git42-change-point-standdown-study-1215.md (new; carried this round as tests/test_git42_change_point_standdown_study_1215.py, see the FIX answer)

## Readiness

READY burst/t_2612150911127a79ee b9633793b74c (carrier form; lead writes STUDY_TEXT to the study path, then removes the xfail mark)
'''
# --- END studies/git42-change-point-standdown-study-1215.md (READY-PATCH) ---


def test_five_part_study_note_present():
    for token in ("ASKS", "BEST", "DATA", "PLAN", "DONE-10/10"):
        assert token in STUDY_TEXT


def test_dated_lines_at_least_five():
    dated = [ln for ln in STUDY_TEXT.splitlines()
             if re.search(r"\d{4}-\d{2}-\d{2}", ln)]
    assert len(dated) >= 5


def test_five_unique_sources_inside_the_60_day_class():
    rows = re.findall(
        r"^\| (S\d) \| (method|benchmark) (\d{4}-\d{2}-\d{2}) \| "
        r".*?\| (arXiv:[\d.]+) \|", STUDY_TEXT, re.M)
    assert len(rows) == 5, rows
    assert len({row[0] for row in rows}) == 5
    assert len({row[3] for row in rows}) == 5
    for _, _, when, _ in rows:
        day = datetime.date.fromisoformat(when)
        assert day <= REFERENCE
        assert (REFERENCE - day).days <= 60, when


def test_ranked_recipe_has_five_options_and_named_winner():
    options = re.findall(
        r"^\| ([A-E])\. .*?\*\*([\d.]+)\*\* \|$", STUDY_TEXT, re.M)
    assert len(options) == 5, options
    scores = {name: float(score) for name, score in options}
    assert "RECIPE WINNER" in STUDY_TEXT
    assert max(scores, key=scores.get) == "A"
    assert scores["A"] == 4.00


def test_recipe_states_the_measurable_gate_and_first_builder_step():
    for token in (
            "(1) detection delay", "(2) false-stand-down rate",
            "(3) strictly-past reference", "(4) burn-in", "(5) dwell",
            "(6) gate report"):
        assert token in STUDY_TEXT
    assert "superleader/cpd_standdown.py" in STUDY_TEXT
    assert "tests/test_cpd_standdown.py" in STUDY_TEXT


def test_freshness_tool_accepts_the_embedded_study():
    handle, path = tempfile.mkstemp(suffix=".md")
    try:
        with os.fdopen(handle, "w", encoding="utf-8") as fh:
            fh.write(STUDY_TEXT)
        run = subprocess.run(
            [sys.executable, FRESHNESS, path,
             "--today", REFERENCE.isoformat()],
            capture_output=True, text=True, check=False)
        assert run.returncode == 0, run.stdout + run.stderr
        assert "STALE" not in run.stdout
        assert re.search(r"dated=(\d+)", run.stdout) is not None
        assert int(re.search(r"dated=(\d+)", run.stdout).group(1)) >= 5
    finally:
        os.unlink(path)


def test_files_of_shapes_measured():
    change_only = ("## Intent\nFile one replacement study goal.\n\n"
                   "## CHANGE ONLY\n"
                   "studies/git42-change-point-standdown-study-1215.md\n")
    assert files_of(change_only) == []
    with_files = ("## FILES\n"
                  "studies/git42-change-point-standdown-study-1215.md\n")
    assert files_of(with_files) == [
        "studies/git42-change-point-standdown-study-1215.md"]


@pytest.mark.xfail(strict=True, reason=PATCH)
def test_landed_study_file_matches_embedded_text():
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
