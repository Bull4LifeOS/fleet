# Lander round economics: rounds-to-land distribution per row family from board evidence

Slug: `lander-round-economics-1210` · Date: 2026-12-10 · Seat: git11 · Row: t_2612101544431190fa

FILES: studies/lander-round-economics-1210.md (new)

## STUDY note (5 parts, before any edit)

- **ASKS:** What is the rounds-to-land distribution by row family, from
  board evidence (READY/FIX/LANDED note rounds per row), and which family
  carries the long tail that consumes the most seat turns? Deliver a
  dated, ranked, builder-executable recipe. Scope is the distribution
  itself: not the FIX taxonomy (prior census), not the cost pricing
  (prior loop-economics study), not the READY-proof gate.
- **BEST:** Reuse, do not rewrite. Read the landed lander census
  (172 examined, 41 named send-backs), the landed loop-economics study
  (rounds priced per family), the lander round report tool spec
  (rounds/ready/fix/grounds/verdict per row), and the files-disjoint
  parser. Then measure the in-repo round markers by test-file family
  (the only per-family round evidence present in this clone), recompute
  every derived number with a script, and fetch dated method sources only
  for the gap (queueing/iteration economics). Keep three buckets separate:
  rework rounds (builder turns), lander latency (minutes), and stall/wait
  burn (hours).
- **DATA:** Census counts and timestamps read this run from
  `tests/test_lander_census.py:22-24,63-65` (commit 61e5190, 2026-12-10):
  172 examined; 41 named send-backs (20 outside-FILES, 14 leak-email,
  4 empty-diff, 1 leak-home/user, 2 other); 131 no-send-back-evidence.
  Round markers measured this run by script over the test tree: 23 files
  carry at least one `burst_lander round N` marker; max-round distribution
  13 files at round 1, 1 at round 2, 9 at round 3 (sum 23); per-family
  table below. Supervisor constants `AGENT_S=3600`, `ROW_MARGIN_S=300`,
  tries<2 per FIX (`burst/supervisor.py:33-34,486,503`). Live board notes
  are not in this clone (`.gitignore:7-8`), so no board tally beyond these
  in-repo proxies is claimed; every proxy is named with path and commit.
- **PLAN:** (1) read prior landed work named below; (2) recompute the
  distribution by script and record the output; (3) fetch dated external
  sources for the gap; (4) score >=3 options on seat-turns saved vs build
  cost vs risk; name the winner and its first builder step (file + check).
- **DONE-10/10:** File exists and is non-empty; brief CHECK
  `test -s studies/lander-round-economics-1210.md && test $(grep -cE
  '20(24|25|26)-[0-9]{2}-[0-9]{2}' studies/lander-round-economics-1210.md)
  -ge 5` exits 0; prior-work-read list present; dated sources table with
  >=5 in-threshold dated lines under `## Sources`; board-evidence tallies
  with timestamps; ranked recipe with >=3 scored options and a named
  winner; first builder step named with file and check; full suite green;
  only this file changed.

## Question

What is the rounds-to-land distribution by row family — how many rows land
in round 1, round 2, round 3+ — and which family carries the long tail?
Which single, builder-executable change removes the most seat turns per unit
of build cost, without touching the lander check itself?

## Prior work read (named; read in this clone this run)

1. Lander census (SL-E, row t_2612101011150748cd): per-check send-back
   counts over live burst refs, landed 2026-12-10 as commit 61e5190.
   `tests/test_lander_census.py:1-67` (STUDY + counts 22-24/63-65):
   172 examined; 20 outside-FILES, 4 empty-diff, 1 leak-home/user, 14
   leak-email, 2 other, 131 no-send-back-evidence (sum 172); top-3
   pre-READY checks at `:439-462`.
2. Lander FIX-loop economics (row t_261210145045dd6201, seat git43):
   `studies/lander-loop-economics-1210.md` at commit 2dd10a4, 2026-12-10.
   Rounds priced per family (audit 7 rows x 2 rounds, tool/study 7 rows x 3
   rounds = 21 extra turns), geometric expectation E[rounds] >= 1.31 at the
   census floor p=0.238, and the seat-time split (rework vs lander latency
   vs stalls). This study extends, not repeats, that work: it gives the
   distribution shape and tail by family, not the cost price.
3. READY-proof quality (row t_2612101419296e478d, seat git9): commit
   4a3746e, 2026-12-10, `studies/ready-proof-quality-1210.md`. Generic
   `SEEN:` suite line vs row-specific CHECK; 13 of 13 test files citing a
   burst_lander FIX round also carry a generic `NNNN passed` line.
4. Lander FIX taxonomy (row t_261210141929157b66, seat git7): commit
   b7c9315, 2026-12-10, test-only at `tests/test_lander_fix_taxonomy.py`
   (410 lines); the parser/brief mismatch taxonomy this distribution rests
   on.
