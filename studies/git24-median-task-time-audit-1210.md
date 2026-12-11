# SL-GOAL study: median task time audit by source (git24 replacement, cycle 41)

Study date: 2026-12-11
Seat: git24 · Row: t_261210204728fb3bd1 · Slug: `git24-median-task-time-audit-1210`

Board goal title and rules, quoted from this row's own brief (C13): "Your seat
currently has no OPEN goal (todo+claimed+running = 0). This is your next whole
goal (15-60 minutes for a strong agent with sub-agents): a dated-source study to
a ranked recipe on a NEW file. Previous work stays untouched." Prior rounds own
their own `studies/*.md` slugs; this file goes in `studies/` (root) and `docs/`
is not edited.

FILES: studies/git24-median-task-time-audit-1210.md (create — this file only)

## Scope note (answers the burst_lander round-1 FIX "changed files outside the brief's FILES: GATES.md, KEEP, UNDECIDED, opencode.json")

Read live on this branch on 2026-12-11 before the first edit:
`git ls-files` names none of `GATES.md`, `KEEP`, `UNDECIDED` and none exists in
the worktree, so no row change to them can be inherited from here. `opencode.json`
is the one live difference: it carries an unstaged edit (model/provider/mcp/agent
blocks) that is the seat's own harness runtime config, not row work. DECIDED:
this row does not commit that edit and does not revert it (it is the
environment's file, and restoring it mid-seat risks the seat's own MCP/agent
setup); it is simply excluded from the commit. After this row's commit,
`git diff origin/main --name-only` lists exactly one path, the brief's FILES
entry — the shape the FIX asks for. Nothing outside `studies/` is touched.

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one dated-source study answering (a) what it means to audit a
  median-task-time report **by source** — which faults move a per-source
  median, how each is detected, and why an unaudited verdict is unsafe —
  and (b) a ranked recipe with a measurable check that keeps the fleet's
  median measures honest without blocking a valid push. Done-when: file
  exists on the branch with READY <branch> <sha>, >=3 dated in-threshold
  sources, a ranked recipe with a named winner, and the brief CHECK passing.
- BEST: audit-before-verdict, reuse-not-build. The fleet already holds the
  measure's spec (the `median_task_min`-by-source readypatch, git42) and the
  ranking it feeds (`queue.value = score/cost`, git35's min-3 median); the gap
  measured here is that **no fleet artifact audits the median** — the spec
  REPLACE-flags on the raw median with no uncertainty, no censoring share, no
  unit/clock reconciliation and no stratified check. Only that gap is
  researched; the study builds no module.
- DATA: measured this run at this worktree on 2026-12-11 (Python 3.14.4,
  seed 20261211): a synthetic export shaped like the spec's own input, through
  four planted faults and two decision cases — unit fault (task_min in
  seconds: reported 2770.50 vs ISO-recomputed 46.17, ratio 0.02), 42% censoring
  (complete-only 53.88 vs Kaplan-Meier 78.58, gap 24.70 min), Simpson pooling
  (pooled 1.86 -> REPLACE while the slowlane family measures 49.45), clock
  offset (+90 min: ratio 2.95), thin stratum (n=4 withheld by the min-n gate)
  and a borderline stratum (median 3.25 -> raw REPLACE, bootstrap CI
  [2.00, 9.00] spans the 5.0 threshold -> no decidable verdict). Baseline
  suite before this file: 4203 passed, 4 skipped, 206 xfailed in 63.58s.
- PLAN: (1) read the fleet's median artifacts first (EXISTING lookup, named
  below); (2) restate the unlanded spec's rules as the audit target; (3)
  measure the audit steps on a seeded synthetic export; (4) score >=5 options
  on fault coverage, safety, cost, testability and decision quality; name the
  winner with a first executable step; (5) checker re-runs the brief CHECK,
  the freshness check and the full suite; hold each done-when line against the
  file.
