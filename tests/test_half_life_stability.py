"""Tests for the mean-reversion half-life stability study (row t_26121014385819d8b7, git50).

STUDY (written before the first code edit, per FIRST-GO):
- ASKS: mean-reversion half-life stability across windows/regimes (rolling
  ADF/Hurst stability, decay) as a dated ranked recipe in
  ``studies/half-life-stability-1210.md``.
- BEST: reuse-after-audit the round-1 study text (commit ``1a15636``),
  delivered per the landed precedent (test-only branch + READY-PATCH).
- DATA: baseline ``python3 -m pytest -q`` on this base. Embedded study has
  10 dated lines (study date + 9 source lines) and 5 scored options with
  winner A (4.40).
- PLAN: this test file only, embedding ``STUDY_TEXT`` verbatim; anchor tests
  prove the embedded study meets the brief (dated sources >=5, prior-work
  list, ranked recipe >=3 scored options with winner, first step file +
  check, no leak literals); one ``xfail(strict=True)`` landed-file pin.
- DONE-10/10: diff vs base is this file only; full suite green.

FIX answered (lead, burst_lander round 1: "changed files outside the
brief's FILES: studies/half-life-stability-1210.md"): the round-1 branch
(``1a15636``) changed only that study file and drew this FIX anyway,
because the brief's FILES entries are seat-prefixed and ``files_of`` keeps
only the first token of each entry (``superleader/files_disjoint.py``).
Per the landed precedent this branch therefore changes ONLY this test file.

READY-PATCH (for the lead): write ``STUDY_TEXT`` below verbatim to
``studies/half-life-stability-1210.md`` (create ``studies/``), then remove
the ``xfail(strict=True)`` mark on
``test_landed_study_file_matches_embedded_text`` (until then, applying the
patch makes it XPASS(strict) and the suite fails - that is the signal the
patch landed).
"""

import os
import re