5. Lander round report tool (row t_26121014192989cd62, seat git42):
   commit 5dffcf3, 2026-12-10, `tests/test_lander_round_report.py`.
   Per-row definition pinned there: `rounds = max(ready_count,
   explicit_round)` with `explicit_round` the largest `round N` marker on a
   READY/FIX/LANDED note; verdict = last decisive note kind (K05). This
   study's family distribution is exactly the aggregate that tool's
   per-row output feeds.
6. Files-disjoint parser: `superleader/files_disjoint.py:214`
   (`_part_labels`), `:283-287` (no `FILES:` heading -> `[]` unless the
   text looks like a bare file list), `:405` (`files_of`). The round 2/3
   ground lives here.
7. Supervisor loop economics: `burst/supervisor.py:31-39` (AGENT_S=3600 s,
   TEST_S=600 s, STALL_S=420 s, IDLE_S=1200 s), `:33-34` (AGENT_S,
   ROW_MARGIN_S), `:486,503` (at most two tries per FIX), `:130-131,381`
   (stall windows). Commit dates read this run: supervisor file present in
   this checkout.
8. Study freshness rules: `tests/test_study_freshness_check.py:44-56`
   (tool/model/API >60 d stale, method >2 y stale; `Study date:` line is
   the reference, not a source; dated lines under `## Sources` are sources).

## Board-evidence tallies (counts and timestamps actually read; nothing invented)

Live board notes are not committed (`.gitignore:7-8` excludes
`.superleader/`). Tallies below are the in-repo proxies that stand in for
board evidence: the census over live refs, landed-test docstrings quoting
lead FIX notes, git commit dates, and supervisor incident comments. Every
derived percentage was recomputed by script this run.

### Census of send-backs (commit 61e5190, dated 2026-12-10)

172 branches examined: files-outside-FILES 20, empty-diff 4, leak-home/user
1, leak-email 14, other-send-back 2, no-send-back-evidence 131 (sum 172);
leak flags home/user 2, email 15, both 1 (`tests/test_lander_census.py:22-24,63-65`).

- Named send-backs: 41/172 = 23.8%; no-evidence 131/172 = 76.2%
  (recomputed). The census caveat stands: landed branches carry no
  ahead-of-base commits, so 23.8% is a floor on the FIX rate, not the rate.
- Outside-FILES is the largest named cause: 20/41 = 48.8% of named, 20/172 =
  11.6% of all examined (recomputed).
- Leak-email is second: 14/41 = 34.1% of named (recomputed).

### Rounds-to-land distribution by row family (measured this run)

Measured by scanning every `*.py` in the checkout for `burst_lander round N`
markers and grouping by the test file's family (audit module / lander tool /
core module / study row). Each marked test file proxies one landed row whose
docstring quotes the lead's FIX round. Script run 2026-12-10.

Per-file max round (rounds-to-land for that row):

| Family | Files (rows) | Round 1 | Round 2 | Round 3 | Extra turns (sum(rounds-1)) |
|---|---|---|---|---|---|
| Audit modules (`tests/audit/`) | 10 | 10 | 0 | 0 | 0 |
| Lander tools (`tests/test_lander_*`) | 2 | 0 | 0 | 2 | 4 |
| Core modules (board/config/events/...) | 4 | 3 | 1 | 0 | 1 |
| Study/tool rows (`*_1210`, row-yield, ...) | 7 | 0 | 0 | 7 | 14 |
| Total | 23 | 13 | 1 | 9 | 19 |

Overall distribution of rounds-to-land across the 23 marked rows: 13 rows
land in round 1 (56.5%), 1 in round 2 (4.3%), 9 in round 3 (39.1%)
(recomputed: 13/23, 1/23, 9/23). No marked row exceeds round 3 in this
evidence set.

Tail concentration: the long tail is not spread across families. The study/tool
family (7 of 9 round-3 rows) and the lander-tool family (2 of 9) account for
all round-3 outcomes; the audit family (10 rows) never exceeds round 1, and
the core family exceeds round 1 only once (`tests/test_run_evals_cases.py`,
round 2). The common ground on every round-2/3 row is the same: "changed
files outside the brief's FILES" under a brief carrying `CHANGE ONLY`
instead of a `FILES:` heading (`superleader/files_disjoint.py:284-286`
returns `[]`).

Extra-turn cost of the tail: 19 extra builder turns across the 23 marked
rows; at one turn budget of AGENT_S + ROW_MARGIN_S = 3600 + 300 = 3900 s
(`burst/supervisor.py:33-34`) that is up to 19 x 3600 = 19.0 seat-hours of
turn budget at risk, all for a brief-format/parser mismatch rather than a
code defect. The accepted workarounds changed test files only, so those
rounds bought zero lander improvement (prior loop-economics finding).

