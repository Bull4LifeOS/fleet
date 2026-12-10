# SEEN suite-count drift: 3598 -> 3654 passed as a quality signal

Row: `t_261210145046b173ab` (seat git6). Study date: 2026-12-10.
Slug note: the brief allocates this seat `studies/seem-suite-drift-1210.md`;
"seem" is the brief's slug spelling for the SEEN-note topic, kept verbatim.

ROUND 2 (lead FIX: "changed files outside the brief's FILES:
`studies/seem-suite-drift-1210.md`", burst_lander round 1): round 1
changed this file only, but the lander's FILES parser split the
seat-labelled entry `- git6: studies/seem-suite-drift-1210.md` on the
colon and kept the label `git6`, so no `studies/` path could match.
Engine 12-10 added the LANDER-SEAT-FILES rule that reads the path after
a seat label; this round re-verifies the study against the current tree
and changes this one file only. No code or brief change is involved.

## STUDY note (FIRST-GO, written before the first edit of this study)

- ASKS: decide whether growth in the passed count quoted in SEEN notes
  (3598 -> 3654) is a usable quality signal, and give a builder a ranked,
  executable recipe for using it correctly. Deliverable: this one file.
- BEST: read the counts where they are actually recorded (audit-file
  headers and git log), decompose the delta by mechanism, and judge the
  signal against the gate that consumes SEEN notes — not against the
  headline number alone.
- DATA: header tallies in `tests/audit/` and `tests/test_*.py` (quoted
  below with file:line and commit timestamps, all 2026-12-10), the SEEN
  posting code in `burst/supervisor.py`, and the SEEN check in
  `superleader/land_gate.py`.
- PLAN: (1) tally every distinct baseline quoted in-tree; (2) decompose
  one branch's delta into pin tests vs defect pins vs fixes; (3) check
  what the landing gate does with the number (nothing); (4) score four
  options for turning the drift into a signal and rank them.
- DONE-10/10: question answered with quoted tallies; prior work named;
  gap named; dated sources table (>= 5 in-threshold dates); ranked
  recipe with winner and a first builder step (file + check).

## Question

When a SEEN note says the suite grew from 3598 passed to 3654 passed,
what grew — quality, test inventory, or bookkeeping — and what should a
builder record instead so the next lead can tell the difference?

Short answer: the +56 is real test inventory stacked by one landing
wave on 2026-12-10, not a measured quality improvement. Passed-count
growth in this fleet currently confounds three different events (new
pin tests, new `xfail(strict=True)` defect pins, and landed fixes).
The usable signal hiding in the same numbers is the conversion rate:
xfail pins that turn into passes when their fix lands. Recommendation:
stop reading raw passed growth; record a normalized SEEN ledger
(option A below).

## Prior work read (named, with what was taken from each)

1. `tests/audit/test_board_audit.py` — STUDY header (lines 3-22),
   READY-PATCH results (lines 81-89: baseline 3650, this file
   4 passed / 10 xfailed, full suite 3654 passed / 110 xfailed), and
   the pin-vs-bug test split (lines 91-92). Source of the 3654 figure.
2. `tests/audit/test_meter_audit.py` — baseline 3598 (line 15) and
   round-2 results (lines 92-100: this file 13 passed / 10 xfailed,
   full suite 3611 passed / 10 xfailed; applying the patch made the
   10 defect bodies pass as XPASS(strict)).
3. `tests/audit/test_landing_process_audit.py` — baseline 3650 /
   100 xfailed (lines 13-14) and a fix-in-branch shape (lines 53-56:
   after fixes, full suite 3665 passed / 100 xfailed).
4. `tests/audit/test_sl_measures_summary_audit.py` — conversion
   semantics stated plainly (lines 100-102: remove the
   `xfail(strict=True)` marks after the patch; XPASS failures are "the
   signal the patch landed") and results (lines 104-117: baseline
   3650, this file 8 passed / 14 xfailed, full suite 3658 / 114).
5. `tests/test_lander_census.py` — baseline 3650 (lines 19-20),
   results 3659 passed / 100 xfailed = "baseline 3650 + 9 new"
   (lines 60-66), and why audit branches are test-only (lines 37-46:
   the brief has no parseable `FILES:` heading, so the lander allows
   only the test file and the fix travels as a READY-PATCH).
6. `tests/test_validate_next_rows.py` — lines 60-67: this file
   7 passed / 2 xfailed, full suite 3657 passed / 102 xfailed, and the
   temporarily-applied patch producing 2 XPASS(strict) as the
   patch-landed signal.
7. `superleader/land_gate.py` — `_is_seen` checks only the `SEEN:`
   prefix (line 51); `decide` (lines 110-159) never parses any count
   out of a SEEN note. The number is human evidence, not gate input.
8. `burst/supervisor.py` — lines 440-449: the supervisor runs
   `pytest -q`, takes the last output line, truncates it to 160 chars,
   and posts it as the SEEN note on rc=0. That tail line is the only
   place the count enters the board.
9. `evals/cases/README.md` — class 4 (wrong evidence of done, line 47)
   and class 12 (done without evidence, or evidence of the wrong
   kind, line 55): the failure classes a raw-count headline risks.
10. `pytest.ini` — `testpaths = tests` only (line 2); the suite whose
    count drifts is exactly `tests/` (285 `test_*.py` files under it in
    this tree, counted 2026-12-10).

No prior `studies/` files exist in this clone's base tree (checked
2026-12-10): this study creates the directory. `tools/test_study_door.py`
and the round-3 study files `lander-fix-taxonomy` /
`ready-proof-quality` are not in this clone either. Their topics are
covered in-tree by items 5-6 above (READY-PATCH mechanics), which
this study cites instead of inventing prior coverage.

