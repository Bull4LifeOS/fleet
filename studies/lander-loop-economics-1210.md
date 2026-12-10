# Lander FIX-loop economics: rounds-to-land per row family, and where seat time goes

Study date: 2026-12-10. Seat: git43. Row: t_261210145045dd6201.
Deliverable is this file only; no code changes.

## STUDY note (FIRST-GO, written before the first edit)

- ASKS: burst_lander FIX-loop economics — rounds-to-land per row family
  from board evidence, and where seat time goes; deliver a dated, ranked,
  builder-executable recipe. Topic gap only: price the rework loop, do not
  re-do the FIX taxonomy (prior census) or READY-proof quality (land gate).
- BEST: price rounds from (a) the in-repo lander census counts, (b) the
  round-2/round-3 cohort docstrings in landed tests (the only per-family
  rounds evidence present in this clone), and (c) supervisor seat-budget
  constants and incident windows. Separate three costs that notes usually
  merge: rework rounds (builder turns), lander latency (minutes), and
  stall/wait burn (hours, not a FIX at all).
- DATA: census 172 examined / 41 named send-backs / 20 outside-FILES
  (`tests/test_lander_census.py:22-24`, commit 61e5190, 2026-12-10);
  outside-FILES cohorts counted by script this study: 7 round-2 rows +
  7 round-3 rows (file lists below); supervisor constants AGENT_S=3600,
  ROW_MARGIN_S=300, tries<2 per FIX (`burst/supervisor.py:33-34,486,503`);
  stall windows 2026-12-09 08:36-12:20Z and 2026-12-10 00:14-11:08Z
  (`burst/supervisor.py:130-131,381`). Live board notes are not in this
  clone (`.gitignore:7-8` excludes `.superleader/`), so no board tally
  beyond these in-repo proxies is claimed.
- PLAN: (1) read prior census, land gate, files-disjoint parser, supervisor
  loops; (2) recompute every derived number with a script, quote counts and
  timestamps as read; (3) fetch dated external sources only for the gap
  (review latency, rerun economics); (4) score >=3 options on seat-hours
  saved vs build cost vs risk; name the winner and its first builder step.
- DONE-10/10: question answered per family; prior work named; every tally
  traced to a file:line or a git commit date read this run; >=5 dated
  sources inside thresholds; ranked recipe with winner, first step
  (file + check); CHECK green; only this file changed.

## Question

When the lander sends a burst branch back with a FIX, how many extra
builder rounds does landing actually cost, by row family — and is the
seat time going to the lander check, to builder rework, or to stalls
that are not FIXes at all? Which single fix removes the most seat time
per unit of build cost?

## Prior work read (named; read in this clone this run)

1. Lander census (SL-E, row t_2612101011150748cd): exact per-check
   send-back counts over live burst refs, taxonomy priority
   outside-FILES > empty-diff > leak-home/user > leak-email >
   other-send-back > no-send-back-evidence, embedded in
   `tests/test_lander_census.py` (STUDY at lines 3-35, counts at 22-24,
   results at 63-66; top-3 pre-READY checks at 441-457 per reader index).
   Landed 2026-12-10 as commit 61e5190. Note an unreconciled internal
   discrepancy flagged, not hidden: its embedded tool docstring says
   "194 unique burst rows surveyed live" (line 101-102) while the final
   census says 172 examined (lines 22, 63); this study uses 172, the
   rerun-verified figure, and treats 194 as the wider survey universe.
2. READY-proof gate: `superleader/land_gate.py:1-5,110-159` (newest READY
   decides; FIX after READY holds; SEEN evidence required; sha prefix
   >=7 at lines 84-91), `superleader/ready_note.py` note formats, and
   K05 (`burst/KIT_PREAMBLE.txt:23`: FIX after READY needs a new READY).
   Hardened 2026-12-09 (commit 2bc5454, `superleader/land_gate.py`).
3. Files-disjoint parser: `superleader/files_disjoint.py:214`
   (`_part_labels`), `:283-287` (no FILES label -> `[]` unless the text
   looks like a bare file list), `:405` (`files_of`). The round-2/3 FIX
   cause lives here: briefs carry `CHANGE ONLY`, no `FILES:` heading.