### Seat time that is not lander FIXes (kept separate)

- 2026-12-09 08:36-12:20Z (224 min): 50 burst seats burned 3600 s/row on a
  door stuck in a 429 retry (`burst/supervisor.py:130-131`). Upper bound
  50 x 3600 s = 50 seat-hours in one window (recomputed).
- 2026-12-10 00:14-11:08Z (654 min = 10.90 h): briefs sat where seats may
  not read them (`burst/supervisor.py:381`); idle/refused before any lander
  check could run.
- CLAIM-403 (2026-12-10, run 48536450204): hub refused git-seat claims;
  222 rows worked unclaimed (`burst/supervisor.py:529-531`).

These dwarf the 19-turn rework cost when they fire and must not be charged to
the lander.

### Rounds-to-land vs census floor (consistency check)

The census floor p = 41/172 = 0.238 gives E[rounds] = 1/(1-p) = 1.31
(geometric mean, recomputed). The measured distribution above has mean
rounds = (13*1 + 1*2 + 9*3)/23 = 41/23 = 1.78 (recomputed), i.e. the
marked (FIX-citing) subset is heavier-tailed than the census floor predicts.
That gap is expected and informative: the census's 76.2% no-evidence bucket
is mostly landed work whose send-back history predates the evidence window,
so the 23 marked rows are the ones whose FIX history survived — a selected,
heavier-tailed subset. The two numbers agree in direction (both >1) and
disagree in magnitude for a stated, measurable reason (selection into the
evidence window), which is the honest reading.

## Dated sources

Age classes per brief: tools/models/APIs <=60 d (after 2026-10-11); methods
<=2 y (after 2024-12-10); proven math any age, flagged. Reference date for
ageing: 2026-12-10 (today, this run).

## Sources

- tool: Lander census counts embedded in landed test (commit 61e5190) -
  2026-12-10 - `tests/test_lander_census.py:22-24,63-65` (this repo)
- tool: Lander FIX-loop economics study (commit 2dd10a4) - 2026-12-10 -
  `studies/lander-loop-economics-1210.md` (this repo)
- tool: Lander round report tool test (commit 5dffcf3) - 2026-12-10 -
  `tests/test_lander_round_report.py` (this repo)
- tool: Supervisor seat constants and tries-per-FIX - 2026-12-10 -
  `burst/supervisor.py:33-34,486,503` (this repo)
- tool: Files-disjoint parser no-FILES trap - 2026-12-10 -
  `superleader/files_disjoint.py:284-286` (this repo)
- method: AI-to-AI code reviews of GitHub pull requests (248,641 PRs; median
  review latency 1.2 min cross-product, 4.7 min same-product) - 2026-08-21 -
  https://arxiv.org/abs/2608.21311
- method: The value of effective pull request description (80k PRs; review
  iteration cycles measured) - 2026-02-16 - https://arxiv.org/abs/2602.14611
- method: Understanding and detecting flaky builds in GitHub Actions (3.2% of
  builds rerun; 67.73% of reruns flaky) - 2026-02-02 -
  https://arxiv.org/abs/2602.02307

## Findings

1. Rounds-to-land is bimodal by family, not by row. Audit rows (10 of them)
   land in round 1 with zero observed rework; study/tool rows (7 of them)
   and lander-tool rows (2 of them) land in round 3. The family, not the
   individual defect, predicts the round count — because the family predicts
   whether the brief carries a `FILES:` heading or a `CHANGE ONLY` label.
2. The long tail is concentrated and small in count but large in cost: 9 of
   23 marked rows (39.1%) take 3 rounds, and those 9 rows account for 18 of
   the 19 extra turns (94.7%, recomputed: 18/19). Removing the single
   parser cause (Option A) removes 18 of 19 extra turns in this evidence set.
3. The tail is a brief-format tax, not a code-quality tax. Every round-2/3
   row's ground is "changed files outside the brief's FILES" under
   `CHANGE ONLY`; the accepted workaround changed test files only, so the
   rework bought zero lander improvement. This is the same conclusion the
   census (48.8% of named send-backs) and the loop-economics study
   (21 extra turns) reached from independent angles.
4. The measured subset is heavier-tailed than the census floor predicts
   (mean 1.78 vs E[rounds] 1.31), and the reason is stated and measurable:
   the no-evidence bucket (76.2%) is selected out of the marked subset by
   construction. Closing that measurement gap needs the landing-events stream
   (Option C), not more docstring archaeology.
5. Lander latency is not where seat time goes. External AI-review median
   latency is 1.2-4.7 minutes per review event (source 6 above); one builder
   turn budget is 3600 s. Preventing one FIX round is worth ~12.8x one
   same-product review latency (recomputed: 3600/282). Optimising lander
   speed while leaving the parser trap in place optimises the small term.