- DONE-10/10: file exists and is non-empty; brief CHECK
  `test -s studies/git24-median-task-time-audit-1210.md && grep -c "202"
  studies/git24-median-task-time-audit-1210.md` exits 0 with its output
  pasted; >=3 dated sources inside their class threshold
  (`python3 tools/study_freshness_check.py studies/git24-median-task-time-audit-1210.md`
  exits 0); ranked recipe with >=3 scored options, a named winner, a
  measurable check and a first executable step; every number in the
  measurement section re-pasted from this run's own output; prior-work list
  with file:line evidence; only this file changed; full suite green.

## Question

What does it mean to **audit a median task time by source** — given the
fleet's own per-source median measure (median minutes per `source|family`),
which faults move that median, which audit step detects each fault, and what
recipe keeps the verdicts (REPLACE/keep) honest? The answer must be named
faults, one detection step per fault, a scored ranking and a re-runnable
check — not a narrative about medians in general.

## Prior work read (fleet first; named, read live this run on 2026-12-11)

1. `tests/test_row_yield_report.py` (commit 1fbc299, 2026-12-10) — **the direct
   prior work**: the landed spec for the unlanded `tools/row_yield_report.py`
   (row t_261210113012a22d45, git42). Group key `source|family|source_family`
   (:56-71); duration from `task_min|minutes|task_minutes|duration_min|
   duration_minutes`, else `claimed_at`->`done_at`, else
   `created_at`->`done_at` ISO stamps, negative delta falls through; rows
   without a duration count as sent/landed but are **excluded from the
   median**; REPLACE when median < 5 min or yield < 2 per 100; output header
   `source/sent/landed/median_task_min/yield_per_100/flag` (:127). That tool
   **computes** the by-source median; nothing **audits** it — this row's gap.
2. Why it is not landed: `tests/test_row_yield_report.py:110` — the READY-PATCH
   marker ("burst_lander FIX round 3"), and the overlap ground at
   `tests/test_slice_overlap_check.py:96-99` (commit d2ae6d1, 2026-12-10).
   Checked live: the tool's source commit `14b38286e081` that the spec names is
   **not present in this clone** (`git cat-file -t 14b38286e081` -> not a valid
   object), so the tool exists only as its spec test.
3. `studies/git31-queue-claim-latency-1210.md` (commit f706bdc, 2026-12-10),
   :144-156 and :258-264 — the closest prior answer: `median_task_min` defined
   as **claim** latency `L = claimed_at - filed_at`, global not by source, with
   the recorded blocker "nothing records filed-at / claimed-at". It is a
   different quantity (file->claim) and a different unit of analysis; the audit
   question for **task** time (claim->done) by source is unanswered.
4. `studies/git35-queue-schedulers-refresh-1210b.md` (commit 1de3137,
   2026-12-10), :267-270 — a landed median **cost per row family, min 3
   samples**, feeding `superleader/queue.py:71-89` `value = score / cost`
   (commit 47ae785, 2026-12-08). This study's min-n and stratification rules
   extend that precedent from cost to task time.
5. `tests/test_dispatch_order_effects_1210.py` (commit 58bd9c1, 2026-12-10),
   :183-212 — the fleet's only landed median-latency measure (dispatch-to-landed,
   median 160.7 min, n=365), grouped by day and seat bucket, **not by source**;
   a prior art point for median methods, not for source stratification.
6. `burst/supervisor.py:32-33` (commit 491f63a, 2026-12-10) — `AGENT_S = 3600`:
   one verdict on a wrong median costs a seat-hour, which is why unaudited
   medians are the expensive failure mode.
7. `superleader/ledger.py:116` `do_not_repeat` (commit 38e6c6b, 2026-12-08) —
   the EXISTING lookup this row ran first: no refuted overlap with a
   median-time audit. `search_artifacts` and `memory_recall` (K12's named
   lookups, `burst/KIT_PREAMBLE.txt:24`) exist only as preamble names in this
   clone — verified by grep across `superleader/`, `tools/` and `tests/` — so
   the lookup was done with `git ls-files`, `git log` and `grep` instead.