## Board evidence: tallies actually read, with timestamps

All counts below are quoted from audit/test-file headers in-tree.
Commit timestamps are from `git log` on 2026-12-10 (quoted per row
below). No header carries a calendar date next to its
count; the commit that landed each file is the timestamp anchor.

| Stage | Quoted baseline (passed / skipped / xfailed) | Where read | Landed (git log, 2026-12-10) |
|---|---|---|---|
| A | 3598 / 6 / (unstated) | `tests/audit/test_meter_audit.py:15`, `tests/audit/test_verify_gate_audit.py:13`, `tests/audit/test_opencode_adapter_audit.py:15`, `tests/audit/test_notify_audit.py:14` | 08:01 verify_gate audit; 08:29 meter audit; 08:30 notify audit |
| A-branch totals | 3600/11, 3601/11, 3605, 3611/10 | `test_notify_audit.py:74`, `test_verify_gate_audit.py:61`, `test_opencode_adapter_audit.py:57`, `test_meter_audit.py:96-97` | same morning, branch-local runs |
| B | 3605 / 6 / 16 | `tests/audit/test_board_transfer_audit.py:13`, `tests/test_study_freshness_check.py:18` | 09:01 study-freshness build; 09:05 board_transfer audit |
| C | 3650 / 6 / 100 | `tests/audit/test_board_audit.py:14`, `tests/audit/test_landing_process_audit.py:14`, `tests/test_lander_census.py:19-20` | 09:54 board audit; 09:55 landing_process audit; 09:57 lander census |
| D (the 3654) | 3654 / 6 / 110 | `tests/audit/test_board_audit.py:85-87`: baseline re-verified 3650; this file 4 passed, 10 xfailed; full suite 3654 passed, 6 skipped, 110 xfailed | board-audit branch vs the 3650 base |
| Beyond 3654, same tree | 3657/102, 3658/114, 3659/100, 3665 (patch applied) | `tests/test_validate_next_rows.py:61-62`, `tests/audit/test_sl_measures_summary_audit.py:117`, `tests/test_lander_census.py:66`, `tests/audit/test_landing_process_audit.py:55` | branch-local; not a mainline sequence |

Derived from the quoted stages (computed 2026-12-10):

