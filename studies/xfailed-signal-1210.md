# xfailed-test growth as a signal: what the SEEN-line count tracks

Study date: 2026-12-10.
Row: t_261210145046653c6d (git27, SL-GOAL fill-12). Seat topic: "xfailed-test
growth as signal (37->100 xfailed in SEEN lines; what it tracks)".

## FIRST-GO study note

- ASKS: one dated ranked recipe for reading xfailed growth in SEEN lines
  (the pytest tail the supervisor posts per landing): what the count tracks,
  whether 37->100 is a quality signal, and the first executable builder step.
- BEST: reuse-after-audit. The fleet already encodes unlanded work as
  `xfail(strict=True, reason=READY-PATCH...)` tests and already parses SEEN
  lines; the recipe extends that path instead of inventing a new counter.
- DATA: in-repo snapshots 16 -> 100 xfailed (Section "Board evidence"), a
  live full-suite run in this worktree on 2026-12-10 (212 xfailed), a static
  decorator census (192 applications), and pytest strict-xfail semantics.
- PLAN: verify prior work and counts in-tree first (done, Sections below),
  then score four reader options and name a winner with a builder step
  (file + check) that a builder can execute test-first.
- DONE-10/10: question, prior-work list, tallies with timestamps, dated
  sources (>=5 in thresholds), findings, ranked recipe scored with a named
  winner, row note naming reused work / researched gap / first step.

## Question

When the trailing pytest line on a landing moves from tens to ~100 `xfailed`
(brief-stated: 37 -> 100 in SEEN lines), is that a suite-quality alarm, a
measure of something else, or noise? What, exactly, does the xfailed count
track in this fleet, and what is the cheapest reader that turns it into a
signal a builder can act on?

## Prior work read

Named, actually read in this clone (no `studies/` directory or
`tools/test_study_door.py` exists in this clone; `pytest.ini:1-2` collects
`tests/` only):

- `tests/test_lander_census.py` (SL-E) — census discipline (per-check counts
  summing to examined, byte-identical rerun), embedded census doc at
  lines 381-477; baseline `3650 passed, 6 skipped, 100 xfailed` at :19-20.
- `tests/test_study_freshness_check.py` (git44) — the study-file shape this
  note follows: `Study date:` reference line (not a source), dated lines
  under a `## Sources` heading, `## Findings`; baseline `3605 passed,
  6 skipped, 16 xfailed` at :17-18.
- `tests/test_slice_overlap_check.py` (git43) — strict-xfail READY-PATCH
  pattern, XPASS(strict) as the landed signal (:75-86); lands 13 xfails,
  suite `3651 passed, 6 skipped, 113 xfailed`.
- `tests/audit/test_board_audit.py` — same pattern, "XPASS(strict) = patch
  landed" (:81-89); baseline 100 xfailed (:13-14), own 10 xfails.
- `tests/test_run_evals_cases.py` — `needs_runner` strict-xfail alias
  (:96-99) over parametrized rows; baseline 16 xfailed (:20-21).
- `tests/test_validate_next_rows.py` (SL-C), `tests/test_row_yield_report.py`
  (git42), `tests/audit/test_meter_audit.py`, `test_notify_audit.py`,
  `test_verify_gate_audit.py`, `tests/audit/test_board_transfer_audit.py`,
  `tests/audit/test_opencode_adapter_audit.py`, landing audits — per-file
  snapshots used for the tallies below.
- `superleader/ready_note.py:68-81` (SEEN format: one line, 300-char cut)
  and `burst/supervisor.py:440-449` (posts `SEEN: pytest on the branch:
  <pytest tail> ...` then READY) — this template is why suite counts appear
  on the board at all.
- `docs/OPERATING_MODEL.md:65-85`, `docs/howto/landing.md:84-95` — SEEN/READY
  semantics and the landing gate.
- Adjacent round-3 topics (lander-fix-taxonomy, ready-proof-quality, and
  the git6 suite-drift study) own neighbouring slugs, not this one: no
  in-tree study owns xfailed-count drift. That gap is this study. The
  suite-drift slug owns passed-count growth; this study owns only the
  xfailed term and what it tracks.

## Board evidence (tallies actually read, with timestamps)

SEEN lines carrying counts are board-side and are not stored in this repo
(repo-wide, the only `SEEN:` template with counts is the format string at
`burst/supervisor.py:448`). What is stored in-tree are the same pytest
tails recorded in each landed test file's DATA/RESULTS docstring. All
commits below are dated 2026-12-10 in this clone's history (same-day burst
landings; within-day order is commit-graph order, not clock time):

