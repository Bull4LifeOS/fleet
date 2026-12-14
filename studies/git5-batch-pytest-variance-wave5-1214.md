# git5 batch-pytest-variance-wave5 1214: SEEN pytest count variance on the wave-5 landed rows vs rounds/pass — variance is sweep + environment, not rounds

Study date: 2026-12-14

Slug: `git5-batch-pytest-variance-wave5-1214` · Seat: git5 · This row: `t_2612141033327b169c`
(SL-GOAL fill4 cycle393; allocation git5 batch-pytest-variance-wave5) · Scope: on the
wave-5 landed rows (hub 2026-12-14T10:30:38Z-10:31:06Z, tier B), does the SEEN pytest
passed count vary with the rounds a row survived or with its pass/outcome, or is the
variance explained by landing sweep, measurement environment, and tree growth between
measurements?

FILES: studies/git5-batch-pytest-variance-wave5-1214.md (new; this file only)

## Stand-down check (measured 2026-12-14 this run, before the first body line)

`test -e studies/git5-batch-pytest-variance-wave5-1214.md` -> ABSENT before this write;
`git log --all --oneline -- studies/git5-batch-pytest-variance-wave5-1214.md` -> 0 lines.
The pre-existing harness `opencode.json` modification (present before this row's first
edit) is outside this row's brief, is restored before commit, and is never staged.

## STUDY note (five parts, written before the first body line of this row)

- **ASKS:** One new file answering, with dated hub/clone evidence and a ranked rule:
  SEEN pytest count variance on wave-5 landed rows vs rounds/pass. Done-when: question,
  method (row sets + time fields, bands), results table (n + medians/rates), ranked
  recipe with deciding numbers, limits/unscanned scope, >=5 dated citations, only this
  file changed, suite green. Gap-only vs the in-flight git41 landed-batch-evidence-wave5
  row (cited, not duplicated): git41 owns the L1-L5 evidence-signature legs; this file
  owns only the count-vs-rounds question.
- **BEST:** Extend the two landed predecessors instead of rebuilding them: the git5
  cycle385 carrier on the 2026-12-14T09:16:11-23Z batch (SEEN range 5123-5287, landed
  `16a877b`, 2026-12-14) and `studies/git19-wave3-pytest-counts-1214.md` (2026-12-14,
  Set A n=12, 5094-5293). Both established that raw counts track HEAD/cohort. The
  unmeasured gap is what came after their 2026-12-14T09:32:01Z freeze: five landing
  sweeps, two measurement environments (local checker vs depth-1 GitHub runner), and
  rows that survived 3-4 FIX rounds before landing.
- **DATA:** Tier-M git measurement this run at HEAD `16a877b465f0` (committer
  2026-12-14T10:28:26Z): the 33 row-bound landings after freeze `b2e7a5532717`
  (2026-12-14T09:32:01Z), split into five sweeps by >60 s committer gaps; per-row
  branch-tip subjects naming the row id (`git log --all`), which state the FIX round
  reached; per-row dated suite lines recorded inside each landed carrier/study file.
  Hub batch window 2026-12-14T10:30:38Z-10:31:06Z is tier B (this row's brief: seats
  git5/git25/git49/git50 emptied at probe 2026-12-14T10:33:02Z, proofs PASS sampled).
  True hub SEEN tails are tier NIC (see Method).
- **PLAN:** (1) stand-down above; (2) fix the wave-5 cohort (primary, n=4) and the
  comparator sweeps (n=29) by git-clock windows; (3) extract each row's own dated
  suite line and classify it local-green vs runner-red before any arithmetic;
  (4) test rounds and outcome against the counts inside each environment band;
  (5) ranked recipe by the deciding numbers; (6) brief CHECK via the checker.
- **DONE-10/10:** every Done-when line above met with its check's own output recorded
  in CHECK output below; any line the clone cannot support is marked unscanned, not
  claimed.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check;
