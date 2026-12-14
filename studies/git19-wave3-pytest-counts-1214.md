# git19 wave3-pytest-counts 1214: SEEN pytest counts (5123-5305 this wave) vs outcome — variance is HEAD/cohort growth, not outcome

Study date: 2026-12-14

Slug: `git19-wave3-pytest-counts-1214` · Seat: git19 · This row: `t_2612140936455c3005`
(SL-GOAL study git19 wave3-pytest-counts [fill4-cycle387]; filed 2026-12-14 by row-id decode) ·
Scope: does the SEEN pytest pass count predict or reflect a row's outcome (LANDED / READY /
FIX / blocked), or is its variance explained by cohort, round, and measurement HEAD?

FILES: studies/git19-wave3-pytest-counts-1214.md (new; this file only)

## Stand-down check (measured 2026-12-14 this run, before the first body line)

`test -e studies/git19-wave3-pytest-counts-1214.md` -> ABSENT before this write;
`git log --all --oneline -- studies/git19-wave3-pytest-counts-1214.md` -> 0 lines.
No sibling landed this slug first, so this file is written. The pre-existing harness
`opencode.json` modification (present before this row's first edit) is outside this row's
brief and is not staged.

## STUDY note (five parts, written before the first body line of this row)

- **ASKS:** One new file answering, with dated hub/clone evidence and a ranked rule:
  SEEN pytest counts in the 5123-5305 range this wave vs outcome — what explains the
  variance, cohort/round or the row's own result? Done-when: question, method (row sets +
  time fields, bands), results table (n + medians/rates), ranked recipe with deciding
  numbers, limits/unscanned scope, >=5 dated citations, only this file changed, suite green.
- **BEST:** Reuse the in-clone dated suite lines already recorded by sibling cycle372 /
  cycle381 carriers and 2026-12-14 renewal baselines (tier M: payload-recorded suite line,
  not the hub SEEN tail), instead of inventing a hub export that is not in this clone.
  Format follows `studies/git35-verify-fix-rate-1214.md` (2026-12-14).
- **DATA:** 12 dated suite lines, 2026-12-13 to 2026-12-14 (Set A below), each with row id
  (filed time decoded from the id), passed/skipped/xfailed, and outcome stage at citation;
  plus the brief-only wave3 endpoints for row `t_2612140936455c3005` (2026-12-14).
- **PLAN:** (1) extract every dated in-clone suite line 2026-12-13..2026-12-14; (2) band by
  filed cohort + stated HEAD, never by outcome first; (3) test outcome/round against the
  bands; (4) rank the reporting rule by the deciding numbers.
- **DONE-10/10:** every Done-when line above met with its check's own output recorded in
  CHECK output below; any line the clone cannot support is marked unscanned, not claimed.

## Question

The brief for `t_2612140936455c3005` (2026-12-14) frames this wave's SEEN pytest counts as a
5123-5305 range. Do rows with higher SEEN passed counts land (or avoid FIX) more often, or
is the spread between 5123 and 5305 fully explained by *when / at which HEAD* the suite was
run — i.e. by sibling tests landing in between — plus the FIX round a carrier happened to be
re-measured in?

## Method

**Row sets.**

- **Set A — in-clone dated suite lines (tier M), n=12, 2026-12-13 to 2026-12-14.** The
  payload/carrier-recorded `python3 -m pytest -q` line of each row, as preserved in its
  landed carrier test or dated baseline note. This is a *proxy* for the hub SEEN note: the
  supervisor writes `SEEN: pytest on the branch: <tail> (agent %d s, model %s)` hub-side at
  `burst/supervisor.py:537` (read 2026-12-14), and no SEEN tail, agent-seconds, or model is
  in this clone (the board DB `.superleader/board.db` is gitignored; no JSON/CSV hub export
  exists in-tree — grep 2026-12-14). Set A therefore cannot measure true hub SEEN tails;
  it measures the same suite line the SEEN tail quotes.
- **Set B — brief-only wave3 endpoints (tier B), n=unattributed.** Row
  `t_2612140936455c3005` (2026-12-14) states the range 5123-5305 "this wave" and the
  2026-12-14T09:34:04-17Z LANDED batch (git36 `t_261214080618b5b3cc`, git27
  `t_2612140835084c0c65`, git19 `t_261214083506202a44`, git13 `t_261214083501620155`).
  Word-boundary grep `\b5305\b` over `*.py`/`*.md` in this clone on 2026-12-14: **0 hits**
  (substring hits are row ids such as `t_261212045305afbb35`, 2026-12-12). The 5305 endpoint
  and the four 09:34Z rows' own counts are therefore **unscanned in-clone**.