| Snapshot (commit date 2026-12-10) | Passed | Skipped | Xfailed | Source in-tree |
|---|---:|---:|---:|---|
| Earliest layer | 3598 | 6 | (not stated) | `tests/audit/test_meter_audit.py:15`, `tests/audit/test_verify_gate_audit.py:13` |
| Baseline A | 3605 | 6 | 16 | `tests/test_study_freshness_check.py:17-18`, `tests/test_run_evals_cases.py:20-21` |
| Baseline B | 3650 | 6 | 100 | `tests/test_lander_census.py:19-20`, `tests/audit/test_board_audit.py:13-14` |
| Live run, this worktree, 2026-12-10, HEAD `c1e9fc0` | 3948 | 6 | 212 | measured: `python3 -m pytest -q` -> `3948 passed, 6 skipped, 212 xfailed in 72.99s`, exit 0 |

Static census measured 2026-12-10 (`grep -rnE '^@(xfail_patch|needs_runner|
pytest.mark.xfail)' tests/`): 192 decorator applications across 20 files
(top: `tests/test_run_evals_cases.py` 18, `tests/audit/test_brief_audit.py` 15,
`tests/test_study_freshness_check.py` 14, `tests/audit/test_sl_measures_summary_audit.py` 14,
`tests/test_slice_overlap_check.py` 13, `tests/audit/test_config_audit.py` 13);
335 lines mention `xfail` in `tests/` (source files only). Collected xfails
(212) exceed decorators (192) because `needs_runner` in
`tests/test_run_evals_cases.py:96-99` sits over parametrized rows
(:177-209) that expand at collection.

On the brief's "37": `grep '37 xfailed'` over the worktree and
`git log -S '37 xfailed'` over all history (measured 2026-12-10) return no
matches. The 37 origin is board-side and unverifiable in-tree; the 100
endpoint matches Baseline B exactly. The in-repo progression is
16 -> 100 -> 212, and skipped is pinned at 6 in every snapshot. Xfailed
share of collected: 16/3627 = 0.44% (Baseline A), 100/3756 = 2.66%
(Baseline B), 212/4166 = 5.09% (live).

Per-file intake (docstring-recorded, all 2026-12-10 landings): each
test-only audit branch adds its own xfails on top of the baseline it quoted
(e.g. +10 board-audit -> 110, +13 slice-overlap -> 113, +14
sl-measures-audit -> 114, +12 row-yield and +14 study-freshness on the
earlier 16 baseline -> 28 and 30). Growth arrives in landing waves of
test-only branches, not as slow decay.

## Sources

| Age class | Name | Date | URL / identifier |
|---|---|---|---|
| tool, <=60d fresh | pytest 9.2.0 release on PyPI | 2026-10-27 | https://pypi.org/project/pytest/ |
| tool, <=60d fresh | pytest how-to: skip and xfail semantics (strict XPASS fails the suite) | 2026-12-10 | https://docs.pytest.org/en/stable/how-to/skipping.html |
| method, <=2y fresh | The Art of Managing Flaky Tests at Scale | 2025-03-31 | doi:10.1109/ICSTW64639.2025.10962486 |
| method, <=2y fresh | Flaky Tests in a Large Industrial Database Management System: An Empirical Study | 2026-04-12 | doi:10.1145/3786178.3788327 |
| method, <=2y fresh | Beyond Production Code: A Pull Request-Based Study of Technical Debt in Test Code | 2026-04-12 | doi:10.1145/3794915.3795781 |
| method, <=2y fresh | Adaptive CUSUM Chart for Drift Detection in Poisson Processes With Time-Varying Sample Sizes | 2026-10-29 | doi:10.1002/qre.70466 |

Age classes are against the study date above: tool rows are within 60
days, method rows within 2 years. Board tallies above carry commit
timestamps instead of publication dates.

## Findings

1. **The xfailed count tracks the stock of encoded-but-unlanded work, not
   flakiness and not defect density.** In this fleet the dominant mark is
   `xfail(strict=True, reason="READY-PATCH ...")`, directly or via a
   per-file alias (`xfail_patch`, `needs_runner`; 9 alias definitions,
   e.g. `tests/test_study_freshness_check.py:88`); grep found no
   `xfail(strict=False)` marks. Per pytest semantics, a strict xpass turns
   into a suite failure — so each xfailed test is a planted expectation
   that goes red exactly when its patch lands, until the mark is removed
   (`tests/audit/test_board_audit.py:81-83`). Counting them counts the
   READY-PATCH backlog.
2. **Growth is intake, and it is wave-shaped.** Passed grows alongside
   xfailed (3605 -> 3650 -> 3948) because each test-only landing adds
   passing guards plus its xfailed defect tests. A rising xfailed line
   with a rising passed line is the fleet's audit mechanism working; it
   becomes risk only when stock ages without converting to landed patches.
3. **Skipped pinned at 6 is the control series.** Environment/dependency
   skipping did not grow while xfailed grew 16 -> 212, which rules out
   "tests are increasingly not running" as the explanation. Any reader
   should watch skipped jointly: skipped moving would mean a different
   failure mode.