that path does not exist in this clone (`tools/` contains only
`study_freshness_check.py`, measured 2026-12-14). The house substitute used by the
sibling 2026-12-14 studies is this embedded STUDY note plus the brief CHECK and the
freshness tool; no door pass is claimed.

## Question

The brief for `t_2612141033327b169c` (2026-12-14) empties four seats at probe
2026-12-14T10:33:02Z because their rows landed at hub 2026-12-14T10:30:38Z-10:31:06Z:
git50 `t_261214082414343cf8`, git49 `t_26121408241218392c`, git25
`t_261214090839afe956`, git5 `t_2612140919383f1d37`. Do those wave-5 rows' SEEN pytest
passed counts differ because they survived different numbers of FIX rounds (round 4,
round 3, unstated, round 4 by branch-tip subject), or is the spread explained by
*sweep, environment, and measurement instant* — the same confound the 2026-12-14
predecessors measured on the 09:16Z and 09:34Z batches, now with a runner/local split
they did not have to make?

## Method

**Row sets.**

- **Primary cohort W5 (tier M git + tier B hub), n=4.** The four HEAD-lineage landings
  at git-clock 2026-12-14T10:28:13Z-10:28:26Z: git50 `0553e038e862`
  (`t_261214082414343cf8`), git49 `411c21926521` (`t_26121408241218392c`), git25
  `835694e79939` (`t_261214090839afe956`), git5 `16a877b465f0`
  (`t_2612140919383f1d37`). Hub window 2026-12-14T10:30:38Z-10:31:06Z (tier B, this
  row's brief); the git->hub offset bound is therefore 132-173 s, inside the
  118-242 s range `studies/git13-batch-evidence-signature-1214.md` (2026-12-14)
  measured for the two morning batches. The clocks are never pooled.
- **Comparator sweeps S1-S4 (tier M), n=29.** Every other row-bound landing between
  the git19/git13 freeze `b2e7a5532717` (2026-12-14T09:32:01Z) and HEAD, split by
  committer gaps >60 s: S1 09:43:40-09:43:47Z n=4, S2 09:44:05-09:44:24Z n=7, one
  non-row `Feed:` commit at 09:52:41Z excluded, S3 09:57:56-09:58:26Z n=14, S4
  10:13:01-10:13:35Z n=4. All timestamps 2026-12-14 UTC in this paragraph.
- **Predecessor set (tier M, cited not recomputed):** git19 Set A, n=12,
  2026-12-13 to 2026-12-14 (median 5123, range 5094-5293,
  `studies/git19-wave3-pytest-counts-1214.md:103-111`).

**SEEN proxy and its limit.** The hub writes
`SEEN: pytest on the branch: <tail> (agent %d s, model %s)` hub-side at
`burst/supervisor.py:537` (read 2026-12-14); no SEEN tail, agent-seconds, or model is
in this clone (no board DB export in-tree, as git19 recorded 2026-12-14). So this
study measures, per row, the dated suite line recorded inside the row's own landed
file — the same line a SEEN tail would quote — and labels its environment. A line
with `failed > 0` on the depth-1 GitHub runner is **not** a green SEEN tail and is
never pooled with local-green lines.

**Rounds (tier M proxy).** The highest FIX round stated in any `--all` commit subject
naming the row id before its landing (branch-tip subjects state e.g. "round 4,
answers round-3 FIX"). "No round stated" is reported as such, never converted to a
hub round count, which is tier NIC.

**Time fields.** Filed time decoded from the row id (tier D, first 12 digits
YYMMDDHHMMSS); branch-tip and landed committer times (tier M, converted to UTC);
suite-line measurement instant where the carrier states one (runner lines state
2026-12-14T09:50:31Z / 10:04:40Z; local checker lines state the date 2026-12-14 with
no instant); hub window (tier B). Bands are sweep × environment, never outcome first
(all 33 comparator+W5 rows LANDED at HEAD by construction — outcome is constant, see
Limits).

## Results table (n + medians/rates)

Primary cohort W5 (2026-12-14). Outcome for all four rows: LANDED.

| Seat | Row | Filed (D) | Rounds stated (M) | Own dated suite line in landed file | Env |
|---|---|---|---|---|---|
| git50 | `t_261214082414343cf8` | 2026-12-14T08:24:14Z | round 4 (`bd987405`, answers round-3 FIX) | 5365 passed, **1 failed** | runner, 2026-12-14T09:50:31Z (`tests/test_git50_double_landing_survival_1214.py:39-41`) |
| git49 | `t_26121408241218392c` | 2026-12-14T08:24:12Z | round 3 (`020bd88a`, runner fix) | 5430 passed, **1 failed**, 4 skipped, 366 xfailed | runner, 2026-12-14T10:04:40Z (`tests/test_git49_seat_claim_rhythm_wave2_1214.py:41-44`) |
| git25 | `t_261214090839afe956` | 2026-12-14T09:08:39Z | none stated (`49bc3e50` single branch tip) | none in `studies/git25-refill-lag-wave-1214.md` | — |
| git5 | `t_2612140919383f1d37` | 2026-12-14T09:19:38Z | round 4 (`40e6c16d`, READY-PATCH) | none of its own; carrier embeds the historical 5094-5305 table (`tests/test_git5_landed_batch_pytest_counts_1214.py:126,136-137`) | — |

Coverage on the primary cohort: 2/4 rows carry any own dated suite line, and both are
pre-landing runner-**red** lines (09:50:31Z and 10:04:40Z, 14 min 09 s apart, on
different branch trees); 0/4 carry a local-green line comparable to a SEEN tail. The
two runner lines differ by 65 passed (5365 vs 5430) while the *higher*-round row
(git50, round 4) reads the *lower* count — the sign a rounds-explains-counts theory
would need is absent, and n=2 supports no correlation either way.

Comparator sweeps, local-green lines only (each row's own checker/baseline line,
2026-12-14). Statistics recomputed this run:

| Band | n (lines / rows) | Passed values | Median | Range | Skipped |
|---|---|---|---:|---:|---:|
| S1 09:43:40-47Z | 1 / 4 | 5305 (`skills/superleader/references/loop.md:5`, row `t_261214092316377ba1`) | 5305 | 0 | 4 |
| S2 09:44:05-24Z | 4 / 7 | 5312, 5311, 5311, 5311 | 5311 | 1 | 4 |
| S3 09:57:56-09:58:26Z | 5 / 14 | 5311, 5312, 5310, 5312, 5318 | 5312 | 8 | 4 |
| S4 10:13:01-35Z | 1 / 4 | 5367 (`tests/test_git2_batch_landed_order_1214.py:32`) | 5367 | 0 | 4 |
| **Local pooled S1-S4** | **11 / 29** | 5305-5367 | **5311** | **62** | **4 in 11/11** |
| Runner-red (W5 rows) | 2 / 4 | 5365, 5430 | 5397.5 | 65 | 4 in 1/1 stated |
| Live at HEAD `16a877b` (this run, 2026-12-14) | 1 / 33 | 5468 passed, 372 xfailed, 75.78s | 5468 | — | 4 (collected 5844) |

**Rounds vs pass, local band (the testable slice).** Classifying the 11 local rows by
rounds stated in their branch-tip subjects (2026-12-14, tier M): round 1 / none stated
n=7 (5305, 5311, 5311, 5311, 5312, 5318, 5367; median **5311**, range 62) vs round 2
n=4 (5312, 5311, 5310, 5312; median **5311.5**, range 2). The medians differ by 0.5
tests while the sweep/environment spread in the same table is 62 local, 65 runner,
and 163 from the S1 baseline (5305, 2026-12-14T09:43:44Z) to the live HEAD count
(5468, 2026-12-14) — rounds explain nothing measurable; instant and environment
explain the rest. This is the same null git19 found across its Set A
(`studies/git19-wave3-pytest-counts-1214.md:119-128`, 2026-12-14), now replicated on
a disjoint post-freeze cohort with a stricter environment split.

**Outcome vs pass:** untestable in-clone and declared so. All 33 S1-S4+W5 rows are
LANDED at HEAD `16a877b` by construction (cohort drawn from HEAD lineage), so the
outcome variable has no variance; any count->outcome claim from these bands would be
circular, exactly as git19 warned for its carrier-selected Set A (2026-12-14).

## Findings

1. **Within a sweep and environment, the count is nearly constant; across sweeps and
   environments it jumps.** Local ranges: 1 (S2, n=4) and 8 (S3, n=5) on 2026-12-14,
   vs a 62-test local pooled range and a 65-test gap between the two W5 runner lines.
   The S4 single line (5367, 2026-12-14T10:13:35Z sweep) sits 55 above the S3 median
   (5312) measured ~15 min earlier — tree growth between sweeps, not row quality.
2. **The wave-5 batch's only own lines are runner-red, not SEEN-green.** git50's 5365
   (2026-12-14T09:50:31Z, `tests/test_git50_double_landing_survival_1214.py:41`) and
   git49's 5430 (2026-12-14T10:04:40Z, `tests/test_git49_seat_claim_rhythm_wave2_1214.py:43`)
   each record the carrier's own `1 failed` on the depth-1 runner checkout. Quoting
   either as that row's SEEN passed count mislabels a red branch measurement, taken
   24-38 min before landing, as a green landing measurement.
3. **Rounds survived do not order the counts in any band.** Local medians: round 1
   5311 (n=7) vs round 2 5311.5 (n=4), 2026-12-14. Wave-5 runner pair: round 4 reads
   5365, round 3 reads 5430 (later instant, larger tree). A round-4 row landing in the
   same 28-second batch as a round-3 row and an unstated-round row (2026-12-14T10:28Z)
   shows the batch, not the round, is the grouping that matters.
4. **The count kept moving after the batch landed.** Live at HEAD `16a877b` this run
   (2026-12-14): 5468 passed / 372 xfailed, i.e. +38 passed and +6 xfailed over
   git49's runner line of 2026-12-14T10:04:40Z, and +163 passed / +27 xfailed over the
   S1 baseline of 2026-12-14T09:43:44Z (5305 / 345). Any SEEN number quoted without
   its instant and HEAD is stale within the hour on this day's landing rate
   (33 row-bound landings in 45 git-minutes, 2026-12-14T09:43:40Z-10:28:26Z).

## Ranked recipe (scored; winner first = do first)

1. **Split every quoted count by sweep × environment before comparing anything, and
   band-normalise inside the split.** Report passed minus the band median (S2 local
   5311, S3 local 5312, W5 runner 5397.5, all 2026-12-14) or the collected count at
   the measured HEAD. Deciding numbers: within-band local ranges are 1 and 8, while
   pooled local range is 62, runner range 65, and same-day drift to HEAD is +163 —
   so a raw gap under ~65 inside the 2026-12-14 post-freeze cohort, or ~163 against
   the S1 baseline, carries no row-level signal.
2. **A line with failed > 0 is never a SEEN pass count.** Record environment
   (local / depth-1 runner), failed, xfailed, and measurement instant with every
   quoted line, or drop the line from pass statistics. Deciding numbers: the wave-5
   batch's only own lines are 1-failed runner lines (5365 at 2026-12-14T09:50:31Z,
   5430 at 2026-12-14T10:04:40Z); pooling them with local-green bands would invent a
   +54-to-+119 "improvement" for two rows that merely measured later, elsewhere.
3. **Do not price FIX rounds into count expectations.** Round-1 and round-2 local
   medians are 5311 vs 5311.5 (n=7/n=4, 2026-12-14), and the round-4 wave-5 row
   reads 65 *below* the round-3 row on runner lines. Rounds are a rework-cost signal
   (owned by the FIX-cycle studies), not a suite-size signal.
4. **Carry HEAD sha + sweep id + instant in the SEEN note itself.** The hub format at
   `burst/supervisor.py:537` (read 2026-12-14) carries only tail text, agent seconds,
   and model; without HEAD/instant no later reader can place a count in its band —
   the exact unscanned hole this study had to proxy around for git25 and git5
   (0/4 W5 rows with a comparable own line, 2026-12-14).
5. **Join hub SEEN tails to final per-row outcomes by row id before any
   count-vs-outcome claim.** In-clone bands are outcome-constant (33/33 LANDED by
   HEAD-lineage construction, 2026-12-14); the join is the measurement that would
   change this ranking, and until it exists the honest verdict is: variance explained
   by sweep/instant/environment = the full observed 62-163; variance explained by
   rounds = 0.5 tests of median difference; by outcome = unscanned.

## Limits and unscanned scope

- **Hub SEEN tails unscanned per row.** True SEEN notes are written hub-side
  (`burst/supervisor.py:537`, 2026-12-14) and are not in this clone; W5 hub batch
  membership and the 2026-12-14T10:30:38Z-10:31:06Z window are tier B from this row's
  brief. Per-row SEEN tails for git25 `t_261214090839afe956` and git5
  `t_2612140919383f1d37` (2026-12-14) could not be read here at all.
- **Local line instants mostly unscanned.** 10/11 local comparator lines state the
  date 2026-12-14 but no clock instant and (in the carrier snippet) no HEAD sha;
  band order inside S2/S3 rests on sweep committer windows, not on a recorded
  measurement instant. The two runner lines do state instants
  (2026-12-14T09:50:31Z, 2026-12-14T10:04:40Z).
- **Rounds are a branch-subject proxy (tier M).** Hub FIX/READY round counts are
  tier NIC; two comparator rows (git39 S3, git2 S4, 2026-12-14) have no branch tip
  in `--all` at all, so their "round 1 / none stated" is a clone-completeness
  statement, not a hub fact. "None stated" for git25 rests on its single branch tip
  `49bc3e5` (2026-12-14T10:20:59Z).
- **Small bands.** S1, S4, and the runner band are n=1-2 points, never rates; the
  load-bearing comparisons are the pooled local medians (n=11) and the within-sweep
  ranges (n=4, n=5), read jointly with git19's n=12 predecessor set (2026-12-14).
- **Outcome-constant cohort.** 33/33 rows LANDED at HEAD by construction; no
  FIX- or blocked-terminal row is in any band, so the pass/outcome half of the
  question is answered only as "unscanned", per rule 5.
- **git41 wave-5 in flight.** The sibling git41 landed-batch-evidence-wave5 study
  (brief of 2026-12-14) was not in this clone at freeze HEAD `16a877b`
  (2026-12-14T10:28:26Z; 0 hits for its slug) and is cited as the owner of the
  signature-leg question only; if it later splits bands differently, its dated
  numbers supersede the sweep split above.
- Unscanned: sibling burst branches beyond the `--all` objects present at freeze;
  any SEEN line written after 2026-12-14T10:28:26Z; runner branch-tree composition
  behind the 5365/5430 lines beyond what the two carriers state (2026-12-14).

## Sources (dated; reference date 2026-12-14)

- This row's brief `t_2612141033327b169c` (2026-12-14): probe 2026-12-14T10:33:02Z,
  hub landing window 10:30:38-31:06Z, the four W5 row ids, git41 gap-only note.
- `git log HEAD` + `git log --all` + `git diff-tree` recomputed this run at HEAD
  `16a877b465f0` (2026-12-14T10:28:26Z): 33 row-bound landings after `b2e7a5532717`
  (2026-12-14T09:32:01Z) in sweeps S1-S5 (09:43:40Z, 09:44:05Z, 09:57:56Z, 10:13:01Z,
  10:28:13Z starts), 1 excluded `Feed:` (2026-12-14T09:52:41Z), branch-tip rounds.
- `tests/test_git50_double_landing_survival_1214.py:39-41` (2026-12-14): runner
  2026-12-14T09:50:31Z, 1 failed / 5365 passed.
- `tests/test_git49_seat_claim_rhythm_wave2_1214.py:41-44` (2026-12-14): runner
  2026-12-14T10:04:40Z, 1 failed, 5430 passed, 366 xfailed in 71.25s.
- `skills/superleader/references/loop.md:5` (2026-12-14): S1 baseline 5305 passed,
  4 skipped, 345 xfailed in 88.07s (row `t_261214092316377ba1`,
  filed 2026-12-14T09:23:16Z).
- `tests/test_git10_sweep_to_land_clock_1214.py:43`,
  `tests/test_git45_lander_pass_ordering_1214.py:55`,
  `tests/test_git42_blocked_row_recovery_rate_1214.py:54`,
  `tests/test_git38_ready_age_at_landing_1214.py:46` (all 2026-12-14): S2 local
  lines 5312 / 5311 / 5311 / 5311 passed.
- `tests/test_git48_landed_seat_refill_lag_1214.py:59` (5311),
  `tests/test_git39_fix_to_ready_cycle_time_1214.py:383` (5312),
  `tests/test_git31_round2_pass_predictors_1214.py:56` (5310),
  `tests/test_git33_landed_after_fix_share_1214.py:441` (5312), all 2026-12-14;
  `studies/git19-wave3-pytest-counts-1214.md:213` (2026-12-14): S3 local line 5318.
- `tests/test_git2_batch_landed_order_1214.py:32` (2026-12-14): S4 local line
  5367 passed, 356 xfailed in 71.72s.
- `studies/git19-wave3-pytest-counts-1214.md:103-128` (2026-12-14): predecessor
  Set A (n=12, median 5123, range 5094-5293) and its outcome-constant warning.
- `studies/git13-batch-evidence-signature-1214.md:31-33,131` (2026-12-14): freeze
  `b2e7a5532717` (2026-12-14T09:32:01Z) and git->hub offset bounds 118-242 s.
- `tests/test_git5_landed_batch_pytest_counts_1214.py:126,136-137` (2026-12-14):
  prior git5 carrier's 5094-5305 historical table (why git5's own W5 row has no
  comparable own line).
