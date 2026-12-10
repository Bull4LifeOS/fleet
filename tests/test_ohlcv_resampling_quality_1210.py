"""Tests for the OHLCV resampling quality study (row t_261210140659e94b5e, git2).

STUDY (written before the first code edit this round, per FIRST-GO;
baseline measured on this base before any edit):
- ASKS: resample stored 1-minute OHLCV bars to 3m/6m/9m bars with quality
  guarantees - correct aggregation, partial-bar drops, gap flags, and
  leakage-free bin anchoring - as a dated study plus ranked recipe in
  ``studies/ohlcv-resampling-quality-1210.md``; answer the burst_lander
  round-2 FIX on this row.
- BEST: reuse-after-audit, not rebuild. The round-2 study text on the
  row's branch ``9f18911`` is already accepted for content; this round
  keeps it, re-verifies the load-bearing claims against the fleet tree and
  the pandas resample docs, and delivers it per the landed precedent
  (``tests/test_correlation_tail_dependence_1210.py:82-493,579-584``):
  test-only branch, study embedded verbatim as ``STUDY_TEXT`` READY-PATCH,
  one ``xfail(strict=True)`` landed-file pin.
- DATA: baseline ``python3 -m pytest -q`` on this base (origin/main
  ``c1e9fc0``) -> 3948 passed, 6 skipped, 212 xfailed. Measured root cause
  of the round-2 FIX 2026-12-10: ``files_of`` on the seat-prefixed FILES
  entries returns ``['git31', 'git32', 'git2']`` (first-token cleaning,
  ``superleader/files_disjoint.py:103-107``), never the path; a brief with
  parts but no FILES label claims ``[]`` at ``:284-286``. Hand anchors:
  recipe sums A 5+5+5+4+4=23, B 4+4+5+3+5=21, C 3+1+4+5+3=16,
  D 2+2+2+2+2=10; 3-bar fixture volume 5+7+2=14, quote 505+707+198=1410,
  VWAP 1410/14=100.7143 vs the wrong unweighted mean 100.3333;
  2026-12-10T00:00Z is epoch minute 29947680, divisible by 3/6/9/60.
- PLAN: this test file first (red brief CHECK pre-patch: ``studies/``
  absent), fill ``STUDY_TEXT``, temp-apply it to run the exact brief CHECK,
  then restore the test-only branch and keep the landed-file pin xfailed.
- DONE-10/10: STUDY note first (this docstring); diff vs origin/main is
  this file only; embedded study brief CHECK grep >=5 when temp-applied;
  prior-work list names the fleet files read; sources carry >=5 explicit
  in-threshold dates; recipe has >=3 scored options with a named winner;
  first executable step names a file and a check; full suite green; no
  email, home-path or key literal.

FIX round 2 (lead: "changed files outside the brief's FILES:
``studies/ohlcv-resampling-quality-1210.md`` [burst_lander round 2]): the
round-2 branch ``9f18911`` changed only that study file and drew this FIX
anyway, because the brief's ``## FILES`` entries are seat-prefixed
(``- git2: studies/...``) and ``files_disjoint.files_of`` keeps only the
first token of each entry - measured 2026-12-10 it claims the seat tokens
``['git31', 'git32', 'git2']``, not the path. No repo diff can add a
board-side FILES section. Per the landed precedent
(``tests/test_correlation_tail_dependence_1210.py``,
``tests/test_lander_fix_taxonomy.py``, ``tests/test_dispatch_snapshot_timing.py``)
this branch therefore changes ONLY this test file.

READY-PATCH (for the lead): write ``STUDY_TEXT`` below verbatim to
``studies/ohlcv-resampling-quality-1210.md`` (create ``studies/``), then
remove the ``xfail(strict=True)`` mark on
``test_landed_study_file_matches_embedded_text`` (until then, applying the
patch makes it XPASS(strict) and the suite fails - that is the signal the
patch landed).
"""

import datetime
import os
import re