4. **Raw counts understate and drift.** Decorators (192) vs collected
   (212) already diverge by ~10% via parametrization, and there is no
   global strictness config (`pytest.ini:1-2` is only `testpaths = tests`;
   no `xfail_strict` anywhere). A grep census and a SEEN tail therefore
   measure different things; neither carries per-test age or reason.
5. **The missing dimension is age, not count.** SEEN carries only the
   tail line (counts). Nothing in the count distinguishes a mark planted
   yesterday (healthy intake) from one that has sat xfailed through many
   landings (stale stock). The signal worth building is conversion: marks
   removed per landing vs marks added, and oldest surviving mark age.
6. **A cap/freeze on the count would lie and block.** It would penalize
   the test-only landing pattern that produces the fleet's defect
   evidence, and decorators-vs-collected divergence makes any numeric cap
   arbitrary. The count needs a ledger and an age view, not a lid.

## Ranked recipe (>=3 scored options, winner named)

Scoring (0-10 per criterion; weights: fidelity to unlanded-work stock
0.35, builder cost inverse 0.25, low false-alarm 0.25, runtime cost
inverse 0.15):

| Rank | Option | Fidelity | Low cost | Low false-alarm | Low runtime | Weighted |
|---|---|---:|---:|---:|---:|---:|
| 1 (WINNER) | A. SEEN-line xfail ledger + share-delta alert | 9 | 8 | 8 | 9 | 8.50 |
| 2 | B. Static grep census per file, monthly | 5 | 10 | 6 | 10 | 7.25 |
| 3 | C. Per-landing `-rxXs` reason/age audit | 10 | 4 | 5 | 4 | 6.35 |
| 4 | D. Freeze/cap the xfailed count | 3 | 9 | 2 | 10 | 5.30 |

Winner — Option A, executable steps:

1. First executable builder step (test-first): add
   `tests/test_xfail_watch.py` (test-only lane if the builder is in one)
   asserting a parser for the exact SEEN tail format posted at
   `burst/supervisor.py:448` and specified in `superleader/ready_note.py`
   (`SEEN:` + pytest tail): parse `(passed, skipped, xfailed)` and reject
   tails without all three counts. Check:
   `python3 -m pytest -q tests/test_xfail_watch.py` must fail red before
   the tool exists, green after.
2. Add stdlib-only `tools/xfail_watch.py`: appends one JSONL ledger row
   per landing `{date, sha, passed, skipped, xfailed, xfail_share}` and
   prints the same row. Baseline to seed from this study: share 2.66% at
   Baseline B, 5.09% live on 2026-12-10.
3. Alert rule (metric + baseline set before the loop runs): alarm only if
   xfail share rises >= 0.5 percentage points over the rolling 7-day
   ledger, or xfailed rises on two consecutive landings while passed
   falls; skipped moving off 6 is a separate alarm. A CUSUM on the count
   series (Sources, method rows) is the stretch upgrade once >= 30 ledger
   rows exist — not before.
4. Monthly age census (Option C lite, monthly not per-landing): grep the
   `reason=` strings, report oldest surviving marks by file; file a
   de-xfail row per mark older than the fleet's landing cadence with no
   linked patch. This converts the count into stock-vs-flow per Finding 5.

Rejected: B alone (192-vs-212 divergence, no age), C per-landing (extra
parse/noise on every landing for a monthly question), D (Finding 6).

## Row note

- Prior work reused: strict-xfail READY-PATCH pattern and per-file
  snapshots (`tests/test_lander_census.py`, `tests/audit/test_board_audit.py`,
  `tests/test_slice_overlap_check.py`), SEEN producer/parser
  (`burst/supervisor.py:440-449`, `superleader/ready_note.py:68-81`),
  study-file shape (`tests/test_study_freshness_check.py`).
- Gap researched: no study owned xfailed-count drift (the 37->100 claim is
  board-side; in-tree measured progression is 16 -> 100 -> 212 with
  skipped pinned at 6); what the count tracks (unlanded-work stock);
  decorators-vs-collected divergence; the missing age/conversion dimension.
- First executable builder step: `tests/test_xfail_watch.py` (parser for
  the SEEN pytest tail), then stdlib `tools/xfail_watch.py` ledger.
  Check: `python3 -m pytest -q tests/test_xfail_watch.py` red before the
  tool, green after; full suite `python3 -m pytest -q` exit 0.

## Verification

- Brief CHECK: `test -s studies/xfailed-signal-1210.md && test $(grep -cE
  '20(24|25|26)-[0-9]{2}-[0-9]{2}' studies/xfailed-signal-1210.md) -ge 5`
  — run on 2026-12-10 after writing. Result: PASS (grep count 16), and
  full suite exit 0 with tail `3948 passed, 6 skipped, 212 xfailed`.
- Full suite: `python3 -m pytest -q` (see commit/row note for its tail).