- 3598 -> 3654 is +56 passed (+1.56%), spanning three successive
  baselines (A: 3598, B: 3605, C: 3650) inside roughly two hours of
  commit time on 2026-12-10 (08:01 to 09:57).
- 3650 -> 3654 is +4 passed and +10 xfailed in a single branch — the
  branch's own 4 pin tests and 10 defect pins
  (`tests/audit/test_board_audit.py:85-87`).
- Xfailed grew from ~11 (stage-A branch totals) to 100 at stage C and
  110 at stage D: about 10x, while passed grew 1.56%. Xfailed share of
  collected (passed+skipped+xfailed) rose from 0.30% (11/3617) at an
  A-branch total to 2.92% (110/3770) at stage D.
- Skipped stayed at exactly 6 in every quoted stage. Collection rules
  did not drift; inventory did.

## Findings

1. **3654 is one branch's delta against the 3650 base, not the end of
   a measured trend.** The number exists only at
   `tests/audit/test_board_audit.py:87`. The 3598 -> 3654 span crosses
   three baselines stacked by the same morning's landing wave
   (timestamps above). Reading it as growth-over-time mistakes
   branch stacking for a time series.

2. **Passed growth confounds three events.** Audit branches in this
   fleet land test-only (item 5 of prior work: the READY-PATCH shape).
   Each such branch adds (a) pin tests that pass on the unmodified
   module — "the rest pin behaviour that already worked"
   (`tests/audit/test_board_audit.py:91-92`) — which raise passed with
   zero code change; (b) defect tests marked `xfail(strict=True)`
   which raise xfailed, not passed; and (c) only occasionally, when
   the fix lands in-branch, real conversions (the landing_process
   shape: 3650 -> 3665 passed with fixes applied,
   `tests/audit/test_landing_process_audit.py:53-56`). Of the +56,
   the quoted headers attribute the visible increments to (a) and
   (b): e.g. meter branch +13 passed / +10 xfailed
   (`tests/audit/test_meter_audit.py:96-97`), board branch +4 / +10.

3. **The gate never reads the number.** `superleader/land_gate.py:51`
   accepts any note starting with `SEEN:`; `decide` (lines 110-159)
   checks presence and order only. A SEEN note quoting a stale or
   inflated count lands exactly as well as an accurate one. Any
   quality meaning in the count is therefore lead/human reading, not
   machine-checked evidence — exam class 12 territory (evidence of
   the wrong kind, `evals/cases/README.md:55`).

4. **The conversion event is the real signal, and it is visible in
   the same three numbers.** A defect pin is `xfail(strict=True)`: when
   its READY-PATCH lands, the test XPASSes and fails the suite until
   the marker is removed (`tests/audit/test_board_audit.py:81-83`;
   `tests/audit/test_sl_measures_summary_audit.py:100-102`). So a
   genuine fix shows a characteristic signature no pin-only branch
   produces: xfailed drops by the pin count, passed rises by the same
   count, and a marker-removal edit appears in the diff. Raw passed
   growth without the xfailed side of the ledger cannot distinguish
   pins from fixes.

5. **Xfailed growth is pending-defect inventory, and it is the number
   that moved.** 11 -> 100 -> 110 xfailed across the quoted baselines
   is the audit programme writing down known defects faster than
   READY-PATCHes convert them. That is useful backlog visibility, but
   it is the opposite sign from "suite got better": a naive
   passed-count headline improves while known-defect inventory grows
   10x. (A sibling study owns the xfailed-signal topic in depth; this
   study only needs the ledger point: passed and xfailed must be read
   together or neither means anything.)

6. **Nothing in the drift indicates collection gaming.** Skipped is
   pinned at 6 across all stages, `testpaths = tests` is fixed
   (`pytest.ini:2`), and the header increments reconcile exactly
   (baseline + this-file counts = full-suite counts in every quoted
   case, e.g. meter 3598+13=3611 at
   `tests/audit/test_meter_audit.py:96-97`). The drift is honest
   inventory growth with a confounded interpretation, not inflated
   numbers.