4. Supervisor loop economics: `burst/supervisor.py` seat budget
   (AGENT_S=3600 s, ROW_MARGIN_S=300 s, lines 33-34), at-most-twice-per-FIX
   tries (lines 486, 502-504), stall handling (STALL_S=420 s line 35,
   HANG-COOL lines 127-131), brief-first read (lines 381-386).
5. Round-2/3 cohort docstrings (landed tests quoting their lead FIX):
   round-2 audit cohort — `tests/audit/test_board_audit.py`,
   `tests/audit/test_board_transfer_audit.py`, `tests/audit/test_meter_audit.py`,
   `tests/audit/test_notify_audit.py`, `tests/audit/test_opencode_adapter_audit.py`,
   `tests/audit/test_verify_gate_audit.py`, `tests/test_run_evals_cases.py`;
   round-3 tool cohort — `tests/test_lander_census.py:37-46`,
   `tests/test_preamble_reach.py`, `tests/test_row_yield_report.py`,
   `tests/test_sl_measures_summary.py`, `tests/test_slice_overlap_check.py`,
   `tests/test_study_freshness_check.py`, `tests/test_validate_next_rows.py`.
6. Study freshness rules used for source ageing below:
   `tests/test_study_freshness_check.py` (tool/model/API >60 d stale,
   method >2 y stale; dated source = YYYY-MM-DD on a non-heading line).
7. Round-3 studies named in the brief allocation (lander-fix-taxonomy,
   ready-proof-quality, git7/git9) are NOT present in this worktree:
   there is no `studies/` directory and no `tools/` directory in this
   clone (the census tool itself is still an unlanded READY-PATCH inside
   its test file, `tests/test_lander_census.py:48-58`). Their topics are
   covered here only through items 1-2 above; this study does not claim
   to have read those files.

## Board-evidence tallies (counts and timestamps actually read; nothing invented)

Board notes themselves are not committed (`.gitignore:7-8`; local board
would be `.superleader/board.db`). Tallies below are the in-repo proxies:
the census over live refs, landed-test docstrings quoting lead FIX notes,
git commit dates, and supervisor incident comments. Derived percentages
were recomputed by script this run, not estimated.

### Census of send-backs (commit 61e5190, 2026-12-10)

172 branches examined: files-outside-FILES 20, empty-diff 4,
leak-home/user 1, leak-email 14, other-send-back 2, no-send-back-evidence
131 (sum 172); leak flags home/user 2, email 15, both 1
(`tests/test_lander_census.py:22-24,63-65`).

- Named send-back: 41/172 = 23.8%; no-evidence 131/172 = 76.2%
  (recomputed). Caveat quoted from the census itself: branches already
  landed carry no ahead-of-base commits, so most of the no-evidence
  bucket is landed work whose send-back history predates the evidence
  window — 23.8% is a floor on the FIX rate, not the rate.
- Outside-FILES is the largest named cause: 20/41 = 48.8% of named
  send-backs, 20/172 = 11.6% of all examined (recomputed).
- Leak-email is second: 14/41 = 34.1% of named (recomputed).

### Rounds-to-land per family (from landed docstrings, counted by script)

Every cohort row below was sent back once for the same ground: changed
files outside the brief's FILES, because the brief carries `CHANGE ONLY`
rather than the `FILES:` heading the parser reads
(`superleader/files_disjoint.py:284-286` returns `[]`).

| Family | Rows observed | Rounds-to-land (as cited in docstring) | Extra builder turns |
|---|---|---|---|
| Audit rows (single `superleader/*.py` module + audit test) | 7 | 2 | 7 x 1 = 7 |
| Tool/study rows (`tools_dev`-style deliverable + test) | 7 | 3 | 7 x 2 = 14 |
| Total outside-FILES cohort | 14 | — | 21 |

Round-2 cohort files and round-3 cohort files are listed in Prior work
item 5; the split 7+7 with no overlap was recomputed this run by scanning
test docstring heads for `burst_lander round 2/3` + outside-FILES grounds
(the census row itself is in the round-3 cohort). Why the tool family
needed a third round: the round-2 workaround (change the test file only)
was itself established by precedent in a round-3 docstring
(`tests/test_lander_census.py:44-46` citing `tests/test_sl_measures_summary.py`),
so the parser defect taxed that family twice before the workaround
stabilised.