**Time fields.** Filed time decoded from the row id (`t_261214065638...` -> 2026-12-14T06:56:38Z),
the same decode prior studies use; measurement date as stated in the carrier (2026-12-14 for
all Dec-14 rows); HEAD sha where stated (4/12 rows: `04bd28e`, `1238abb`, `d3bd1c3`).
Most carriers state no measurement clock-time, so bands use *filed cohort + stated HEAD*,
never an inferred measurement instant. Outcome = stage at citation (landed first-try /
post-FIX READY-PATCH or READY carrier / pre-edit baseline), because that is what the dated
line itself records; final LANDED-vs-terminal-FIX per Set A row is not in-clone (see Limits).

**Bands.** B0 baseline 2026-12-13; B1 cycle372 filed 2026-12-14T06:56:23Z-06:57:12Z
(49-second filing spread); B2 cycle372 re-measured at later HEAD 2026-12-14; B3 renewal
baselines filed 2026-12-14T07:52:36Z and 07:52:42Z; B4 cycle381 filed 2026-12-14T08:35:04Z.
Statistics recomputed from the 12 lines on 2026-12-14 (medians/ranges/correlations below
are this study's arithmetic, not copied).

## Results table (n + medians/rates)

Set A rows, in band order. Passed/skipped/xfailed are the dated suite line; duration where stated.

| Band | Row (filed, decoded) | Passed | Skipped | Xfailed | Duration | Outcome stage at citation | Source |
|---|---|---:|---:|---:|---:|---|---|
| B0 2026-12-13 | `t_2612131123535caa5c` | 5094 | 4 | 312 | 85.29s | landed first-try | `studies/git27-wave300-landing-1213.md:149` |
| B1 2026-12-14T06:56:38Z | `t_261214065638a45cee` git20 | 5103 | 4 | 313 | 113.16s | FIX round 1 -> READY-PATCH round 2 | `tests/test_claim_wave_duration_1214.py:381` |
| B1 2026-12-14T06:56:33Z | `t_261214065633eba69b` git17 | 5106 | 4 | 314 | 157.04s | FIX round 2 -> READY-PATCH | `tests/test_git17_study_file_size_outcome_1214.py:386` |
| B1 2026-12-14T06:57:07Z | `t_26121406570722cf20` git30 | 5100 | 4 | 313 | 265.04s | FIX round 3 -> READY-PATCH | `tests/test_git30_file_outside_fixes_wave_1214.py:243` |
| B1 2026-12-14T06:57:12Z | `t_2612140657125e30b5` git33 | 5100 | 4 | 313 | — | FIX round 3 -> READY-PATCH (HEAD `d3bd1c3` + this file) | `tests/test_git33_conflicts_rebase_rate_1214.py:444` |
| B1 2026-12-14T06:56:23Z | `t_261214065623dcff72` git11 | 5123 | 4 | 316 | 112.41s | FIX rounds 1-2 -> READY-PATCH round 3 | `tests/test_git11_seen_ready_gap_wave_1214.py:65` |
| B1 2026-12-14T06:56:30Z | `t_261214065630e3211c` git15 | 5123 | 4 | 316 | 102.05s | FIX round 3 -> READY round 4 | `tests/test_git15_routed_vs_landed_share_1214.py:59` |
| B2 2026-12-14 (HEAD `04bd28e`) | `t_2612140822418a4ae4` renewal | 5158 | 4 | 322 | — | pre-edit baseline | `skills/superleader/references/verification-landing.md:5` |
| B2 2026-12-14T06:56:43Z filed, re-measured HEAD `04bd28e` | `t_261214065643c105bd` git23 | 5165 | 4 | 323 | 122.05s | FIX rounds 1-3 -> READY-PATCH round 4 | `tests/test_git23_checker_fix_rounds_wave_1214.py:407` |
| B3 2026-12-14T07:52:36Z | `t_261214075236513f95` | 5287 | 4 | 342 | 132.45s | pre-edit baseline | `skills/superleader/references/loop.md:5` |
| B3 2026-12-14T07:52:42Z | `t_26121407524226cef8` | 5287 | 4 | 342 | — | baseline at HEAD `1238abb` | `skills/superleader/references/delegation-briefs.md:5` |
| B4 2026-12-14T08:35:04Z | `t_261214083504254d00` git16 | 5293 | 4 | 343 | 95.98s | FIX round 1 -> READY-PATCH round 2 | `tests/test_git16_blocked_seat_workload_1214.py:57` |

**Band summary (this study's arithmetic on Set A, 2026-12-14).**

| Band | n | Passed median | Passed range | Xfailed median | Skipped | What the band shows |
|---|---:|---:|---|---:|---|---|
| B0 2026-12-13 baseline | 1 | 5094 | 0 | 312 | 4 | the one first-try LANDED row sits at the *lowest* count of the whole set |
| B1 cycle372 filed in 49s, 2026-12-14T06:56:23Z-06:57:12Z | 6 | 5104.5 | 23 (5100-5123) | 313.5 | 4/6 | filing time explains ~none of the 23-test spread inside one minute |
| B1+B2 git23 re-measured later same morning | +1 | 5106 (n=7 median) | 65 (5100-5165) | 316 | 4/7 | re-measurement at HEAD `04bd28e` (2026-12-14) adds the top of the cycle372 range |
| B2 renewal at HEAD `04bd28e` | 1 | 5158 | 0 | 322 | 4 | same stated HEAD as git23, 7 tests below it — carrier-file difference, not outcome |
| B3 07:52Z renewals | 2 | 5287 | 0 | 342 | 4/2 | two seats, identical line: count is a function of tree/HEAD, replicated exactly |
| B4 cycle381 08:35Z | 1 | 5293 | 0 | 343 | 4 | +6 over the 07:52 pair, 43 filed-minutes later on 2026-12-14 |
| **Set A overall** | **12** | **5123** | **199 (5094-5293)** | **316** | **4 in 12/12** | collected (passed+skipped+xfailed) grew 5410 -> 5640 (+230) |

Headline arithmetic (recomputed 2026-12-14): Set A passed median 5123 — coincidentally the
brief's lower endpoint (row `t_2612140936455c3005`, 2026-12-14) — range 199; correlation
(passed, xfailed) = 0.9998 over n=12; duration stated for n=9, median 113.16s, range
85.29-265.04s, correlation (passed, duration) = -0.236 (the slowest run, 265.04s, is a
5100 row, `tests/test_git30_file_outside_fixes_wave_1214.py:243`, 2026-12-14).

**Outcome and round explain nothing measurable in Set A.** All 11 Dec-14 rows (2026-12-14)
sit at the same outcome stage at citation — post-FIX READY-PATCH/READY carrier or pre-edit
baseline — while their counts span 5100-5293 (193). The single Dec-13 row is the only
first-try LANDED citation (5094, `studies/git27-wave300-landing-1213.md:149`, 2026-12-13)
and it is the minimum of the set. FIX round likewise does not order the counts: within
cycle372 (filed 2026-12-14T06:56:23Z-06:57:12Z) round-3 rows read 5100, 5100, 5123 and
round-4 rows read 5123, 5165 — round spans overlap fully, while stated HEAD (`04bd28e`
re-measure, 2026-12-14) sits at the top. This is a selection effect, not a causal read:
carriers exist in-clone precisely for post-FIX resubmits, so Set A is outcome-constant by
construction and any count->outcome claim from it would be circular.

## Ranked recipe (scored; winner first = do first)

1. **Never compare raw SEEN passed counts across cohorts or HEADs; normalise by band.**
   Report passed minus the band median (B1 2026-12-14: 5104.5; B3: 5287) or, better, the
   collected count at the measured HEAD. Deciding numbers: one filed minute spans 23 tests
   and the same outcome stage spans 193 (5100-5293, 2026-12-14), while the identical-tree
   07:52Z pair differs by 0 — so a raw gap of up to ~65 inside cycle372, or ~193 across
   2026-12-14, is HEAD-growth noise (sibling carriers landing), carrying no outcome signal.
2. **Gate on failed = 0 / exit code, and record HEAD + measurement time with every SEEN
   line.** The hub SEEN tail (`burst/supervisor.py:537`, read 2026-12-14) carries only the
   tail text, agent seconds, and model — no HEAD sha. Only 4/12 Set A citations (33.3%)
   state a HEAD (`04bd28e` 2026-12-14, `1238abb`, `d3bd1c3`); without it, a count cannot be
   placed in any band and rule 1 cannot be applied after the fact.
3. **Read skipped/xfailed as growth accounting, not quality movement.** Skipped is invariant
   (4 in 12/12 lines, 2026-12-13 to 2026-12-14) and xfailed tracks passed at r=0.9998 as
   carriers land (312 -> 343). A rising xfailed beside a rising passed is the suite growing
   (collected 5410 -> 5640), not rows getting worse.
4. **Do not use the 5305 endpoint as evidence until it is attributed.** `\b5305\b` has 0 hits
   in-clone on 2026-12-14; it is 12 above the last in-clone line (5293, filed
   2026-12-14T08:35:04Z) and 182 above the brief's 5123 floor (row `t_2612140936455c3005`,
   2026-12-14). Plausible as ~1h of further growth to the 09:34Z batch it is nonetheless
   unscanned: name the row + HEAD that produced 5305 before citing it.
5. **Join hub SEEN tails to final outcomes per row id before any count-vs-outcome claim.**
   Set A is outcome-constant (11/11 Dec-14 rows post-FIX or baseline, 2026-12-14) by
   carrier selection, so the honest verdict today is: variance explained by cohort/HEAD
   re-measurement = the full observed 199 range; variance explained by outcome = unscanned.
   The join (SEEN tail + landed/FIX state by row id) is the measurement that would change
   this ranking.

## Limits and unscanned scope

- **Hub SEEN tails unscanned.** True SEEN notes (tail + agent-seconds + model) are written
  hub-side at `burst/supervisor.py:537` (2026-12-14) and are not in this clone; Set A lines
  are payload-recorded proxies (tier M), declared as such above.
- **Wave3 endpoints unscanned in-clone.** The 5305 maximum and the four 2026-12-14T09:34:04-17Z
  LANDED rows' counts (`t_261214080618b5b3cc`, `t_2612140835084c0c65`, `t_261214083506202a44`,
  `t_261214083501620155`, per brief `t_2612140936455c3005`, 2026-12-14) have no dated suite
  line in this clone; no count-vs-outcome join for wave3 proper was possible.