7. **External caution, two-sided.** (a) Counts that become targets
   stop measuring (the class-4/12 failure mode above): a fleet
   rewarded for passed growth will produce pin tests. (b) Even
   stronger signals built on test outcomes carry noise: recent
   flakiness research shows failures cluster by shared root cause
   rather than arriving independently, and code mutations themselves
   can induce flaky outcomes — so any per-test outcome ledger must
   treat single-run pass/fail as a sample, not a fact. Both points
   argue for recording counts in context (base, branch, xfailed,
   conversion) rather than chasing a bigger headline number.

## Dated sources

Age classes per the brief: tool sources <= 60 days old at
2026-12-10 (after 2026-10-11); method sources <= 2 years (after
2024-12-10). Board-derived evidence carries its 2026-12-10 timestamps
in the tally table above instead of publication dates.

| Name | Date | URL / identifier | Age class |
|---|---|---|---|
| pytest 9.2.0 release (stable docs baseline) | 2026-10-27 | https://pypi.org/project/pytest/9.2.0/ and https://docs.pytest.org/en/stable/changelog.html | tool-60d (44 days before 2026-12-10) |
| pytest docs: skip/xfail semantics incl. `strict` XPASS failure and `--runxfail` | 2026-10-27 (stable docs shipped with 9.2.0) | https://docs.pytest.org/en/stable/how-to/skipping.html | tool-60d |
| pytest docs: output and `-r` summary counts (passed/skipped/xfailed/xpassed listed separately) | 2026-10-27 (stable docs shipped with 9.2.0) | https://docs.pytest.org/en/stable/how-to/output.html | tool-60d |
| pytest docs: flaky tests explanation and research list | 2026-10-27 (stable docs shipped with 9.2.0) | https://docs.pytest.org/en/stable/explanation/flaky.html | tool-60d |
| Systemic Flakiness: co-occurring flaky failures cluster by root cause (arXiv:2504.16777) | 2025-04-23 | https://arxiv.org/abs/2504.16777 | method-2y |
| Test flimsiness: mutations to code under test can induce flakiness (ICSE 2026, DOI 10.1145/3744916.3773125; online 2026-09-11) | 2026-09-11 | https://eprints.whiterose.ac.uk/id/eprint/236716/ | method-2y |
| How to manage flaky tests in CI workflows (industry practice write-up) | 2025-01-01 | https://mill-build.org/blog/4-flaky-tests.html | method-2y |

## Ranked recipe

Goal restated: make SEEN-note suite counts a trustworthy quality
signal for the next lead, with stdlib-only fleet code and no new gate
rule invented along the way (exam class 11). Scoring: validity
(50%: does it measure fixes/regressions rather than inventory),
cost-efficiency (20%), gaming resistance (15%), fit to this fleet
(15%). Each criterion 0-10; weighted total /10.

| Rank | Option | Validity | Cost-eff. | Gaming resist. | Fit | Weighted |
|---|---|---|---|---|---|---|
| 1 — WINNER | A. Normalized SEEN ledger | 8 | 8 | 7 | 9 | 8.00 |
| 2 | C. Per-test history store (FSM per test) | 9 | 3 | 8 | 4 | 6.90 |
| 3 | D. Periodic mutation-score gate | 7 | 2 | 6 | 3 | 5.25 |
| 4 | B. Raw passed-count headline (status quo) | 2 | 10 | 1 | 10 | 4.65 |

### Option A — normalized SEEN ledger (winner)