6. The dominant seat-time losses are not FIX rounds at all: the 2026-12-09
   door-stall window (50 seats x 3600 s) and the 2026-12-10 unreadable-brief
   window (654 min) exceed the entire 19-turn rework cost. Keep the three
   buckets separate (H08: metric + baseline before the next cycle).

## RANKED recipe (scored; winner named)

Scoring: seat-turns saved per 23-row marked set at observed rates (one extra
turn = one AGENT_S = 3600 s = 1 seat-hour upper bound), build cost in
builder turns, risk of masking real defects. Scores 1 (worst) to 5 (best)
per column; net = gain - cost - risk penalty, derived from the tallies
above, not from preference.

| Rank | Option | Expected saving | Build cost | Risk | Scores G/C/R | Net |
|---|---|---|---|---|---|---|
| 1 (WINNER) | A. Accept `CHANGE ONLY` as a `FILES` alias in `files_of`/`_part_labels`, and emit a `FILES:` section in the brief mirror going forward | Removes the round-2/3 ground for 9 of 9 round-3 rows (18 of 19 extra turns); census outside-FILES class 20/172 | 1 builder turn (1 file + tests) | Low: alias widens what counts as declared; disjointness still enforced over the widened set | 5/5/5 | +9 |
| 2 | B. Pre-READY local lander self-check: builder runs land-gate + files-disjoint + added-lines leak scan + non-empty-diff check and pastes output before posting READY | Catches leak-email (14) + empty-diff (4) + residual outside-FILES locally; each catch saves ~1 full turn for seconds of scan (TEST_S 600 s cap exists) | 1-2 turns (script + brief line); depends on builder compliance every row | Medium: compliance drift; self-check with the un-fixed parser still forces test-only workarounds (needs A first) | 4/3/3 | +4 |
| 3 | C. Extend the lander round report tool with a `--by-family` distribution mode that aggregates rounds/ready/fix by family from a board export | Saves 0 seat-hours directly; converts the distribution above from a 23-row selected subset into a measured per-family number over the full board within one burst cycle (H08 baseline) | 1-2 turns (aggregation over existing `summarize_row` output) | Low: read-only measurement; risk is only delay if sequenced before A | 3/4/5 | +6 |
| — | D. Raise tries-per-FIX or turn budget (REJECTED) | Saves 0; pays more seat-hours per defect | 0 turns (one constant) | High: masks the parser defect, violates H03, and K05 still requires a new READY per FIX | 1/5/1 | -3 |

Winner: Option A, with B sequenced immediately after (A makes B's
files-disjoint leg truthful; B then catches the email/empty classes), and C
in parallel as measurement only. D is rejected explicitly so it is not
rediscovered as a shortcut.

## First executable builder step (Option A)

- File: `superleader/files_disjoint.py` — in `files_of` (line 405) /
  `_part_labels` (line 214), treat a `CHANGE ONLY` section label as
  equivalent to `FILES` (same entry parsing), so a brief carrying
  `CHANGE ONLY: \`path\`` declares its files; keep returning `[]` for
  briefs with neither label.
- Check (red first, then green): add cases to
  `tests/test_files_disjoint.py` proving (i) a `CHANGE ONLY` brief yields
  its declared files, (ii) a brief with neither label still yields `[]`,
  (iii) the round-3 cohort shape (test-file-only branch under a
  `CHANGE ONLY` brief) is no longer outside-FILES; run
  `python3 -m pytest tests/test_files_disjoint.py -q`, then the full suite
  `python3 -m pytest -q`.
- Done when: the 9 round-3 cohort docstrings' ground ("changed files outside
  the brief's FILES" under a `CHANGE ONLY` brief) reproduces as in-FILES
  under both headings, and the census outside-FILES count drops on the next
  lander pass over an unchanged branch set.

## Row note (for row t_2612101544431190fa; post verbatim)

Prior work reused: lander census 2026-12-10 (172 examined, 41 named, 20
outside-FILES), lander FIX-loop economics 2026-12-10 (rounds priced per
family, 21 extra turns), READY-proof quality 2026-12-10, lander FIX
taxonomy 2026-12-10, lander round report tool 2026-12-10 (per-row
rounds/ready/fix/grounds/verdict), files-disjoint parser lines 214/284/405,
supervisor seat budget and tries cap. Gap researched: rounds-to-land
distribution by row family from in-repo board proxies (23 marked test files:
13 round 1, 1 round 2, 9 round 3; mean 1.78 rounds vs census-floor
E[rounds] 1.31; tail concentrated in study/tool families). First executable
builder step: Option A — `superleader/files_disjoint.py` `files_of`/
`_part_labels` accept `CHANGE ONLY` as FILES alias; check
`python3 -m pytest tests/test_files_disjoint.py -q` (red-first cases listed
in the study), then full suite.
PY