- **No measurement clock-times.** 8/12 citations give a date (2026-12-14) but no instant, and
  only 4/12 state a HEAD; band order inside cycle372 is therefore by filed cohort + stated
  HEAD, and the within-49s spread (23 tests, 2026-12-14T06:56:23Z-06:57:12Z) is attributed
  to re-measurement time/HEAD by elimination, not by a recorded timestamp.
- **Small bands, selected sample.** Band n = 1-7; carriers survive in-clone only for
  post-FIX resubmits and renewal baselines, so Set A over-represents FIX rounds and cannot
  estimate a first-try rate. The Dec-13 first-try counterpoint is n=1
  (`studies/git27-wave300-landing-1213.md:149`, 2026-12-13).
- **Duration is seat/machine noise here.** n=9 durations, r(passed, duration) = -0.236
  (2026-12-14 arithmetic); the 265.04s outlier is a 5100 row. Duration explains none of the
  count variance and is reported only to close that hypothesis.
- Unscanned: sibling burst branches/worktrees beyond the landed carriers quoted above;
  cycles 383-386 study files (0 files in-clone on 2026-12-14); any SEEN line written after
  the 2026-12-14 freeze of this clone's HEAD.

## Sources (dated; reference date 2026-12-14)

- Brief row `t_2612140936455c3005` (2026-12-14): 5123-5305 range, 09:34Z LANDED batch ids.
- `studies/git27-wave300-landing-1213.md:149` (2026-12-13): 5094 passed, 4 skipped, 312 xfailed.
- `tests/test_claim_wave_duration_1214.py:381` (2026-12-14): 5103 passed.
- `tests/test_git17_study_file_size_outcome_1214.py:386` (2026-12-14): 5106 passed.
- `tests/test_git30_file_outside_fixes_wave_1214.py:243` (2026-12-14): 5100 passed, 265.04s.
- `tests/test_git33_conflicts_rebase_rate_1214.py:444` (2026-12-14): 5100 passed at HEAD `d3bd1c3`.
- `tests/test_git11_seen_ready_gap_wave_1214.py:65` (2026-12-14): 5123 passed.
- `tests/test_git15_routed_vs_landed_share_1214.py:59` (2026-12-14): 5123 passed.
- `tests/test_git23_checker_fix_rounds_wave_1214.py:407` (2026-12-14): 5165 passed at HEAD `04bd28e`.
- `skills/superleader/references/verification-landing.md:5` (2026-12-14): 5158 passed baseline.
- `skills/superleader/references/loop.md:5` (2026-12-14): 5287 passed, 342 xfailed baseline.
- `skills/superleader/references/delegation-briefs.md:5` (2026-12-14): 5287 passed at HEAD `1238abb`.
- `tests/test_git16_blocked_seat_workload_1214.py:57` (2026-12-14): 5293 passed, 343 xfailed.
- `burst/supervisor.py:537` (read 2026-12-14): hub-side SEEN note writer.
- Format precedent `studies/git35-verify-fix-rate-1214.md` (2026-12-14).

## FILES

- studies/git19-wave3-pytest-counts-1214.md (new, only changed file; the pre-existing
  harness `opencode.json` modification is not staged)

## CHECK

`test -f studies/git19-wave3-pytest-counts-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git19-wave3-pytest-counts-1214.md) -ge 5 && python3 -m pytest -q`

## CHECK output (measured, not claimed)

Checker sub-agent run, 2026-12-14: file exists (`FILE_OK`); dated-line count 83 (>=5);
`python3 -m pytest -q` exit 0, last line `5318 passed, 4 skipped, 348 xfailed in 81.49s`
(0 failed). `git status --short` shows only this new study file plus the pre-existing
harness `opencode.json` modification, which is not staged. Note: the live 5318 count
(2026-12-14) already exceeds the brief's 5305 endpoint — further evidence for rule 1:
the number moves with the tree, not with any single row's outcome.