Seat-time price of those rounds: one builder turn is budgeted at
AGENT_S + ROW_MARGIN_S = 3600 + 300 = 3900 s wall clock
(`burst/supervisor.py:33-34`), and a row is tried at most twice per FIX
(lines 486, 503). 21 extra turns therefore put up to 21 x 3600 s = 21.0
seat-hours of turn budget at risk for this 14-row cohort alone
(recomputed; budget-at-risk is an upper bound — a turn that ends early
burns less, and no per-turn actual durations exist in this clone).
Not one of those 21 turns changed lander code; the FIX was a brief-format
parser mismatch, and the landed workarounds changed test files only.

Expected rounds from the census floor: if p is the per-presentation FIX
probability, expected presentations are 1/(1-p) (geometric mean). At the
census floor p = 0.238, E[rounds] = 1.31; outside-FILES alone
(p = 0.116) gives E[rounds] = 1.13 (recomputed). Because 76.2% of the
census is no-evidence (mostly landed, history lost), the true p — and
true E[rounds] per family — is higher than 1.31; measuring it needs the
landing-events stream (Option C), not more docstring archaeology.

### Seat time that is NOT lander FIXes (supervisor incident windows)

These dwarf the per-FIX cost when they fire, and must not be charged to
the lander:

- 2026-12-09 08:36-12:20Z (224 min): "the 50 burst seats burned 3600 s a
  row on a door stuck in a 429 retry ... the timeout read as 'no change',
  so no seat moved on" (`burst/supervisor.py:130-131`). If every seat
  burned its full row budget that is 50 x 3600 s = 50 seat-hours in one
  224-minute window (recomputed upper bound; the quoted fact is the
  3600 s per row and the 50 seats).
- 2026-12-10 00:14-11:08Z (654 min = 10.90 h): "every row's brief sat
  where the seats may not read it" (`burst/supervisor.py:381`), i.e.
  seats idled or were refused (BRIEF-FIRST) before any work, let alone any
  lander check, could happen.
- CLAIM-403 (2026-12-10, run 48536450204): hub refused git-seat claims;
  "the 222 rows the burst finished were all worked unclaimed"
  (`burst/supervisor.py:529-531`) — 222 rows of work proceeded without
  claim bookkeeping, a provenance tax on later census work, not seat time.

### Where a builder turn's hour actually goes (budget split)

Per `burst/supervisor.py:31-39`: one turn = AGENT_S 3600 s budget;
TEST_S = 600 s is the in-turn test allowance; STALL_S = 420 s of no
output marks a hang; IDLE_S = 1200 s ends a seat with no workable row.
A FIX round therefore costs up to one full 3600 s turn even when the
accepted fix is a one-line docstring (the round-2/3 cohort pattern:
"changed only those two files"). The lander check itself is not in this
budget at all — it runs lead-side between turns — which is why review
latency (minutes, external source below) is the wrong place to hunt for
seat savings: one prevented FIX round (~3600 s) is worth roughly
12.8x a 4.7-minute review event (3600/282, recomputed).

## Dated sources

Age classes per brief: tools/models/APIs <=60 d (after 2026-10-11);
methods <=2 y (after 2024-12-10); proven math any age, flagged.
Reference date for ageing: 2026-12-10 (today, this run).

| # | Name | Date | URL / identifier | Age class |
|---|---|---|---|---|
| 1 | Lander census counts embedded in landed test (commit 61e5190) | 2026-12-10 | `tests/test_lander_census.py:22-24` (this repo) | tool/fleet, <=60 d |
| 2 | Supervisor seat constants + tries-per-FIX + stall windows | 2026-12-10 | `burst/supervisor.py:33-34,130-131,381,486` (this repo) | tool/fleet, <=60 d |
| 3 | Land-gate hardening commit 2bc5454 | 2026-12-09 | `superleader/land_gate.py` (this repo) | tool/fleet, <=60 d |
| 4 | AI-to-AI code reviews of GitHub pull requests (248,641 PRs; median review latency 1.2 min cross-product, 4.7 min same-product) | 2026-08-21 | https://arxiv.org/abs/2608.21311 | method, <=2 y |
| 5 | The value of effective pull request description (80k PRs; review iteration cycles measured) | 2026-02-16 | https://arxiv.org/abs/2602.14611 | method, <=2 y |
| 6 | Understanding and detecting flaky builds in GitHub Actions (3.2% of builds rerun; 67.73% of reruns flaky; 51.28% of projects affected) | 2026-02-02 | https://arxiv.org/abs/2602.02307 | method, <=2 y |
| 7 | Cross-project flakiness case study (flakiness significantly increases review time and compute cost) | 2026-02-10 | https://arxiv.org/abs/2602.09311 | method, <=2 y |
| 8 | State of AI-assisted Software Development report (AI amplifies existing strengths and weaknesses; measure the system, not just tool adoption) | 2025 (report year on page; page fetched 2026-12-10) | https://dora.dev/research/2025/dora-report/ | method, <=2 y |
| 9 | Little's law L = lambda*W (queueing: work-in-system = arrival rate x time-in-system; proof 1961, flagged proven math) | 1961 (page last edited 2026-12-09) | https://en.wikipedia.org/wiki/Little%27s_law | proven math, any age (flagged) |