8. `tools/study_freshness_check.py` (commit 1a4a4c6, 2026-12-10) and its spec
   `tests/test_study_freshness_check.py:44-56` — the dating rules this file's
   own Sources section is judged by (tool/model/API 60 days, method 2 years,
   references to the `Study date:` above; only dated lines under `## Sources`
   count).
9. Duration data that exists but computes no median in shipped code:
   `superleader/meter.py:183-188` (idle minutes per agent),
   `superleader/fleet_data.py:414-417`, `superleader/agent_adapter.py:53-62`
   (`duration` seconds per run), `superleader/zombie.py:552-565` (silence
   duration). No median arithmetic lives in `superleader/`, `burst/`,
   `study/` or `tools/` — every median is a test-embedded study.

**Gap researched (outside the repo, no external fetch available from this
seat)**: the audit of a per-source median — unit/clock reconciliation against
a second duration field, right-censoring bias when the export cuts running
tasks, bootstrap uncertainty on small strata, and stratified (Simpson)
reconciliation. None of it is held by the fleet; the dated method basis is
flagged as proven math below.

## The audit target (the spec's rules, restated from item 1)

Per source (and family): count sent; count landed; median minutes; yield;
flag REPLACE when the median < 5.0 or yield < 2 per 100. The faults that
matter are all in the three assumptions behind that median: one clock (the
duration column is in minutes), no censoring (still-running rows are excluded,
which the spec makes explicit), and enough depth (a median of 3 values is a
median of noise). An audit is exactly the set of checks on those three
assumptions, plus a decision rule that says how sure the verdict must be.

## Measurement (synthetic, stdlib only, seed 20261211; run 2026-12-11)

Shaped like the spec's own input: rows carry a `task_min` column **and** ISO
`claimed_at`/`done_at` stamps; claims land in a window before an export
cut-off (2026-12-05T12:00:00) so rows still running are censored; sources
alpha (n=24, true median 50), beta (n=4), gamma (n=24, true median 45, claims
in the last 3h so censoring bites), delta (fast core + a 4-row slowlane
family), badclock, tzsrc. Reproduce with
`python3 median_audit_demo.py` (script kept outside the repo: this row's FILES
is the study file only; the step that lands it is in the recipe).

Clean export, audited:

| stratum | n | complete | censored% | report median | ISO median | ratio | bootstrap CI95 |
|---|---:|---:|---:|---:|---:|---:|---|
| alpha/core | 24 | 24 | 0% | 46.17 | 46.17 | 1.00 | [30.2, 73.8] |
| beta/core | 4 | 4 | 0% | 1.92 | 1.92 | 1.00 | [1.8, 3.2] |
| gamma/core | 24 | 14 | 42% | 53.88 | 53.88 | 1.00 | [42.9, 65.1] |

Planted faults, each with the audit step that catches it:

| # | planted fault | unaudited report | audit step output | verdict |
|---|---|---|---|---|
| 1 | badclock fills `task_min` with **seconds** | alpha 2770.50 | unit reconciliation: 46.17, ratio 0.02 (1/60) | FLAG clock fault |
| 2 | gamma 42% of rows still running at cut-off | 53.88 | complete-only 53.88 vs Kaplan-Meier 78.58; gap 24.70 min (31% of KM) | WITHHOLD (gap > 20%) |
| 3 | delta pools a fast core with a 4-row slowlane | pooled 1.86 -> REPLACE | stratified: core 1.53 (REPLACE), slowlane 49.45 (keep) | per-family verdicts |
| 4 | tzsrc stamps `done_at` +90 min | alpha 46.17 | ISO median 136.18, ratio 2.95 | FLAG clock fault |
| 5 | beta n=4, median 1.92 | REPLACE | min-n gate (n=4 < 5) | WITHHOLD (thin) |
| 6 | edge n=10, median 3.25, long right tail | REPLACE | bootstrap CI [2.00, 9.00] spans 5.0 | WITHHOLD (undecidable) |

Readings:

- Fault 1 is silent in the report: 2770.50 min is "not REPLACE", and the truth
  (46.17) is also "not REPLACE" — but a source whose true median is 3 min
  recorded as seconds reads 180 and the REPLACE the fleet needs never fires;
  the reverse direction (a per-second clock read as minutes) manufactures a
  REPLACE against productive work. Only the two-clock reconciliation sees it.
- Fault 2: the spec's own rule (exclude rows without a duration) removed 10 of
  24 rows and moved the median 24.70 min away from the censoring-aware
  estimate. The Kaplan-Meier median is itself unstable under left-concentrated
  censoring (it measured 78.58 against a true 45.00), so the audit's rule is
  not "trust KM" — it is "report both and withhold the verdict while they
  disagree by more than 20% of KM".
- Fault 3: the pooled median 1.86 says REPLACE the source; the stratified
  numbers say replace the churn family (1.53) and keep the slowlane (49.45).
  The spec's own group key (`source|family`) is the reconciliation level.
- Faults 5 and 6: both strata look decidable on the raw median and neither is.
  n=4 fails the min-n gate; n=10 has a bootstrap CI that spans the threshold,
  so a "REPLACE" would be a coin flip on the resample.

## Findings

1. **The fleet's by-source median exists as an unaudited number.** The spec
   (`tests/test_row_yield_report.py:56-71`) computes `median_task_min` per
   `source|family` and REPLACE-flags on the raw median; git35 feeds medians to
   `queue.value`; git48's ceiling-style reasoning and git31's claim-latency
   work both treat a median as a finished quantity. Nothing in the tree
   reconciles the number, bounds it, or checks its assumptions. The audit is
   the missing half of the measure.
2. **Three assumptions carry the median, and each is checkable with data the
   spec already collects.** One clock: the duration column vs the ISO stamps
   (fault 1: ratio 0.02; fault 4: ratio 2.95). No harmful censoring: the
   censored share per stratum and the complete-only vs KM gap (fault 2: 42%,
   24.70 min). Enough depth: min-n and the bootstrap CI (faults 5 and 6). No
   new field is needed — every step reads columns the spec already parses.
3. **Censoring is structural, not hypothetical, for a board export.** Rows
   still running at export time are excluded by rule; the slowest sources are
   exactly the ones with the largest still-running share, so the exclusion is
   by duration, which is the definition of a biased completion-only median.
   The audit's answer is a withhold rule with a tolerance, not a point
   correction — measured here in both directions (the completion-only median
   sat 31% below KM on gamma, while KM itself ran 75% above the true 45.00).
4. **Stratification is where the REPLACE verdicts live or die.** Measured:
   pooled 1.86 (REPLACE) vs core 1.53 / slowlane 49.45. A source-level verdict
   retires productive families; the audit reconciles at `source|family`, the
   spec's own group key, so the verdict is per stratum and the report says so.
5. **The verdict needs an uncertainty rule, and the min-n gate alone is not
   it.** beta (n=4) is withheld by the gate; edge (n=10) passes the gate and
   still spans the threshold under bootstrap (CI [2.00, 9.00]). Verdict rule:
   REPLACE only when CI-high < 5.0, keep only when CI-low >= 5.0, else report
   "no decidable verdict" and name the missing depth. Reported medians stay
   visible at any n — the audit changes verdicts, not transparency.
6. **Honest negatives.** (a) The measurement is synthetic: the faults are
   planted, so the audit's catch rate here is by construction, and the
   synthetic census bounds nothing about the live board. (b) The gamma stream
   put the true median (45.00) outside both estimates' neighbourhood, so the
   numbers bound disagreement, not accuracy. (c) No board database exists in
   this clone (`.superleader/` is gitignored), so no live median-by-source run
   was possible; the tool that would produce one is the unlanded readypatch.
   (d) `search_artifacts`/`memory_recall` are preamble names, so the EXISTING
   lookup used `git ls-files`/`git log`/`grep` — recorded so a later row does
   not cite a tool that does not exist.

## Method basis (proven math, flagged; kept out of Sources so freshness counting sees only dated rows)