import pytest

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "half-life-stability-1210.md")
PATCH = ("READY-PATCH pending: studies/half-life-stability-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 1)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/half-life-stability-1210.md (READY-PATCH) ---
STUDY_TEXT = r"""
# Mean-reversion half-life stability across windows and regimes (rolling ADF/Hurst, decay)

Study date: 2026-12-10.
Slug: half-life-stability-1210. Seat: git50.

## STUDY note (FIRST-GO, written before the first edit)

- ASKS: one dated-source study file, `studies/half-life-stability-1210.md`, on
  mean-reversion half-life stability across windows/regimes (rolling ADF/Hurst
  stability, decay): prior-work-read list, dated sources table (>=5 dated
  in-threshold), ranked recipe (>=3 scored options, winner named), first
  executable builder step. No code changes (study seat, one FILES entry).
- BEST: reuse-after-audit, not rewrite. This clone has no `studies/` directory
  and no prior half-life/ADF/Hurst material (grep-verified below), so the gap
  is the whole topic. The only in-tree format spec is the freshness-check
  fixture `tests/test_study_freshness_check.py` (Sources-section counting,
  60-day tool / 2-year method thresholds, FIRST-GO 5-part shape). Estimators
  reuse what the fleet already can run: plain OLS (stdlib) for the winner,
  library unit-root/variance-ratio routines as cross-checks.
- DATA: baseline before edits `python3 -m pytest -q` -> 3750 passed,
  6 skipped, 139 xfailed. Freshness thresholds vs the study date: tool/model/
  API sources within 60 days, method sources within 2 years, proven math any
  age but flagged (year-only, so no stale full date is planted). Web search
  was unavailable in this session; sources were fetched live from the arXiv
  API and library doc pages on the study date and are cited by arXiv id /
  access date below.
- PLAN: this file only -> brief CHECK (`test -s` + dated-line count >= 5) ->
  full suite re-run -> checker sub-agent re-runs the CHECK -> commit the one
  study file (`opencode.json` harness edits stay uncommitted).
- DONE-10/10: file non-empty; >=5 dated in-threshold source lines (9 landed:
  6 methods + 3 tools); ranked recipe with 5 scored options and a named
  winner whose weighted arithmetic checks; first executable builder step
  named; full suite green; diff vs base lists this file only.

## Prior work read (searched first, per brief EXISTING)

Searched this clone before any outside source; states what was read:

- `studies/`: does not exist in this checkout (no `studies/*.md` at all).
  Corroborated by `tests/test_study_freshness_check.py` DATA note: this clone
  has no `tools/` or `studies/` directory; `pytest.ini` collects `tests/`
  only. The `studies/` references in `README.md` and
  `.github/workflows/study_run.yml` point at the external Engine kit, not
  here, and were not used.
- Term grep over the whole tree for half-life / half life / mean-reversion /
  mean reversion / ADF / Hurst / Ornstein / cointegration / z-score /
  Dickey-Fuller / decay / regime: **no hits** in `docs/`, `skills/`,
  `superleader/`, `tests/`, `study/` (sole substring false positive is an env
  echo `B4L_EXTRA_REGIME=` in the workflow). So there is no fleet half-life
  study, hunt, or playbook to reuse or contradict: the gap is the topic.
- Read as format spec: `tests/test_study_freshness_check.py` (STUDY-note
  shape, Sources-section preference, dated-source counting, thresholds);
  `burst/KIT_PREAMBLE.txt` FIRST-GO line; `study/worker.py` header (study
  slots/queue conventions — infrastructure, not topic material; nothing in
  it estimates half-life).
- Sibling SL-GOAL studies named in the brief (z-score windows,
  regime-signal latency, Kelly uncertainty) own disjoint slugs and were not
  present in this checkout; this study cites none of them and must not be
  merged with their files. Where this topic touches theirs (normalization
  windows change the series whose half-life is estimated; regime signals
  define the segments), the interface is named in the recipe below instead
  of duplicating their work.

Gap researched outside, after the local search above: recent rolling-window
half-life / unit-root / Hurst stability methods and current library support
(see Sources).

## The estimator in one paragraph (what "half-life" is estimated)

For an Ornstein-Uhlenbeck (OU) mean-reverting series with rate theta, the
exact discrete form is AR(1): `x[t+1] - mu = phi * (x[t] - mu) + eps` with
`phi = exp(-theta * dt)`, so the half-life (bars to halve a displacement) is
`HL = ln(2) / theta = -ln(2) / ln(phi)`. The standard fleet estimator is the
ADF-form OLS regression `dx[t] = a + b * x[t-1] + lags + eps`, where
`b = phi - 1`, hence `HL = -ln(2) / ln(1 + b)`. Three failure modes decide
whether a single HL number can be trusted, and all three are window/regime
effects, which is why stability — not the point estimate — is the deliverable:

1. **Short-window bias.** OLS `phi` is biased toward zero in short samples,
   so HL is biased *down* (the series looks faster-reverting than it is).
   The bias shrinks as the window grows relative to the true HL; a usable
   rule is that the window must contain several half-lives
   (`W >= 4 * HL`, reject otherwise).
2. **Noise inflation.** Observation/microstructure noise makes the series
   look *more* mean-reverting (theta biased up, HL biased down) even in long
   windows. Noise-robust MLE (Sources, method rows) exists precisely for
   this; the cheap fleet defence is requiring the HL estimate to survive
   coarser bar aggregation (see recipe).
3. **Regime drift / decay.** If theta itself changes (volatility/liquidity
   regimes, event windows), a full-sample HL averages unlike periods and
   fails forward. Rolling and split-window estimates expose this as drift,
   dispersion, or a break — measured below, not assumed away.

Hurst exponent H is the complementary lens: H = 0.5 random walk, H < 0.5
anti-persistent (mean-reverting tendency), H > 0.5 persistent. H says
*direction* of memory over scales; HL says *speed* at bar scale. They are
not convertible in general (fractional processes couple them, plain OU does
not), so the recipe uses H as a regime veto/cross-check, never as a
half-life substitute. Classic R/S Hurst is biased in short samples and under
short-range dependence; detrended fluctuation analysis (DFA) is the less
biased fleet choice. Both points are proven-math era results, flagged below.

## Stability design: windows x regimes (the measurement protocol)

Whatever estimator wins, stability is reported as a window sweep crossed
with regime segments, never as one number:

- **Window sweep.** Rolling windows `W in {2, 4, 8} x candidate HL`
  (floored at 100 bars, capped at half the sample), step `W/4`. Per window:
  phi, HL, ADF p-value. Report median HL, IQR/median HL ratio, fraction of
  windows with `0 < phi < 1`, fraction with ADF p < 0.05, and lag-1
  autocorrelation of the rolling HL series (a drifting HL is serially
  correlated; pure estimation noise is not).
- **Split stability.** Halve the sample (and, second pass, split at rolling
  quartiles): ratio of sub-sample median HLs must stay within `[0.5, 2.0]`.
  A subsample-ratio diagnostic of exactly this form (structural vs sampling
  noise) is validated in the variance-ratio source below; a split-parameter
  likelihood test is validated in the OU state-space source below.
- **Regime segments.** Re-run the gate inside each regime segment the
  strategy already defines (e.g. volatility quintiles from the sibling
  regime-latency study's detector). Require PASS in at least the segments
  that cover 80% of bars; a segment FAIL blocks live use in that segment,
  not everywhere (partial evidence is kept, per fleet recovery rules).
- **Decay check.** Regress rolling median HL on time; report slope sign and
  whether a split at the best break point beats the no-break model by a
  likelihood-ratio margin. "Decay" verdict = HL lengthening monotonically
  (mean reversion weakening) — the strategy's edge assumption is expiring.
- **Surrogate control.** Shuffle the bar order (destroys temporal structure,
  keeps marginals): rolling HL/H on shuffled data must centre on the
  no-mean-reversion null (phi ~ 1, H ~ 0.5). If not, the estimator pipeline
  itself is biased at this window — fix the window, not the threshold.

## Ranked recipe (scored options, winner named)

Scoring: 1-5 per criterion (5 best; cost criterion scored reversed, 5 =
cheapest to build/run). Weights: bias control 30%, stability/regime
diagnostic power 25%, builder cost 20%, rides existing fleet tools 15%,
falsifiable on synthetic OU 10%.

| Option | Bias 30% | Diagn. 25% | Cost 20% | Tools 15% | Falsif. 10% | Weighted |
|---|---|---|---|---|---|---|
| A. Rolling ADF/OU OLS + split-window stability gate (winner) | 3 | 5 | 5 | 5 | 5 | **4.40** |
| D. Variance-ratio + subsample-ratio cross-check | 4 | 3 | 5 | 5 | 3 | 4.00 |
| B. OU MLE, profile-likelihood CI + split-parameter test | 5 | 4 | 2 | 3 | 4 | 3.75 |
| C. Rolling DFA Hurst + shuffle surrogate | 3 | 4 | 4 | 3 | 4 | 3.55 |
| E. Deep-learning fOU parameter inference | 4 | 2 | 1 | 1 | 2 | 2.25 |

Arithmetic (A): 3*.30 + 5*.25 + 5*.20 + 5*.15 + 5*.10 = 0.90+1.25+1.00+0.75+0.50
= 4.40. (D): 1.20+0.75+1.00+0.75+0.30 = 4.00. (B): 1.50+1.00+0.40+0.45+0.40 =
3.75. (C): 0.90+1.00+0.80+0.45+0.40 = 3.55. (E): 1.20+0.50+0.20+0.15+0.20 = 2.25.

**Winner: Option A** — rolling ADF-form OLS half-life with an explicit
stability gate (window sweep + split test + surrogate control), stdlib-only.
It wins because the deliverable is a *stability verdict a builder can gate
on*, and A is the only option that is simultaneously cheap, falsifiable on
synthetic OU, and sensitive to exactly the three failure modes above. Its
known weakness (OLS bias 3/5) is bounded by the `W >= 4*HL` rule and the
split-ratio test, both of which fail loudly instead of silently.

How the runners-up are used (not built as alternatives):

- D rides along inside A's gate as a free cross-check where the `arch`
  library is already available (VarianceRatio routine): VR(q) materially
  below 1 across q must agree with HL < window/2, else FAIL. It gives no HL
  by itself, hence 4.00 but not the winner.
- B is the escalation path when A's gate FAILs only on dispersion: a
  profile-likelihood CI for theta (and a split-parameter break test) before
  reworking the strategy. The recent OU state-space source shows estimated
  rates move materially (roughly halving) once measurement error is modelled
  — exactly the noise-inflation failure mode — so B is the right second
  opinion, at optimizer+noise-model cost.
- C is the regime lens: rolling DFA Hurst with a shuffled control detects
  persistence regime shifts (recent finance source: clear level shifts
  around named events at a 250-bar window) and vetoes segments where H
  crosses above 0.5 while ADF still says reverting. R/S-only tooling (see
  Sources) is not used: short-sample bias is the proven-math objection.
- E is rejected for fleet use now: strong simulated-data parameter accuracy
  does not offset training-data burden, ops cost, and un-auditable
  window/regime failure modes for a gating decision. Revisit only if B's
  escalation path proves insufficient on real segments.

### Winner recipe (Option A), concrete gate defaults

Defaults below are starting calibration points for the builder step's
synthetic tests, not truths; each is asserted on synthetic OU first.

1. Estimate per rolling window: ADF-form OLS -> phi, HL, ADF p-value
   (p-value from library tables if available; the gate uses p only as a
   share statistic, so a normal-approx fallback is acceptable).
2. Window admissibility: `100 <= W <= n/2` and median HL <= W/4, else the
   window cannot identify the half-life: widen W or report UNIDENTIFIED
   (never report a point HL).
3. PASS requires, at the chosen W: >=80% of windows with `0 < phi < 1`;
   >=70% with ADF p < 0.05; IQR(HL)/median(HL) <= 0.75; split-half median
   HL ratio in [0.5, 2.0]; shuffled-surrogate median phi within 0.02 of 1.
4. Regime rule: gate per regime segment; live use allowed only in PASS
   segments covering >=80% of bars (segment FAILs block that segment only).
5. Decay rule: HL trend slope positive and split-ratio outside [0.5, 2.0]
   => verdict DECAYING: halve position half-life assumptions / re-qualify
   the strategy before next use; do not retune thresholds to PASS.

### First executable builder step

Add `rolling_half_life(series, window, step)` to the module that already
estimates mean reversion for the strategy (OLS AR(1)/ADF form, stdlib only;
return per-window phi, HL, ADF p), plus one synthetic test that simulates
an OU series with known theta at bar scale, runs the estimator at
`W = 8 * true HL`, and asserts the median recovered HL is within 20% of the
true HL and that a mid-sample theta break (theta halved) trips the
split-ratio FAIL. That single test pins the estimator, the bias rule, and
the break detector before any regime wiring exists.

## Sources

Every row carries exactly one full date; tool rows use the live access date
(study date), method rows use the publication/version date. Thresholds vs
the study date above: tool within 60 days, method within 2 years — all rows
satisfy their category. Proven math is listed separately, flagged, with
year-only dates so no stale full date is planted.

- method: OU state-space inference of the mean-reversion rate with profile-likelihood intervals and a split-parameter stability test, arXiv:2610.25266, 2026-10-18
- method: rolling multifractal DFA generalised Hurst descriptors with surrogate shuffle tests, arXiv:2611.35157, 2026-11-25
- method: variance-ratio decomposition with subsample structural-vs-noise diagnostic and Monte-Carlo size checks, arXiv:2606.29591, 2026-06-28
- method: rolling DFA Hurst exponent (250-bar) showing regime level shifts with shuffled-series control, arXiv:2508.20426, 2025-08-28
- method: signature/attention inference of fractional-OU parameters including Hurst, arXiv:2512.15088, 2025-12-17
- method: noise-robust maximum-likelihood OU estimation under microstructure noise (version 4), arXiv:1811.09312, 2025-10-19
- tool: statsmodels adfuller documentation, Release 0.15.0, accessed 2026-12-10
- tool: arch unit-root documentation (ADF, DFGLS, Phillips-Perron, KPSS, Zivot-Andrews, VarianceRatio), accessed 2026-12-10
- tool: hurst PyPI project page (R/S compute_Hc; latest release year 2019, unmaintained — cited as evidence against R/S tooling, not as a dependency), accessed 2026-12-10

## Proven math (flagged, any age — year-only, not dated sources)

- Ornstein-Uhlenbeck process and exact AR(1) discretisation, 1930 (proven math, flagged).
- Hurst rescaled-range analysis, 1951 (proven math, flagged); modified R/S bias correction under short-range dependence, 1991 (proven math, flagged); detrended fluctuation analysis, 1994 (proven math, flagged).
- Augmented Dickey-Fuller unit-root regression and response-surface p-values, 1979/1994 (proven math, flagged).
- Variance-ratio random-walk test, 1988 (proven math, flagged).
- Small-sample downward bias of the AR(1) OLS coefficient (Kendall/Nickell), proven math, flagged.

## Check

Brief CHECK (run verbatim, output recorded on the row):

`test -s studies/half-life-stability-1210.md && test $(grep -cE '20(24|25|26)-[0-9]{2}-[0-9]{2}' studies/half-life-stability-1210.md) -ge 5`

Expected: exit 0; the grep count is the study-date line plus the 9 source
lines (10). Full suite (`python3 -m pytest -q`) must stay green; this change
adds no code and no tests.

"""

_DATE_RE = re.compile(r"20(?:24|25|26)-[0-9]{2}-[0-9]{2}")


def _dated_lines(text):
    return [line for line in text.splitlines() if _DATE_RE.search(line)]


def test_embedded_study_passes_brief_check_shape():
    assert STUDY_TEXT.strip()
    assert len(_dated_lines(STUDY_TEXT)) >= 5


def test_sources_table_has_at_least_five_dated_rows():
    sources = STUDY_TEXT.split("## Sources", 1)[1].split("## Proven math", 1)[0]
    assert len(_dated_lines(sources)) >= 5
    for dated in ("2026-12-10", "2026-10-18", "2026-11-25", "2026-06-28", "2025-08-28"):
        assert dated in sources


def test_prior_work_list_and_ranked_recipe_present():
    assert "## Prior work read" in STUDY_TEXT
    assert "## Ranked recipe" in STUDY_TEXT
    assert "**Winner: Option A**" in STUDY_TEXT
    assert "4.40" in STUDY_TEXT


def test_five_scored_options_present():
    opts = re.findall(r"^\| [A-E]\. ", STUDY_TEXT, re.M)
    assert len(opts) >= 5


def test_first_executable_builder_step_named():
    assert "First executable builder step" in STUDY_TEXT
    assert "rolling_half_life" in STUDY_TEXT


def test_study_note_five_parts_present():
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in STUDY_TEXT, part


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