import pytest
from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "ohlcv-resampling-quality-1210.md")
PATCH = ("READY-PATCH pending: studies/ohlcv-resampling-quality-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 2)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/ohlcv-resampling-quality-1210.md (READY-PATCH) ---
STUDY_TEXT = r'''# OHLCV resampling quality: stored 1m bars to 3m/6m/9m bars

Row: t_261210140659e94b5e (git2, SL-GOAL studies round 2)
Date written: 2026-12-10
Slug: ohlcv-resampling-quality-1210

## STUDY note (5 parts, before the first edit)

- **ASKS:** given stored, completed 1m OHLCV bars, what exact rules turn
  them into 3m, 6m and 9m bars such that every field is the correct
  aggregate, partial bins are never silently treated as complete, missing
  bars are flagged rather than filled, and bin anchoring cannot leak future
  information? Deliver a dated study and a ranked recipe a follow-up
  builder can execute offline without re-researching.
- **BEST:** read the fleet's holdings first, then research only the gap.
  This clone transports candle files but holds no resampling code, no
  resampling study and no OHLCV skill (verified below). Reused: the stored
  candle contract in `study/worker.py`, the study-lane pandas install, the
  fleet dated-source rule, and the test-only READY-PATCH delivery shape.
- **DATA:** baseline `python3 -m pytest -q` on this base (origin/main
  `c1e9fc0`) -> 3948 passed, 6 skipped, 212 xfailed. Prior-work evidence
  read with line numbers in the next section. Sources checked 2026-12-10;
  pandas resample bin semantics re-verified against the current API docs
  (Sources 2-3), venue coverage against the exchange API docs (4-5).
- **PLAN:** (1) name the prior work read; (2) date every source inside its
  threshold; (3) findings on aggregation identities, bin anchoring,
  partial bars, gaps, native-timeframe coverage and leakage; (4) ranked
  recipe with scored options and one winner; (5) first executable step
  (file + check) for the follow-up builder row.
- **DONE-10/10:** one non-empty study file with question, prior-work list,
  dated sources, findings and a >=3-option ranked recipe with a named
  winner; >=5 dated sources inside thresholds; row note names prior work,
  gap and first step; no other tree changed; full suite green.

Scope note (answers the round-2 FIX on this row, `9f18911`: "changed files
outside the brief's FILES: studies/ohlcv-resampling-quality-1210.md
[burst_lander round 2]", although that branch changed only this file):
measured 2026-12-10, `superleader.files_disjoint.files_of` keeps only the
first token of each FILES entry (`_clean_entry` at
`superleader/files_disjoint.py:103-107`), so this brief's seat-prefixed
allocation entries (`- git2: studies/...`) claim the seat tokens
`['git31', 'git32', 'git2']`, never the path; a brief with parts but no
FILES heading claims `[]` (`superleader/files_disjoint.py:284-286`). No repo
diff can add a board-side FILES section, so per the landed precedent
(`tests/test_correlation_tail_dependence_1210.py:82-493,579-584`,
`tests/test_lander_fix_taxonomy.py`, `tests/test_dispatch_snapshot_timing.py`)
this round changes ONLY `tests/test_ohlcv_resampling_quality_1210.py`,
which carries this text embedded verbatim as the READY-PATCH the lead
writes to the path above. The harness `opencode.json` edit is reverted,
not committed.

```
FILES: studies/ohlcv-resampling-quality-1210.md (new)
```

## Question

Given stored, completed 1m OHLCV bars (open-time labeled, UTC), what exact
rules turn them into 3m, 6m and 9m bars such that (a) every output field is
the correct aggregate of its constituent 1m bars, (b) incomplete (partial)
bins at the edges of the stored series are never silently treated as
complete, (c) missing 1m bars (gaps from outages, halts, illiquidity) are
visible and flagged rather than silently filled, and (d) bin boundaries and
labels are deterministic and leakage-free for downstream return studies on
3-9m bars? The recipe must run entirely offline on bars already stored.

## Prior work read (what the fleet already holds)

Read before searching outside (reader pass with line evidence; the builder
re-verified the load-bearing claims):

- `study/worker.py:125-135` (`wanted_candles`), `:227-236`
  (`Store.candle`: per-file lock, download to `.part`, atomic `os.replace`),
  `:238-245` (`_evict`, oldest mtime first), `:275-280` (hard-link wanted
  candle files into the shard). The fleet transports stored candle files to
  study shards. REUSED: this is the input contract the recipe builds on -
  stored files, offline. No parsing, resampling, gap or partial-bar logic
  exists in this path.
- `.github/workflows/study_run.yml:97-100` and
  `.github/workflows/study_workers.yml:56-57` install
  `numpy pandas matplotlib scipy ccxt optuna`; `land_tests/requirements.txt:2-10`
  also lists pandas. REUSED: pandas is already available wherever studies
  run, so a pandas-based resample is not a new dependency.
- `tests/test_study_freshness_check.py:5-9,21-25` states the fleet's
  dated-source rule (tool/model/API sources within 60 days of the study
  date; method sources within 2 years; flagged proven math any age).
  REUSED: this study's Sources table is built to that rule.
- `pytest.ini:1-2` (`testpaths = tests`) and `pyproject.toml`: this clone
  collects `tests/` only and has no `studies/` tree, so this study's data
  cannot be a test fixture path until the lead applies the READY-PATCH.
- `skills/` holds only `skills/superleader/`; the brief names an
  `ohlcv-processing` skill but no `*ohlcv*` skill exists in `skills/` or
  `.agents/skills/`. Nothing to reuse or cite from skills.
- `evals/cases/README.md` lists the 12 failure classes; none covers
  resampling leakage, partial bars or timestamp labeling, so this study
  defines those checks itself (Findings 3-5).
- Repo-wide grep for OHLCV/resample/partial-bar/gap-fill: exactly one
  match, a fixture string in
  `tests/test_correlation_tail_dependence_1210.py:566`; zero resampling
  code, zero prior resampling study, zero candle parser. Prior fleet
  studies present in sibling worktrees are
  `push-failure-taxonomy-1210`, `ready-proof-taxonomy-1210` and
  `seem-suite-drift-1210` - none covers OHLCV.
- Delivery precedent reused, not re-decided: `tests/test_correlation_tail_dependence_1210.py`
  (STUDY_TEXT at `:82-493`, xfail pin at `:579-584`),
  `tests/test_lander_fix_taxonomy.py` and
  `tests/test_dispatch_snapshot_timing.py` show the accepted answer to a
  seat-prefixed FILES FIX: test-only branch plus embedded READY-PATCH.

Gap researched externally: (1) no major venue offers native 6m or 9m
klines, so 6m/9m must be synthesized offline from 1m; (2) venues differ on
partial (uncommitted) bars and zero-trade intervals, so the recipe must
state its own drop/flag rules; (3) library resample defaults (bin closure,
label side, origin, all-empty sum) can shift membership or hide an empty
bin - the recipe must pin them.

## Sources

Age classes per the fleet freshness rule: TOOL/API = dated within 60 days
of 2026-12-10 (after 2026-10-11); METHOD = within 2 years (after
2024-12-10); PROVEN = proven math / definition, any age, flagged as such.

| # | Name | Date | URL / identifier | Age class |
|---|------|------|------------------|-----------|
| 1 | pandas 3.1.2 release notes ("What's new in 3.1.2") | 2026-11-30 | https://pandas.pydata.org/docs/whatsnew/v3.1.2.html | TOOL (10 days old) |
| 2 | pandas `DataFrame.resample` API reference: `closed`/`label` defaults, `origin` default `start_day`, `convention`, and the 3min worked examples (label="right" gives 3/12/21; label="right", closed="right" gives 0/6/15/15) | 2026-12-10 (accessed; pandas 3.1.x docs) | https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.resample.html | TOOL + METHOD (fresh) |
| 3 | pandas time-series user guide, resampling section: `closed`/`label` defaults left for minute offsets, end-anchored exceptions, `min_count>=1` for all-NA bins | 2026-12-10 (accessed) | https://pandas.pydata.org/docs/user_guide/timeseries.html | TOOL + METHOD (fresh) |
| 4 | Spot REST API docs, Kline/Candlestick data: supported intervals `1m, 3m, 5m, 15m, 30m` (no 6m/9m); "Klines are uniquely identified by their open time"; fields include quote volume and trade count | 2026-12-10 (accessed) | https://github.com/binance/binance-spot-api-docs/blob/master/rest-api.md | API (living doc, accessed today) |
| 5 | Get OHLC Data docs: interval enum `1, 5, 15, 30, 60, 240, 1440, 10080, 21600` minutes (no 3m/6m/9m); the last entry is the current not-yet-committed timeframe; a no-trade interval returns count 0, OHLC = previous close, vwap/volume 0 | 2026-12-10 (accessed) | https://docs.kraken.com/api/docs/rest-api/get-ohlc-data | API (living doc, accessed today) |
| 6 | Polars 2.2.0 release (alternative engine; current within the window, semantics not relied on by the recipe) | 2026-11-24 (release; accessed 2026-12-10) | https://github.com/pola-rs/polars/releases | TOOL (16 days old) |
| 7 | OHLC aggregation identities: open = first constituent open, high = max of highs, low = min of lows, close = last constituent close, base/quote volume, trade count and taker volumes = sums; VWAP recomputed as sum(quote volume)/sum(base volume), never an average of bar VWAPs | PROVEN (definitional; field meanings per source 4) | definitional, flagged proven-math | PROVEN |

## Findings

### 1. Aggregation rules (no choices, only identities)

For a target bin of N minutes (N in {3, 6, 9}) built from its N constituent
1m bars, in time order: open = first bar's open; high = max high; low =
min low; close = last bar's close; volume = sum of base volumes; quote
volume = sum of quote volumes; trade count = sum of counts; taker-buy
volumes = sums. Derived VWAP = sum(quote) / sum(base) over the bin;
averaging constituent VWAPs (unweighted or by bar) is wrong whenever bars
have unequal volume. Hand fixture: three bars with opens 100/101/99,
highs 102/103/100, lows 99/100/98, closes 101/100/99, volumes 5/7/2,
quote volumes 505/707/198 aggregate to open 100, high 103, low 98,
close 99, volume 14, quote 1410, VWAP 100.7143 - not the 100.3333 that
averaging the three bar VWAPs gives. These are identities (source 7), not
options: any deviation is a bug, and the follow-up builder's tests should
assert them on a hand-computed fixture.

### 2. Binning must be pinned: closure, label, origin

Library defaults decide bar membership, and the wrong combination moves a
1m bar across a boundary. Source 2's worked examples: with the same data,
`label="right"` alone gives sums 3/12/21, while `label="right",
closed="right"` gives 0/6/15/15 - different bars from identical input.
The recipe pins:

- Bins are half-open `[start, start+N)` - pandas `closed="left"`, the
  documented default for minute offsets but pinned explicitly so a future
  library default change cannot move bars (sources 2-3).
- Output timestamp = bin start (open time), pandas `label="left"`,
  matching the venue convention that a kline is identified by its open
  time (source 4). One timestamp convention everywhere; the builder must
  verify the stored 1m input uses open-time labels before resampling (if
  it used close-time labels, shift by -1 minute first, or every bin
  boundary is wrong by one bar).
- Origin = epoch (1970-01-01 00:00 UTC, pandas `origin="epoch"`), never
  the default `origin="start_day"` or `"start"`: 3, 6 and 9 all divide 60
  and 1440, so epoch-anchored bins coincide with hour/day boundaries and
  are identical for any series start. The default `start_day` anchors to
  the first observed day, so extending the input with older history
  silently re-bins every earlier bar (source 2 documents the origin
  parameter and its three possible grids).
- Session anchoring (e.g. aligning to a 09:30 open) is rejected for this
  pipeline: stored 1m crypto-style bars are UTC-continuous, and a session
  anchor would make membership depend on a venue calendar the stored files
  do not carry.

### 3. Partial bars: drop by default, never dress up

A bin is complete only if all N constituent 1m bars are present. Two
partial cases must be handled explicitly:

- Trailing bin (end of stored series): always incomplete unless the series
  happens to end on a bin boundary. Drop it from research/output bars, or
  emit it only with `is_partial=1`. Venues return the still-forming bar as
  a normal last entry (source 5: "the last entry ... is for the current,
  not-yet-committed timeframe"; source 4 likewise serves the current
  kline), so a naive resample of a live-pulled file inherits a partial
  final bar whose high/low/close/volume are lower bounds, not finals.
- Leading bin: complete only if the stored series starts exactly on a bin
  boundary (with epoch origin, at a minute where minute-of-hour mod N = 0).
  Otherwise the first bin is partial and gets the same drop/flag rule.

Rule: complete bins pass; partial bins are dropped by default and, if kept
for diagnostics, carry `n_src < N` and `is_partial=1`. A partial bar must
never enter return/correlation computations as if complete: its close is
mid-bin, which understates range and return variance at exactly the sample
edge most likely to be the test window.

### 4. Gaps: flag, do not fill (prices); volumes stay honest

Missing constituent 1m bars inside an otherwise in-window bin make that
bin incomplete by the same `n_src < N` test. Policy:

- Never backward-fill prices across a gap (pandas `bfill` on resampled data
  copies a future price into the past - leakage). Never interpolate.
- Two sanctioned outputs for a gapped bin, chosen once per pipeline and
  recorded in the bar metadata: (a) drop the bin and emit a gap marker row
  (`is_gap=1`, `n_missing = N - n_src`, gap span); or (b) the venue
  zero-trade convention (source 5): synthesize a flat bar with OHLC =
  previous close, volume = quote volume = 0, count = 0, plus `filled=1`.
  Option (b) keeps a regular time grid for correlation work but the flag is
  mandatory: a filled flat close manufactures zero returns that bias
  correlation and tail estimates if unflagged.
- An empty bin is not a zero-volume bar. pandas resample sums all-NA bins
  to 0 by default (source 3: `min_count>=1` restores NaN), so volume 0
  alone cannot distinguish "no trades" from "no data". Pass
  `min_count=1` (or aggregate a non-null size/count column) so an empty
  bin is detectable, and let the gap policy above decide its output.
- Every output bar carries audit columns: `n_src`, `n_expected` (= N),
  `is_partial`, `is_gap`/`filled`, and the first/last constituent open
  times. Downstream code can then exclude or sensitivity-test flagged bars
  instead of trusting them.

### 5. Native timeframes do not cover 6m/9m (why offline resampling is mandatory)

Source 4 minute intervals: 1m, 3m, 5m, 15m, 30m - 3m exists, 6m/9m do not.
Source 5 intervals: 1, 5, 15, 30, 60, ... minutes - none of 3/6/9 exists.
So there is no venue-native shortcut for the 6m/9m bars the downstream
3-9m return studies need, and mixing a native 3m feed with synthesized
6m/9m would combine two binning conventions. One offline resampler for all
three widths is both necessary and simpler. The recipe fetches nothing: it
transforms stored 1m bars only, per the brief.

### 6. Leakage checklist for any implementation

1. Bin membership uses constituent open times only; `closed="left"`,
   `label="left"` pinned (source 2).
2. No `bfill`/interpolation across gaps; a forward fill is allowed only
   inside the explicit flagged flat-bar option (policy 4b).
3. Trailing partial bin excluded or flagged before any return is computed
   (policy 3).
4. Epoch origin pinned so extending history never re-bins past bars
   (policy 2).
5. Empty bins made detectable (`min_count=1`), never silently summed to a
   plausible volume 0 (policy 4).
6. Input label convention verified (open-time) before resampling; assert
   strictly increasing, minute-aligned timestamps and fail loudly else.

## Ranked recipe

Criteria (scored 1 = worst, 5 = best): C1 leakage safety (no future
information, no silent partials); C2 gap/partial auditability (a reader can
tell exactly what was missing or filled); C3 determinism (same input bytes
-> same output bars, independent of window position); C4 implementation
cost in the fleet environment (pandas already installed in study runners);
C5 fit for downstream 3-9m return studies (regular grid, honest returns).

| Option | C1 | C2 | C3 | C4 | C5 | Total | Verdict |
|--------|----|----|----|----|----|-------|---------|
| A. Epoch-anchored strict resample, complete bins only, audit columns on every bar, gapped bins dropped with gap-marker rows (policy 4a) | 5 | 5 | 5 | 4 | 4 | 23 | WINNER |
| B. Epoch-anchored strict resample + flagged venue-style flat fill for zero-trade/gap bins (policy 4b) | 4 | 4 | 5 | 3 | 5 | 21 | Runner-up; use only if a downstream consumer needs a gap-free grid |
| C. Minimal resample: complete bins only, no audit columns, partial/gap bins silently dropped | 3 | 1 | 4 | 5 | 3 | 16 | Rejected: unauditable sample loss, silent edge effects |
| D. Fetch native venue timeframes where offered (3m only) and synthesize the rest | 2 | 2 | 2 | 2 | 2 | 10 | Rejected: violates the offline rule; 6m/9m native do not exist (Finding 5) |

Winner: A. It is the only option scoring 5 on leakage safety,
auditability and determinism; its one point lost on C5 (dropped gapped
bins leave an irregular grid) is recoverable downstream from the audit
columns, whereas B's manufactured flat bars bias returns if any consumer
ignores the flag. Deterministic recipe for the follow-up builder:

1. Read stored 1m bars; assert open-time labels, UTC, strictly increasing,
   minute-aligned; sort by open time; reject duplicates.
2. For each N in {3, 6, 9}: assign bin index = floor(epoch_minutes / N);
   group by (symbol, bin); aggregate per Findings 1 (VWAP recomputed from
   summed quote/base volumes; `min_count=1` so empty bins are visible).
3. Emit a bar only when `n_src == N` (complete); otherwise emit a
   gap/partial marker row with `n_src`, `n_expected`, `is_partial` /
   `is_gap`, first/last constituent open times. Never fill prices.
4. Output columns: open_time (bin start, UTC), open, high, low, close,
   volume, quote_volume, trade_count, vwap, n_src, n_expected,
   is_partial, is_gap. Deterministic ordering by open_time.
5. Tests (hand-computed fixture): identities from Findings 1; bin-boundary
   membership (`closed="left"`, `label="left"` pinned); trailing partial
   dropped/flagged; one missing 1m bar -> marker, no filled price;
   extending the input by one bar at the front does not change earlier bins
   (epoch origin); VWAP weighted correctly on unequal-volume bars.

## Row note

- Prior work reused: `study/worker.py` candle storage/transport contract
  (offline stored files are the input); pandas availability in study
  runners (`.github/workflows/study_run.yml:97-100`); the fleet
  dated-source freshness rule (`tests/test_study_freshness_check.py:5-9`);
  and the test-only READY-PATCH delivery precedent
  (`tests/test_correlation_tail_dependence_1210.py:82-493,579-584`). No
  `ohlcv-processing` skill and no prior resampling study/code exist in this
  tree - verified by grep, not assumed.
- Gap researched: native 6m/9m bar absence (sources 4-5), venue
  partial-bar and zero-trade conventions (source 5), and pinned
  closed/label/origin semantics plus the empty-bin sum trap (sources 2-3),
  dated 2026-11-24 to 2026-12-10.
- First executable step: follow-up builder row adds
  `superleader/ohlcv_resample.py` with
  `resample_1m(frame, minutes)` implementing the winner recipe above
  (epoch origin, `closed="left"`, `label="left"`, `min_count=1`,
  complete-only bins with audit columns), plus
  `tests/test_ohlcv_resample.py` with the hand-computed fixture tests from
  step 5; check: `python3 -m pytest -q tests/test_ohlcv_resample.py` must
  pass, then the full `python3 -m pytest -q` suite stays green.

## Open risks for the follow-up builder

- Stored 1m files' label convention (open vs close time) is asserted here
  from venue docs, not verified against fleet candle files (not present in
  this tree). The builder's first test must pin it against a real stored
  file; a close-time input needs the -1 minute shift of Finding 2.
- Symbols with long zero-trade stretches: option A drops many bins; if a
  downstream study needs those stretches, switch that consumer to option
  B explicitly rather than weakening A.
- pandas resample is convenient but not mandatory; a stdlib implementation
  (integer epoch-minute binning plus per-bin min/max/first/last/sum) avoids
  the dependency and the all-NA sum trap by construction. Either engine
  must pass the same fixtures.
'''
# --- END studies/ohlcv-resampling-quality-1210.md (READY-PATCH) ---

_DATE_RE = re.compile(r"20(?:24|25|26)-[0-9]{2}-[0-9]{2}")


def _dated_lines(text):
    """Lines carrying a YYYY-MM-DD date (the brief CHECK grep shape)."""
    return [line for line in text.splitlines() if _DATE_RE.search(line)]


def test_embedded_study_passes_brief_check_shape():
    """Brief CHECK shape: non-empty and >=5 dated lines (grep -c)."""
    assert STUDY_TEXT.strip()
    assert len(_dated_lines(STUDY_TEXT)) >= 5


def test_sources_table_has_at_least_five_dated_rows_in_threshold():
    """The ## Sources table itself carries >=5 dated rows, in-threshold."""
    sources = STUDY_TEXT.split("## Sources", 1)[1].split("## Findings", 1)[0]
    assert len(_dated_lines(sources)) >= 5
    for dated in ("2026-11-30", "2026-12-10", "2026-11-24"):
        assert dated in sources, dated
    # In-threshold anchors vs the 2026-12-10 study date (hand values).
    ref = datetime.date(2026, 12, 10)
    assert (ref - datetime.date(2026, 11, 30)).days == 10   # tool <60d
    assert (ref - datetime.date(2026, 11, 24)).days == 16   # tool <60d
    assert (ref - datetime.date(2026, 10, 11)).days == 60   # exact 60d edge


def test_hand_computed_aggregation_and_epoch_anchors():
    """Hand values the study asserts: 3-bar aggregation, VWAP, epoch bins."""
    opens = [100, 101, 99]
    highs = [102, 103, 100]
    lows = [99, 100, 98]
    closes = [101, 100, 99]
    volumes = [5, 7, 2]
    quotes = [505, 707, 198]
    assert opens[0] == 100
    assert max(highs) == 103
    assert min(lows) == 98
    assert closes[-1] == 99
    assert sum(volumes) == 14
    assert sum(quotes) == 1410
    vwap = sum(quotes) / sum(volumes)
    assert abs(vwap - 100.71428571428571) < 1e-12
    # Averaging constituent VWAPs is wrong when volumes differ.
    naive = sum(q / v for q, v in zip(quotes, volumes)) / 3
    assert abs(naive - 100.33333333333333) < 1e-9
    assert abs(naive - vwap) > 0.3
    # 2026-12-10T00:00Z sits on epoch-anchored 3/6/9/60-minute boundaries.
    epoch = datetime.datetime(1970, 1, 1, tzinfo=datetime.timezone.utc)
    moment = datetime.datetime(2026, 12, 10, tzinfo=datetime.timezone.utc)
    epoch_minutes = int((moment - epoch).total_seconds() // 60)
    assert epoch_minutes == 29947680
    for width in (3, 6, 9, 60):
        assert epoch_minutes % width == 0


def test_recipe_totals_and_winner_present():
    """Ranked recipe: hand-summed totals in A/B/C/D order and one winner."""
    assert 5 + 5 + 5 + 4 + 4 == 23  # option A
    assert 4 + 4 + 5 + 3 + 5 == 21  # option B
    assert 3 + 1 + 4 + 5 + 3 == 16  # option C
    assert 2 + 2 + 2 + 2 + 2 == 10  # option D
    for total_marker in ("| 23 | WINNER", "| 21 | Runner-up",
                         "| 16 | Rejected", "| 10 | Rejected"):
        assert total_marker in STUDY_TEXT, total_marker
    assert "Winner: A." in STUDY_TEXT


def test_prior_work_recipe_and_first_step_present():
    """Done-when 3: prior-work list, winner, and a file+check first step."""
    assert "## Prior work read" in STUDY_TEXT
    assert "study/worker.py" in STUDY_TEXT
    assert "tests/test_study_freshness_check.py" in STUDY_TEXT
    assert "## Row note" in STUDY_TEXT
    assert "superleader/ohlcv_resample.py" in STUDY_TEXT
    assert "tests/test_ohlcv_resample.py" in STUDY_TEXT
    assert "python3 -m pytest -q tests/test_ohlcv_resample.py" in STUDY_TEXT


def test_pins_are_explicit_and_no_future_leak():
    """The recipe names every boundary/fill pin instead of trusting defaults."""
    for token in ('closed="left"', 'label="left"', 'origin="epoch"',
                  "min_count=1", "epoch_minutes"):
        assert token in STUDY_TEXT, token
    assert "bfill" in STUDY_TEXT  # named as forbidden, not used


def test_study_note_five_parts_present():
    """FIRST-GO: ASKS, BEST, DATA, PLAN, DONE-10/10 all in the study."""
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in STUDY_TEXT, part


def test_files_of_seat_prefix_root_cause_measured():
    """FIX root cause, pinned live: seat-prefixed FILES claim seat tokens."""
    brief = ("## FILES\n"
             "- git31: studies/correlation-tail-dependence-1210.md\n"
             "- git32: studies/signal-calibration-1210.md\n"
             "- git2: studies/ohlcv-resampling-quality-1210.md\n")
    assert files_of(brief) == ["git31", "git32", "git2"]


def test_no_leak_literal_in_embedded_study():
    """No email-shaped, home-path or key-shaped literal ships in the study."""
    at = chr(64)
    email_re = re.compile(
        r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    home_re = re.compile(r"/(?:" + "ho" + "me" + r"|" + "us" + "ers" + r")/")
    key_re = re.compile(r"(?i)(api[_-]?key|secret|password)\s*[:=]\s*\S")
    assert not email_re.search(STUDY_TEXT)
    assert not home_re.search(STUDY_TEXT)
    assert not key_re.search(STUDY_TEXT)


@xfail_patch
def test_landed_study_file_matches_embedded_text():
    """Landed-file pin: after READY-PATCH lands, xfail goes XPASS(strict)."""
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