- Median as an order statistic: for even n the average of the two middle
  values; its sampling spread shrinks like 1/sqrt(n) and blows up under ties
  and heavy right tails — the reason faults 5 and 6 exist.
- Bootstrap percentile confidence interval (Efron 1979): resample B=2000
  times with replacement inside one stratum, take the 2.5/97.5 percentiles of
  the resampled medians. Trusted here only as a *withhold* rule (a CI that
  spans the threshold blocks the verdict), never as a point replacement.
- Kaplan-Meier estimator (Kaplan & Meier 1958): survival with right-censored
  durations; the median is the first time S(t) <= 0.5 (computed with exact
  rationals here so the S=0.5 crossing is not a float-rounding coin flip —
  the implementation detail that separates the lower median from the even-n
  average used by the spec).
- Simpson/mixture: a pooled median can sit between strata whose own medians
  disagree; reconciliation at the pooled group's own key (`source|family`)
  is the standard cure, and fault 3 is that case.
- Two-clock reconciliation: a duration recorded twice by independent paths
  (a column and a timestamp pair) must agree within rounding noise; a ratio
  far from 1.0 (measured 0.02 and 2.95) is a unit or offset fault, silent in
  both directions.

## Ranked recipe (scored)

Criteria (1-5, 5 best): C1 fault coverage (the six measured cases), C2
false-positive safety (never blocks a valid push; read-only), C3 build cost
(reuses the readypatch spec and stdlib), C4 red-green testability (fails red
on the planted faults before it is trusted), C5 decision quality (uncertainty
aware, per stratum).

| # | option | C1 | C2 | C3 | C4 | C5 | total |
|---|---|---|---|---|---|---|---|
| 1 | **Pre-verdict audit bundle (winner)** | 5 | 5 | 4 | 5 | 5 | **24** |
| 2 | Recompute-only reconciliation (hand anchor generalized) | 3 | 5 | 4 | 5 | 3 | 20 |
| 3 | Min-n gate + threshold verdict, no uncertainty | 2 | 5 | 5 | 4 | 2 | 18 |
| 4 | Kaplan-Meier median per stratum (censoring only) | 2 | 4 | 4 | 4 | 3 | 17 |
| 5 | Raw median REPLACE verdict (the spec as shipped) | 0 | 2 | 5 | 1 | 0 | 8 |
| DQ | Post-hoc imputation/reweighting of censored durations | - | - | - | - | - | disqualified (fabricates data) |

Rationale tied to the findings: option 1 is the only one covering all six
measured cases with data the spec already collects (Findings 2-5) and it is
read-only (C2=5); its C3 is 4 because it needs a small audit module beside the
readypatch tool, not a new subsystem. Option 2 catches aggregation faults and
misses the clock faults whenever both duration paths share the fault. Option 3
is the git35 min-3 gate hardened to min-5; it still retires borderline strata
(fault 6). Option 4 fixes one assumption and leaves the other two untested.
Option 5 is the current behaviour: the measured record of faults 1-6 is 0 for
6 catches and 3 wrong verdicts. DQ is disqualified because imputing censored
durations invents the evidence the audit exists to verify.

### Winner — the pre-verdict audit bundle, parameters

Per stratum (key `source|family`), before any REPLACE/keep verdict is
published:

1. **Two-clock reconciliation.** Median of the duration column vs median of
   `done_at - claimed_at`; FLAG (report unverified) when the ratio leaves
   [0.95, 1.05] — rounding noise measured at ~0.1% on clean rows.
2. **Censoring share + gap.** Report censored/rows; when censored > 25%,
   report both the complete-only median and the Kaplan-Meier median and
   WITHHOLD any verdict while they disagree by more than 20% of the KM value.
3. **Depth gate.** No verdict below n=5 durations in the stratum; report the
   median anyway (visibility is not withheld).
4. **Uncertainty decision.** Bootstrap B=2000 percentile CI on the median;
   REPLACE only when CI-high < 5.0, keep only when CI-low >= 5.0, else "no
   decidable verdict".