The supervisor already posts the pytest tail line into every SEEN
note (`burst/supervisor.py:441,448`, truncated to 160 chars — a
`-q` summary line fits). Record, per SEEN, the parsed tuple
(passed, skipped, xfailed, xpassed, duration) plus the branch base,
and report four derived numbers instead of one raw count:
collected = passed+skipped+xfailed+xpassed; pin growth (passed up
with xfailed up equally = new audit pins); conversions (xfail pins
whose markers were removed in the landed diff, i.e. xfailed down and
passed up by matching counts); and net defect inventory (xfailed
trend). Validity 8: conversions are exactly the fix signal of
finding 4, and the ledger makes pin-vs-fix decomposition mechanical.
Cost-efficiency 8: one parser over an existing string; no new runs.
Gaming resistance 7: pin-spamming raises pin growth, not conversions,
and conversions require marker removal tied to a landed fix.
Fit 9: stdlib regex over a line the fleet already emits; the gate's
behaviour is unchanged (evidence quality up, no invented rule).

### Option C — per-test history store

A per-test-history ledger keyed by fully-qualified test name with a
per-test state machine (stable/unstable/disabled) over run history.
Highest validity (9) — it would catch flake clusters and stale pins
per test — but it is a service, not a patch: storage, ingestion from
every runner format, and months of tuning for a 269-file suite.
Revisit only if pin counts and xfailed inventory stop reconciling
with the simple ledger.

### Option D — periodic mutation-score gate

Run mutants over changed modules and gate on kill rate. Real
signal (7), but expensive at 3650+ tests, and the 2026 flimsiness
result (mutations inducing flaky outcomes in over half a million
executions) means kill-rate deltas need rerun discipline the fleet
does not yet have. A research spike, not the next builder row.

### Option B — raw passed headline (status quo) — rejected

Free and already emitted, which is its only virtue. Findings 1-3
show it measures audit-branch stacking, rewards pin production, and
is invisible to the gate that consumes it. Keep posting the tail
line (it is the raw material for option A); stop quoting passed
growth as quality.

### Execution order for the winner

1. Parser + tests (red first): parse the `-q` summary line into the
   five-tuple; malformed lines return None, never raise. The parser
   is evidence-only — `decide()` verdicts must not change.
2. Ledger writer at the SEEN posting site: same tail line, plus the
   parsed tuple and branch base sha recorded where the lead already
   reads SEEN notes.
3. Ledger reader for the lead: prints collected, pin growth,
   conversions, and xfailed inventory per landing wave, reconciled
   against `pytest --collect-only` counts so a drift in collection
   (finding 6's check) fails loudly instead of silently.

## Risks and limits

- Header tallies are branch-local snapshots written by agents, not a
  central time series; stage-A xfailed is unstated in several headers
  (used branch totals instead, labelled as such above).
- The 160-char truncation in the SEEN tail
  (`burst/supervisor.py:448`) can clip a long summary line; the
  parser must treat a clipped line as missing data, not zero.
- Conversions counted from marker removals assume every
  `xfail(strict=True)` removal ships its fix in the same wave; a
  removal without a fix is visible as a red defect test, which is
  the desired alarm, but the ledger reader should name it.
- This study does not re-run the suite; all counts are quoted
  headers cross-checked for internal reconciliation (finding 6).

## Row note (prior work / gap / first step)

- Prior work reused: audit-header STUDY/results blocks in
  `tests/audit/test_board_audit.py`, `test_meter_audit.py`,
  `test_landing_process_audit.py`,
  `test_sl_measures_summary_audit.py`; `tests/test_lander_census.py`
  and `tests/test_validate_next_rows.py` for the READY-PATCH shape;
  `superleader/land_gate.py` and `burst/supervisor.py` for the SEEN
  mechanism; `evals/cases/README.md` classes 4 and 12.
- Gap researched: nobody had decomposed the 3598 -> 3654 delta by
  mechanism or checked whether the landing gate reads the count
  (it does not); the pin-vs-fix confound and the conversion
  signature are derived here from quoted tallies.
- First executable builder step: add a SEEN summary-line parser to
  `superleader/land_gate.py` with tests in
  `tests/test_land_gate_suite_line.py`; check:
  `python3 -m pytest tests/test_land_gate_suite_line.py -q`
  (red first on the missing parser, then green; malformed or
  truncated lines parse to None and `decide()` verdicts unchanged).