Sources 4-7 were fetched this run (arXiv API, 2026-12-10); quoted figures
are from their abstracts as returned. Source 8's page carries no
day-level publication date, so it is dated by report year and fetch date
above rather than given an invented day.

## Findings

1. The lander FIX loop is mostly a brief-format tax, not a code-quality
   tax. The largest named send-back cause (outside-FILES, 20/41 = 48.8%
   of named) is produced by the parser reading `[]` from briefs that
   carry `CHANGE ONLY` instead of `FILES:`
   (`superleader/files_disjoint.py:284-286`). The 14-row cohort paid 21
   extra builder turns (up to 21.0 seat-hours of turn budget) for a
   defect in the check's input format; the accepted workaround changed
   test files only, so those rounds bought zero lander improvement.
2. Rounds-to-land by family (observed, docstring-cited): audit family
   lands in round 2, tool/study family in round 3 — the extra round in
   the second family is precedent-setting cost (the test-only workaround
   had to be established once before it could be reused). No family in
   the in-repo evidence lands first-try when its brief lacks a `FILES:`
   heading; every observed multi-round case has the same single ground.
3. The remaining named causes are cheap to catch pre-READY and expensive
   to catch post-READY: leak-email 14 (added-lines literal scan, census
   top-3) and empty-diff 4 (non-empty diff check) each cost a full extra
   ~3600 s turn when the lander finds them, versus seconds of local scan.
4. Lander latency is not where seat time goes. External AI-review median
   latency is 1.2-4.7 minutes per review event (source 4); one builder
   turn budget is 3600 s. Preventing one FIX round is worth ~12.8x one
   same-product review latency (recomputed). Optimising lander speed
   while leaving the parser trap in place optimises the small term.
5. The dominant seat-time losses are not FIX rounds at all: door-stall
   burn (2026-12-09, 50 seats x 3600 s in 224 min) and unreadable-brief
   idle (2026-12-10, 654 min window) exceed the entire 21-turn cohort
   cost. Any economics that charges stalls to the lander will misprice
   every option below; keep the three buckets separate per H08 (metric
   + baseline before the next cycle).
6. The true FIX probability is under-measured by construction: 131/172
   census rows (76.2%) carry no send-back evidence because landed
   branches lose ahead-of-base history. E[rounds] >= 1.31 (census floor)
   is a lower bound; per-family rounds beyond the two docstring cohorts
   cannot be priced from this clone. Little's law (source 9, proven
   math) prices the consequence: at fixed throughput, every extra round
   of time-in-system for a row raises work-in-progress (rows in flight)
   proportionally — FIX rounds inflate WIP even when seats are free.
7. Rerun economics rhyme: externally, 3.2% of builds are rerun and
   67.73% of those reruns are flaky (source 6) — blind retry mostly
   re-rolls noise. The fleet analogue is the supervisor's tries<2 per
   FIX cap (`burst/supervisor.py:486,503`): correct instinct, but a cap
   treats the symptom; the parser fix removes the cause for the largest
   named class. Raising tries or turn budgets instead would violate H03
   (measure the cause; never only raise the time limit).

## RANKED recipe (scored; winner named)

Scoring: seat-hours saved per 14-row cohort at observed rates (turn
budget 3600 s = 1 seat-hour per extra round, upper-bound pricing as
above), build cost in builder turns, risk of masking real defects.
Scores are 1 (worst) to 5 (best) per column; net = gain - cost - risk
penalty, all derived from the tallies above, not from preference.