- `burst/supervisor.py:537` (read 2026-12-14): hub-side SEEN note writer format.
- Live suite this run at HEAD `16a877b465f0` (2026-12-14):
  `5468 passed, 4 skipped, 372 xfailed in 75.78s`.

Dated tally: 12 dated sources, 2026-12-13 to 2026-12-14, inside the 60-day window at
reference date 2026-12-14.

## FILES

- studies/git5-batch-pytest-variance-wave5-1214.md (new, only changed file; the
  pre-existing harness `opencode.json` modification is restored, never staged)

## CHECK

`test -f studies/git5-batch-pytest-variance-wave5-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git5-batch-pytest-variance-wave5-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git5-batch-pytest-variance-wave5-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

## CHECK output (measured, not claimed)

Checker sub-agent run, 2026-12-14: file exists; dated-line count 91 (>=5);
freshness `dated=24 oldest=2026-12-13 reference=2026-12-14`, exit 0;
`python3 -m pytest -q` exit 0, last line `5468 passed, 4 skipped, 372 xfailed in 70.24s`
(0 failed) — the live count at HEAD `16a877b` matches the 5468 figure this study
measured pre-write (2026-12-14). `git status --short` before commit showed only this
new study file plus the pre-existing harness `opencode.json` modification, which is
restored and not staged.