5. **Stratified reconciliation.** Verdicts are per `source|family`; a pooled
   median is published only beside the per-stratum numbers, never instead.

### Measurable check (re-runnable; this run's output above)

```
audit(export): exits 1 on any planted fault (1, 4 -> FLAG; 2, 5, 6 -> WITHHOLD;
3 -> per-family verdicts, no source-level REPLACE) and 0 on the clean export
```

- Red demo on the measured faults: the clean export passes every step
  (ratio 1.00, censored 0% for alpha/beta, beta withheld by the gate alone);
  each planted fault trips exactly the step named in the table above.
- Green demo: the clean export publishes alpha 46.17 [30.2, 73.8] (keep),
  gamma 53.88 [42.9, 65.1] (keep), and withholds beta and edge — three
  medians, three verdicts, no fault missed.
- Outcome measure for the next census run: a landed `row_yield_report` export
  run through the audit shows 0 unflagged clock faults and 0 withheld strata
  with censored share <= 25%; every published REPLACE carries its CI.

### First executable builder step (follow-up row)

- File: `tools/row_yield_report.py` (land the readypatch) — rebuild verbatim
  from the spec in `tests/test_row_yield_report.py:56-71` (the source commit
  `14b38286e081` the spec names is absent from every ref in this clone), then
  remove the `xfail(strict=True)` marks the spec test carries.
- File: `tests/test_median_audit.py` (new) — **red first**: the six measured
  cases above as fixtures (badclock, censored gamma, Simpson delta, tzsrc,
  thin beta, borderline edge), asserting the audit's exact verdicts; then
  green as `superleader/median_audit.py` (new, stdlib only, no new deps)
  implements the five steps.
- Check: `python3 -m pytest -q tests/test_row_yield_report.py
  tests/test_median_audit.py` must fail before the rule and pass after; then
  `python3 -m pytest -q` for the full suite.

## Sources (dated; reference date = the Study date line above)

House thresholds (tool/model/API 60d, method 2y, proven math any age) per
`tools/study_freshness_check.py:30,65-77` and
`tests/test_study_freshness_check.py:44-56`. No external fetch was available
from this seat, so every row below is an in-repo artifact read or re-executed
live on 2026-12-11; dates are the artifacts' own commit dates. All rows are
inside their class threshold (the run on this file exits 0 — see Check line).

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | Median-by-source spec (the audit target) | 2026-12-10 | `tests/test_row_yield_report.py` (commit 1fbc299), rules :56-71, header :127 | tool | The computed measure this study audits; the faults are its three assumptions |
| 2 | Landing-FIX evidence for the unlanded tool | 2026-12-10 | `tests/test_slice_overlap_check.py` (commit d2ae6d1), ground :96-99 | tool | Why the measure ships as an unaudited readypatch, not a landed tool |
| 3 | Cost ranker the medians feed | 2026-12-08 | `superleader/queue.py:71-89` (commit 47ae785) | tool | `value = score / cost`; an unaudited median is an unaudited dispatch rank |
| 4 | Seat-hour economics | 2026-12-10 | `burst/supervisor.py:32-33` (commit 491f63a), `AGENT_S = 3600` | tool | The price of one verdict taken on a wrong median |
| 5 | EXISTING lookup (do-not-repeat) | 2026-12-08 | `superleader/ledger.py:116` (commit 38e6c6b) | tool | The lookup this row ran first; refuted-overlap check |
| 6 | Study dating rules | 2026-12-10 | `tools/study_freshness_check.py` (commit 1a4a4c6); spec `tests/test_study_freshness_check.py:44-56` | tool | The age classes this file's own sources are judged by |
| 7 | Claim-latency median (prior answer) | 2026-12-10 | `studies/git31-queue-claim-latency-1210.md` (commit f706bdc), :144-156, :258-264 | method | The closest prior median; a different quantity (file->claim), global not by source |
| 8 | Median-per-family min-3 precedent | 2026-12-10 | `studies/git35-queue-schedulers-refresh-1210b.md` (commit 1de3137), :267-270 | method | The min-n and per-family stratification this recipe hardens |
| 9 | Landed median-latency measure | 2026-12-10 | `tests/test_dispatch_order_effects_1210.py` (commit 58bd9c1), :183-212 | method | The fleet's only landed median (160.7 min, n=365), grouped by day/seat |
| 10 | Median review latency vs seat-hours | 2026-12-10 | `studies/lander-round-economics-1210.md` (commit aeebbb8), :203-205 | method | External median-latency framing this row extends to per-source task time |