| Rank | Option | Expected saving | Build cost | Risk | Scores G/C/R | Net |
|---|---|---|---|---|---|---|
| 1 (WINNER) | A. Accept `CHANGE ONLY` as a FILES alias in the parser + emit `FILES:` in the brief mirror going forward | Removes outside-FILES class: 20/172 presentations (48.8% of named); ~21 extra turns per 14-row cohort of the observed shape | 1 builder turn (1 file + tests) | Low: alias only widens what counts as declared; disjointness still enforced over the widened set | 5/5/5 | +9 |
| 2 | B. Pre-READY local lander self-check: builder runs land-gate + files-disjoint + added-lines leak scan + non-empty-diff check and pastes output before posting READY | Catches email (14) + empty-diff (4) + residual outside-FILES locally: each catch saves ~1 full turn for seconds of scan (TEST_S 600 s cap exists) | 1-2 turns (script + brief line); depends on builder compliance every row | Medium: compliance drift; self-check with the un-fixed parser still forces test-only workarounds (needs A first) | 4/3/3 | +4 |
| 3 | C. Land the rounds ledger: emit per-row family, FIX ground, round number and timestamps from the existing landing-events schema; rerun census weekly | Saves 0 seat-hours directly; converts E[rounds] from a 1.31 floor to a measured per-family number within one burst cycle (H08 baseline) | 2-3 turns (events path is external config; schema exists in `superleader/landing_events.py`) | Low: read-only measurement; risk is only delay if sequenced before A | 2/2/5 | +3 |
| — | D. Raise tries-per-FIX or turn budget (REJECTED) | Saves 0; pays more seat-hours per defect | 0 turns (one constant) | High: masks the parser defect, violates H03, and K05 still requires a new READY per FIX | 1/5/1 | -3 |

Winner: Option A, with B sequenced immediately after (A makes B's
files-disjoint leg truthful; B then catches the email/empty classes),
and C in parallel as measurement only. D is rejected explicitly so it
is not rediscovered as a shortcut.

### First executable builder step (Option A)

- File: `superleader/files_disjoint.py` — in `files_of` (line 405) /
  `_part_labels` (line 214), treat a `CHANGE ONLY` section label as
  equivalent to `FILES` (same entry parsing), so a brief carrying
  `CHANGE ONLY: \`path\`` declares its files; keep returning `[]` for
  briefs with neither label. Mirror-side follow-up (same row or next):
  brief filing emits a `FILES:` section in addition to `CHANGE ONLY`.
- Check (red first, then green): add cases to
  `tests/test_files_disjoint.py` proving (i) a `CHANGE ONLY` brief yields
  its declared files, (ii) a brief with neither label still yields `[]`,
  (iii) the round-3 cohort shape (test-file-only branch under a
  `CHANGE ONLY` brief) is no longer outside-FILES; run
  `python3 -m pytest tests/test_files_disjoint.py -q`, then the full
  suite `python3 -m pytest -q`.
- Done when: the 14 cohort docstrings' ground ("changed files outside
  the brief's FILES" under a `CHANGE ONLY` brief) reproduces as
  in-FILES under both headings, and the census outside-FILES count drops
  on the next lander pass over an unchanged branch set.

## Row note (for row t_261210145045dd6201; post verbatim)

Prior work reused: lander census 2026-12-10 (172 examined, 41 named,
20 outside-FILES), land gate + K05, files_disjoint parser lines 214/284,
supervisor seat budget and tries cap, round-2/round-3 cohort docstrings
(7+7 rows, 21 extra turns). Gap researched: rounds-to-land economics per
family and seat-time split (rework vs lander latency vs stalls), with
dated external review-latency/rerun sources; git7/git9 round-3 studies
named in the brief are absent from this clone (no studies/ dir), covered
only via the census and gate above. First executable builder step:
Option A — `superleader/files_disjoint.py` `files_of`/`_part_labels`
accept `CHANGE ONLY` as FILES alias; check
`python3 -m pytest tests/test_files_disjoint.py -q` (red-first cases
listed in the study), then full suite.

## FILES

studies/lander-loop-economics-1210.md (new)