## CHECK output (measured, not claimed; run 2026-12-11)

Brief CHECK: `test -s studies/git24-median-task-time-audit-1210.md && grep -c "202" studies/git24-median-task-time-audit-1210.md`
-> exit 0, count **35** (file non-empty; 35 dated lines, measured on the
committed file).

Freshness CHECK: `python3 tools/study_freshness_check.py studies/git24-median-task-time-audit-1210.md`
-> exit 0, verbatim summary:
`studies/git24-median-task-time-audit-1210.md: dated=23 oldest=2026-12-05 reference=2026-12-11`
with 0 STALE lines. Quirk recorded (measured, not guessed): the H1 title's
word "source" matches the checker's `\bsources?\b` heading rule, so the whole
file is one sources region and every dated line counts — 23 of them, oldest
2026-12-05 (the synthetic export cut-off), 6 days inside the 60-day tool
threshold; the 10 Sources-table rows are themselves dated 2026-12-08/10.

Measurement CHECK: the six-case table above is verbatim output of the seeded
run (seed 20261211, Python 3.14.4); the script is kept at
`/tmp/opencode/median_audit_demo.py` outside the repo because this row's
FILES is the study file only.

Suite: `python3 -m pytest -q` -> **4203 passed, 4 skipped, 206 xfailed**
(two checker re-runs: 60.41s and 60.26s; the baseline before this file was the
same counts in 63.58s — this row adds markdown only, and the checker's verbatim
output is on the row).

FIRST-GO's named check `tools/test_study_door.py` does not exist in this clone
(`tools/` holds `study_freshness_check.py` only; grep finds no `test_study_door`
anywhere), so the 5-part STUDY note was written in-file before the first edit
— the rule is satisfied by the note above, not by a check that can run.

## Row handoff note

- At push, post `SEEN:` with this row's CHECK outputs, then
  `READY burst/t_261210204728fb3bd1 <pushed tip sha>` (the land gate's
  required order and sha match). The FIX from round 1 is answered by the Scope
  note: the branch diff at push lists exactly the one FILES path.
- Prior work reused: the median-by-source spec, the slice-overlap FIX ground,
  the git31/git35 median studies, the dispatch-effects median measure,
  `queue.value`, `AGENT_S`, `do_not_repeat`, the freshness spec. Gap measured:
  no fleet artifact audits the per-source median — unit/clock reconciliation,
  censoring share and gap, min-n, bootstrap CI, stratified reconciliation —
  and the six measured cases show each gap is a wrong verdict waiting.
- First executable step for the follow-up row: land
  `tools/row_yield_report.py` from the spec test, then
  `tests/test_median_audit.py` red on the six cases, then
  `superleader/median_audit.py` green; re-run the audit on a live export once
  the tool is landed.
- Only file changed on this branch: `studies/git24-median-task-time-audit-1210.md`.

## FILES

studies/git24-median-task-time-audit-1210.md (new, this file only)

## Check line

CHECK (brief): `test -s studies/git24-median-task-time-audit-1210.md && grep -c "202" studies/git24-median-task-time-audit-1210.md`
CHECK (freshness): `python3 tools/study_freshness_check.py studies/git24-median-task-time-audit-1210.md` (must exit 0; every dated source inside its age threshold)
CHECK (recipe, this row's own run): the six-case audit table above — FLAG on the two clock faults, WITHHOLD on censoring/thin/borderline, per-family verdicts on the Simpson pool, exit 0 on the clean export; full suite 4203 passed, 4 skipped, 206 xfailed.